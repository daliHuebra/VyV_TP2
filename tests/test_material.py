import pytest
from biblioteca.material import Material, EstadoMaterial

# --- PASO 1: Subclase de prueba concreta mínima (Test Double) ---
class MaterialStub(Material):
    def prestar(self, dni: str, dias: int) -> str:
        self._estado = EstadoMaterial.PRESTADO
        self._lector = dni
        return "OK"

    def devolver(self) -> None:
        self._estado = EstadoMaterial.DISPONIBLE
        self._lector = None

# --- PASO 2: Test de métodos concretos ---
class TestMaterialMetodosConcretos:
    
    @pytest.fixture
    def material(self):
        return MaterialStub("Rayuela", "Julio Cortázar", 1963)

    # --- Test de get_estado() ---
    def test_get_estado_inicial(self, material):
        assert material.get_estado() == EstadoMaterial.DISPONIBLE

    # --- Test de reservar() ---
    def test_reservar_exito(self, material):
        material.reservar("36.634.675")
        assert material.get_estado() == EstadoMaterial.RESERVADO

    # --- Tests de dar_de_baja()  ---
    def test_dar_de_baja_desde_DISPONIBLE(self, material):
        # 1: Desde Disponible (Estado inicial de la fixture)
        material.dar_de_baja()
        assert material.get_estado() == EstadoMaterial.BAJA

    def test_dar_de_baja_desde_RESERVADO(self, material):
        # 2: El objeto pasa a RESERVADO primero
        material.reservar("36.634.675")
        material.dar_de_baja()
        assert material.get_estado() == EstadoMaterial.BAJA

    def test_dar_de_baja_desde_PRESTADO_lanza_error(self, material):
        # 3: El objeto pasa a PRESTADO
        material.prestar("36.634.675", 5)
        with pytest.raises(PermissionError, match="Prestado: no se puede dar de baja"):
            material.dar_de_baja()

from abc import ABC, abstractmethod

# --- PASO 4: Suite Heredada (Definición 2.11) ---
class TestMaterialContrato(ABC):
   
    @abstractmethod
    def crear_material(self) -> Material:
        """Fixture abstracto: las subclases deben retornar una instancia concreta"""
        pass

    # Caso heredado 1: Verificar cambio de estado tras préstamo
    def test_contrato_prestar_cambia_estado_a_prestado(self):
        m = self.crear_material()
        m.prestar("36.634.675", 7)
        assert m.get_estado() == EstadoMaterial.PRESTADO

    # Caso heredado 2: Verificar que devolver limpia los datos del lector
    def test_contrato_devolver_limpia_lector(self):
        m = self.crear_material()
        m.prestar("36.634.675", 7)
        m.devolver()
        assert m._lector is None
        assert m.get_estado() == EstadoMaterial.DISPONIBLE

    # Caso heredado 3: Verificar que el título nunca sea vacío (Propiedad del constructor)
    def test_contrato_datos_basicos_consistentes(self):
        m = self.crear_material()
        assert len(m._titulo) > 0
        assert m._anio >= 1400

# --- PASO 5: Ejecución sobre una subclase concreta ---
# Al heredar de TestMaterialContrato, esta clase "recibe" los 3 tests de arriba
class TestMaterialStubReal(TestMaterialContrato):
    def crear_material(self):
        return MaterialStub("El Principito", "Antoine de Saint-Exupéry", 1943)

# --- CONSIGNA 5: Test de Modalidad ---
def test_instanciacion_directa_falla():
    with pytest.raises(TypeError):
        # No se puede instanciar porque tiene métodos abstractos
        Material("Mafalda 1", "Quino", 1964)
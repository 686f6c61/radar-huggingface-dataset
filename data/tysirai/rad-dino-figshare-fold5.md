# tysirai/RAD-DINO-Figshare-fold5

## Resumen

RAD-DINO-Figshare-fold5 (v1) es un modelo de clasificación multiclase de imágenes médicas cerebrales publicado por TysirAI bajo el identificador `tysirai/RAD-DINO-Figshare-fold5`. Se trata de un modelo del tipo "rebuild": un encoder RAD-DINO congelado (procedente de `microsoft/rad-dino`) al que se le ha añadido una cabeza lineal de regresión logística entrenada para distinguir tres tipos de tumor cerebral: meningioma, glioma y tumor pituitario. El problema que resuelve es, por tanto, el triaje y la clasificación automatizada de imágenes de resonancia magnética cerebral en esas tres categorías.

El componente de clasificación se ha ajustado sobre la partición de entrenamiento del protocolo `brain/figshare-fold5@v1` (2421 filas de los folds 1 a 4 del dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`) y se evalúa sobre el fold 5, no visto durante el ajuste, obteniendo un balanced accuracy de 0,831. Es relevante porque demuestra un patrón de reutilización de encoders médicos preentrenados con datos torácicos (RAD-DINO) para una tarea craneal mediante un probe lineal muy ligero, con pesos del encoder verificados por SHA-256 y trazabilidad completa de licencias y datos.

El modelo se distribuye en formato TysirAI (librería `tysirai`, versión mínima 0.1.7) y su tamaño de repositorio es de 0,0 GB porque solo contiene la cabeza lineal (`head.safetensors`), descargándose los pesos del encoder desde el repositorio original de Microsoft en la primera carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder RAD-DINO congelado + cabeza lineal de regresión logística sobre características estandarizadas |
| Parametros totales | no disponible (el repositorio apenas ocupa 0,0 GB; el encoder se descarga aparte) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin modalidad textual) |
| Licencia | MIT para los pesos; Apache-2.0 para el código; datos de entrenamiento mixtos con CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (`head.safetensors` local; `model.safetensors` del encoder descargado desde `microsoft/rad-dino`) |

## Arquitectura y entrenamiento

El modelo combina dos piezas. Por un lado, el encoder visual `tysirai/RAD-DINO@v2`, idéntico al original `microsoft/rad-dino` descrito en Perez-Garcia et al., *Exploring scalable medical image encoders beyond text supervision* (Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w), preentrenado con grandes corpus de radiología torácica: MIMIC-CXR, CheXpert, NIH-ChestXray14, PadChest y BRAX. Este encoder se mantiene congelado durante el ajuste de la tarea cerebral. Por otro lado, una cabeza lineal implementada como regresión logística de scikit-learn sobre características estandarizadas, con el escalado integrado en la propia cabeza.

El ajuste sigue la receta `probe/1` definida en `src/tysirai/packs/brain/recipes/rad-dino-figshare-v1.yaml`. El hiperparámetro de regularización C = 0,001 se seleccionó maximizando el balanced accuracy sobre una submuestra de 256 filas (10 % de los pacientes de los folds 1 a 4, semilla 0) y, a continuación, la cabeza se reentrenó con todas las 2421 filas de esos cuatro folds. El modelo corresponde al fold 5 de una validación cruzada de cinco particiones: no debe evaluarse sobre otro fold porque habría visto esos datos durante el entrenamiento.

## Capacidades

- Clasificación de imágenes médicas cerebrales en tres clases: meningioma, glioma y tumor pituitario.
- Salida directa con `cls:logits` (tensor B×C), `cls:probs` (opcional) y `cls:label` (índice de clase predicha).
- Interfaz simple de un único slot de entrada `images` de tipo imagen, pensada para lotes de slices individuales.
- Uso como feature extractor congelado para análisis de características radiológicas.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento ni de capacidades de audio o visión genérica más allá de la clasificación entrenada.
- Fidelidad numérica garantizada frente a la implementación de referencia: atol 0,0001 y rtol 0 en `cls:probs`, atol 0,001 en `cls:logits` y exactitud bit a bit en `cls:label`.

## Casos de uso

- Triaje preliminar de resonancias cerebrales: el modelo puede etiquetar slices individuales como meningioma, glioma o tumor pituitario, permitiendo priorizar los estudios que requieren revisión radiológica inmediata.
- Segunda opinión en flujos de investigación clínica: integrado en pipelines de estudio retrospectivo, sirve para estratificar cohortes de imágenes por tipo de tumor antes de análisis más profundos.
- Construcción de conjuntos etiquetados a gran escala: al ser un probe lineal de bajo coste, puede aplicarse a miles de slices para generar etiquetas preliminares que luego revisa un especialista.
- Validación metodológica de encoders médicos: permite reproducir el protocolo de validación cruzada fold5 y compararlo con otros encoders o cabezas entrenados sobre el mismo dataset Figshare.
- Referencia de investigación en aprendizaje por transferencia: útil para estudiar hasta qué punto un encoder entrenado con radiología torácica (RAD-DINO) conserva información útil para tareas cerebrales.
- Integración en cuadernos de análisis exploratorio: la API de tres líneas (`tysirai.load`, `model(images=...)`) facilita el uso en notebooks de investigación sin infraestructura de despliegue compleja.
- Evaluación de reproducibilidad: los pesos del encoder se verifican por SHA-256 contra un commit fijado, lo que lo hace apto para experimentos que exijan trazabilidad exacta de artefactos.

## Benchmarks y rendimiento

Métricas publicadas por el autor para el fold 5 del protocolo `brain/figshare-fold5@v1`:

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,831 (intervalo del 95 %: 0,802 a 0,861; remuestreo de slices) |
| Accuracy | 0,841 |
| Macro F1 | 0,826 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación; al tratarse de un encoder RAD-DINO congelado más una cabeza lineal, el consumo depende del tamaño del lote de slices y de la implementación del encoder de Microsoft.
- GPU recomendadas: no disponibles de forma explícita; por el tipo de modelo (encoder visual) cabría esperar ejecución correcta en GPU de gama media y alta (RTX 3090/4090, A100, H100), aunque no hay cifras publicadas que lo confirmen.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: la única vía documentada es la librería `tysirai` (versión 0.1.7 o superior), con carga de pesos mediante `tysirai.load("hf://tysirai/RAD-DINO-Figshare-fold5@v1")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Contexto / modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/RAD-DINO-Figshare-fold5 | Encoder RAD-DINO congelado + cabeza logística | Clasificación de tumor cerebral en 3 clases | Imagen (slices) | MIT (pesos), Apache-2.0 (código) | Hugging Face, librería `tysirai` |
| tysirai/RAD-DINO-Figshare (fold 1) | Mismo esquema, fold 1 | Igual | Imagen (slices) | MIT | Hugging Face |
| microsoft/rad-dino | Encoder visual de radiología torácica | Extracción de características / clasificación torácica | Imagen (radiografías de tórax) | No indicada en la información disponible | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables de clasificación de tumores cerebrales entrenados con este dataset concreto.

## Limitaciones y advertencias

- Uso exclusivo en investigación; no está destinado a diagnóstico clínico.
- Solo debe evaluarse sobre el fold 5; el modelo fue entrenado con los folds 1 a 4 y puntuarlo en ellos produciría resultados artificialmente inflados.
- El intervalo de confianza del balanced accuracy (0,802-0,861) se calculó remuestreando slices, no pacientes; un análisis a nivel de paciente daría un intervalo más amplio.
- La cabeza lineal se ha entrenado solo con ~2400 filas, lo que limita su robustez frente a distribuciones de imagen distintas a las del dataset Figshare.
- El encoder base se preentrenó con radiología torácica, por lo que su representación puede no ser óptima para imágenes cerebrales; los autores no reportan comparación con encoders específicamente cerebrales.
- No se documentan sesgos demográficos ni de adquisición en la model card.
- Riesgo de alucinación no aplica en el sentido textual, pero sí existe riesgo de clasificaciones erróneas en slices fuera del dominio de entrenamiento.
- La licencia MIT de los pesos convive con licencias Apache-2.0 del código y CC-BY-4.0 de los datos Figshare; cualquier uso comercial debe revisar la compatibilidad de todas las capas.
- Los pesos del encoder no están en el repositorio: la primera carga descarga `model.safetensors` desde `microsoft/rad-dino` en un commit fijado, lo que introduce una dependencia de red y de disponibilidad del repositorio original.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/RAD-DINO-Figshare-fold5
- Encoder original: https://huggingface.co/microsoft/rad-dino
- Pesos del encoder (commit fijado): https://huggingface.co/microsoft/rad-dino/resolve/110cbc18d5133582e320b43d53bf5c44e410c936/model.safetensors
- Paper: Perez-Garcia et al., *Exploring scalable medical image encoders beyond text supervision*, Nature Machine Intelligence, 2025, doi:10.1038/s42256-024-00965-w
- Dataset de entrenamiento: https://huggingface.co/datasets/tysirai/Figshare-Brain-Tumor-Cls
- Modelo hermano (fold 1): https://huggingface.co/tysirai/RAD-DINO-Figshare

# Staryo40/itbcatproject-identifier

## Resumen

`itbcatproject-identifier` es un artefacto de modelos ONNX publicado por el usuario Staryo40 en Hugging Face, no un modelo de lenguaje generativo. Se trata de un paquete de despliegue que agrupa dos redes neuronales de visión por computador —un detector de objetos de la familia D-FINE (variante `nano-coco`) y un extractor de embeddings de la familia DINOv2 (variante `large`)— junto con ficheros de configuración y umbrales de decisión. El objetivo declarado es la identificación de gatos: el detector localiza instancias y el embedder genera vectores que permiten comparar y reconocer individuos concretos.

El repositorio sigue una convención de nombres estricta (`<modelo>_<variante>_<precisión>_<entrenamiento>[_<fecha>]_<commit>`) y un contrato de artefacto documentado en `Planning/IdentifierContract.md`, con un `MANIFEST.json` que registra versiones, hashes SHA-256 y tamaños de cada fichero. La versión actual usa pesos preentrenados en fp32, sin fine-tuning propio, con commits upstream `066438d` (D-FINE) y `47b73ee` (DINOv2).

Es relevante por su enfoque de ingeniería de despliegue: separa modelos, settings y métricas de evaluación en carpetas versionadas, permite cambiar el método de agregación de puntuaciones (`max`, `mean`, `soft_max`) por configuración y exige re-embeddear el catálogo cuando cambia el modelo. No obstante, la información pública es mínima: cero descargas, cero likes, sin licencia declarada y sin model card en sentido convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes ONNX: detector D-FINE (nano-coco) y embedder DINOv2 (large) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de visión, no de texto) |
| Tipos de cuantizacion | fp32 en la versión actual; fp16 e int8 mencionados como futuros |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`model.onnx` + `model.json` por modelo) |

## Arquitectura y entrenamiento

El artefacto combina dos componentes con roles distintos. El detector pertenece a D-FINE en su variante `nano-coco`, un detector de objetos basado en transformers con mecanismo de refinamiento de distribución (D-FINE se caracteriza por refinar las predicciones de bounding boxes mediante transformaciones de distribución). El embedder es DINOv2 en variante `large`, un modelo auto-supervisado de representación visual que produce embeddings de imagen útiles para comparación por similitud. Ambos se exportan a ONNX y se acompañan de un `model.json` con nombres y formas de tensores, preprocesado, decodificación y procedencia.

No hay evidencia de entrenamiento propio ni de fine-tuning: los pesos son `pretrained` según la convención de nombres, y la fecha solo aparecería en variantes `ft`. El ajuste real del sistema reside en los umbrales de decisión de `settings.json`, que se reajustan cuando cambian los datos o la configuración y cuyas métricas se guardan en `eval.json`. La agregación de puntuaciones entre detecciones se selecciona con `match.aggregation`. No se documentan número de tokens, composición del dataset ni uso de RLHF/DPO, lo cual es coherente con modelos de visión.

## Capacidades

- Detección de objetos: localización de gatos (y potencialmente otras clases COCO) mediante D-FINE nano.
- Extracción de embeddings visuales: representación vectorial de recortes de imagen mediante DINOv2 large.
- Identificación de individuos: comparación de embeddings contra un catálogo previamente indexado, con umbrales por método de puntuación.
- Decisión con nivel de confianza: umbral de coincidencia y umbral de consulta ("ask threshold") por método (`max`, `mean`, `soft_max`).
- Versionado y trazabilidad: `MANIFEST.json` con sha256 y tamaño por fichero, `matcher_version` y versión por detección almacenada.
- Despliegue multiplataforma: inferencia vía ONNX Runtime en cualquier lenguaje, con implementación de referencia en Python (`catgo_ref/`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Identificación de gatos domésticos en un hogar: el detector recorta la instancia y el embedder genera un vector que se compara contra el catálogo; útil para alimentadores automáticos o puertas selectivas.
- Gestión de colonias felinas: registro fotográfico de individuos y reconocimiento posterior para seguimiento de salud o censo, aprovechando el versionado de settings para recalibrar umbrales con nuevos datos.
- Aplicación móvil o de escritorio con ONNX Runtime: el formato ONNX permite ejecutar el pipeline en dispositivos sin infraestructura de servidor GPU.
- Integración en pipelines de investigación: la implementación de referencia en Python y el contrato de artefacto facilitan reproducir experimentos y comparar variantes de detector o embedder.
- Auditoría de modelos desplegados: los hashes SHA-256 del manifiesto permiten verificar que los pesos en producción coinciden con los evaluados.
- Prototipado de reconocimiento visual de individuos en otras especies: sustituyendo el catálogo y reajustando umbrales, el mismo artefacto sirve como base para identificación de animales en general.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El fichero `eval.json` contiene métricas sobre los datos con los que se ajustaron los umbrales, pero sus valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio pesa 1,2 GB en fp32, lo que sugiere que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponible; al ejecutarse con ONNX Runtime puede usar CPU, GPU NVIDIA (CUDA/TensorRT) o aceleradores alternativos.
- GPU de consumo: previsiblemente compatible con RTX 3060 en adelante por el tamaño del artefacto, aunque no se confirma en la documentación.
- Despliegue: ONNX Runtime es la vía documentada; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Componentes | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| itbcatproject-identifier | D-FINE nano + DINOv2 large | ONNX | no disponible | Hugging Face, 0 descargas |
| D-FINE (upstream) | Detector de objetos | PyTorch | según repositorio upstream | Público |
| DINOv2 (upstream) | Embedder visual | PyTorch | según repositorio upstream | Público |
| Alternativas de re-identificación animal | Pipelines específicos de re-ID | variable | variable | no disponible en la información |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de re-identificación de individuos.

## Limitaciones y advertencias

- Ausencia de licencia declarada: no se puede asumir uso comercial permitido; conviene contactar con el autor o verificar los términos de los modelos upstream (D-FINE y DINOv2).
- Sin model card convencional ni documentación de sesgos: no hay evaluación de sesgo por raza, iluminación, ángulo o calidad de imagen.
- Riesgo de falsos positivos y negativos en la identificación: los umbrales se ajustaron sobre un conjunto concreto y pueden no generalizar a nuevos entornos.
- Dependencia del catálogo: cualquier cambio de modelo obliga a re-embeddear todos los individuos almacenados, según el propio contrato del artefacto.
- Idiomas y texto: el artefacto no procesa lenguaje natural; no debe evaluarse como modelo conversacional.
- Madurez: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Fechas del repositorio (creado en 2026) y nombres de commits deben verificarse contra los repositorios upstream antes de confiar en la procedencia.

## Enlaces

- Hugging Face: https://huggingface.co/Staryo40/itbcatproject-identifier
- Repositorio D-FINE (referencia upstream, commit `066438d`): no disponible en la información
- Repositorio DINOv2 (referencia upstream, commit `47b73ee`): no disponible en la información
- Documento de contrato `Planning/IdentifierContract.md`: no disponible públicamente en la información
- Implementación de referencia `Analysis/ArtifactBuild/catgo_ref/`: no disponible públicamente en la información

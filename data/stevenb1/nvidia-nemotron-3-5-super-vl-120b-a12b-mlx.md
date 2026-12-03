# stevenb1/nvidia-nemotron-3.5-super-vl-120b-a12b-mlx

## Resumen

Este repositorio contiene una cuantización a 5 bits en formato MLX del modelo NVIDIA Nemotron 3.5 Super VL 120B A12B, un modelo de lenguaje y visión de tipo Mixture of Experts (MoE) desarrollado por NVIDIA. La conversión la ha realizado el usuario stevenb1 y está específicamente optimizada para ejecutarse en hardware Apple Silicon mediante la librería mlx-vlm. El modelo resuelve tareas de image-text-to-text, es decir, comprensión conjunta de imágenes y texto con generación de respuestas conversacionales.

El modelo base emplea una arquitectura híbrida denominada nemotron_h_omni, con 121.511 millones de parámetros totales y, según el sufijo A12B, aproximadamente 12.000 millones de parámetros activos por token, lo que lo sitúa en la categoría de MoE disperso de gran escala. Esta ficha describe la versión cuantizada distribuida en este repositorio, que ocupa 84,5 GB en safetensors y requiere hardware de Apple con memoria unificada abundante.

La relevancia de esta publicación radica en que permite ejecutar localmente en Mac un modelo vision-language de 120B parámetros totales, algo impensable con pesos en precisión completa en ese ecosistema. No obstante, la información pública del repositorio es muy escasa: la model card se limita a indicar el método de cuantización y un quickstart con mlx-vlm, sin detallar datos de entrenamiento, benchmarks ni composición del dataset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | nemotron_h_omni (MoE, según tag del repositorio) |
| Parametros totales | 121.511.070.726 |
| Parametros activos | aproximadamente 12B (deducido del sufijo A12B del nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits (MLX) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3.5 Super VL 120B A12B, identificado en el repositorio con la arquitectura nemotron_h_omni. El tag "omni" y la pipeline image-text-to-text sugieren un transformer multimodal con torre de visión acoplada a un backbone de lenguaje de tipo Mixture of Experts. El sufijo A12B indica activación dispersa de aproximadamente 12.000 millones de parámetros por token sobre un total de 121.511 millones, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o instrucción supervisada. Tampoco se documentan innovaciones técnicas concretas como decodificación especulativa o atención lineal. La model card del repositorio cuantizado no aporta detalles arquitectónicos más allá de la referencia al modelo base de NVIDIA.

## Capacidades

- Generación de texto conversacional en formato image-text-to-text.
- Comprensión de imágenes combinada con instrucciones textuales (vision-language).
- Razonamiento multimodal a partir de pares imagen-texto.
- Soporte de conversación multi-turno (tag "conversational").
- Ejecución local en Apple Silicon mediante MLX y mlx-vlm.
- Capacidades de tool calling, agentes, matemáticas o código: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente visual local en Mac: el modelo puede procesar capturas de pantalla o fotografías y responder preguntas sobre su contenido, aprovechando la cuantización a 5 bits para caber en memoria unificada de equipos Apple de gama alta.
- Análisis de documentos escaneados: extracción y descripción de información en imágenes de documentos, facturas o formularios, con respuestas conversacionales en local sin enviar datos a la nube.
- Prototipado de aplicaciones vision-language en Apple Silicon: desarrolladores que quieran validar pipelines image-text-to-text con mlx-vlm antes de desplegar en infraestructura NVIDIA.
- Descripción automática de imágenes para accesibilidad: generación de texto alternativo descriptivo a partir de fotografías, ejecutado en estación de trabajo local.
- Investigación en cuantización: estudio del impacto de la cuantización a 5 bits MLX sobre un MoE multimodal de 120B parámetros, comparando con el modelo base en precisión completa.
- Evaluación offline y privada: escenarios donde la confidencialidad impide usar APIs en la nube y se requiere un modelo multimodal grande ejecutándose íntegramente en hardware propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria: el repositorio ocupa 84,5 GB en safetensors a 5 bits, por lo que se necesita un Mac con memoria unificada de al menos 96 GB, y preferiblemente 128 GB o más para margen de contexto y activaciones.
- GPU recomendadas: Apple Silicon de gama alta con memoria unificada amplia (M2 Ultra, M3 Ultra o M4 Max con 128 GB o más). No aplicable a GPUs NVIDIA en este formato MLX.
- Cabe en consumer GPU: no en el sentido tradicional; requiere hardware Apple con memoria unificada muy alta.
- Opciones de despliegue: mlx-vlm (librería indicada en la model card); otras opciones como vLLM, llama.cpp, Ollama o TGI no están documentadas para este repositorio MLX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| stevenb1/nvidia-nemotron-3.5-super-vl-120b-a12b-mlx (este) | 121,5B | ~12B | no disponible | openmdw-1.1 | safetensors MLX 5-bit |
| nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B (base) | 121,5B | ~12B | no disponible | openmdw-1.1 | safetensors |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- La model card del repositorio es mínima: no documenta sesgos, datos de entrenamiento ni evaluación, lo que dificulta valorar su fiabilidad en producción.
- La cuantización a 5 bits puede degradar la precisión respecto al modelo base en precisión completa, especialmente en tareas de razonamiento fino o lectura de texto en imágenes.
- Riesgo de alucinación inherente a los modelos generativos multimodales; no hay evaluaciones publicadas que lo cuantifiquen.
- Idiomas soportados no documentados; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos o conversaciones largas.
- Licencia openmdw-1.1: deben revisarse sus términos antes de uso comercial; no se detallan restricciones en la información disponible.
- Formato MLX exclusivo para Apple Silicon; no es desplegable directamente en infraestructura NVIDIA sin reconversión.
- Repositorio con muy pocas descargas y likes (14 y 1), lo que sugiere validación comunitaria escasa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stevenb1/nvidia-nemotron-3.5-super-vl-120b-a12b-mlx
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Super-VL-120B-A12B
- Librería mlx-vlm: se instala con `pip install --upgrade mlx-vlm` según la model card; no se proporciona URL directa en la información disponible.

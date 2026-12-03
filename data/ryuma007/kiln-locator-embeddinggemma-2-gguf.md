# ryuma007/kiln-locator-embeddinggemma-2-GGUF

## Resumen

Kiln Dual-Tap V2 Locator Head es una cabeza de detección de cajas delimitadoras (bounding-box head) de código abierto y vocabulario abierto, publicada por el usuario ryuma007 en Hugging Face. No se trata de un modelo generativo completo, sino de un componente auxiliar de 1.381.829 parámetros (~2,65 MB en disco) que se acopla a un backbone multimodal EmbeddingGemma 2 para implementar la función `kiln_locate` de la herramienta kiln. Dada una imagen y una o varias consultas de texto libre (por ejemplo, "a bottle" o "a person"), el sistema codifica la imagen una sola vez y esta cabeza predice las cajas correspondientes directamente en CPU mediante ggml, sin dependencias de PyTorch ni ONNX Runtime.

El componente implementa la arquitectura `DualTapBoxHeadV2`, que extrae características de los parches de imagen en dos puntos del backbone: antes del bloque LM (`d_pre = 512`) y después del mismo (`d_post = 768`). Esta doble lectura permite combinar información de bajo y alto nivel semántico para localizar objetos descritos con lenguaje natural. El entrenamiento reportado se realizó sobre 24.000 imágenes de COCO `train2017`, alcanzando su mejor época en la sexta iteración.

Su relevancia actual reside en la eficiencia: es un añadido de apenas 2,65 MB que habilita detección de vocabulario abierto en dispositivos de consumo, integrándose en un pipeline puramente ggml pensado para inferencia on-device. La licencia Apache 2.0 facilita su uso comercial, aunque conviene tener presente que se distribuye únicamente en inglés y que depende de un backbone y un proyector visual externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DualTapBoxHeadV2` (cabeza de detección de cajas sobre backbone EmbeddingGemma 2) |
| Parametros totales | 1.381.829 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica; es una cabeza de detección, no un modelo de contexto) |
| Tipos de cuantizacion | Pesos Conv2d/Linear en F16, biases y GroupNorm en F32 (único fichero publicado) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`locator-embeddinggemma-2-dualtap-v2-f16.gguf`) |

## Arquitectura y entrenamiento

La cabeza `DualTapBoxHeadV2` recibe características de parches de imagen procedentes del backbone EmbeddingGemma 2 en dos puntos distintos: una representación pre-LM de dimensión 512 (`d_pre`) y una representación post-LM de dimensión 768 (`d_post`). Ambas se combinan en una red convolucional/lineal compacta con 64 canales visuales (`vis_ch`) y 128 unidades ocultas (`hidden`), que produce predicciones de cajas delimitadoras. Sobre las predicciones se aplica supresión de no máximos (NMS) directamente en ggml. El modelo se declara con `general.architecture: kiln-locator` y `locator.version: 2`.

El entrenamiento se realizó sobre 24.000 imágenes de COCO `train2017`, con el mejor resultado en la época 6. No se detalla en la información disponible el número de tokens, la composición exacta del dataset más allá de COCO, ni si se aplicaron técnicas de RLHF o DPO (no procede para una cabeza de detección). La innovación destacable es la lectura "dual-tap" de características pre y post LM, que permite al detector beneficiarse tanto de la información visual de bajo nivel como de la semántica alineada con texto del backbone, todo ello sin runtime de PyTorch ni ONNX.

## Capacidades

- Detección de objetos de vocabulario abierto: localiza objetos descritos mediante consultas de texto libre en inglés.
- Soporte de múltiples consultas simultáneas en una misma imagen (por ejemplo, "a person,a bottle,a remote control").
- Predicción de cajas delimitadoras con puntuación de confianza por consulta y umbral configurable (`--min-score`).
- Supresión de no máximos (NMS) integrada en el pipeline ggml.
- Inferencia en CPU sin dependencias de PyTorch ni ONNX Runtime.
- Funcionamiento on-device, orientado a despliegues ligeros.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso: es un componente de detección, no un modelo de lenguaje.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Detección de objetos en aplicaciones de escritorio o móviles: integrar `kiln_locate` con el backbone EmbeddingGemma 2 y el proyector `mmproj` para localizar objetos descritos por el usuario en tiempo de ejecución, aprovechando que la cabeza pesa solo 2,65 MB y corre en CPU.
- Anotación asistida de datasets: usar consultas de texto libre para preetiquetar cajas en imágenes nuevas antes de la revisión humana, reduciendo el trabajo manual en pipelines de etiquetado.
- Búsqueda visual por lenguaje natural: localizar "a remote control" o "a bottle" dentro de una fotografía para construir interfaces de búsqueda o recorte automático de regiones.
- Robótica ligera y sistemas embebidos: al no requerir PyTorch ni ONNX y ejecutarse en ggml sobre CPU, es adecuado para dispositivos con recursos limitados que necesiten localización visual básica.
- Moderación de contenido o inspección de imágenes: detectar la presencia y posición de categorías de objetos definidas por consultas configurables sin reentrenar el modelo.
- Prototipado rápido de detección personalizada: al ser de vocabulario abierto, permite probar nuevas categorías de objetos sin reentrenar, útil en pruebas de concepto y demos.
- Preprocesado en pipelines multimodales: generar cajas candidatas que alimenten etapas posteriores de análisis de imagen o de un modelo mayor.

## Benchmarks y rendimiento

Resultados de validación publicados en `results_dualtap_full_v2.json` (entrenamiento sobre 24k imágenes COCO `train2017`, mejor época 6):

| Metrica | Valor |
|---|---:|
| Top-1 Mean IoU | 0,5886 |
| Top-1 Acc@50 | 66,41 % |
| Top-1 Acc@75 | 41,22 % |
| AP@50 | 41,17 % |
| Recall@50 | 49,73 % |
| Absent Query Mean Max Score | 0,0686 |

No se han publicado comparaciones con otros modelos de detección de vocabulario abierto en la información disponible.

## Requisitos de hardware

- La cabeza en sí ocupa 2,65 MB en disco y sus pesos están en F16/F32, por lo que su huella de memoria es mínima (del orden de megabytes).
- El requisito real de VRAM/RAM lo determina el backbone EmbeddingGemma 2 y su proyector visual (`mmproj`), no esta cabeza; no se dispone de cifras concretas de memoria para el backbone en la información proporcionada.
- Diseñada para ejecución en CPU mediante ggml, por lo que no requiere GPU dedicada para la cabeza.
- Opciones de despliegue: `kiln-cli` (binario `./build/host/kiln-cli`) con los parámetros `-m` (backbone), `--mmproj` (proyector) y `--locator` (esta cabeza).
- No se dispone de datos de latencia ni throughput en la información disponible.
- No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI para esta cabeza concreta; el runtime previsto es kiln.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables de detección de vocabulario abierto en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A modo de contexto cualitativo:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kiln Dual-Tap V2 Locator Head (este) | 1.381.829 | no aplica | Apache 2.0 | GGUF | Cabeza de detección sobre EmbeddingGemma 2, CPU/ggml |
| Alternativas de detección de vocabulario abierto | no disponible | no disponible | no disponible | no disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- Solo soporta inglés; las consultas en otros idiomas no están contempladas en la model card.
- No es un modelo autónomo: requiere el backbone EmbeddingGemma 2 GGUF y el proyector `mmproj-embeddinggemma-2-Q8_0.gguf` para funcionar.
- Rendimiento moderado: Acc@50 del 66,41 % y AP@50 del 41,17 % en validación, lo que implica falsos positivos y negativos en escenarios reales.
- Entrenado únicamente sobre COCO `train2017`; puede generalizar mal a dominios visuales distintos (imágenes médicas, satelitales, industriales, etc.).
- Riesgo de detecciones espurias: la puntuación media máxima para consultas ausentes es 0,0686, por lo que conviene ajustar el umbral `--min-score` según el caso.
- Es una cabeza de detección, no un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- El repositorio tiene muy poca tracción (102 descargas, 0 likes) y fue creado en diciembre de 2026; la validación comunitaria es escasa.
- Aunque la licencia es Apache 2.0, el uso comercial debe verificar también las licencias del backbone y del proyector empleados.
- No se documentan sesgos específicos más allá de los inherentes al dataset COCO.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryuma007/kiln-locator-embeddinggemma-2-GGUF
- Repositorio kiln: https://github.com/RaihanulHaque/kiln
- Backbone de referencia: https://huggingface.co/ryuma007/embeddinggemma-2-en36k-GGUF

# northlight-ai/clipseg-multilingual-rd64-onnx

## Resumen

CLIPSeg Multilingual RD64 es un modelo de segmentación de imágenes guiada por texto, desarrollado por Pankaj Garg en Northlight (organización `northlight-ai`), que constituye una actualización multilingüe directa del modelo `CIDAS/clipseg-rd64-refined`. El modelo original de CLIPSeg combina una torre visual CLIP con un decodificador ligero tipo FiLM que genera máscaras de segmentación a partir de una imagen y una consulta textual; esta variante sustituye únicamente la torre de texto por una versión destilada multilingüe que cubre 16 idiomas en 8 sistemas de escritura. El objetivo es que el mismo modelo pueda segmentar objetos descritos en español, árabe, hindi o tailandés sin necesidad de traducir previamente las consultas al inglés.

La relevancia de esta ficha radica en que el modelo mantiene intactos (bit a bit) los 87,3 millones de parámetros de la torre visual y del decodificador FiLM, de modo que la segmentación en inglés no se degrada de forma significativa, mientras que el rendimiento en 15 idiomas no ingleses mejora de forma sustancial según los datos declarados por el autor. Además, se distribuyen exportaciones ONNX en FP32 e INT8 por canal (q8) de 137,28 MiB, pensadas para despliegue en navegador (WebAssembly/WebGPU) y en dispositivos de borde.

El modelo tiene 150.773.857 parámetros totales, un contexto textual de 128 tokens (compatible con llamadas de 77 tokens), licencia Apache 2.0 y pesos en safetensors y ONNX. Está etiquetado para `transformers.js` y ComfyUI, lo que lo hace atractivo para flujos de trabajo de edición de imagen y aplicaciones web sin backend de GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIPSeg (torre visual CLIP congelada + decodificador FiLM + torre de texto multilingüe destilada) |
| Parametros totales | 150.773.857 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (compatible con 77 tokens) |
| Tipos de cuantizacion | FP32 y INT8 por canal (q8) en ONNX; safetensors en precisión original |
| Idiomas soportados | en, es, fr, de, it, pt, nl, pl, ru, zh, ja, ko, ar, hi, el, th |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (FP32 e INT8 q8) |

## Arquitectura y entrenamiento

La arquitectura es la de CLIPSeg: un codificador visual CLIP que extrae características de la imagen, una torre de texto CLIP que codifica la consulta y un decodificador basado en FiLM que combina ambas representaciones para producir un mapa de logits de segmentación por píxel. En esta variante, los 87.319.650 parámetros de `clip.vision_model`, `clip.visual_projection`, `clip.logit_scale` y `CLIPSegDecoder` se mantienen bit a bit idénticos al modelo base `CIDAS/clipseg-rd64-refined` (SHA-256 del checkpoint: `62c88b52a40154069765f49e4f82da87b37e4913479988a0561e8bd41227f926`). Solo se entrenó la torre de texto de 63M parámetros (`clip.text_model` + `clip.text_projection`).

El entrenamiento de la torre de texto se realizó mediante destilación multilingüe preservando FiLM, con enmascaramiento cero y centrado en cono, sobre datos exclusivamente textuales. El corpus declarado combina Wikidata con licencia permisiva CC0-1.0, una lista de permitidos de Open Multilingual WordNet 1.4 y 315.771 frases paralelas de Tatoeba (CC-BY-2.0-FR) procedentes de `sentence-transformers/parallel-sentences-tatoeba`. No se menciona RLHF ni DPO, ya que no es un modelo generativo conversacional. La innovación técnica principal es la separación estricta entre visión congelada y texto adaptado, junto con la exportación ONNX cuantizada a INT8 por canal que mantiene el decodificador en FP32 para preservar la calidad de la máscara.

## Capacidades

- Segmentación de imágenes guiada por texto (text-prompted segmentation): genera una máscara binaria o mapa de logits a partir de una imagen y una descripción textual del objeto.
- Multilingüe real: acepta consultas en 16 idiomas y 8 sistemas de escritura (latino, cirílico, han, kana, hangul, árabe, devanagari, griego y tailandés).
- Compatibilidad hacia atrás: admite llamadas con contexto de 77 tokens además del contexto extendido de 128 tokens.
- Integración con `transformers.js`: ejecución en navegador mediante WebAssembly y WebGPU.
- Integración con ComfyUI para flujos de edición y generación de imágenes.
- Exportación ONNX estándar (opset 17) con operadores estándar (`DequantizeLinear`), sin operadores personalizados.
- No incluye tool calling, function calling ni razonamiento multi-paso; es un modelo de percepción visual, no un LLM generativo.
- No dispone de modo thinking, visión generativa, audio ni capacidades de agente.

## Casos de uso

- Edición de imagen asistida por texto en ComfyUI: el modelo permite seleccionar regiones de una imagen describiéndolas en el idioma del usuario, lo que facilita flujos de inpainting y outpainting sin necesidad de traducir las consultas al inglés.
- Herramientas de recorte automático en aplicaciones web: gracias a la exportación ONNX INT8 de 137,28 MiB y a la compatibilidad con `transformers.js`, se puede ejecutar la segmentación directamente en el navegador del cliente mediante WebAssembly o WebGPU, sin enviar imágenes a un servidor.
- Etiquetado y anotación de datasets multilingües: el modelo puede preanotar máscaras a partir de descripciones en español, árabe o hindi, reduciendo el coste de anotación manual en proyectos de visión por computador con equipos internacionales.
- Moderación de contenido visual: segmentación de regiones específicas (por ejemplo, marcas de agua, logotipos o elementos sensibles) descritas mediante texto en distintos idiomas, integrable en pipelines de revisión automatizada.
- Accesibilidad y descripción de imágenes: generación de máscaras de objetos concretos para resaltar elementos en interfaces de asistencia visual, usando consultas en el idioma del usuario final.
- Procesamiento en dispositivos de borde: la versión q8 ONNX permite desplegar segmentación guiada por texto en hardware con recursos limitados (Raspberry Pi, dispositivos móviles o navegadores), útil en aplicaciones de campo sin conectividad.
- Investigación en alineación visión-lenguaje multilingüe: el modelo sirve como referencia para estudiar hasta qué punto una torre de texto destilada puede transferir capacidades multilingües sin reentrenar la visión.

## Benchmarks y rendimiento

Los datos declarados por el autor en la model card son los siguientes (checkpoint congelado, SHA-256 `a934c2d9f58a4d255c7c60080a395a8a66089904143111fc5b71fca23f9f9a73`):

| Benchmark | Metrica | Modelo base | Modelo multilingue | Diferencia |
|---|---|---|---|---|
| PASCAL VOC 2012 Val (1.449 imagenes), ingles | mIoU@0.5 | 69,20 | 69,47 | +0,26 (IC 95% [-0,01, +0,55]) |
| PASCAL VOC 2012 Val, macro 15 idiomas no ingleses | mIoU@0.5 | 16,14 | 53,24 | +37,10 (+229,9% relativo) |
| LVIS v1 Val Shard 2 (1.847 imagenes), ingles | metrica de segmentacion | 28,82 | 29,30 | +0,49 (IC 95% [+0,31, +0,67]) |
| XM3600 [2000:3600] (1.553 imagenes), ingles | Mean R@1 | 50,90 | 49,20 | -1,71 |
| XM3600 [2000:3600], macro 15 idiomas no ingleses | Mean R@1 | 9,90 | 18,61 | +8,71 |

El autor declara además que el modelo supera a `BAAI/bge-m3` (568M parámetros) combinado con regresión Ridge en todos los benchmarks de segmentación evaluados (16/16 en VOC no visto, 8/8 en LVIS Shard 2, 16/16 en COCO de desarrollo y 8/8 en LVIS Shards 0-1 de desarrollo). En recuperación de frases completas sobre XM3600, el modelo de 63M lidera en 7 de 16 idiomas, mientras que BGE-M3 + Ridge lidera en 9 de 16. La exportación INT8 q8 presenta una diferencia máxima de mIoU@0.5 de 0,1603 y de AP de 0,0707 frente a PyTorch, con una coincidencia mínima de píxeles de máscara binaria del 99,817% sobre 200 imágenes de COCO en EN/ES/ZH/AR.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 600 MB para los pesos (150,8M parámetros) más memoria de activaciones para imágenes de 352×352; en la práctica, menos de 1 GB.
- VRAM estimada para inferencia en INT8 ONNX: aproximadamente 140 MB para los pesos, más activaciones; adecuado para entornos con menos de 512 MB de memoria disponible.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funcionan correctamente tarjetas consumer como GTX 1650, RTX 3060, RTX 4060 o superiores. Para lotes grandes, se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna, e incluso en iGPU y navegadores con WebGPU.
- Opciones de despliegue: `transformers` (PyTorch), ONNX Runtime (CPU, CUDA, WebAssembly, WebGPU), `transformers.js`, ComfyUI y TensorRT mediante conversión desde ONNX.
- Latencia y throughput: no disponibles de forma agregada; la model card menciona tiempos de evaluación por conjunto (por ejemplo, 92,2 s para PASCAL VOC 2012 Val con 1.449 imágenes y 19,3 s para XM3600 [2000:3600] con 1.553 imágenes), pero no se especifica el hardware utilizado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| northlight-ai/clipseg-multilingual-rd64-onnx | 150,8M | 128 tokens | 16 | Apache 2.0 | safetensors, ONNX | Segmentacion guiada por texto multilingue, vision congelada |
| CIDAS/clipseg-rd64-refined | 150,8M | 77 tokens | Ingles principalmente | Apache 2.0 | safetensors | Modelo base original, sin capacidades multilingues |
| BAAI/bge-m3 + Ridge | 568M | no aplica | Multilingue | MIT (bge-m3) | safetensors | Modelo de embeddings de texto; el autor lo usa como referencia de recuperacion, no de segmentacion |
| SAM (Segment Anything) | 632M (ViT-B) a 2,4B (ViT-H) | no aplica | no aplica | Apache 2.0 | safetensors, ONNX | Segmentacion por puntos o cajas, no guiada por texto libre |

La comparativa con SAM no es directa porque SAM no acepta consultas textuales; se incluye como referencia de la categoría de segmentación. El modelo de Northlight se distingue por su tamaño reducido, su licencia permisiva y su capacidad multilingüe real, aunque su rendimiento absoluto en segmentación es inferior al de modelos especializados de mayor tamaño.

## Limitaciones y advertencias

- El rendimiento en inglés en XM3600 desciende 1,71 puntos de Mean R@1 respecto al modelo base, según los datos declarados; en tareas de recuperación de frases completas, el modelo no supera a alternativas de mayor tamaño en 9 de 16 idiomas.
- La segmentación en idiomas no ingleses, aunque mejora sustancialmente, parte de una base baja (53,24 mIoU@0.5 en VOC frente a 69,47 en inglés), por lo que la calidad sigue siendo inferior a la del inglés.
- El modelo no es generativo: no produce texto, código ni razonamiento; cualquier expectativa de uso como LLM es incorrecta.
- Riesgo de alucinación de máscaras: al ser un modelo de segmentación, puede producir regiones incorrectas o incompletas cuando la consulta textual es ambigua o el objeto no está presente en la imagen.
- La ventana de contexto de 128 tokens limita la longitud de las consultas; descripciones muy largas pueden truncarse.
- La licencia Apache 2.0 permite uso comercial, pero el corpus de entrenamiento incluye Tatoeba (CC-BY-2.0-FR) y Wikidata (CC0-1.0); la model card menciona una excepción de licencia del propietario y atribución a los contribuyentes, por lo que conviene revisar los términos de atribución antes de un despliegue comercial.
- La evaluación en navegador headless con WebAssembly no se automatizó según la model card; la paridad se verificó en Node.js y Python con ONNX Runtime, no en un navegador real.
- No se han publicado resultados de benchmarks independientes fuera de los proporcionados por el autor; los intervalos de confianza y las métricas deben interpretarse como declaraciones del desarrollador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/northlight-ai/clipseg-multilingual-rd64-onnx
- Modelo base: https://huggingface.co/CIDAS/clipseg-rd64-refined
- Perfil del autor: https://huggingface.co/pankajmlai
- Organización Northlight: https://huggingface.co/northlight-ai
- Dataset de frases paralelas Tatoeba: https://huggingface.co/datasets/sentence-transformers/parallel-sentences-tatoeba
- Modelo de referencia BGE-M3: https://huggingface.co/BAAI/bge-m3
- Repositorio de transformers.js: https://github.com/huggingface/transformers.js
- Repositorio de ComfyUI: https://github.com/comfyanonymous/ComfyUI

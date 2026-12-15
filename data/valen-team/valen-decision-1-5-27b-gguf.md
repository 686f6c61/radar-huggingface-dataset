# Valen-Team/Valen-Decision-1.5-27B-GGUF

## Resumen

Valen-Decision-1.5-27B-GGUF es la conversión a formato GGUF del modelo Valen-Decision-1.5-27B, desarrollado por el equipo Valen. Se trata de un modelo multimodal (image-text-to-text) especializado en tareas de decisión estructurada: clasificación de mensajes, verificación de imágenes contra requisitos y localización de acciones en vídeos mediante preguntas tipadas (`choice`, `score`, `noul` y `bbox`). Deriva del modelo base Qwen/Qwen3.8-27B, con 25.638.540.077 parámetros según los metadatos del Hub.

La propuesta diferencial es un modelo de decisión en lugar de un generador de texto libre: en una única pasada hacia delante devuelve probabilidades para preguntas de predicado, elección y puntuación, además de una caja delimitadora (bbox) para preguntas de grounding. Incorpora atención bidireccional por bloques y una cabeza de grounding de bbox. Se distribuye bajo licencia Apache 2.0 y requiere el runtime personalizado Valen llama.cpp 0.2.0, no el llama.cpp estándar.

El repositorio GGUF contiene dos ficheros: el de texto en cuantización Q8_0 (25,43 GiB) y el de visión en F32 (1,72 GiB). El modelo es relevante para pipelines de moderación, enrutado de tickets y etiquetado de vídeo donde se necesita salida estructurada y calibrada en lugar de texto generativo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atención bidireccional por bloques y cabeza de grounding de bbox (derivada de Qwen/Qwen3.8-27B) |
| Parámetros totales | 25.638.540.077 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de servicio usa `-c 4096` |
| Tipos de cuantización | Q8_0 (texto); F32 (visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime Valen llama.cpp 0.2.0); el modelo base también se publica en pesos nativos para Transformers y en ONNX |
| Tamaño del repositorio | 81,4 GB |
| Ficheros GGUF | `Valen-Decision-1.5-27B-Q8_0.gguf` (25,43 GiB), `vision-native-limits-F32.gguf` (1,72 GiB) |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | image-text-to-text |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B y añade dos modificaciones arquitectónicas declaradas por el autor: atención bidireccional por bloques y una cabeza de grounding de bbox. El resultado es un modelo que, en una sola pasada hacia delante, devuelve probabilidades para preguntas de tipo predicado, elección y puntuación, y una caja delimitadora para cada pregunta de tipo bbox. La inferencia se expone mediante los endpoints `/v1/systemone` y `/v1/decisions` del runtime Valen llama.cpp 0.2.0, que aceptan preguntas tipadas (`choice`, `score`, `noul`, `bbox`) sobre texto e imagen.

El autor indica que los datos de entrenamiento de Valen-Decision-1.5 no son públicos. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí se publica el código de entrenamiento en el repositorio de GitHub del proyecto, lo que permite afinar el modelo sobre datos propios. La familia se distribuye en cinco tamaños (0,8B, 2B, 4B, 9B y 27B) y en tres formatos (pesos nativos, ONNX y GGUF), y el autor señala que los tamaños mayores obtienen puntuaciones superiores en su métrica Decision Index.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo `choice` con criterios y etiquetas definidos por el usuario.
- Verificación de imágenes contra requisitos (p. ej. cribado de imágenes de producto) con preguntas de elección, puntuación y bbox.
- Localización de acciones en vídeos y etiquetado mediante preguntas tipadas.
- Salida estructurada y tipada: probabilidades por candidato en lugar de texto libre, apta para consumo programático.
- Preguntas de tipo `score` para puntuaciones graduadas y `noul` para casos sin etiqueta aplicable.
- Grounding visual: devuelve una caja delimitadora por cada pregunta de tipo bbox.
- Procesamiento multimodal image-text-to-text en una única pasada por petición.
- Soporte de peticiones por lotes mediante los parámetros `-c`, `-b` y `-ub` del runtime.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, modo de razonamiento ni audio.

## Casos de uso

- Enrutado de tickets de soporte: el modelo clasifica el mensaje del cliente con preguntas `choice` (categoría, prioridad, departamento) y devuelve probabilidades por candidato, lo que permite aplicar políticas de incertidumbre y escalado automático. El Cookbook oficial incluye un tutorial específico de ticket routing.
- Cribado de imágenes de producto: se envían la imagen y los requisitos como preguntas de elección y puntuación; el modelo verifica si la imagen cumple los criterios y, con preguntas `bbox`, localiza el elemento relevante. El Cookbook incluye el flujo product-image screening.
- Etiquetado de vídeo: identificación de acciones en vídeos mediante preguntas tipadas, con salida estructurada consumible por un pipeline de anotación. El Cookbook incluye el tutorial video-tagging.
- Moderación de contenido: clasificación de mensajes e imágenes con umbrales de probabilidad configurables, aprovechando que la salida son probabilidades calibradas y no texto generado.
- Automatización de control de calidad visual: verificación de que una imagen cumple especificaciones (encuadre, presencia de objetos, cumplimiento de requisitos) en líneas de producción, usando la cabeza de bbox para localizar defectos.
- Servicio de decisión vía API HTTP: despliegue del runtime Valen en CPU x86-64 con los endpoints `/v1/systemone` y `/v1/decisions` para integrar decisiones estructuradas en servicios existentes sin GPU.
- Afinado sobre datos propios: el código de entrenamiento publicado permite adaptar el modelo a dominios específicos de clasificación o grounding.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor menciona una métrica propia, Decision Index, que aumenta con el tamaño del modelo, pero no se proporcionan valores numéricos en la información disponible.

La única comparación numérica publicada es la fidelidad del runtime GGUF frente al modelo nativo en FP32, medida como diferencia absoluta máxima sobre seis peticiones (texto, imagen y cuatro de bbox), con un umbral de aceptación de 0,08 en probabilidad:

| Fichero | Probabilidad | Box | Confianza de bbox |
|---|---:|---:|---:|
| Q8_0 | 0,00252 | 0,0553 | 0,0113 |

Los recuentos de tokens fueron iguales en todas las peticiones comparadas.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de texto Q8_0 ocupa 25,43 GiB y el de visión F32 1,72 GiB; el total de pesos ronda los 27,15 GiB. Con overhead de contexto y buffers, se recomienda al menos 32 GB de memoria para servir texto e imagen juntos.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño de pesos, encajan A100 40/80 GB, H100 y GPUs de 32 GB o más; en consumer, una RTX 4090 (24 GB) queda por debajo del total de pesos en Q8_0, por lo que no cabe completa en una sola unidad.
- El runtime publicado es para CPU Linux x86-64 (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2); el ejemplo de servicio usa `-ngl 0` y `--device none`, es decir, ejecución en CPU.
- Opciones de despliegue: runtime Valen llama.cpp 0.2.0 (`./serve` con `-m` y `--mmproj`), endpoints `/v1/systemone` y `/v1/decisions`; para pesos nativos, Transformers con código personalizado (`custom-code`). No se indica compatibilidad con vLLM, TGI, Ollama ni el llama.cpp estándar.
- Latencia y throughput: no disponibles. El ejemplo de servicio usa `-t 4 --parallel 1`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. La comparación se limita a los propios tamaños de la familia Valen-Decision-1.5, todos bajo Apache 2.0 y con pesos nativos, ONNX y GGUF:

| Modelo | Parámetros | Contexto | Licencia | Formatos |
|---|---|---|---|---|
| Valen-Decision-1.5-27B (este) | 25,64B | no disponible | Apache 2.0 | GGUF, nativo, ONNX |
| Valen-Decision-1.5-9B | no disponible | no disponible | Apache 2.0 | GGUF, nativo, ONNX |
| Valen-Decision-1.5-4B | no disponible | no disponible | Apache 2.0 | GGUF, nativo, ONNX |
| Valen-Decision-1.5-2B | no disponible | no disponible | Apache 2.0 | GGUF, nativo, ONNX |
| Valen-Decision-1.5-0.8B | no disponible | no disponible | Apache 2.0 | GGUF, nativo, ONNX |

El autor indica que los tamaños mayores obtienen puntuaciones superiores en Decision Index a cambio de más memoria y cómputo. No se dispone de comparativas con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que impide auditar la composición del dataset y los posibles sesgos.
- No se documentan los idiomas soportados; la información de idiomas figura como no disponible, por lo que no hay garantía de cobertura multilingüe.
- La longitud de contexto no está especificada; el ejemplo de servicio usa 4096 tokens, y el autor indica que hay que aumentar `-c`, `-b` y `-ub` conjuntamente para peticiones mayores.
- El modelo está diseñado para devolver probabilidades y cajas, no texto generativo; no debe esperarse una respuesta conversacional en estilo libre.
- Requiere el runtime Valen llama.cpp 0.2.0, un runtime propio del proyecto; no se indica compatibilidad con llama.cpp estándar, vLLM, Ollama ni TGI, lo que limita las opciones de despliegue.
- La fidelidad del GGUF frente al nativo en FP32 presenta una diferencia máxima de 0,0553 en coordenadas de caja y 0,00252 en probabilidad; el umbral de aceptación del autor es 0,08 en probabilidad.
- El repositorio ocupa 81,4 GB, aunque los ficheros necesarios para inferencia suman unos 27,15 GiB.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.8-27B y del código personalizado incluido.
- Riesgo de alucinación en las probabilidades: no se documentan métricas de calibración ni de incertidumbre más allá de la comparación GGUF frente a FP32.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B-GGUF
- Modelo nativo 27B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Modelo 0.8B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Modelo 2B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Modelo 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Modelo 9B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Modelo ONNX 27B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B-ONNX
- API y demo web: https://valen-team.github.io/
- Space de playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- Guía GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook: https://valen-team.github.io/cookbook/
- Cookbook, API basics: https://valen-team.github.io/cookbook/api-quickstart/
- Cookbook, inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Cookbook, ticket routing: https://valen-team.github.io/cookbook/ticket-routing/
- Cookbook, product screening: https://valen-team.github.io/cookbook/product-screening/
- Cookbook, video tagging: https://valen-team.github.io/cookbook/video-tagging/
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper referenciado en los tags: arXiv:2612.19976

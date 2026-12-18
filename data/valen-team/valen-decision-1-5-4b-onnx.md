# Valen-Team/Valen-Decision-1.5-4B-ONNX

## Resumen

Valen-Decision-1.5-4B-ONNX es la exportación a ONNX Runtime del modelo Valen-Decision-1.5-4B, desarrollado por Valen-Team y construido sobre el modelo base Qwen/Qwen3.5-4B. Está especializado en tareas de clasificación y toma de decisiones estructuradas: recibe texto, imágenes o fotogramas de vídeo junto con preguntas tipadas (predicados booleanos, elección múltiple, puntuaciones y localización de objetos mediante bounding boxes) y devuelve respuestas estructuradas con probabilidades o coordenadas normalizadas.

El modelo se distribuye en tres variantes de precisión (fp32, q8-mlp y cuda-fp16) con grafos separados para backbone, embedding, visión, decisión y grounding, y se ejecuta mediante los SDK oficiales de Python y JavaScript sin necesidad de PyTorch ni Transformers. Su relevancia actual radica en que ofrece una alternativa ligera y desplegable en local para pipelines de decisión estructurada (enrutado de tickets, cribado de imágenes, etiquetado de vídeo) con una licencia Apache 2.0 permisiva.

La información disponible no detalla la longitud de contexto, los idiomas soportados ni los parámetros activos, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (backbone, embedding, visión, decisión y grounding como grafos ONNX separados) |
| Parametros totales | 4B (según el nombre del modelo y el modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp32 (FP32 completo), q8-mlp (MLP en 8 bits weight-only, atención/embedding/visión/cabezas en FP32), cuda-fp16 (backbone y embedding en FP16, visión y cabezas en FP32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos bajo `onnx/`, con SHA256 en `valen_onnx.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se especializa en decisiones estructuradas mediante preguntas tipadas: `predicate` (booleano con probabilidad), `choice` (selección entre opciones), `score` (puntuación) y `bbox` (localización de objetos con caja `[x1, y1, x2, y2]`, punto `[x, y]` y confianza normalizados a 0-1). La exportación ONNX separa el modelo en cinco grafos (backbone, embedding, visión, decisión y grounding) que se ejecutan con ONNX Runtime y se cargan a través de los SDK de Python o JavaScript.

No se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor indica explícitamente que los datos de entrenamiento de Valen-Decision-1.5 no son públicos. Sí se libera el código de entrenamiento en el repositorio GitHub del proyecto, lo que permite afinar el modelo con datos propios. La validación frente al modelo nativo en FP32 sobre CPU muestra una concordancia de decisión del 100 % en las variantes fp32 y q8-mlp (215 números evaluados en 13 recetas del Cookbook) y del 100 % en cuda-fp16 sobre H200 (44 números), con errores absolutos medios de probabilidad entre 1,2e-05 y 0,00054.

## Capacidades

- Clasificación de mensajes de texto mediante preguntas tipadas (predicados, elecciones, puntuaciones) con salida de probabilidad.
- Verificación de imágenes frente a requisitos definidos por el usuario.
- Identificación de acciones en vídeos a partir de fotogramas.
- Localización de objetos en imágenes mediante preguntas `bbox` con coordenadas y confianza normalizadas.
- Salida estructurada y tipada (image-text-to-typed-output), adecuada para integrarse en pipelines automatizados.
- Soporte multimodal texto-imagen (pipeline `image-text-to-text`).
- Ejecución local mediante ONNX Runtime sin dependencia de PyTorch ni Transformers.
- Disponibilidad de SDK en Python y JavaScript/Node.js.
- Estado compartido (`shared-state`) entre preguntas dentro de una misma petición.
- No se documentan capacidades de tool calling, agentes multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Enrutado de tickets de atención al cliente: el modelo evalúa predicados como "¿el cliente solicita un cambio de dirección?" y devuelve una probabilidad que alimenta reglas de asignación automática. Es adecuado porque la salida tipada evita parsear texto libre.
- Cribado de imágenes de producto: se formulan preguntas de tipo `predicate` o `choice` sobre si una imagen cumple los requisitos (fondo, presencia del producto, calidad) y se descartan automáticamente las que no pasan.
- Etiquetado de vídeo: a partir de fotogramas, el modelo identifica acciones mediante preguntas estructuradas, útil para indexar archivos audiovisuales.
- Localización de objetos en imágenes: las preguntas `bbox` devuelven coordenadas normalizadas y confianza, lo que permite recortar o resaltar regiones en interfaces de revisión.
- Moderación de contenido: clasificación de mensajes o imágenes con umbrales de probabilidad configurables para derivar casos dudosos a revisión humana.
- Extracción de señales para analítica: puntuaciones (`score`) sobre reseñas o conversaciones para construir métricas agregadas sin entrenar un clasificador propio.
- Despliegue en entornos sin GPU: la variante q8-mlp (11,77 GB) o fp32 (18,28 GB) permite ejecutar en CPU con ONNX Runtime, útil en entornos con restricciones de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única validación reportada compara las variantes ONNX con el modelo nativo en FP32 sobre CPU:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| fp32 | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00 %; MAE de probabilidad 1,2e-05, máximo 0,00016 |
| q8-mlp | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00 %; MAE de probabilidad 0,00054, máximo 0,0076 |
| cuda-fp16 | NVIDIA H200, CUDA | Peticiones de texto, imagen y bbox, 44 números | Concordancia de decisión 100,00 %; MAE de probabilidad 3,8e-05, máximo 0,00023; error máximo de caja 0,0002 |

## Requisitos de hardware

- VRAM/almacenamiento estimado: fp32 ocupa 18,28 GB, q8-mlp 11,77 GB y cuda-fp16 9,87 GB (tamaños de descarga que incluyen el grafo de visión).
- GPU recomendadas: la variante cuda-fp16 se ha validado en NVIDIA H200 con `CUDAExecutionProvider`; no se especifican otras GPU.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo; las variantes fp32 y q8-mlp están pensadas para CPU.
- Opciones de despliegue: ONNX Runtime mediante el SDK de Python (`valen-sdk[onnx]==0.5.1` o `valen-sdk[cuda]==0.5.1`) o el SDK de JavaScript (`@valen-team/sdk@0.4.0` con `onnxruntime-node@1.30.0`). El SDK descarga solo la variante seleccionada y reutiliza la caché.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la información proporcionada. Como referencia estructural, el modelo se construye sobre Qwen/Qwen3.5-4B, pero no se ofrecen métricas que permitan una comparación cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Valen-Decision-1.5-4B-ONNX | 4B | No disponible | Apache 2.0 | ONNX | Especializado en decisiones estructuradas multimodales |
| Qwen/Qwen3.5-4B | 4B | No disponible | No disponible en la información | No disponible | Modelo base sobre el que se construye |
| Alternativas de clasificación estructurada | No disponible | No disponible | No disponible | No disponible | No se identifican comparables en la información |

## Limitaciones y advertencias

- Los datos de entrenamiento no son públicos, lo que dificulta evaluar sesgos y cobertura.
- No se documentan los idiomas soportados; no se puede asumir un rendimiento multilingüe sin validación propia.
- No se especifica la longitud de contexto máxima.
- El modelo está orientado a decisiones estructuradas, no a generación de texto libre; usarlo fuera de ese dominio no está respaldado por la documentación.
- Riesgo de alucinación en preguntas mal formuladas o ambiguas: las probabilidades devueltas deben calibrarse con datos propios antes de usarse en producción.
- La variante q8-mlp introduce un error de probabilidad mayor (MAE 0,00054, máximo 0,0076) que fp32; en aplicaciones sensibles al umbral conviene validar la variante elegida.
- Aunque la licencia Apache 2.0 permite uso comercial, el modelo base Qwen/Qwen3.5-4B tiene su propia licencia que debe verificarse por separado.
- El repositorio ocupa 48,9 GB en total; el SDK descarga solo la variante seleccionada, pero conviene planificar el espacio en disco.
- La variante cuda-fp16 solo se ha validado en H200; el comportamiento en otras GPU NVIDIA no está documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Paper (arXiv): https://arxiv.org/abs/2612.19976
- Paper en Hugging Face: https://huggingface.co/papers/2612.19976
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- SDK de Python: https://github.com/valen-team/valen-sdk-python
- SDK de JavaScript: https://github.com/valen-team/valen-sdk-js
- Guía ONNX: https://valen-team.github.io/docs/valen/onnx/
- Cookbook: https://valen-team.github.io/cookbook/
- Receta de enrutado de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Receta de cribado de imágenes de producto: https://valen-team.github.io/cookbook/product-screening/

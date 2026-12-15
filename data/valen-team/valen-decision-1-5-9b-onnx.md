# Valen-Team/Valen-Decision-1.5-9B-ONNX

## Resumen

Valen-Decision-1.5-9B-ONNX es la exportacion a ONNX Runtime de Valen-Decision-1.5-9B, un modelo multimodal desarrollado por Valen-Team orientado especificamente a la toma de decisiones estructuradas sobre texto, imagenes y fotogramas de video. A diferencia de un LLM generativo al uso, el modelo no produce texto libre: responde a preguntas tipadas (predicados booleanos, opciones, puntuaciones y cajas delimitadoras) devolviendo probabilidades y coordenadas normalizadas en una sola pasada hacia delante.

El modelo parte del backbone Qwen/Qwen3.5-9B y anade atencion bidireccional por bloques y una cabeza de grounding para bbox, lo que le permite clasificar mensajes de clientes, verificar si una imagen cumple requisitos y localizar objetos dentro de una imagen. Esta version ONNX elimina la dependencia de PyTorch y Transformers en inferencia y ofrece tres variantes (fp32, q8-mlp y cuda-fp16) con tamanos de descarga de entre 17,83 GB y 33,71 GB.

Su relevancia radica en que cubre un nicho poco servido: modelos de decision deterministas y tipados, con salidas estructuradas y verificables, pensados para integrarse en pipelines de enrutamiento, moderacion y control de calidad en lugar de generar respuestas conversacionales. La licencia es Apache 2.0 y el modelo base es Qwen3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-9B con atencion bidireccional por bloques y cabeza de grounding para bbox; exportado a grafos ONNX Runtime (backbone, embedding, vision, decision y grounding) |
| Parametros totales | 9B (segun el nombre del modelo y el modelo base Qwen/Qwen3.5-9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (FP32 completo), q8-mlp (MLP en 8 bits weight-only, atencion/embedding/vision/cabezas en FP32), cuda-fp16 (backbone y embedding en FP16, vision y cabezas en FP32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos bajo `onnx/`, listados con SHA256 en `valen_onnx.json`) |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen/Qwen3.5-9B y le incorpora dos modificaciones clave: atencion bidireccional por bloques, que permite que las preguntas tipadas condicionen la representacion de la entrada en ambos sentidos, y una cabeza de grounding para bbox que devuelve cajas delimitadoras normalizadas (0-1) junto con un punto y una confianza. La exportacion ONNX separa el modelo en cinco grafos (backbone, embedding, vision, decision y grounding) que se ejecutan con ONNX Runtime sin necesidad de PyTorch ni Transformers.

Los datos de entrenamiento de Valen-Decision-1.5 no son publicos, segun indica la propia model card. No se detalla el numero de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona un articulo asociado (arxiv:2612.19976) y codigo de entrenamiento disponible en GitHub para ajustar el modelo con datos propios.

## Capacidades

- Clasificacion de mensajes de clientes mediante preguntas de tipo predicado (booleano con probabilidad).
- Preguntas de tipo choice (seleccion entre opciones) y score (puntuacion numerica).
- Preguntas de tipo bbox: localizacion de objetos en imagen con caja `[x1, y1, x2, y2]`, punto `[x, y]` y confianza, normalizados 0-1.
- Procesamiento conjunto de texto, imagenes y fotogramas de video en una misma peticion.
- Salidas estructuradas y tipadas (probabilidades y coordenadas), sin generacion de texto libre.
- Respuesta a multiples preguntas en una sola pasada hacia delante.
- Soporte de inferencia local en CPU (variantes fp32 y q8-mlp) y en GPU NVIDIA via CUDAExecutionProvider (variante cuda-fp16).
- SDK oficial en Python (`valen-sdk`) y JavaScript/Node.js (`@valen-team/sdk`).
- No se documentan capacidades de tool calling, agentes, modo thinking ni generacion de codigo.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo evalua predicados como "el cliente solicita cambio de direccion" o "el cliente reporta un fallo de facturacion" y devuelve probabilidades que alimentan un enrutador de colas. La salida tipada evita parsear texto generado.
- Cribado de imagenes de producto: con preguntas bbox y predicados, se verifica que una imagen contiene el producto esperado, que cumple requisitos de encuadre y donde esta localizado, integrandose en un pipeline de control de calidad previo a publicacion.
- Etiquetado de video: el modelo procesa fotogramas y responde a preguntas de choice y score para identificar acciones o eventos, util en catalogacion automatica de contenido audiovisual.
- Moderacion y verificacion de contenido multimodal: combinando predicados y bbox se detectan elementos no permitidos en imagenes y se localizan para revision humana.
- Extraccion de senales para analitica: puntuaciones (score) sobre resenas o conversaciones que alimentan dashboards sin necesidad de un LLM generativo.
- Despliegue en entornos sin PyTorch: la exportacion ONNX permite ejecutar el modelo con ONNX Runtime en CPU o GPU, con variantes cuantizadas para reducir la descarga (q8-mlp, 19,81 GB) o acelerar en NVIDIA (cuda-fp16, 17,83 GB).
- Ajuste fino con datos propios: el codigo de entrenamiento publicado en GitHub permite adaptar el modelo a dominios especificos (por ejemplo, requisitos internos de una empresa).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye una validacion de fidelidad de las variantes ONNX frente al modelo nativo en FP32 sobre CPU:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| `fp32` | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de video), 215 numeros | Concordancia de decision 100,00%; MAE de probabilidad 1,1e-06, max 1,9e-05 |
| `q8-mlp` | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de video), 215 numeros | Concordancia de decision 100,00%; MAE de probabilidad 0,00054, max 0,013 |
| `cuda-fp16` | NVIDIA H200, CUDA | Peticiones de texto, imagen y bbox, 44 numeros | Concordancia de decision 100,00%; MAE de probabilidad 0,00023, max 0,00098; max de caja 0,0002 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: la variante fp32 ocupa 33,71 GB de descarga y se ejecuta en CPU; la q8-mlp ocupa 19,81 GB en CPU; la cuda-fp16 ocupa 17,83 GB y requiere GPU NVIDIA. Los tamanos de descarga incluyen el grafo de vision.
- GPU recomendadas: la validacion de cuda-fp16 se realizo en una NVIDIA H200. No se documentan pruebas en GPUs de gama consumer.
- Cabe en GPU consumer: no disponible (no se especifica; el modelo base es de 9B y la variante cuda-fp16 pesa 17,83 GB, por lo que previsiblemente requiere GPUs con al menos 24 GB de VRAM, pero no hay dato confirmado).
- Opciones de despliegue: ONNX Runtime mediante el SDK de Valen en Python (`valen-sdk[onnx]` o `valen-sdk[cuda]`) y en JavaScript/Node.js (`@valen-team/sdk` con `onnxruntime-node`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se apoya en Qwen/Qwen3.5-9B, pero no se ofrecen metricas que permitan una comparacion cuantitativa con alternativas.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Valen-Decision-1.5-9B-ONNX | 9B | no disponible | apache-2.0 | ONNX | Salidas tipadas (predicado, choice, score, bbox); multimodal texto/imagen/video |
| Qwen/Qwen3.5-9B | 9B | no disponible | no disponible | no disponible | Modelo base; generativo, sin cabezas de decision ni grounding |
| Alternativas de clasificacion multimodal | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

## Limitaciones y advertencias

- El modelo no genera texto libre: solo responde a preguntas tipadas, por lo que no sirve para tareas conversacionales abiertas.
- Los datos de entrenamiento no son publicos, lo que dificulta auditar sesgos y cobertura de dominios.
- No se documentan los idiomas soportados; no se puede asumir multilingue.
- No se dispone de longitud de contexto ni de resultados de benchmarks clasicos.
- La variante cuda-fp16 solo se ha validado en NVIDIA H200; el comportamiento en GPUs consumer no esta confirmado.
- La variante q8-mlp introduce un error maximo de probabilidad de 0,013 frente al modelo nativo, aceptable para clasificacion pero a tener en cuenta en umbrales muy ajustados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B tiene su propia licencia que debe verificarse por separado.
- Riesgo de alucinacion en el sentido de falsos positivos o negativos en las probabilidades de decision; se recomienda calibrar umbrales con datos propios.
- El repositorio ocupa 91,2 GB en total, aunque el SDK descarga solo la variante seleccionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Demo web y API gratuita: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Codigo de entrenamiento: https://github.com/Valen-Team/Valen
- SDK Python: https://github.com/valen-team/valen-sdk-python
- SDK JavaScript: https://github.com/valen-team/valen-sdk-js
- Guia ONNX: https://valen-team.github.io/docs/valen/onnx/
- Cookbook: https://valen-team.github.io/cookbook/
- Articulo asociado: arxiv:2612.19976

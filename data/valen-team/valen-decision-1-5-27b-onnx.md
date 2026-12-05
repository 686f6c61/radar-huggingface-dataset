# Valen-Team/Valen-Decision-1.5-27B-ONNX

## Resumen

Valen-Decision-1.5-27B-ONNX es la exportacion a ONNX Runtime del modelo Valen-Decision-1.5-27B, un modelo de decision especializado desarrollado por Valen-Team a partir de Qwen/Qwen3.8-27B. A diferencia de un LLM generativo convencional, el modelo no produce texto libre: recibe una entrada multimodal (texto, imagen o video) junto con un conjunto de preguntas tipadas (predicate, choice, score, bbox) y devuelve, en una sola pasada forward, probabilidades y cajas delimitadoras normalizadas. Esto lo convierte en una pieza de infraestructura para clasificacion y grounding estructurado mas que en un asistente conversacional.

La arquitectura parte del backbone de Qwen3.8-27B (27 000 millones de parametros, transformer denso) al que se anaden una cabeza de grounding para bbox y atencion bidireccional por bloques, segun indica la model card. El repositorio pesa 301,7 GB e incluye tres variantes ONNX: `fp32` (104,49 GB), `q8-mlp` (55,29 GB, cuantizacion 8-bit solo en capas MLP) y `cuda-fp16` (53,24 GB, backbone y embedding en FP16). La inferencia se ejecuta sobre ONNX Runtime sin PyTorch ni Transformers, mediante los SDK oficiales de Python y JavaScript.

Su relevancia practica reside en el formato de salida tipado y determinista: en lugar de parsear texto generado, el integrador recibe probabilidades calibradas y coordenadas, lo que simplifica el despliegue en pipelines de produccion (routing de tickets, cribado de imagenes, etiquetado de video). La licencia Apache 2.0 y la validacion publicada frente al modelo nativo (acuerdo del 100 % en decisiones para `cuda-fp16`) refuerzan su idoneidad para entornos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.8-27B) con atencion bidireccional por bloques y cabeza de grounding bbox |
| Parametros totales | 27 000 millones (heredados del modelo base Qwen/Qwen3.8-27B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32, q8-mlp (8-bit weight-only en capas MLP), FP16 (CUDA) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos backbone, embedding, vision, decision y grounding en `onnx/`) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27 000 millones de parametros construido sobre Qwen3.8-27B. La model card describe dos modificaciones respecto a un decoder estandar: atencion bidireccional por bloques (block-bidirectional attention), que permite que las representaciones de la consulta atiendan a toda la entrada sin las restricciones causales habituales, y una cabeza de grounding dedicada que devuelve cajas delimitadoras y puntos normalizados en el rango 0-1. La salida se articula en cinco grafos ONNX separados: backbone, embedding, vision, decision y grounding, cada uno con su hash SHA256 registrado en `valen_onnx.json`.

Los datos de entrenamiento no son publicos, segun declara el autor. No se especifica el volumen de tokens, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que se libera el codigo de entrenamiento en GitHub para permitir el ajuste fino sobre datos propios. La validacion publicada compara cada variante ONNX con el modelo nativo en FP32 sobre CPU: `fp32` presenta una diferencia maxima de 1,3e-06 en texto, 2,7e-07 en imagen y 2,6e-07 en bbox; `q8-mlp` de 0,00058, 1,1e-05 y 0,0006 respectivamente; y `cuda-fp16` sobre NVIDIA H200 alcanza un acuerdo de decision del 100,00 % con MAE de probabilidad de 3e-05.

## Capacidades

- Clasificacion de texto mediante preguntas de tipo predicate (si/no con probabilidad) y choice (seleccion entre opciones).
- Puntuacion de tipo score sobre entradas de texto.
- Comprension de imagenes: verificacion de requisitos visuales y preguntas de tipo bbox que devuelven caja `[x1, y1, x2, y2]`, punto `[x, y]` y confianza normalizados a 0-1.
- Procesamiento de video para identificacion de acciones y etiquetado de contenido.
- Salida estructurada tipada en una sola pasada forward, sin generacion de texto libre ni necesidad de parseo.
- Respuesta conjunta a preguntas predicate, choice, score y bbox dentro de una misma peticion.
- Integracion via SDK oficiales de Python (`valen-sdk[onnx]==0.5.1`) y JavaScript (`@valen-team/sdk@0.4.0`).
- Inferencia en CPU (variantes `fp32` y `q8-mlp`) y en GPU NVIDIA mediante `CUDAExecutionProvider` (variante `cuda-fp16`).
- Soporte de multiples tamanos del mismo modelo (0.8B, 2B, 4B) accesibles via API HTTP gratuita y Space de playground.

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo responde a preguntas predicate como "¿el cliente solicita un cambio de direccion de entrega?" y devuelve una probabilidad directamente consumible por un sistema de triaje, sin necesidad de parsear texto generado.
- Cribado de imagenes de producto: preguntas de tipo predicate y bbox permiten verificar que una fotografia cumple requisitos (fondo, encuadre, presencia de elementos) y localizar objetos concretos con coordenadas normalizadas.
- Etiquetado de video: identificacion de acciones y eventos en secuencias mediante preguntas choice y score, util para catalogos de contenido y moderacion.
- Automatizacion de back-office documental: clasificacion de comunicaciones entrantes (reclamaciones, solicitudes, cancelaciones) con umbrales de confianza configurables por el integrador.
- Moderacion de contenido multimodal: evaluacion combinada de texto e imagen con puntuaciones de score que permiten aplicar politicas de incertidumbre definidas por el equipo.
- Despliegue en infraestructura sin GPU: la variante `q8-mlp` (55,29 GB) permite ejecutar inferencia en CPU con una degradacion maxima documentada de 0,0006 en probabilidades, adecuada para servicios de bajo volumen.
- Integracion en pipelines Node.js: el SDK JavaScript con `onnxruntime-node` facilita el uso en backends ya existentes en el ecosistema JS sin introducir dependencias de Python.
- Ajuste fino sobre datos propios: el codigo de entrenamiento publicado en GitHub permite adaptar el modelo a dominios especificos de clasificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). La unica validacion publicada es la comparacion de fidelidad entre las variantes ONNX y el modelo nativo en FP32:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| `fp32` | CPU | Texto, imagen y bbox | Diferencia maxima: texto 1,3e-06; imagen 2,7e-07; bbox 2,6e-07 |
| `q8-mlp` | CPU | Texto, imagen y bbox | Diferencia maxima: texto 0,00058; imagen 1,1e-05; bbox 0,0006 |
| `cuda-fp16` | NVIDIA H200, CUDA | Texto, imagen y bbox, 44 valores | Acuerdo de decision 100,00 %; MAE de probabilidad 3e-05, maximo 0,00016; caja maximo 0,0001 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: `fp32` requiere 104,49 GB de descarga; `q8-mlp` 55,29 GB; `cuda-fp16` 53,24 GB. El consumo en ejecucion sera proximo al tamano de los pesos mas el overhead de activaciones.
- GPU recomendadas: la validacion oficial se realizo sobre NVIDIA H200 con `CUDAExecutionProvider`. Por volumen de pesos, la variante `cuda-fp16` necesita GPUs de 80 GB o superior (H100, H200, A100 80 GB); no cabe en GPUs de consumo como RTX 4090 (24 GB).
- Cabe en GPU de consumo: no, con las variantes publicadas. Las alternativas 0.8B, 2B y 4B del mismo modelo, servidas via API o playground, estan pensadas para pruebas sin GPU.
- Opciones de despliegue: ONNX Runtime con los SDK oficiales de Python (`valen-sdk[onnx]`) y JavaScript (`@valen-team/sdk`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que el modelo no es generativo y usa grafos ONNX propietarios.
- Latencia y throughput: no disponibles. La model card no publica mediciones de latencia ni de peticiones por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| Valen-Decision-1.5-27B-ONNX | 27B (denso) | no disponible | Clasificacion y grounding estructurado multimodal | Apache 2.0 | ONNX |
| Valen-Decision-1.5-27B (nativo) | 27B (denso) | no disponible | Clasificacion y grounding estructurado multimodal | Apache 2.0 | no disponible |
| Qwen/Qwen3.8-27B (base) | 27B (denso) | no disponible | Generacion de texto e imagen-texto | no disponible | no disponible |

No se dispone de informacion sobre modelos de clasificacion estructurada comparables de otros autores en la documentacion proporcionada. La propia familia Valen-Decision-1.5 (0.8B, 2B, 4B) constituye la alternativa natural cuando el presupuesto de hardware es limitado.

## Limitaciones y advertencias

- El modelo no es generativo: no produce texto libre ni mantiene conversaciones. Solo responde a preguntas tipadas predefinidas por el integrador.
- Los datos de entrenamiento no son publicos, lo que impide auditar la composicion del dataset y los sesgos potenciales.
- No se documentan los idiomas soportados; no debe asumirse cobertura multilingue sin validacion previa.
- No se especifica la longitud de contexto soportada, lo que limita la planificacion de entradas largas.
- El modelo base es Qwen3.8-27B y hereda los sesgos y riesgos de alucinacion de este; las probabilidades de salida deben tratarse con politicas de umbral e incertidumbre definidas por el integrador.
- El tamano del repositorio (301,7 GB) y de cada variante (53-104 GB) exige infraestructura significativa y descargas largas; el SDK cachea variantes para reutilizacion.
- Las variantes ONNX introducen pequenas desviaciones respecto al modelo nativo; `q8-mlp` presenta diferencias de hasta 0,0006 en probabilidades, relevante si se usan umbrales muy ajustados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y las notas de procedencia de medios que menciona el cookbook oficial.
- No se han publicado benchmarks estandar, por lo que la calidad del modelo en tareas genericas no puede compararse con alternativas publicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- API gratuita y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Codigo de entrenamiento: https://github.com/Valen-Team/Valen
- SDK Python: https://github.com/valen-team/valen-sdk-python
- SDK JavaScript: https://github.com/valen-team/valen-sdk-js
- Guia ONNX: https://valen-team.github.io/docs/valen/onnx/
- Documentacion de preguntas bbox: https://valen-team.github.io/docs/valen/onnx/#bbox-questions
- Cookbook oficial: https://valen-team.github.io/cookbook/
- Cookbook: fundamentos de la API: https://valen-team.github.io/cookbook/api-quickstart/
- Cookbook: inferencia local: https://valen-team.github.io/cookbook/local-inference/
- Cookbook: enrutamiento de tickets: https://valen-team.github.io/cookbook/ticket-routing/
- Cookbook: cribado de imagenes de producto: https://valen-team.github.io/cookbook/product-screening/
- Cookbook: etiquetado de video: https://valen-team.github.io/cookbook/video-tagging/

# Valen-Team/Valen-Decision-1.5-0.8B-ONNX

## Resumen

Valen-Decision-1.5-0.8B-ONNX es la exportacion a ONNX Runtime de Valen-Decision-1.5-0.8B, un modelo de 0,8 mil millones de parametros desarrollado por Valen-Team y afinado a partir de Qwen/Qwen3.5-0.8B. No es un modelo generativo al uso: esta especializado en toma de decisiones estructuradas, es decir, responde a preguntas tipadas (predicados booleanos, elecciones, puntuaciones y localizacion de objetos mediante bounding boxes) sobre entradas de texto, imagen o fotogramas de video, devolviendo probabilidades y coordenadas normalizadas en lugar de texto libre.

La relevancia practica del modelo radica en su formato de salida tipado y en su despliegue ligero: al estar exportado a ONNX, la inferencia se ejecuta sin PyTorch ni Transformers, mediante los SDK oficiales de Python y JavaScript, e incluso en navegador con WebGPU. El repositorio ocupa 10,4 GB e incluye cuatro variantes de precision (fp32, q8-mlp, cuda-fp16 y web-portable) con tamanos de descarga entre 2,01 GB y 3,52 GB.

El modelo se publica bajo licencia Apache 2.0, con codigo de entrenamiento abierto en GitHub, aunque los datos de entrenamiento de la version 1.5 no son publicos. La model card no detalla la longitud de contexto, los idiomas soportados ni resultados de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo derivado de Qwen/Qwen3.5-0.8B, con grafos ONNX separados de backbone, embedding, vision, decision y grounding) |
| Parametros totales | 0,8 mil millones (segun el nombre del modelo) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, q8-mlp (pesos MLP a 8 bits, resto FP32), FP16 (cuda-fp16), mixta FP16/FP32 (web-portable) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos bajo `onnx/`, listados con SHA256 en `valen_onnx.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y se presenta como un modelo multimodal de tipo image-text-to-text orientado a decision-making. La exportacion ONNX separa la inferencia en cinco grafos: backbone, embedding, vision, decision y grounding. El grafo de grounding responde a preguntas de tipo bbox, devolviendo la caja `[x1, y1, x2, y2]`, un punto `[x, y]` y una confianza normalizados en el rango 0-1.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Si se indica que los datos de entrenamiento de Valen-Decision-1.5 no son publicos, que el codigo de entrenamiento esta disponible en GitHub para afinar el modelo con datos propios y que existe un articulo asociado (arXiv:2612.19976). Como innovacion destacable, el modelo utiliza un mecanismo de shared-state y salidas tipadas (predicados, elecciones, puntuaciones y bboxes) que permiten consultar varias preguntas en una misma peticion.

## Capacidades

- Clasificacion de mensajes de clientes mediante preguntas de tipo predicado con probabilidad asociada.
- Verificacion de requisitos sobre imagenes (por ejemplo, comprobar si una imagen cumple una condicion descrita).
- Identificacion de acciones en videos a partir de fotogramas.
- Preguntas de tipo choice y score, ademas de predicados booleanos.
- Localizacion de objetos en imagenes mediante preguntas bbox con caja, punto y confianza.
- Salida estructurada y tipada, adecuada para integrarse en pipelines automatizados.
- Procesamiento conjunto de texto, imagen y fotogramas de video en una misma peticion.
- Ejecucion sin PyTorch ni Transformers mediante ONNX Runtime, con soporte para CPU, GPU NVIDIA (CUDAExecutionProvider) y navegador (WebGPU).
- No se documentan capacidades de generacion de texto libre, razonamiento abierto, codigo ni tool calling.

## Casos de uso

- Clasificacion de tickets de atencion al cliente: el modelo responde a predicados como "el cliente solicita un cambio de direccion de entrega", devolviendo una probabilidad que puede enrutar el ticket al departamento correspondiente sin necesidad de un LLM generativo.
- Verificacion automatica de imagenes en comercio electronico: con preguntas de tipo predicado o bbox, se comprueba que una foto de producto cumple requisitos (fondo, presencia del articulo, etiquetas) y se localiza el objeto de interes.
- Moderacion de contenido visual: el grafo de grounding permite localizar elementos concretos en imagenes y asociarles una confianza, util para revisiones automatizadas.
- Analisis de video para deteccion de acciones: a partir de fotogramas, el modelo identifica si ocurre una accion descrita, lo que sirve para monitorizacion o catalogacion de clips.
- Extraccion estructurada en pipelines de datos: al devolver probabilidades y coordenadas tipadas, los resultados se integran directamente en bases de datos o sistemas de decision sin postprocesado de texto.
- Despliegue en navegador: la variante web-portable con WebGPU permite ejecutar la clasificacion en el cliente, sin enviar imagenes o mensajes a un servidor, lo que reduce costes y mejora la privacidad.
- Fine-tuning especifico: al publicarse el codigo de entrenamiento, un equipo puede adaptar el modelo a sus propias categorias de decision con datos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card si incluye una validacion de las variantes ONNX frente al modelo nativo en FP32 sobre CPU, con los siguientes resultados:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| `fp32` | CPU | 13 recetas (texto, imagen, fotogramas de video), 216 numeros | Concordancia de decision 100,00 %; MAE de probabilidad 4,5e-05, max 0,0032 |
| `q8-mlp` | CPU | 13 recetas (texto, imagen, fotogramas de video), 216 numeros | Concordancia de decision 98,39 %; MAE de probabilidad 0,002, max 0,028 |
| `cuda-fp16` | NVIDIA H200, CUDA | Peticiones de texto, imagen y bbox, 44 numeros | Concordancia de decision 100,00 %; MAE de probabilidad 5,9e-05, max 0,00032; error maximo de caja 0,0002 |
| `web-portable` | No disponible (texto truncado en la model card) | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; como referencia, los tamanos de descarga de las variantes son 3,52 GB (fp32), 2,76 GB (q8-mlp), 2,01 GB (cuda-fp16) y 2,46 GB (web-portable), a los que hay que sumar la memoria de trabajo de ONNX Runtime.
- GPU recomendadas: la model card valida la variante `cuda-fp16` en una NVIDIA H200 con CUDAExecutionProvider; no se indican otras GPU concretas.
- GPU de consumo: no se confirma compatibilidad con GPU de consumo; la variante `cuda-fp16` esta pensada para GPU NVIDIA con CUDA, y las variantes `fp32` y `q8-mlp` para CPU.
- Opciones de despliegue: ONNX Runtime mediante el SDK de Python (`valen-sdk[onnx]` o `valen-sdk[cuda]`, version 0.5.1), el SDK de JavaScript (`@valen-team/sdk` 0.4.0 con `onnxruntime-node`) y navegador con `onnxruntime-web` y WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la model card menciona que existen variantes de 0,8B, 2B y 4B de Valen-Decision-1.5 accesibles mediante API y playground, pero no se ofrecen especificaciones ni resultados de las versiones mayores.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Valen-Decision-1.5-0.8B-ONNX | 0,8B | No disponible | Apache 2.0 | ONNX | Exportacion ONNX del modelo nativo; salida tipada |
| Valen-Decision-1.5-0.8B (nativo) | 0,8B | No disponible | Apache 2.0 | No disponible | Modelo de referencia en FP32 sobre CPU |
| Valen-Decision-1.5-2B / 4B | 2B / 4B | No disponible | No disponible | No disponible | Accesibles via API y playground; sin especificaciones publicadas |

## Limitaciones y advertencias

- Los datos de entrenamiento de Valen-Decision-1.5 no son publicos, lo que dificulta evaluar sesgos y cobertura.
- No se documentan los idiomas soportados; no debe asumirse un rendimiento multilingue sin validacion previa.
- No se indica la longitud de contexto, por lo que los mensajes o descripciones muy largos pueden truncarse o degradar la calidad.
- El modelo esta disenado para responder preguntas tipadas, no para generar texto libre; usarlo como LLM generativo no es su proposito.
- La variante `q8-mlp` reduce la concordancia de decision al 98,39 % y aumenta el error de probabilidad (MAE 0,002, max 0,028) frente al modelo nativo.
- La validacion publicada se basa en un conjunto reducido (13 recetas, 216 numeros en CPU; 44 numeros en CUDA), por lo que no constituye una evaluacion exhaustiva.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-0.8B.
- La variante `web-portable` requiere una version concreta de `onnxruntime-web` (1.31.0-dev.20260914-8d85527a0) y servir los ficheros de runtime bajo `/ort/`, lo que anade complejidad de despliegue.
- El repositorio ocupa 10,4 GB, aunque el SDK descarga solo la variante seleccionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Articulo arXiv: https://arxiv.org/abs/2612.19976
- HF Daily Paper: https://huggingface.co/papers/2612.19976
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Codigo de entrenamiento: https://github.com/Valen-Team/Valen
- SDK de Python: https://github.com/valen-team/valen-sdk-python
- SDK de JavaScript: https://github.com/valen-team/valen-sdk-js
- Ejemplo de navegador (Vite): https://github.com/valen-team/valen-sdk-js/tree/main/examples/browser
- Documentacion de bbox questions: https://valen-team.github.io/docs/valen/onnx/#bbox-questions

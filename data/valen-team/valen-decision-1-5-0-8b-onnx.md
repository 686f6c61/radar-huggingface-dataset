# Valen-Team/Valen-Decision-1.5-0.8B-ONNX

## Resumen

Valen-Decision-1.5-0.8B-ONNX es la exportación a ONNX Runtime de Valen-Decision-1.5-0.8B, un modelo de decisión multimodal desarrollado por Valen-Team y construido sobre el backbone Qwen/Qwen3.5-0.8B. No es un modelo generativo al uso: su función es responder preguntas estructuradas (predicados booleanos, elecciones, puntuaciones y localización de objetos mediante bounding boxes) sobre entradas de texto, imagen y fotogramas de vídeo, devolviendo salidas tipadas y probabilidades calibradas.

El modelo resuelve tareas de clasificación y verificación que normalmente se abordan con LLM grandes más ingeniería de prompts: clasificar mensajes de clientes, comprobar si una imagen cumple requisitos o identificar acciones en vídeo. Al ser un modelo de 0,8B parámetros con salida estructurada, ofrece latencia baja y coste reducido frente a alternativas generativas de mayor tamaño.

La relevancia de esta variante concreta está en el formato: al distribuirse como grafos ONNX (backbone, embedding, visión, decisión y grounding) puede ejecutarse sin PyTorch ni Transformers, en CPU, en GPU NVIDIA vía CUDAExecutionProvider o incluso en navegador con WebGPU. El repositorio ocupa 10,4 GB e incluye cuatro variantes de precisión con tamaños de descarga entre 2,01 GB y 3,52 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-0.8B, con grafos separados de backbone, embedding, visión, decisión y grounding |
| Parametros totales | 0,8B (según nomenclatura del modelo; desglose no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32, q8-mlp (MLP a 8 bits weight-only), FP16 (CUDA), mixta FP16/FP32 (web-portable) |
| Idiomas soportados | No disponibles (la model card no los declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos bajo `onnx/`, inventariados con SHA256 en `valen_onnx.json`) |

Variantes ONNX publicadas:

| Variante | Uso previsto | Precisión | Descarga |
|---|---|---|---|
| `fp32` | CPU por defecto | FP32 en todo el modelo | 3,52 GB |
| `q8-mlp` | CPU con descarga reducida | MLP a 8 bits weight-only; atención, embedding, visión y cabezas en FP32 | 2,76 GB |
| `cuda-fp16` | GPU NVIDIA vía CUDAExecutionProvider | Backbone y embedding en FP16; visión y cabezas en FP32 | 2,01 GB |
| `web-portable` | Navegador con WebGPU | Backbone mixto FP16/FP32; embedding, visión y cabezas en FP32 | 2,46 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen/Qwen3.5-0.8B y le añade una cabeza de decisión con salidas tipadas. La exportación ONNX separa el cómputo en cinco grafos: backbone, embedding, visión, decisión y grounding. El grafo de grounding resuelve preguntas de tipo `bbox`, devolviendo `bbox` [x1, y1, x2, y2], `point` [x, y] y `confidence` normalizados en el rango 0-1, en la misma petición que las preguntas de tipo predicado, elección y puntuación.

Los tipos de pregunta soportados que aparecen en la documentación son `predicate` (booleano con probabilidad), `choice`, `score` y `bbox`. La model card menciona el concepto de "shared-state" entre las etiquetas del repositorio, pero no detalla su funcionamiento. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card indica explícitamente que los datos de entrenamiento de Valen-Decision-1.5 no son públicos, y que el código de entrenamiento sí está publicado en GitHub.

## Capacidades

- Clasificación de mensajes de texto mediante preguntas de tipo predicado con probabilidad asociada.
- Verificación de imágenes frente a requisitos descritos en lenguaje natural.
- Identificación de acciones en vídeos a partir de fotogramas.
- Localización de objetos en imágenes con bounding boxes, puntos y nivel de confianza (grafo de grounding).
- Salidas estructuradas y tipadas (predicate, choice, score, bbox), no generación libre de texto.
- Procesamiento conjunto de texto e imagen en una misma petición (pipeline image-text-to-text).
- Ejecución sin PyTorch ni Transformers mediante ONNX Runtime, a través de los SDK de Python y JavaScript.
- Ejecución en navegador con WebGPU mediante la variante `web-portable`.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Clasificación de mensajes de clientes: el modelo responde preguntas booleanas como "¿el cliente solicita un cambio de dirección de entrega?" con una probabilidad, lo que permite enrutar tickets sin desplegar un LLM generativo. El ejemplo de la model card usa exactamente ese caso.
- Verificación de imágenes contra requisitos: comprobar si una foto de producto, un documento o una imagen subida por un usuario cumple criterios definidos en las instrucciones de cada pregunta.
- Moderación y control de calidad visual: evaluar lotes de imágenes con preguntas de tipo predicado o score para filtrar contenido que no cumple una política.
- Análisis de vídeo por fotogramas: identificar acciones en secuencias de vídeo, útil en vigilancia, deporte o revisión de contenido.
- Localización de objetos en interfaz o documentos: el grafo de grounding devuelve bbox y punto normalizados, aplicable a automatización de UI o extracción de regiones de interés.
- Despliegue en navegador: la variante `web-portable` con WebGPU permite clasificar texto e imagen en cliente sin backend, útil para aplicaciones con requisitos de privacidad o de coste cero en servidor.
- Procesamiento en CPU sin GPU: las variantes `fp32` y `q8-mlp` están pensadas para entornos sin acelerador, con descargas de 3,52 GB y 2,76 GB respectivamente.
- Fine-tuning sobre datos propios: el código de entrenamiento está publicado, lo que permite adaptar el modelo de decisión a dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí incluye una validación de fidelidad de cada variante ONNX frente al modelo nativo Valen-Decision-1.5-0.8B en FP32 sobre CPU, a partir de `validation.json`:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| `fp32` | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 216 números | Concordancia de decisión 100,00 %; MAE de probabilidad 4,5e-05, máximo 0,0032 |
| `q8-mlp` | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 216 números | Concordancia de decisión 98,39 %; MAE de probabilidad 0,002, máximo 0,028 |
| `cuda-fp16` | GPU NVIDIA, CUDA | Peticiones de texto, imagen y bbox, 44 números | Concordancia de decisión 100,00 %; MAE de probabilidad 5,9e-05, máximo 0,00032; error máximo de caja 0,0002 |
| `web-portable` | CPU | No disponible (la tabla de la model card queda truncada) | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el tamaño de descarga de cada variante es de 3,52 GB (`fp32`), 2,76 GB (`q8-mlp`), 2,01 GB (`cuda-fp16`) y 2,46 GB (`web-portable`), incluyendo el grafo de visión.
- GPU recomendadas: la model card solo menciona GPU NVIDIA mediante `CUDAExecutionProvider` con la variante `cuda-fp16`; no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- GPU de consumo: no se indica compatibilidad con GPU de consumo concretas. La variante `cuda-fp16` de 2,01 GB es compatible en principio con cualquier GPU NVIDIA con soporte CUDA y memoria suficiente, pero no hay cifras publicadas.
- CPU: las variantes `fp32` y `q8-mlp` están diseñadas para ejecución en CPU mediante ONNX Runtime.
- Navegador: la variante `web-portable` se ejecuta con WebGPU y requiere `onnxruntime-web@1.31.0-dev.20260914-8d85527a0` servido bajo `/ort/`.
- Opciones de despliegue: SDK de Python (`valen-sdk[onnx]==0.5.1`, con extra `cuda` para GPU) y SDK de JavaScript (`@valen-team/sdk@0.4.0`, con `onnxruntime-node@1.30.0`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo no está pensado para esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. Como referencia estructural, el modelo se construye sobre Qwen/Qwen3.5-0.8B, pero no se han publicado comparativas frente a otros modelos de decisión o clasificadores multimodales.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Valen-Decision-1.5-0.8B-ONNX | 0,8B | No disponible | Apache 2.0 | ONNX | Modelo de decisión multimodal con salidas tipadas |
| Qwen/Qwen3.5-0.8B (modelo base) | 0,8B | No disponible | No disponible en la información | No disponible | Backbone sobre el que se construye Valen |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No se han identificado en la información disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card. Al derivar de Qwen3.5-0.8B, puede heredar sesgos del modelo base, pero no hay información concreta.
- Riesgo de alucinación: el modelo no genera texto libre, sino probabilidades y coordenadas; el riesgo se traslada a falsos positivos o negativos en las decisiones y a imprecisiones en las bounding boxes, no a texto inventado.
- Idiomas: la model card no declara los idiomas soportados, por lo que no se puede garantizar el rendimiento multilingüe.
- Longitud de contexto: no disponible, lo que impide evaluar su idoneidad para entradas largas.
- Licencia: Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribución y aviso de licencia.
- Dependencia de SDK propietario: la carga se realiza mediante los SDK de Valen (`valen-sdk` en Python, `@valen-team/sdk` en JavaScript), no con `transformers` estándar, aunque el repositorio declare `library_name: transformers` y etiquetas `custom-code`. Esto implica una dependencia de terceros en producción.
- Versiones fijadas: los SDK y `onnxruntime-web` requieren versiones concretas (por ejemplo, `onnxruntime-web@1.31.0-dev.20260914-8d85527a0`), lo que puede complicar el mantenimiento.
- Datos de entrenamiento no públicos: no se puede auditar la composición del dataset ni reproducir el entrenamiento.
- Variante `web-portable` sin validación publicada en la información disponible: la tabla de comparación con el modelo nativo queda truncada para esta variante.
- El repositorio ocupa 10,4 GB, aunque el SDK descarga solo la variante seleccionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B
- Paper (arXiv): https://arxiv.org/abs/2612.19976
- HF Daily Paper: https://huggingface.co/papers/2612.19976
- API y demo web: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Código de entrenamiento: https://github.com/Valen-Team/Valen
- SDK de Python: https://github.com/valen-team/valen-sdk-python
- SDK de JavaScript: https://github.com/valen-team/valen-sdk-js
- Ejemplo de navegador (Vite): https://github.com/valen-team/valen-sdk-js/tree/main/examples/browser
- Documentación de bbox questions: https://valen-team.github.io/docs/valen/onnx/#bbox-questions

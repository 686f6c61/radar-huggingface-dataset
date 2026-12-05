# Valen-Team/Valen-Decision-1.5-2B-ONNX

## Resumen

Valen-Decision-1.5-2B-ONNX es la exportación a ONNX Runtime del modelo Valen-Decision-1.5-2B, desarrollado por Valen-Team. No es un modelo generativo de propósito general, sino un modelo de decisión especializado que responde a preguntas tipadas (predicados booleanos, elecciones múltiples, puntuaciones y localización de objetos en imágenes) sobre entradas multimodales de texto, imagen y fotogramas de vídeo. Su base es Qwen/Qwen3.5-2B, sobre la que el equipo ha añadido cabezas específicas de decisión y atención bidireccional por bloques.

La relevancia de esta ficha concreta reside en que el repositorio contiene exclusivamente los grafos ONNX (backbone, embedding, visión, decisión y grounding), lo que permite ejecutar inferencia sin PyTorch ni Transformers, usando únicamente ONNX Runtime a través de los SDK oficiales de Python y JavaScript. Esto reduce la huella de dependencias y facilita el despliegue en entornos de producción donde el stack de PyTorch no está disponible o resulta excesivo.

El modelo está pensado para tareas de clasificación y enrutamiento: triaje de tickets de soporte, verificación de imágenes de producto contra requisitos, etiquetado de acciones en vídeo y localización de objetos mediante preguntas de tipo bbox. La model card indica que los datos de entrenamiento de Valen-Decision-1.5 no son públicos y que la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-2B, con atención bidireccional por bloques y cabezas de decisión y grounding |
| Parametros totales | 2B (según el nombre del modelo y el modelo base Qwen/Qwen3.5-2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, q8-mlp (MLP con pesos a 8 bits, resto FP32), cuda-fp16 (backbone y embedding FP16, visión y cabezas FP32) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (grafos backbone, embedding, vision, decision y grounding) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y añade dos modificaciones descritas en la model card: atención bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding para bbox. El resultado es que una sola pasada forward devuelve probabilidades para preguntas de tipo predicate, choice y score, además de una caja delimitadora para cada pregunta de tipo bbox. La exportación a ONNX separa el grafo en cinco componentes (backbone, embedding, vision, decision y grounding), cada uno con su hash SHA256 registrado en `valen_onnx.json`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card indica explícitamente que los datos de entrenamiento de Valen-Decision-1.5 no son públicos. Tampoco se detalla la innovación de decodificación especulativa ni otras optimizaciones de inferencia más allá de la exportación ONNX y las variantes de precisión.

## Capacidades

- Clasificación de mensajes de cliente mediante preguntas de tipo predicate (respuesta probabilística booleana).
- Preguntas de tipo choice (selección entre opciones) y score (puntuación numérica).
- Verificación de imágenes contra requisitos mediante preguntas tipadas sobre la imagen.
- Localización de objetos en imágenes mediante preguntas de tipo bbox, que devuelven caja `[x1, y1, x2, y2]`, punto `[x, y]` y confianza normalizados a 0–1.
- Procesamiento de fotogramas de vídeo para identificar acciones.
- Salida estructurada y tipada (image-text-to-typed-output), no generación de texto libre.
- Inferencia sin PyTorch ni Transformers, solo con ONNX Runtime mediante los SDK de Python y JavaScript.
- Soporte de ejecución en CPU (variantes fp32 y q8-mlp) y en GPU NVIDIA mediante CUDAExecutionProvider (variante cuda-fp16).
- No se documentan capacidades de tool calling, agentes ni modo thinking en la información disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo responde a preguntas predicate como "¿el cliente solicita un cambio de dirección de entrega?" y devuelve una probabilidad que permite enrutar el ticket al equipo adecuado. El Cookbook oficial incluye un tutorial específico de ticket routing.
- Verificación de imágenes de producto: se envían preguntas tipadas sobre la imagen para comprobar si cumple requisitos (por ejemplo, presencia de un objeto o característica concreta) y se usa la probabilidad devuelta como criterio de aceptación o rechazo. El Cookbook incluye un tutorial de product-image screening.
- Etiquetado de acciones en vídeo: procesando fotogramas como entrada, el modelo identifica acciones mediante preguntas tipadas, lo que permite generar metadatos estructurados para catálogos o sistemas de búsqueda. Hay un tutorial de video tagging en el Cookbook.
- Localización de objetos en imágenes: mediante preguntas bbox se obtienen cajas y puntos normalizados, útil para anotación asistida, recorte automático o control de calidad visual.
- Clasificación de intención en conversaciones: las preguntas de tipo choice permiten mapear un mensaje a una de varias categorías predefinidas con una probabilidad asociada, sin necesidad de generar texto.
- Puntuación de cumplimiento o calidad: las preguntas de tipo score permiten asignar una puntuación numérica a un mensaje o imagen, útil para priorización o filtrado.
- Despliegue en entornos sin PyTorch: al ejecutarse solo con ONNX Runtime, encaja en servicios ligeros, funciones serverless o aplicaciones Node.js donde instalar el stack completo de Transformers no es viable.

## Benchmarks y rendimiento

La model card incluye una validación comparativa de cada variante ONNX frente al modelo nativo Valen-Decision-1.5-2B en FP32 sobre CPU, a partir de `validation.json`:

| Variante | Dispositivo | Peticiones | Resultado |
|---|---|---|---|
| fp32 | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00 %; MAE de probabilidad 2,8e-05, máximo 0,00057 |
| q8-mlp | CPU | 13 recetas del Cookbook (texto, imagen, fotogramas de vídeo), 215 números | Concordancia de decisión 100,00 %; MAE de probabilidad 0,00086, máximo 0,012 |
| cuda-fp16 | NVIDIA H200, CUDA | Peticiones de texto, imagen y bbox, 44 números | Concordancia de decisión 100,00 %; MAE de probabilidad 0,00018, máximo 0,001; caja máximo 0,00022 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los tamaños de descarga de cada variante son 8,97 GB (fp32), 6,36 GB (q8-mlp) y 5,20 GB (cuda-fp16), incluyendo el grafo de visión.
- GPU recomendadas: la validación de la variante cuda-fp16 se realizó en una NVIDIA H200. No se documentan requisitos mínimos de VRAM ni otras GPU probadas.
- Cabe en GPU de consumo: no confirmado en la información disponible; el tamaño de la variante cuda-fp16 (5,20 GB) sugiere que podría caber en GPUs con al menos 6–8 GB de VRAM, pero no se aporta confirmación oficial.
- Opciones de despliegue: ONNX Runtime con los SDK oficiales de Python (`valen-sdk[onnx]` o `valen-sdk[cuda]`) y JavaScript (`@valen-team/sdk`), con proveedores CPUExecutionProvider y CUDAExecutionProvider. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión multimodal con salida tipada) en la documentación proporcionada. Se puede comparar con su modelo base y con su versión nativa:

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Valen-Decision-1.5-2B-ONNX | 2B | no disponible | ONNX | apache-2.0 | Variantes fp32, q8-mlp, cuda-fp16; inferencia sin PyTorch |
| Valen-Decision-1.5-2B (nativo) | 2B | no disponible | no disponible | apache-2.0 | Modelo de referencia FP32 en CPU para la validación |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | no disponible | no disponible | Modelo base sobre el que se construye Valen |

## Limitaciones y advertencias

- No es un modelo generativo de texto libre: está diseñado para responder preguntas tipadas y devolver probabilidades o cajas, no para mantener conversaciones abiertas.
- Los datos de entrenamiento no son públicos, lo que impide auditar la composición del dataset y evaluar sesgos de forma independiente.
- No se documentan sesgos conocidos ni evaluaciones de robustez más allá de la validación de concordancia con el modelo nativo.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero las probabilidades y cajas devueltas pueden ser incorrectas en entradas fuera de distribución; la model card menciona políticas de incertidumbre en el Cookbook, pero no se detallan aquí.
- Limitaciones de contexto e idioma: no disponibles; la ficha de Hugging Face no lista idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las notas de licencia de los materiales del Cookbook y del modelo base Qwen3.5-2B.
- La validación reportada es limitada (13 recetas y 215 números en CPU; 44 números en GPU), por lo que no constituye una evaluación exhaustiva de producción.
- El repositorio ocupa 21,3 GB, aunque el SDK descarga solo la variante seleccionada y reutiliza la caché.

## Enlaces

- Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B-ONNX
- Modelo nativo: https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Web y API gratuita: https://valen-team.github.io/
- Playground Space: https://huggingface.co/spaces/Valen-Team/Valen-API
- Repositorio de código de entrenamiento: https://github.com/Valen-Team/Valen
- SDK Python: https://github.com/valen-team/valen-sdk-python
- SDK JavaScript: https://github.com/valen-team/valen-sdk-js
- Guía ONNX: https://valen-team.github.io/docs/valen/onnx/
- Cookbook: https://valen-team.github.io/cookbook/
- API basics: https://valen-team.github.io/cookbook/api-quickstart/
- Local inference basics: https://valen-team.github.io/cookbook/local-inference/
- Ticket routing: https://valen-team.github.io/cookbook/ticket-routing/
- Product-image screening: https://valen-team.github.io/cookbook/product-screening/
- Video tagging: https://valen-team.github.io/cookbook/video-tagging/

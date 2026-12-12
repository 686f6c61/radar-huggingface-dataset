# netprojects/Clef-2-LayerFit-MLX-4bit

## Resumen

Clef-2 LayerFit MLX 4-bit es una cuantización comunitaria del modelo Cloudflare/clef-2, un modelo de decisión construido sobre un backbone Qwen4-35B-A3B (arquitectura MoE con 35 000 millones de parámetros totales y 3000 millones activos) más una cabeza de esquema conjunta desarrollada por Cloudflare. A diferencia de un modelo generativo, Clef-2 recibe un estado (texto o JSON arbitrario) y un conjunto de preguntas tipadas (`noul` sí/no, `choice`, `score`) y devuelve, en un único forward pass, una probabilidad para cada opción permitida de cada pregunta, sin generar texto.

La versión que nos ocupa, publicada por NetProjects el 12 de diciembre de 2026, aplica la receta propietaria LayerFit para comprimir únicamente los expertos enrutados a 4 bits, manteniendo en 8 bits los pesos que usa cada token (atención, expertos compartidos, hiperconexiones y embeddings). La cabeza de esquema conjunta se conserva intacta en BF16. El resultado es un paquete MLX orientado a Apple Silicon, distribuido con un runtime propio (`clef2_mlx`) que expone un servidor compatible con el endpoint `/v1/systemone`.

Es relevante porque permite ejecutar un modelo de clasificación y decisión estructurada de gran tamaño en hardware de consumo Apple, con una fidelidad declarada del 97,3 % en la coincidencia de la opción top respecto al modelo BF16 de referencia y una brecha media de probabilidad de 0,022. La licencia Apache 2.0 facilita su uso comercial, aunque el ecosistema MLX limita su despliegue a macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B) con cabeza de esquema conjunta para clasificación/decision |
| Parametros totales | 35 000 millones (heredados del backbone Qwen4-35B-A3B) |
| Parametros activos | 3000 millones (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits en expertos enrutados; 8 bits en atención, expertos compartidos, hiperconexiones y embeddings; cabeza conjunta en BF16 |
| Idiomas soportados | no disponible (la model card menciona pruebas con texto en griego, pero no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors para la cabeza conjunta: `joint_head.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 35 000 millones de parámetros totales y 3000 millones activos por token, correspondiente al backbone Qwen4-35B-A3B del equipo Qwen. Sobre él, Cloudflare añade una cabeza de esquema conjunta que lee las filas de tokens de opción de la capa de salida y produce, en un solo paso, distribuciones de probabilidad sobre las opciones de cada pregunta tipada. No es un modelo generativo: la cabeza MTP se elimina explícitamente en esta build porque Clef-2 no produce texto.

La cuantización LayerFit mantiene en 8 bits los pesos que intervienen en cada token y comprime solo los expertos enrutados a 4 bits, redondeando con una matriz de importancia medida sobre los pesos BF16 originales de Clef-2. La cabeza conjunta se distribuye sin cambios en BF16. El autor declara haber validado su port del codificador de prompt y de la cabeza contra el código oficial de Cloudflare (processor y cabeza PyTorch sobre los mismos estados ocultos), obteniendo identificadores de token idénticos y puntuaciones de opción coincidentes. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas tipadas (`noul` sí/no, `choice` de opciones múltiples, `score` sobre una escala de criterios) devolviendo probabilidades por opción en un único forward pass.
- Entrada de estado flexible: acepta texto libre o JSON arbitrario como estado de entrada.
- Razonamiento multi-pregunta: resuelve varias preguntas de forma conjunta sobre el mismo estado, lo que permite modelar dependencias entre ellas mediante la cabeza de esquema conjunta.
- Casos de triaje y enrutamiento: adecuado para intención, urgencia, sentimiento y etiquetado múltiple en una sola llamada.
- Soporte de tool calling / function calling: no disponible (el modelo no genera texto ni llamadas a herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible como agente generativo; su uso es como componente de decisión dentro de pipelines.
- Capacidades multilingües: no declaradas formalmente; la model card menciona pruebas con texto en griego.
- Capacidades especiales: modo de decisión sin generación de texto; servidor local `/v1/systemone` mediante el runtime `clef2_mlx`; integración con `mlx-vlm` 0.8.4 y con el runtime Qwen4 de oMLX si está instalado.
- Entrada multimodal: no disponible (solo texto; sin imágenes ni vídeo por ahora).

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket como estado y preguntas tipadas de intención (`refund`, `shipping`, `other`), sentimiento (`noul`) y urgencia (`score`), obteniendo todas las probabilidades en una sola llamada. El ejemplo de la model card con el pedido #4411 ilustra exactamente este flujo.
- Enrutamiento de correo o mensajes: clasificar cada mensaje entrante en departamentos o colas mediante preguntas `choice`, con umbrales de confianza derivados de las probabilidades devueltas.
- Moderación y detección de spam: preguntas `noul` sobre toxicidad, spam o contenido sospechoso, aprovechando la salida probabilística para fijar umbrales ajustables en producción.
- Etiquetado de reseñas y encuestas: preguntas `score` sobre escalas de satisfacción o calidad, con la ventaja de que todas las dimensiones se evalúan de forma conjunta y coherente.
- Clasificación de código o incidencias técnicas: la model card incluye código entre los dominios de su conjunto de pruebas, por lo que puede usarse para categorizar issues, errores o fragmentos según criterios definidos.
- Extracción de decisiones en pipelines JSON: al aceptar estados JSON arbitrarios, encaja en flujos donde el estado ya está estructurado y solo se necesita una decisión tipada, sin coste de generación de texto.
- Despliegue local en Apple Silicon: prototipado y evaluación en un MacBook Pro con el servidor `clef2 serve`, útil para equipos que quieren validar la lógica de decisión antes de moverla a infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una comprobación de fidelidad de la cuantización (20 peticiones, 37 preguntas) frente al modelo BF16 de referencia:

| Metrica | Valor |
|---|---|
| Coincidencia con la opcion top del BF16 | 97,3 % |
| Brecha media de probabilidad | 0,022 |
| Tamano del repo (segun la model card) | 34,9 GB |
| Tamano del repo (segun Hugging Face) | 15,2 GB |

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa entre 15,2 GB (dato de Hugging Face) y 34,9 GB (dato de la model card); se recomienda al menos 32 GB de memoria unificada para acomodar pesos y overhead del runtime.
- GPU recomendadas: Apple Silicon exclusivamente (MLX). El autor reporta pruebas en un MacBook Pro M5 Max con MLX 0.32.5; no hay soporte para A100, H100 ni RTX 4090 en este formato.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (M-series Pro/Max con 32 GB o más).
- Opciones de despliegue: runtime `clef2_mlx` con servidor `/v1/systemone` (`clef2 serve --model Clef-2-4bit --port 8091`), instalación vía `pip install 'mlx-vlm>=0.8.4' ./Clef-2-4bit`; compatible con el runtime Qwen4 de oMLX si está instalado. No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 LayerFit MLX 4-bit (este) | 35B totales / 3B activos | no disponible | MLX 4/8 bits | Apache 2.0 | Hugging Face, solo Apple Silicon |
| Cloudflare/clef-2 (BF16 original) | 35B totales / 3B activos | no disponible | PyTorch/BF16 | Apache 2.0 | Hugging Face, referencia oficial |
| Qwen4-35B-A3B LayerFit MLX 4-bit | 35B totales / 3B activos | no disponible | MLX 4/8 bits | Apache 2.0 (heredada) | Hugging Face, mismo autor |
| Modelos de clasificación tipo encoder (p. ej. DeBERTa) | no disponible | no disponible | safetensors/GGUF | variable | amplia |

La comparación directa con clasificadores encoder pequeños no es homogénea: Clef-2 resuelve preguntas tipadas múltiples en un solo paso con un backbone MoE de gran tamaño, mientras que un encoder clásico requeriría una cabeza por tarea. Frente al BF16 original, esta build sacrifica algo de fidelidad (97,3 % de coincidencia top) a cambio de ejecución local en Apple Silicon.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, resúmenes ni respuestas libres; solo probabilidades sobre opciones predefinidas.
- Solo texto: sin soporte de imágenes ni vídeo en esta versión.
- Exclusivo de Apple Silicon: el formato MLX y el runtime `clef2_mlx` no se ejecutan en GPU NVIDIA ni en CPU convencional, lo que limita el despliegue en servidores estándar.
- Fidelidad no perfecta: la cuantización introduce una brecha media de probabilidad de 0,022 y un 2,7 % de casos en los que la opción top difiere del BF16; conviene validar umbrales en el dominio de producción.
- Idiomas no declarados: la model card no publica lista oficial de idiomas; el rendimiento fuera del inglés y el griego probado es incierto.
- Longitud de contexto no disponible: no se puede planificar el truncado de estados largos con datos del autor.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de decisión, el riesgo se traslada a clasificaciones erróneas con alta confianza.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar `LICENSE` y `NOTICE`; el proyecto no está afiliado a Cloudflare, Alibaba Group ni al equipo Qwen, y LayerFit es marca registrada de NetProjects.
- Inconsistencia en el tamaño del repo (15,2 GB en Hugging Face frente a 34,9 GB en la model card): verificar el espacio en disco antes de la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build relacionada del mismo autor: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- NetProjects: https://netprojects.com
- Repositorio `mlx-vlm`: https://github.com/Blaizzy/mlx-vlm

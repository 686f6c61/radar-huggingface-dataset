# zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned

## Resumen

zhiyi-zhen-uni-0.5B-lora-tuned es un conjunto de seis adaptadores LoRA para métodos de entrada (IME) en chino e inglés, publicados por zhiyi-ime y construidos sobre el modelo base Qwen/Qwen2.5-0.5B (un transformer causal de 0,5 mil millones de parámetros). El repositorio empaqueta los seis adaptadores con una única cabeza de salida compartida: `compose` para conversión de frase completa, `select` para predicción de siguiente palabra, `choice` para puntuar candidatos de un motor IME, `correct` para corrección de erratas y limpieza de texto, `rerank` para reordenar candidatos y `memory` para gestión de notas del usuario.

Cada adaptador es un LoRA de rango 64 aplicado a todas las proyecciones de atención y MLP, de modo que el usuario descarga una sola vez el modelo base y alterna entre tareas. Los seis comparten además un subconjunto de 49.152 filas del vocabulario de Qwen, con 16.384 filas adicionales reservadas únicamente para `correct`; esta restricción de vocabulario condiciona de forma importante lo que cada tarea puede escribir.

El proyecto resulta relevante para desarrolladores de motores IME personalizables porque unifica seis funciones del método de entrada sobre un mismo backbone, cubre esquemas como pinyin, Wubi 86, Zhuyin, Jyutping, Cangjie, Quick y Array 30, y añade soporte de decodificación especulativa mediante cabezas draft. No obstante, la propia model card lo califica como experimental: el Zhiyi IME todavía no integra estos modelos y el modelo cuenta con 55 descargas y 0 likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5-0.5B) con adaptadores LoRA de rango 64 en las proyecciones de atención y MLP y una cabeza de salida compartida sobre un subconjunto del vocabulario |
| Parametros totales | Modelo base Qwen2.5-0.5B; cada LoRA ocupa 141 MB en PEFT; el repo completo ocupa 11,8 GB |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF Q8_0 (base y LoRAs); adaptadores PEFT en precisión completa sin cuantizar |
| Idiomas soportados | Chino (simplificado y tradicional) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (safetensors), safetensors para `out_head` y cabezas draft, GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen2.5-0.5B, un transformer decodificador estándar, y no modifica la arquitectura base: los seis LoRAs se aplican concurrentemente pero se seleccionan de uno en uno mediante la librería PEFT. Cada adaptador tiene rango 64 y cubre todas las proyecciones de atención y MLP («all attention and MLP projections», según la model card). El elemento diferenciador es la cabeza de salida: los seis LoRAs fueron entrenados con una matriz de salida compartida sobre las 49.152 filas más frecuentes del vocabulario de salida de los datos de tecleo (incluidos tokens de byte y `<|endoftext|>`), y `correct` extiende la matriz con 16.384 filas adicionales (todos los símbolos y emojis, después las filas más frecuentes). El resto de los 151.936 tokens de Qwen queda fuera del entrenamiento, de ahí que `use(model, task)` ponga en `suppress_tokens` los identificadores que cada tarea no puede escribir.

El entrenamiento cubre seis tareas de IME independientes: conversión de frase completa con texto inglés in situ, predicción de siguiente palabra sin teclas, puntuación de candidatos de un motor IME (calculando `log P(candidato + <|endoftext|> | prompt)`), corrección de erratas y limpieza de texto oral o desordenado, reordenación binaria (sí o no) de candidatos y notas, y gestión de notas del usuario con operaciones `加`, `改2`, `删3` y `无`. Los adaptadores aceptan campos opcionales con notas del usuario, texto anterior y posterior al cursor y palabras propias del usuario que coincidan con las teclas. La model card no proporciona cifras de tokens de entrenamiento ni detalla si hubo RLHF o DPO. Para el despliegue se incluyen cabezas draft (`draft_head/compose` de 252 MB y `draft_head/correct` de 311 MB) que habilitan decodificación especulativa greedy.

## Capacidades

- Generación de texto condicionada a tecleo de entrada: conversión de secuencias de teclas en frases en chino simplificado o tradicional manteniendo inglés en su lugar.
- Predicción de siguiente palabra sin teclas y escritura de la primera palabra para la barra de candidatos cuando hay teclas.
- Puntuación de candidatos de un motor IME: dado un prompt y una lista de candidatos, devuelve una probabilidad logarítmica por candidato y permite ordenar el ranking.
- Corrección de erratas en frases tecleadas y limpieza de texto oral o desordenado (muletillas, repeticiones, autocorrecciones).
- Reordenación binaria de candidatos y notas: responde `是` o `否` según si una frase candidata encaja con las teclas y el contexto, o si una nota del usuario es relevante.
- Gestión de notas personales: convierte el texto tecleado en ediciones sobre las notas del usuario.
- Soporte de múltiples esquemas de entrada: pinyin (todos los estilos comunes, con erratas y tecleo por bloques de palabras), Wubi 86, Zhuyin (disposición Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列).
- Soporte de code-switching chino-inglés y de campos auxiliares de contexto (notas, texto anterior y posterior al cursor, palabras propias del usuario).
- Decodificación especulativa greedy mediante cabezas draft, con la misma salida que la generación estándar.
- Soporte de contexto compartido entre candidatos con prefijo común mediante reutilización de la caché KV.
- No es un modelo de propósito general: no incorpora tool calling, agentes, razonamiento multi-paso ni capacidades de visión o audio según la información disponible.

## Casos de uso

- Motor IME con conversión de frase completa: integrar `compose` en un método de entrada para pasar de una secuencia de tecleo pinyin, Wubi o Zhuyin a una frase completa en chino simplificado o tradicional, conservando intactas las palabras inglesas intercaladas.
- Barra de candidatos inteligente: usar `choice` para puntuar los candidatos que genera el motor IME alfabético y colocar en primera posición el de mayor probabilidad, sin tener que escribir los candidatos dentro del prompt.
- Predicción de siguiente palabra en la interfaz: aplicar `select` antes de que el usuario teclee para anticipar la siguiente palabra en chino o inglés, y escribirla directamente en la barra de candidatos cuando el usuario empieza a teclear.
- Corrección difusa de erratas al vuelo: emplear `correct` para reparar frases tecleadas con errores de pinyin, omisiones o errores de tecleo rápido, pero comparando siempre la salida con la entrada para restaurar símbolos y palabras latinas fuera del vocabulario permitido.
- Limpieza de dictado o notas dispersas: usar `correct` sobre texto de dictado o tecleado improvisado para eliminar muletillas, repeticiones y autocorrecciones antes de enviar el mensaje.
- Asistente de notas personales dentro del IME: usar `memory` para convertir texto tecleado en ediciones sobre las notas del usuario (`加 …`, `改2 …`, `删3`, `无`), lo que permite mantener un bloc de notas personal sin salir del método de entrada.
- Desambiguación contextual en MERC: llamar a `rerank` para ordenar la lista de candidatos de un motor IME según el contexto anterior y posterior al cursor, descartando los que no encajan.
- Despliegue local sin Python: usar los GGUF Q8_0 con llama.cpp (`llama-server` con Vulkan o CUDA) para sustituir un motor IME remoto por uno local y ajustar latencia con la decodificación especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta tasas de conservación de tokens fuera de las filas compartidas para el adaptador `correct`: el 99,9 % de los símbolos no ASCII dentro de las 49.152 filas compartidas, el 98,4 % de 319 símbolos fuera de ellas y aproximadamente el 93 % de las palabras inglesas fuera de esas filas frente al 99,6 % dentro. El resto de los cinco adaptadores solo puede escribir tokens de las 49.152 filas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Orientativamente, un modelo base de 0,5 mil millones de parámetros en bf16 requiere algo más de 1 GB para pesos, pero esta estimación no la proporciona la model card.
- Tamaños de artefactos publicados: cada adaptador LoRA PEFT ocupa 141 MB, `out_head.safetensors` 235 MB, las cabezas draft 252 MB (`compose`) y 311 MB (`correct`), el GGUF Q8_0 base 676 MB y cada LoRA GGUF 37 MB. El repo completo mide 11,8 GB.
- GPU recomendadas: no disponible. El和各种 modelos por su tamaño pequeño debería ejecutarse en GPUs de consumo actuales, pero la model card no da especificaciones.
- Encaje en GPU de consumo: por el tamaño de 0,5B es previsible que quepa en GPUs de consumo, aunque no hay recomendación explícita en la información proporcionada.
- Opciones de despliegue: PyTorch con `torch`, `transformers`, `peft` y `safetensors` (carga mediante `zhiyi_uni.py`), y llama.cpp en formato GGUF (probado con llama.cpp b11480 en `llama-server` con Vulkan y CUDA). No se mencionan vLLM, Ollama, TGI ni otras integraciones.
- Latencia y throughput: no disponibles. La model card solo indica que el uso de la cabeza draft (`generate(..., k=4)`) produce el mismo texto que `model.generate` y permite decodificación especulativa greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque IME / adaptadores | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-uni-0.5B-lora-tuned | Base 0,5B + LoRA rango 64 | No disponible | Apache-2.0 | Seis LoRA sobre un backbone, GGUF Q8_0 y cabezas draft incluidas | Hugging Face (55 descargas, 0 likes) |
| Qwen/Qwen2.5-0.5B | 0,5B | No disponible | Apache-2.0 | Modelo base general; sin LoRAs de IME | Hugging Face (modelo base) |
| Modelos previos del mismo repo (commits d4832f3) | No disponibles | No disponible | Apache-2.0 | Cuatro modelos fusionados anteriores, sustituidos por los seis LoRA actuales | Historial del repositorio |

No se han encontrado en la información proporcionada otros modelos comparables especializados en IME chino sobre base de 0,5B.

## Limitaciones y advertencias

- Vocabulario restringido: los cinco LoRA distintos de `correct` solo pueden emitir tokens de las 49.152 filas compartidas; los símbolos y palabras fuera de ese conjunto pueden no reproducirse tal cual, por lo que conviene comparar entrada y salida y restaurar símbolos o términos latinos perdidos.
- En `correct`, aproximadamente el 93 % de las palabras inglesas fuera de las filas compartidas se conserva frente al 99,6 % dentro de ellas.
- Cambio de tarea: hay que usar la API `use(model, task)` para conmutar de LoRA y activar la máscara de tokens; no se debe usar `model.set_adapter` directamente. Si se calculan logits manualmente hay que aplicar la máscara de tokens de la tarea.
- El modelo es experimental y el propio Zhiyi IME aún no lo integra, por lo que no hay validación en producción.
- La model card no informa de datos de entrenamiento, evaluación, sesgos ni riesgos de alucinación en tareas de IME.
- Al ser un modelo de 0,5B, no dispone de las capacidades de razonamiento, tool calling o generación de código de modelos mayores; su uso debe ceñirse a las tareas de IME descritas.
- Cobertura de idiomas limitada a chino (simplificado y tradicional) e inglés; no se han publicado evaluaciones en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe revisarse la licencia del modelo base Qwen2.5-0.5B y mantener las atribuciones correspondientes.
- El recuento de parámetros del repositorio no se ha verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Artículo arXiv (según tags del repositorio): https://arxiv.org/abs/2503.01840
- Archivos y ejemplos en el repositorio: `adapters/compose`, `adapters/select`, `adapters/choice`, `adapters/correct`, `adapters/rerank`, `adapters/memory`, `zhiyi_uni.py`, `draft_head.py`, `example.py`, `gguf/`

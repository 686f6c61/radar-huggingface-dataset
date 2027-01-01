# zhiyi-ime/zhiyi-zhen-uni-1.7B-lora-tuned

## Resumen

zhiyi-zhen-uni-1.7B-lora-tuned es un conjunto de seis adaptadores LoRA sobre el modelo base Qwen/Qwen3-1.7B-Base, desarrollado por zhiyi-ime para construir un método de entrada (IME) chino-inglés con capacidad de conversión de frases completas, predicción de siguiente palabra, corrección ortográfica, reranking de candidatos y gestión de notas del usuario. Todos los adaptadores comparten una única cabeza de salida de 65.536 identificadores de token, lo que permite cargar el modelo base una sola vez y cambiar de tarea intercambiando el adaptador.

El proyecto cubre esquemas de entrada pinyin (todos los estilos comunes, con erratas y escritura por bloques de palabras), Wubi 86, Zhuyin (disposición Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列), además de soporte para chino tradicional y cambio de código chino-inglés. Se distribuye en formato PEFT (safetensors) y GGUF para llama.cpp, con cabezas de borrador adicionales para decodificación especulativa.

Es relevante ahora porque aborda una tarea habitualmente resuelta con heurísticas y modelos específicos por esquema, unificándola en un único modelo de 1,7B parámetros con licencia Apache-2.0. No obstante, la propia model card advierte de problemas funcionales graves detectados en los LoRA y de un reentrenamiento en curso.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B-Base) con adaptadores LoRA (r = 64, alpha = 64) |
| Parámetros totales | 1,7B en el modelo base; adaptadores LoRA de 279 MB cada uno (PEFT) / 74 MB (GGUF q8_0) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de llama-server usa `-c 4096`) |
| Tipos de cuantización | Q8_0 (GGUF para base y LoRA); PEFT en precisión nativa; cabezas de borrador en float32 |
| Idiomas soportados | zh, en (incluye chino tradicional) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only de 1,7B parámetros, y añade seis adaptadores LoRA de rango 64 con alpha 64. Los seis adaptadores comparten una cabeza de salida común (`out_head.safetensors`, 537 MB) con filas sobre 65.536 identificadores de token de Qwen; los LoRA solo escriben en esos identificadores, y `use(model, task)` coloca el resto en `generation_config.suppress_tokens`. En llama.cpp no existe sesgo de salida para esta arquitectura, por lo que los identificadores fuera de la cabeza no quedan prohibidos (sus filas son cero) y la card recomienda verificar con `return_tokens` y aplicar `logit_bias` si aparece alguno.

Cada adaptador corresponde a una tarea: `compose` (conversión de frase completa desde teclas pulsadas a texto simplificado o tradicional, manteniendo el inglés), `predict` (predicción de siguiente palabra sin texto introducido), `choice` (puntuación de candidatos del motor IME), `correct` (corrección de erratas y limpieza de texto hablado), `rerank` (ranking de notas del usuario, salida `是`/`否`) y `memory` (edición de notas del usuario con comandos `加`/`改2`/`删3`/`无`). La mayoría lee campos opcionales comunes: notas del usuario, texto antes y después del cursor y palabras del usuario que coinciden con las teclas.

Se incluyen cabezas de borrador para decodificación especulativa greedy (`draft_head/compose`, `draft_head/correct`, 823 MB cada una en float32) y un script `draft_head.py` con `generate(model, head, tok, prompt, k=4)`. No se especifican en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Conversión de frases completas desde pulsaciones de teclas a chino simplificado o tradicional, manteniendo inglés, fórmulas o código en su sitio (`compose`).
- Predicción de siguiente palabra sin texto previo (`predict`).
- Puntuación y reranking de candidatos generados por el motor IME para elegir la mejor palabra (`choice`).
- Corrección de erratas y limpieza de texto hablado o desordenado (muletillas, repeticiones, autocorrecciones) (`correct`).
- Ranking de relevancia de notas del usuario mediante clasificación binaria `是`/`否` (`rerank`).
- Edición incremental de notas del usuario (añadir, modificar, eliminar) a partir de lo tecleado (`memory`).
- Soporte de múltiples esquemas de entrada: pinyin (estilos comunes, erratas, escritura por bloques), Wubi 86, Zhuyin (Dachen), Jyutping, Cangjie 5 y 3, Quick (速成) y Array 30 (行列).
- Soporte de chino tradicional y cambio de código chino-inglés.
- Decodificación especulativa greedy con cabezas de borrador para `compose` y `correct`.
- No se indica soporte de tool calling, function calling ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Método de entrada de escritorio para usuarios de pinyin: el adaptador `compose` convierte secuencias de teclas en frases completas en chino simplificado o tradicional, con soporte de erratas y escritura por bloques, lo que permite sustituir heurísticas por un modelo de 1,7B ejecutable en local.
- Escritura en chino tradicional (Taiwán, Hong Kong): Zhuyin y Cangjie están soportados junto con Jyutping para cantonés, con salida en tradicional, lo que cubre mercados que los IME basados solo en pinyin no atienden.
- Corrección integrada en el editor: el adaptador `correct` detecta erratas y limpia texto dictado o desordenado (muletillas, repeticiones) antes de enviar un mensaje o guardar un documento.
- Predicción de siguiente palabra en aplicaciones de chat: `predict` propone una palabra sin texto tecleado, reduciendo pulsaciones en conversaciones repetitivas.
- Reranking de candidatos IME en producción: `choice` puntúa los candidatos del motor y coloca el mejor primero, integrándose en el pipeline existente sin cambiar el generador de candidatos.
- Asistente de notas personales: `rerank` decide si una nota recuperada por búsqueda vectorial es relevante para el contexto actual y `memory` propone altas, modificaciones o bajas en las notas a partir de lo que el usuario teclea.
- Aceleración de inferencia en dispositivos modestos: las cabezas de borrador permiten decodificación especulativa greedy, reduciendo el número de pasadas del modelo en `compose` y `correct`.

## Benchmarks y rendimiento

La model card menciona una sección de precisión ("figures") para `compose`, pero no se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El modelo base ocupa 1,7B parámetros; en Q8_0 el GGUF base pesa 2,2 GB, y cada LoRA cuantizado 74 MB. Con los seis LoRA cargados simultáneamente en llama.cpp serían aproximadamente 2,2 GB más unos 0,45 GB de adaptadores, sin contar la caché KV.
- Las cabezas de borrador suman 823 MB cada una en float32 (solo si se usa decodificación especulativa).
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, el modelo cabe en GPU de consumo; el ejemplo de la card emplea llama-server con backend Vulkan, lo que indica funcionamiento en GPU de consumo.
- Opciones de despliegue: PEFT con `transformers` (vía `zhiyi_uni.py`), llama.cpp (llama-server, probado con la versión b11480), con los seis LoRA servidos en una sola instancia y selección por petición mediante el campo `lora`.
- Latencia y throughput: no disponibles. Se recomienda `temperature: 0`, `top_k: 1` y `samplers: ["top_k"]` en llama.cpp para decodificación greedy.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-uni-1.7B-lora-tuned | 1,7B + LoRA | No disponible | IME chino-inglés multiesquema | Apache-2.0 | Hugging Face (PEFT y GGUF) |
| zhiyi-zhen-uni-0.5B-lora-tuned | Modelo base Qwen2.5-0.5B | No disponible | Mismas tareas y formato de entrada | No disponible | Hugging Face |
| Qwen/Qwen3-1.7B-Base | 1,7B | No disponible | Generación de texto general | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte de problemas funcionales graves identificados en los LoRA y de un reentrenamiento en curso; los pesos actuales pueden no ser aptos para producción hasta la siguiente actualización.
- Los LoRA solo escriben en los 65.536 identificadores de la cabeza compartida; símbolos o palabras raras fuera de esa cabeza pueden dividirse en tokens más pequeños o perderse.
- En llama.cpp, los identificadores fuera de la cabeza no quedan prohibidos por defecto (sin sesgo de salida en esta arquitectura); es necesario comprobarlos y aplicar `logit_bias`. Además, los log-probabilidades de `choice`, `predict`, `rerank` y la puerta de `memory` deben normalizarse solo sobre los identificadores de la cabeza, porque las filas cero participan en la softmax del servidor.
- El tokenizador de Hugging Face aplica normalización NFC, pero llama.cpp no: el texto debe normalizarse a NFC antes de enviarlo.
- Los prompts son cadenas únicas sin plantilla de chat ni BOS.
- `choice` en llama.cpp requiere puntuar candidato a candidato, porque el servidor solo informa de probabilidades de los tokens que escribe.
- Idioma: el modelo está orientado a chino (simplificado y tradicional) e inglés; no se declara soporte de otros idiomas.
- Sesgos y riesgo de alucinación: no se documentan en la información disponible, pero al ser un modelo de generación de texto de 1,7B aplicable a IME debe supervisarse la salida.
- Licencia Apache-2.0 en el base y en el repositorio; el uso comercial está permitido siempre que se respeten las condiciones de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-1.7B-lora-tuned
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Variante de 0,5B: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned
- Repositorio Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Paper referenciado: arxiv:2503.01840 (https://arxiv.org/abs/2503.01840)

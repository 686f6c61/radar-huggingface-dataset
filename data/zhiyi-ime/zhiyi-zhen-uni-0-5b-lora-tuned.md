# zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned

## Resumen

`zhiyi-zhen-uni-0.5B-lora-tuned` es un modelo de lenguaje de 0,5B parámetros (630M según la model card) desarrollado por Zhiyi IME, un proyecto de método de entrada (IME) para chino. Se trata de un fine-tune con LoRA ya fusionado sobre `Qwen/Qwen2.5-0.5B`, orientado a una tarea muy específica: la escritura "sin modos" de chino y inglés en un mismo teclado, donde el usuario teclea pinyin, Zhuyin o Jyutping y el modelo reconstruye el texto final en chino simplificado o tradicional, conservando las palabras en inglés intercaladas, restaurando mayúsculas y añadiendo puntuación de ancho completo.

El modelo cubre cuatro esquemas de entrada (pinyin simplificado, pinyin tradicional, Zhuyin en teclado Dachen y Jyutping cantonés) y admite code-switching chino-inglés, iniciales sueltas, sílabas incompletas, erratas y pinyin difuso (z/zh, n/l). Incluye además una cabeza de borrador (`draft_head/`, estilo EAGLE-3) para decodificación especulativa, que produce el mismo texto que la decodificación greedy en menos pasadas del modelo de 0,5B.

Es relevante porque demuestra que un modelo de menos de 1B parámetros puede resolver una tarea de generación estructurada y sensible al contexto (el texto previo al cursor y las teclas pulsadas) con latencia muy baja, apta para ejecutarse localmente en un IME de escritorio. El autor lo califica explícitamente como experimental: el IME Zhiyi todavía no lo utiliza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), fine-tune LoRA fusionado sobre Qwen/Qwen2.5-0.5B |
| Parametros totales | 630M (modelo principal); 63M adicionales en la cabeza de borrador |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; el entrenamiento usó ventanas de contexto de 1 a 64 caracteres y hasta 128 teclas |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; la cabeza de borrador en fp32) |
| Idiomas soportados | zh (simplificado y tradicional, incl. cantonés escrito), en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tokenizer Qwen2.5 sin cambios |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B`, un transformer decoder-only denso con tokenizer Qwen2.5 (vocabulario de 151.936 tokens). El fine-tune se realizó con LoRA y se fusionó en los pesos finales. La innovación principal está en la matriz de salida: el autor entrenó una cabeza propia sobre los 49.152 token ids que cubren el 99,67% de los tokens de salida del conjunto de entrenamiento (más `<|endoftext|>`). Para mantener la compatibilidad con `transformers`, la capa de salida se restauró a las 151.936 filas completas de Qwen, colocando las 49.152 filas entrenadas en sus ids originales y las filas del modelo base en el resto. Por ello `tie_word_embeddings` es `false` (unos 260 MiB extra en el fichero), y los 102.784 ids restantes se listan en `generation_config.json` como `suppress_tokens`, que `model.generate()` aplica automáticamente. Si se calculan logits manualmente, es obligatorio enmascarar esos ids antes de muestrear, ya que sus logits no están entrenados.

El formato de entrada es fijo: `<|file_sep|><tag><|fim_suffix|><context><|fim_prefix|><keys><|fim_middle|>`, donde `tag` indica el guion de salida y el esquema de entrada (`简体拼音`, `繁體拼音`, `繁體注音`, `繁體粵拼`), `context` es el texto previo al cursor y `keys` son las teclas segmentadas por espacios. La model card recomienda decodificación greedy. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. La cabeza de borrador (`draft_head/`, 63M parámetros, fp32, 49.152 filas de salida) implementa decodificación especulativa greedy estilo EAGLE-3 mediante `draft_head.py`.

## Capacidades

- Generación de texto chino (simplificado y tradicional) a partir de pinyin, Zhuyin (teclado Dachen en ASCII) y Jyutping sin tonos.
- Code-switching chino-inglés: conserva palabras y frases completas en inglés dentro del flujo chino, con mayúsculas restauradas.
- Manejo de entradas ruidosas: pinyin completo, sílabas finales incompletas, pinyin con apóstrofos, solo iniciales, mezcla de pinyin e iniciales, erratas, pinyin difuso (z/zh, n/l) y palabras inglesas mal escritas o a medio teclear.
- Puntuación de ancho completo generada automáticamente.
- Condicionamiento por contexto: usa el texto previo al cursor (1-64 caracteres) para desambiguar la salida.
- Decodificación especulativa con cabeza de borrador EAGLE-3 para reducir el número de pasadas del modelo.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Motor de composición para IME de escritorio: el modelo recibe las teclas segmentadas y el texto previo al cursor y devuelve la frase china con el inglés intercalado, sustituyendo al motor de candidatos clásico en un método de entrada local.
- Escritura bilingüe en entornos técnicos: frases como `wo zheng zai check PR de status , shao hou deploy dao staging` se convierten en texto chino con los términos ingleses intactos, útil para equipos que mezclan chino e inglés en documentación y chats.
- Soporte de chino tradicional para usuarios de Taiwán y Hong Kong: los tags `繁體拼音`, `繁體注音` y `繁體粵拼` cubren pinyin tradicional, Zhuyin en teclado Dachen y cantonés escrito en Jyutping, respectivamente.
- Autocompletado de texto con contexto: al pasar los caracteres previos al cursor, el modelo desambigua sílabas homófonas en función de la frase en curso, lo que mejora la precisión frente a un conversor pinyin-chino sin contexto.
- Integración en editores y terminales: al ser un modelo de 0,5B en bf16, puede ejecutarse en la misma máquina del usuario y responder con latencia baja, sin depender de servicios en la nube.
- Investigación en decodificación especulativa: el repositorio incluye `draft_head.py` y una cabeza de 63M parámetros entrenada para EAGLE-3, lo que permite reproducir y medir aceleraciones de decodificación greedy sobre un modelo pequeño.
- Evaluación de modelos pequeños para tareas estructuradas: sirve como referencia de hasta dónde puede llegar un modelo de 0,5B con un formato de entrada y una matriz de salida restringida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa, los pesos en bf16 del modelo principal (630M parámetros) ocupan del orden de 1,3 GB, y la cabeza de borrador en fp32 (63M parámetros) unos 250 MB; el repositorio completo ocupa 2,7 GB.
- GPU recomendadas: no disponibles. Por tamaño, el modelo cabe en cualquier GPU consumer con al menos 2-3 GB de VRAM libre, así como en CPU.
- Cabe en GPU consumer: sí, por tamaño; no se especifican modelos concretos probados.
- Opciones de despliegue: `transformers` (librería declarada), text-generation-inference y endpoints compatibles según los tags del repositorio. No se mencionan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles. La model card indica que la cabeza de borrador reduce el número de pasadas del modelo de 0,5B para producir el mismo texto que la decodificación greedy, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi-zhen-uni-0.5B-lora-tuned | 630M (+63M draft head) | No disponible (entrenado con contexto de 1-64 caracteres) | IME chino/inglés (pinyin, Zhuyin, Jyutping) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B (modelo base) | 0,5B | 32.768 tokens (según Qwen2.5) | LLM generalista | Apache 2.0 | Hugging Face |
| Otros modelos de IME chino | No disponible | No disponible | Conversión pinyin-chino | No disponible | No disponible |

La comparativa con alternativas específicas de IME chino no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en el formato de entrada con tags y teclas segmentadas, la cabeza de salida restringida a 49.152 ids y la cabeza de borrador para decodificación especulativa.

## Limitaciones y advertencias

- Modelo experimental: la model card indica que el IME Zhiyi todavía no lo utiliza en producción.
- La matriz de salida solo está entrenada en 49.152 de los 151.936 ids; los 102.784 restantes tienen logits sin entrenar y deben enmascararse con `suppress_tokens` si no se usa `model.generate()`.
- La decodificación recomendada es greedy; no se documenta el comportamiento con muestreo.
- El contexto de entrenamiento se limita a 1-64 caracteres previos al cursor y hasta 128 teclas, por lo que entradas más largas quedan fuera de la distribución de entrenamiento.
- Los esquemas Zhuyin y Jyutping requieren que el usuario introduzca los espacios de segmentación manualmente, ya que el motor del IME todavía no segmenta esos esquemas.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de calidad; al ser un modelo de 0,5B especializado, no debe usarse como LLM generalista.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar los avisos de licencia y verificar las condiciones del modelo base Qwen2.5-0.5B.
- El repositorio ocupa 2,7 GB, en parte por la capa de salida no atada (unos 260 MiB adicionales) y por la cabeza de borrador en fp32.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi-zhen-uni-0.5B-lora-tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Paper referenciado en los tags (arXiv:2503.01840): https://arxiv.org/abs/2503.01840

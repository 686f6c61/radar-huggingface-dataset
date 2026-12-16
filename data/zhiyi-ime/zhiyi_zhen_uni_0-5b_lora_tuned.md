# zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned

## Resumen

Zhiyi Zhen Uni 0.5B es un modelo de lenguaje de 0,5 mil millones de parámetros derivado de Qwen2.5-0.5B mediante ajuste fino con LoRA, desarrollado por el proyecto Zhiyi IME. Su propósito es la escritura sin cambio de modo en chino e inglés: el usuario teclea pinyin, zhuyin o jyutping y palabras en inglés en un mismo flujo de teclas, y el modelo genera el texto resultante en chino simplificado o tradicional, conservando las palabras inglesas en su posición, restaurando mayúsculas y añadiendo puntuación de ancho completo.

El modelo cubre cuatro esquemas de entrada etiquetados por un tag inicial: pinyin simplificado, pinyin tradicional, zhuyin tradicional en teclado Dachen y jyutping cantonés. Soporta code-switching chino-inglés, errores tipográficos, pinyin difuso (z/zh, n/l), sílabas incompletas y palabras inglesas mal escritas o a medio teclear. Incluye además una cabeza de borrador al estilo EAGLE-3 para decodificación especulativa.

Es relevante porque aborda un problema concreto de los motores de entrada (IME) mediante un modelo pequeño y de licencia Apache 2.0, con salida determinista por decodificación voraz y un vocabulario de salida reducido a 49.152 tokens que cubre el 99,67 % de los tokens de entrenamiento. El propio autor lo califica como experimental: el IME Zhiyi todavía no lo utiliza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con ajuste fino LoRA fusionado en los pesos |
| Parametros totales | 630M (según la model card); cabeza de borrador: 63M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el contexto de entrenamiento usa los últimos 1-64 caracteres y hasta 128 teclas |
| Tipos de cuantizacion | No disponible (pesos en bf16; cabeza de borrador en fp32) |
| Idiomas soportados | zh, en (chino simplificado, chino tradicional, cantonés escrito e inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo principal y `draft_head/draft_head.safetensors`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-0.5B, un transformer decoder-only, y se ajusta mediante LoRA con los pesos fusionados en el archivo final. La capa de salida se entrena sobre una matriz propia de 49.152 filas de tokens que cubren el 99,67 % de los tokens de salida del entrenamiento, más el token de fin de texto. Para mantener la compatibilidad con la carga estándar de Qwen2 en `transformers`, la capa de salida en `model.safetensors` se restaura a las 151.936 filas completas de Qwen, colocando las 49.152 filas entrenadas en sus identificadores originales y las filas del modelo base en el resto. Esto implica que la capa de salida no está atada a los embeddings de entrada (`tie_word_embeddings: false`), lo que añade unos 260 MiB al archivo.

Los 102.784 identificadores restantes se listan en `generation_config.json` como `suppress_tokens` y se aplican automáticamente en `model.generate()`; si se calculan logits manualmente, deben enmascararse antes de muestrear porque sus logits no están entrenados. El formato de entrada es `<|file_sep|><tag><|fim_suffix|><context><|fim_prefix|><keys><|fim_middle|>`, con decodificación voraz recomendada. Como innovación destacable, el repositorio incluye una cabeza de borrador de 63M parámetros en fp32 con 49.152 filas de salida, estilo EAGLE-3, que produce el mismo texto que la decodificación voraz simple en menos pasadas del modelo de 0,5B. No se dispone de datos sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto en chino simplificado y tradicional a partir de pinyin, zhuyin (teclado Dachen en teclas ASCII, con o sin tonos) y jyutping (sin números de tono).
- Escritura sin cambio de modo: palabras y frases completas en inglés dentro de cualquier flujo chino, con mayúsculas restauradas.
- Manejo de pinyin completo, sílabas finales incompletas, pinyin con apóstrofos, solo iniciales, pinyin mezclado con iniciales, errores tipográficos y pinyin difuso (z/zh, n/l).
- Manejo de palabras inglesas mal escritas o a medio teclear.
- Puntuación de ancho completo generada automáticamente.
- Condicionamiento por contexto: los últimos 1-64 caracteres antes del cursor influyen en la elección del siguiente token.
- Decodificación especulativa mediante cabeza de borrador EAGLE-3 incluida en el repositorio.
- Sin soporte documentado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Motor de entrada para escritura bilingüe chino-inglés: el modelo recibe el contexto antes del cursor y las teclas segmentadas, y devuelve la frase completa con las palabras inglesas en su sitio; es adecuado porque resuelve el code-switching sin cambiar de modo de entrada.
- Teclados de pinyin simplificado en aplicaciones de escritorio y móviles: con decodificación voraz y un modelo de 0,5B, la latencia es baja y el resultado es determinista, lo que encaja con la interacción de un IME.
- Entrada en chino tradicional con zhuyin: usuarios de teclado Dachen pueden teclear en ASCII y obtener caracteres tradicionales con puntuación correcta, incluyendo tonos opcionales.
- Escritura en cantonés con jyutping: permite generar cantonés escrito a partir de sílabas jyutping sin números de tono, útil para comunidades que usan ese esquema.
- Autocompletado de frases con contexto: dado el texto previo (hasta 64 caracteres), el modelo completa la siguiente porción de frase, por ejemplo para sugerencias en editores o campos de texto.
- Corrección de errores de tecleo en pinyin e inglés: al entrenarse con errores tipográficos y pinyin difuso, puede corregir entradas como z/zh o n/l mal pulsadas y palabras inglesas incompletas.
- Despliegue con decodificación especulativa: la cabeza de borrador incluida permite reducir el número de pasadas del modelo en entornos con presupuesto de cómputo ajustado, manteniendo la misma salida que la decodificación voraz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 630M parámetros en bf16, el peso ronda 1,3 GB, más la cabeza de borrador de 63M en fp32 (unos 250 MB) y la sobrecarga de activaciones y caché KV.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo cabe en GPU de consumo.
- Cabe en GPU de consumo: sí, por el tamaño de 0,5B; no se especifican modelos concretos.
- Opciones de despliegue: `transformers` con PyTorch y safetensors (según la model card); el tag `text-generation-inference` y `endpoints_compatible` aparecen en los metadatos de Hugging Face. No se documentan llama.cpp, Ollama ni vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhiyi_zhen_uni_0.5B_lora_tuned | 630M | No disponible (contexto de entrenamiento 1-64 caracteres, hasta 128 teclas) | Sin benchmarks publicados | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B (base) | 0,5B | No disponible en la información proporcionada | No disponible | No disponible en la información proporcionada | Hugging Face |
| Alternativas de IME con modelo pequeño | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría (motores de entrada basados en modelos de lenguaje).

## Limitaciones y advertencias

- Modelo experimental: el propio autor indica que el IME Zhiyi todavía no lo utiliza.
- La capa de salida tiene 102.784 identificadores sin entrenar; si se calculan logits manualmente sin aplicar `suppress_tokens`, se pueden muestrear tokens con logits no entrenados.
- Solo cubre chino (simplificado, tradicional y cantonés escrito) e inglés; no hay soporte documentado de otros idiomas.
- La decodificación recomendada es voraz; no se documenta el comportamiento con muestreo.
- El esquema zhuyin y el de jyutping requieren segmentación manual por espacios, ya que el motor no segmenta esos esquemas todavía.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de 0,5B orientado a una tarea acotada, no debe usarse como modelo de propósito general.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y las del modelo base Qwen2.5-0.5B.
- No hay benchmarks publicados que permitan estimar la calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/zhiyi-ime/zhiyi_zhen_uni_0.5B_lora_tuned
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio del proyecto Zhiyi IME: https://github.com/dd1000001000/zhiyi_ime
- Referencia arXiv en los tags: arxiv:2503.01840
- Resultado de búsqueda web sin relación con el modelo: https://www.zhihu.com/people/yang-zheng-zhu-3

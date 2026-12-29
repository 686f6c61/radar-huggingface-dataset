# Spasy7h/Kotoba-1.0-Eclipse

## Resumen

Kotoba 1.0 Eclipse es un modelo de lenguaje de 137,85 millones de parámetros entrenado desde cero en ruso por el autor Spasy7h. No es un ajuste fino de un modelo existente: tanto el tokenizador SentencePiece BPE de 32.000 tokens como los pesos son propios. Está diseñado específicamente para escribir cuentos infantiles cortos en ruso, continuarlos en capítulos sucesivos con una ventana de contexto de 2048 tokens, gestionar confirmaciones y rechazos breves, responder preguntas básicas sobre sí mismo y rechazar educadamente cualquier otra petición.

Es la versión superior de la línea Kotoba, tras Kotoba 1.0 Quark (31,8 millones de parámetros): supone unas 4,3 veces más parámetros, unos 8 veces más tokens de preentrenamiento (6.500 millones frente a 820 millones) y añade la capacidad de continuar un cuento ya escrito en un segundo y tercer capítulo. El modelo se distribuye bajo licencia Apache 2.0 e incluye pesos en formato safetensors (fp32) y archivos GGUF (F16 y Q8_0), lo que permite ejecutarlo en CPU sin necesidad de GPU.

Su relevancia radica en ser un ejemplo de entrenamiento completo desde cero (tokenizador incluido) para un dominio estrecho y un único idioma con un presupuesto de cómputo muy reducido. El autor documenta con detalle la arquitectura, el plan de aprendizaje y la composición del corpus, lo que lo convierte en una referencia útil para investigadores interesados en modelos pequeños especializados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only), 16 capas, d_model 768, 12 cabezas de atención |
| Parámetros totales | 137.847.552 (~137,85 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantización | GGUF F16, GGUF Q8_0; pesos originales en fp32 |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

Especificaciones adicionales del tokenizador y la arquitectura: FFN de 2048 con SwiGLU, RoPE, pesos de entrada y salida compartidos, tokenizador SentencePiece BPE propio con vocabulario de 32.000 tokens, byte fallback y `split_digits`. Formato de chat ChatML, con plantilla incluida en los GGUF y en `tokenizer_config.json`.

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Llama con 16 capas, dimensión de modelo 768, 12 cabezas de atención, capa feed-forward de 2048 con activación SwiGLU, embeddings posicionales rotatorios (RoPE), pesos de embedding de entrada y salida compartidos y una ventana de contexto de 2048 tokens. El tokenizador es propio: un SentencePiece BPE de 32.000 tokens con byte fallback y separación de dígitos.

El preentrenamiento consumió 6.500 millones de tokens repartidos en 12.398 pasos de 524.288 tokens cada uno. La composición del corpus es un 60 % de texto web de FineWeb-2 (`rus_Cyrl`, tras filtrado), un 25 % de prosa del corpus Taiga (`cointegrated/taiga_stripped_proza`) y un 15 % de Wikipedia en ruso (volcado `20231101.ru`). Se usó un plan de aprendizaje WSD con tasa de aprendizaje máxima `1e-3`, calentamiento del 2 % y un tramo constante a contexto de 1024 hasta el 85 % de los pasos, seguido de un decaimiento con forma «1−√» a contexto de 2048 y mayor proporción de documentos largos.

El ajuste supervisado para chat (SFT) empleó 31.680 diálogos durante 2,5 épocas (2.428 pasos, tasa de aprendizaje `2e-4`), calculando la pérdida únicamente sobre las respuestas del modelo. El conjunto parten de la base de diálogos de Quark (cuentos, respuestas sobre sí mismo, rechazos, turnos multi-step) y añade unas 3.750 parejas de continuación de cuento (capítulo 1 a capítulo 2), unas 1.700 cadenas triples (capítulo 1 a capítulo 2 a capítulo 3) y refuerzo de preguntas breves sobre identidad, confirmaciones breves («давай», «пиши») y rechazos breves («не надо», «потом»). No se documentan fases de RLHF ni DPO.

## Capacidades

- Generación de cuentos infantiles cortos en ruso a partir de una petición con personaje, lugar, moraleja o diálogo.
- Continuación de cuentos existentes en capítulos sucesivos, a petición de expresiones como «продолжи» o «что было дальше?».
- Comprensión de confirmaciones breves («давай», «пиши», «дерзай») y rechazos breves («не надо», «потом», «нет»).
- Respuesta a preguntas básicas sobre su identidad y capacidades.
- Rechazo educado ante solicitudes de hechos, código, groserías o texto incomprensible.
- Formato de chat ChatML y compatibilidad con `text-generation-inference` y endpoints compatibles, según las etiquetas del repositorio.
- Capacidad multilingüe: limitada al ruso; ante entradas en inglés u otros idiomas pide al usuario que escriba algo comprensible.

## Casos de uso

- Generación de cuentos infantiles personalizados: se le pide un cuento indicando un personaje, un lugar y un final feliz, y el modelo produce una historia de varios párrafos en ruso con diálogo. Es adecuado porque el SFT se centró en este dominio y la muestra de la model card obtiene 7 sobre 10 en una evaluación a ciegas frente a una media de 4.
- Continuación narrativa por capítulos: el usuario solicita la continuación de la última historia («продолжи») y el modelo enlaza hasta el tercer capítulo gracias al entrenamiento con cadenas de tres capítulos. Útil para plataformas de cuentos interactivos o aplicaciones de lectura para niños.
- Filtrado o moderación de forma conversacional: el modelo responde de forma educada a insultos y rechaza peticiones fuera de dominio. Puede servir como capa de diálogo en aplicaciones infantiles rusas donde se necesita un comportamiento acotado.
- Prototipos de asistentes con identidad fija: hogares y chatbots de personaje pueden usar respuestas de identidad estables («Меня зовут Котоба», «Мой создатель — Спейси») sin necesidad de un modelo de gran tamaño.
- Educación y ejercicios de escritura en ruso: los profesores pueden generar borradores de cuentos en un intervalo de dificultad bajo para que los alumnos los continúen o reescriban. La ventana de 2048 tokens cubre historias de pocas páginas.
- Investigación sobre modelos pequeños entrenados desde cero: el repositorio documenta plan de aprendizaje, tokenizador, corpus y pasos de entrenamiento, por lo que sirve como referencia reproducible para experimentos de baja escala en un idioma específico.
- Despliegue en CPU y dispositivos de bajo recurso: con GGUF Q8_0 el modelo ocupa 141 MB, lo que facilita integrarlo en aplicaciones locales o en entornos sin GPU, como demuestra la generación con `llama-server`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación citada en la model card es una puntuación a ciegas de 7 sobre 10 para un cuento concreto, frente a una puntuación típica de aproximadamente 4. No se aportan cifras de MMLU, HumanEval, GSM8K ni equivalentes en ruso.

## Requisitos de hardware

- VRAM estimada: el modelo ocupa 526 MB en fp32 y 264 MB en GGUF F16; el formato Q8_0 ocupa 141 MB, por lo que la memoria necesaria es inferior a 1 GB en todos los casos, incluyendo la caché KV para 2048 tokens.
- GPU recomendadas: no requiere GPU; según el autor, «видеокарта не нужна». Puede ejecutarse en cualquier GPU consumer con capacidad suficiente para alojar los pesos en memoria o directamente en CPU.
- Cabe en cualquier GPU consumer, incluso en las integradas, y también en dispositivos móviles o de placa única, dado su tamaño en Q8_0 (141 MB).
- Opciones de despliegue documentadas: llama.cpp (`llama-server -hf Spasy7h/Kotoba-1.0-Eclipse:Q8_0 --jinja`), LM Studio (búsqueda del identificador en el catálogo) y Transformers (`AutoModelForCausalLM` y `AutoTokenizer`). Las etiquetas del Hub incluyen `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponible en la información proporcionada. Con parámetros de generación recomendados (`temperature 0.7`, `top_k 40`, `top_p 0.95`) y `max_new_tokens 600` según el ejemplo de la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kotoba 1.0 Eclipse | 137,85 M | 2048 | Ruso | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Kotoba 1.0 Quark | 31,8 M | no disponible | Ruso | no disponible en la información | Hugging Face |
| Otros modelos comparables en la misma categoría (pequeño, ruso, desde cero) | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa comparable documentada en la información es la versión anterior de la propia línea, Kotoba 1.0 Quark. Quark tiene 31,8 millones de parámetros, un plan de preentrenamiento de 820 millones de tokens (frente a 6.500 millones del Eclipse) y carece de la capacidad de continuar cuentos en capítulos. La model card destaca que Eclipse produce cuentos «notablemente más gramaticales y coherentes» que Quark, aunque la lógica de la trama aún falla a menudo. No se dispone de otros modelos rusos de tamaño y enfoque equivalentes para comparar con datos.

## Limitaciones y advertencias

- Modelo exclusivamente en ruso: acepta entrada en otros idiomas, pero responde pidiendo texto comprensible; no soporta otros idiomas de producción.
- Riesgo de alucinación y de incoherencia argumental: la propia model card advierte que la lógica narrativa «всё ещё нередко хромает» (aún falla a menudo). No debe usarse para tareas factuales; el modelo rechaza expresamente preguntas de cultura general.
- Ausencia de benchmarks verificables: no hay resultados publicados en evaluaciones estándar, por lo que no se puede comparar su calidad con modelos de tamaño comparable más allá de la evaluación a ciegas del autor.
- Sesgos: no se documentan análisis de sesgos en la información disponible. El corpus incluye texto web (FineWeb-2), prosa de Taiga y Wikipedia, lo que puede introducir los sesgos habituales de esas fuentes.
- Restricciones de licencia: licencia Apache 2.0 sin restricciones de uso comercial, aunque algunas fuentes de datos tienen licencias CC BY-SA 3.0 (Taiga y Wikipedia) y ODC-By 1.0 (FineWeb-2); no se detalla cómo afecta esto a las obligaciones de atribución sobre los pesos derivados.
- Limitación de contexto: 2048 tokens, suficiente para cuentos cortos y capítulos, pero insuficiente para documentos largos o multi-turn experimentados sin truncado.
- Uso en producción: la calidad de la prosa y la coherencia de trama no están validadas a gran escala; el modelo está pensado para cuentos infantiles, confirmaciones breves y rechazos, no para tareas generales de generación o razonamiento.
- El modelo se entrenó sin fases de RLHF/DPO documentadas, por lo que no hay garantía de alineación en dominios fuera de los dados de SFT.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Spasy7h/Kotoba-1.0-Eclipse
- Modelo anterior (Kotoba 1.0 Quark): https://huggingface.co/Spasy7h/Kotoba-1.0-Quark
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Taiga prosa: https://huggingface.co/datasets/cointegrated/taiga_stripped_proza
- Dataset Wikipedia (ruso): https://huggingface.co/datasets/wikimedia/wikipedia
- Repositorio de llama.cpp (formato GGUF): https://github.com/ggml-org/llama.cpp
- Página de LM Studio: https://lmstudio.ai/

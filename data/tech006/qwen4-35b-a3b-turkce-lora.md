# tech006/Qwen4-35B-A3B-Turkce-LoRA

## Resumen

Qwen4-35B-A3B-Turkce-LoRA es un adaptador LoRA publicado por el usuario tech006 sobre el modelo base Qwen/Qwen4-35B-A3B, orientado a mejorar la ortografía, la puntuación y la gramática del turco. No es un modelo completo: el repositorio contiene únicamente los pesos del adaptador (50.135.040 parámetros, unos 0,2 GB en total), que deben aplicarse sobre el modelo base Qwen4-35B-A3B para funcionar. El autor lo entrenó para un proyecto personal de asistente local y lo comparte con la comunidad que quiera mejorar el rendimiento del turco en Qwen4.

El problema que aborda es concreto: según la model card, el Qwen4 base mezcla ocasionalmente caracteres chinos y palabras en inglés dentro de respuestas en turco, y comete errores de escritura frecuentes en turco (apóstrofos, partículas "de/da" y "ki", mayúsculas, letras específicas del alfabeto turco). El adaptador se entrenó en tres rondas encadenadas (9.698, 6.686 y 5.938 ejemplos) e incluye una capacidad de llamada a herramienta (`yazim_kurali_ara`) para fundamentar las respuestas en el texto de la guía ortográfica de la TDK (Türk Dili Kurumu) y citar la fuente.

La relevancia es doble: por un lado demuestra un patrón práctico de ajuste fino de subconjunto de capas (atención completa, atención lineal y experto compartido) sobre una arquitectura MoE con atención híbrida; por otro, publica una evaluación manual de 14 preguntas con puntuaciones de 61,8 (base), 82,5 (escala 0,8) y 70,0 (escala 1,0), lo que da una referencia cuantitativa poco habitual en adaptadores LoRA de idioma. La licencia es Apache 2.0 y los pesos se distribuyen en formato GGUF para llama.cpp y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE con atención híbrida (atención completa + atención lineal); el adaptador no define arquitectura propia |
| Parametros totales | 50.135.040 (solo el adaptador LoRA; el modelo base Qwen4-35B-A3B no se incluye en el repo) |
| Parametros activos | no disponible (depende del modelo base Qwen4-35B-A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usó ejemplos de hasta 2.048 tokens) |
| Tipos de cuantizacion | GGUF f16 para el adaptador (~77 MB); el modelo base puede cuantizarse de forma independiente (no especificado) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`qwen4_turkce_lora_v4.gguf` y `qwen4_turkce_lora_v4_birlesik.gguf`) |

## Arquitectura y entrenamiento

El adaptador se entrena con transformers + peft en bf16 (sin Unsloth), sobre una GPU Colab RTX PRO 6000 de 96 GB, con la tabla de embeddings n-gram en memoria de CPU y el resto en GPU. La configuración LoRA es r=32, alpha=64, dropout 0,05, y los módulos objetivo son: atención completa q/k/v/o, atención lineal `in_proj_qkv`, `in_proj_z`, `out_proj` y el experto compartido. La pérdida se calcula solo sobre las respuestas del asistente. Se usa 1 época, batch de 16 (1 × 16 de acumulación), scheduler cosine y longitud máxima de 2.048 tokens por ejemplo.

El entrenamiento se organiza en tres rondas encadenadas (la ronda 2, con rank 64, se descartó por olvidar el apóstrofo y no forma parte del adaptador publicado):

| Ronda | Ejemplos | Composición de datos | Learning rate |
|---|---|---|---|
| 1 | 9.698 | 2.936 QA de la Enciclopedia del Islam, 3.000 de Aya (turco escrito por humanos), 3.762 de chat general, uso de herramientas y escritura en turco | 1e-4 |
| 3 | 6.686 | 2.436 reglas, tests y corrección de errores de la guía de la TDK, 900 de apóstrofo, 850 de letras y diccionario turco, 2.500 de repetición de la ronda 1 | 5e-5 |
| 4 | 5.938 | 471 de respuesta consultando el índice TDK con herramienta, 417 de respuesta fundamentada en el texto de la regla TDK, 1.500 de preguntas gramaticales con justificación, 1.550 de repetición de la ronda 3, 2.000 de repetición de la ronda 1 | 5e-5 |

Parte de los datos se generó con IA y se filtró: los enunciados y parte de las respuestas de las rondas 1 a 3 con el Qwen4 local, y las respuestas de reglas y justificaciones de la ronda 4 con Google Gemini (Antigravity, Gemini 4 Neon). Los scripts de preparación y entrenamiento se escribieron con Anthropic Claude. Los datos de entrenamiento no se publican. La innovación técnica más destacable es la fusión de los tensores `attn_qkv` y `attn_gate` en un único `attn_qkv_gate` para el fichero `birlesik`, porque Ollama almacena ese tensor de forma fusionada en su blob de `qwen4`; el fichero estándar mantiene los tensores separados para llama.cpp.

## Capacidades

- Mejora de ortografía y puntuación en turco: apóstrofo en nombres propios ("Ankara'da"), partículas "de/da" y "ki" separadas, "hâlâ", corrección de letras turcas ("şöför" → "şoför").
- Reducción de la mezcla de idiomas: según la model card, en sus pruebas desaparecen los caracteres chinos y las palabras en inglés que el Qwen4 base introducía en respuestas turcas.
- Llamada a herramienta `yazim_kurali_ara`: el modelo consulta el texto de la guía de la TDK y fundamenta la respuesta solo en ese texto, citando la fuente.
- Respuestas razonadas a preguntas gramaticales de opción múltiple, con justificación.
- Generación de texto y conversación general en turco (heredadas del modelo base).
- Capacidad de razonamiento desactivable: la model card indica el uso con `chat_template_kwargs: {"reasoning_effort": "off", "enable_thinking": false}`.
- No se documentan capacidades de visión, audio ni otros idiomas distintos del turco.

## Casos de uso

- Corrección ortográfica y de estilo en turco: integrado en un editor o pipeline de publicación, el adaptador corrige apóstrofos, partículas y letras turcas en textos generados o redactados, con una tasa de acierto respaldada por la prueba manual de 14 preguntas (82,5/100 a escala 0,8 frente a 61,8 del base).
- Asistente local en turco: desplegado con llama.cpp u Ollama sobre el blob de `qwen4`, sirve como asistente conversacional que no mezcla idiomas en las respuestas, un fallo frecuente del base que rompe la experiencia de usuario.
- Atención al cliente en turco: respuestas multi-turno con registro formal y ortografía consistente; el adaptador puede combinarse con el contexto largo del modelo base (no documentado en esta ficha) para hilos de conversación extensos.
- Herramienta de consulta normativa: el modelo aprende a invocar `yazim_kurali_ara` y a responder citando el texto de la TDK, lo que encaja en asistentes de redacción académica o administrativa que exigen fundamentar cada corrección.
- Enseñanza de turco y gramática: genera preguntas de opción múltiple con justificación, útil en plataformas de ejercicios o en un tutor automatizado.
- Localización de contenido: revisión de traducciones al turco para detectar calcos, errores de puntuación y mayúsculas antes de publicar.
- Moderación de calidad lingüística en pipelines de generación: actuar como segunda pasada (post-proceso) sobre textos producidos por otros modelos para normalizar ortografía turca.

## Benchmarks y rendimiento

La model card solo publica una evaluación manual propia de 14 preguntas (ortografía, modismos, errores de expresión, traducción, estilo, correspondencia oficial, lenguaje cotidiano, lógica, seguimiento de instrucciones, apóstrofo y simplificación), puntuada por Google Gemini sobre 100:

| Configuración | Puntuación media (sobre 100) |
|---|---|
| Qwen4-35B-A3B base | 61,8 |
| Adaptador ronda 4, escala 0,8 | 82,5 |
| Adaptador ronda 4, escala 1,0 | 70,0 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador en sí ocupa ~77 MB en f16 (GGUF) y 0,2 GB el repositorio completo; el coste real de VRAM lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada para el modelo base: no disponible en la información proporcionada; al ser un MoE de 35B totales con activos no especificados, la VRAM depende de la cuantización elegida y del número de expertos activos.
- GPU recomendadas: no disponible para el base; el entrenamiento del adaptador se realizó en una RTX PRO 6000 de 96 GB, lo que da una referencia del orden de magnitud para ajuste fino.
- Despliegue: llama.cpp (`llama-server -m  --lora-scaled qwen4_turkce_lora_v4_birlesik.gguf 0.8 --jinja`) y Ollama con el blob `qwen4` y el fichero `birlesik`. También admite `--lora ... --lora-init-without-apply` y escala por petición con `"lora": [{"id": 0, "scale": 0.8}]`.
- Latencia y throughput: no disponibles; el adaptador añade una sobrecarga mínima frente al base, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turkce-LoRA | LoRA de idioma sobre MoE | 50,1 M (adaptador) | no disponible | Apache 2.0 | Hugging Face (89 descargas) |
| Qwen4-35B-A3B (base) | MoE multimodal | 35B (activos no disponibles) | no disponible | no disponible en esta ficha | Hugging Face (modelo base) |
| Adaptadores LoRA de turco para Llama/Mistral | LoRA de idioma | variable | depende del base | variable | Hugging Face |

No se dispone de datos de benchmarks comparables con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador puede inventar reglas ortográficas al justificar una corrección; la model card indica que este comportamiento se reduce de forma notable cuando se usa con la herramienta y el texto de la guía TDK.
- Las excepciones del apóstrofo siguen fallando a veces: nombres propios con sufijo derivativo ("Türkçenin") y nombres de instituciones ("Türkiye Büyük Millet Meclisine").
- A escala 1,0 se observó un bucle de repetición en una de las preguntas; la escala recomendada es 0,8.
- El adaptador está entrenado solo para turco; no se documenta comportamiento en otros idiomas y podría degradar el rendimiento multilingüe del base si se aplica de forma indiscriminada.
- No se publican los datos de entrenamiento, lo que limita la reproducibilidad y la auditoría de sesgos.
- Parte de los datos se generaron con IA (Qwen4 local y Google Gemini) y se filtraron; los criterios de filtrado no se detallan más allá de dos reglas (proporción de palabras fuera de la guía y justificaciones que no señalan la opción correcta).
- El repositorio no incluye el modelo base; es obligatorio descargarlo por separado y respetar su licencia, que no se especifica en esta ficha.
- La evaluación se basa en 14 preguntas puntuadas por un modelo (Gemini), no por evaluadores humanos; el tamaño de la muestra es reducido y no permite extrapolar a producción.
- Requiere una versión de llama.cpp u Ollama compatible con el tensor fusionado `attn_qkv_gate` para el fichero `birlesik`; con otras versiones debe usarse el fichero estándar.

## Enlaces

- Hugging Face: https://huggingface.co/tech006/Qwen4-35B-A3B-Turkce-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía ortográfica de la TDK: https://yazim.tdk.gov.tr
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Diccionario ortográfico turco: https://huggingface.co/datasets/asimokby/Turkish-Spelling-Dictionary

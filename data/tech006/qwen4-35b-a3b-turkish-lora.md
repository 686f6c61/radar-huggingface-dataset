# tech006/Qwen4-35B-A3B-Turkish-LoRA

## Resumen

Qwen4-35B-A3B-Turkish-LoRA es un adaptador LoRA de bajo rango (r=32, alpha=64) entrenado sobre el modelo base Qwen/Qwen4-35B-A3B para mejorar la ortografía, la puntuación y la gramática del turco. Lo publica el usuario tech006 como parte de un proyecto personal de asistente local, y está pensado para desarrolladores que quieran corregir el comportamiento lingüístico del Qwen4 original en turco sin reentrenar el modelo completo. El adaptador pesa unos 77 MB en formato GGUF f16 y el repositorio ocupa 0,2 GB.

El problema que resuelve es concreto: según la model card, el Qwen4 base mezcla caracteres chinos y palabras en inglés dentro de respuestas en turco, y comete errores frecuentes de apóstrofo (Ankara'da), de escritura separada de "de/da" y "ki", de mayúsculas y de letras turcas (şöför en lugar de şoför). El adaptador también enseña al modelo a invocar una herramienta llamada `yazim_kurali_ara` para consultar el texto de la guía ortográfica de la TDK (Türk Dil Kurumu) y a fundamentar la respuesta únicamente en ese texto, citando la fuente.

Es relevante porque demuestra un patrón de ajuste fino muy ligero y orientado a una tarea: un LoRA de 77 MB que se aplica en tiempo de inferencia sobre un modelo grande con decodificación especulativa y atención lineal, con un coste de entrenamiento de una sola GPU (RTX PRO 6000 de 96 GB en Colab). No obstante, el número de parámetros reales registrado en safetensors (50.135.040) corresponde al adaptador, no al modelo base de 35B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer híbrido Qwen4-35B-A3B (atención completa + atención lineal, con expertos compartidos tipo MoE) |
| Parametros totales | 50.135.040 (adaptador LoRA en safetensors); el modelo base Qwen4-35B-A3B no se detalla en la información disponible |
| Parametros activos | no disponible (el modelo base es A3B, pero no se especifica el número exacto de parámetros activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF f16 para el adaptador; el modelo base admite las cuantizaciones propias de llama.cpp/Ollama (no detalladas) |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos variantes: `qwen4_turkce_lora_v4.gguf` y `qwen4_turkce_lora_v4_birlesik.gguf`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 con alpha 64 y dropout 0,05, aplicado sobre las capas de atención completa (q, k, v, o), sobre las proyecciones de la atención lineal (`in_proj_qkv`, `in_proj_z`, `out_proj`) y sobre el experto compartido del modelo base. El entrenamiento se hizo con transformers y peft en bf16 (sin Unsloth), en una RTX PRO 6000 de 96 GB en Colab, con la tabla de embeddings n-gram en memoria de CPU y el resto en GPU. La pérdida se calculó únicamente sobre las respuestas del asistente, con una época, batch de 16 (acumulación 1), scheduler cosine y longitud máxima de 2048 tokens por ejemplo.

El adaptador publicado se entrenó en tres rondas apiladas (la ronda 2, con rango 64, se descartó por olvidar el apóstrofo). La ronda 1 usó 9.698 ejemplos (2.936 de preguntas y respuestas sobre artículos de la Enciclopedia del Islam, 3.000 de Aya en turco escrito por humanos y 3.762 de conversación general, uso de herramientas y escritura) con tasa de aprendizaje 1e-4. La ronda 3 usó 6.686 ejemplos centrados en la guía ortográfica de la TDK, apóstrofos, letras turcas y repetición de la ronda 1, con tasa 5e-5. La ronda 4 usó 5.938 ejemplos de respuestas fundamentadas en el índice y el texto de la TDK mediante herramienta, preguntas gramaticales de opción múltiple con justificación y repetición de rondas anteriores, también a 5e-5. Parte de los datos se generó con IA (Qwen4 local y Google Gemini) y se filtró; los scripts se escribieron con Anthropic Claude y los datos de entrenamiento no se publican.

## Capacidades

- Generación de texto en turco con ortografía y puntuación corregidas respecto al modelo base.
- Corrección de apóstrofo en nombres propios (Ankara'da), de "de/da" y "ki" separados, de "hâlâ" y de letras turcas (ş, ğ, ı, ö, ü, ç).
- Reducción de la mezcla de idiomas: según la model card, desaparecen los caracteres chinos y las palabras en inglés intercaladas en respuestas turcas.
- Uso de la herramienta `yazim_kurali_ara` para recuperar el texto de la guía ortográfica de la TDK y fundamentar la respuesta solo en ese texto, citando la fuente.
- Respuestas justificadas a preguntas gramaticales de opción múltiple.
- Soporte de tool calling en general, entrenado en la ronda 1 con ejemplos de uso de herramientas.
- Capacidad multilingüe limitada al turco como idioma objetivo; el modelo base conserva sus capacidades originales, pero el adaptador no las refuerza.
- Modo de pensamiento desactivable mediante `chat_template_kwargs` (`reasoning_effort: off`, `enable_thinking: false`), que es como se recomienda usarlo.

## Casos de uso

- Corrección ortográfica y gramatical de textos turcos: el adaptador detecta y corrige apóstrofos, "de/da" y "ki" separados, "hâlâ" y letras turcas mal escritas, lo que lo hace adecuado para un corrector integrado en un editor o en un CMS.
- Asistente local de escritura en turco: al ejecutarse con llama.cpp u Ollama sobre el modelo base, permite mantener conversaciones multi-turno en turco sin mezcla de idiomas, útil para redacción de correos, informes y documentación.
- Atención al cliente en turco: el modelo puede gestionar respuestas formales y de registro cotidiano, con corrección ortográfica automática, reduciendo el riesgo de respuestas con caracteres de otros alfabetos.
- Verificación de reglas ortográficas con fuente: mediante la herramienta `yazim_kurali_ara`, el modelo consulta el texto de la TDK y cita la norma aplicada, lo que sirve para un asistente de dudas ortográficas con trazabilidad.
- Enseñanza de gramática turca: las respuestas justificadas a preguntas de opción múltiple permiten usarlo como tutor que explica por qué una opción es correcta.
- Preprocesado de datos en pipelines de NLP en turco: normalización ortográfica de corpus antes de indexarlos o entrenar otros modelos, aprovechando que el adaptador se aplica en inferencia sin reentrenar.
- Integración en CI/CD de documentación: aplicar el adaptador a la revisión de textos turcos en repositorios (README, mensajes de release) con un paso de inferencia batch mediante llama-server.

## Benchmarks y rendimiento

La model card reporta una prueba manual de 14 preguntas de escritura turca (ortografía, modismos, errores de expresión, traducción, estilo, correspondencia oficial, lenguaje cotidiano, lógica, seguimiento de instrucciones, apóstrofo y simplificación), puntuada por Google Gemini sobre 100. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Configuración | Puntuación media (sobre 100) |
|---|---|
| Modelo base Qwen4-35B-A3B | 61,8 |
| Ronda 4, escala 0,8 (recomendada) | 82,5 |
| Ronda 4, escala 1,0 | 70,0 (con un bucle de repetición en una pregunta) |

## Requisitos de hardware

- El adaptador en sí ocupa unos 77 MB en GGUF f16, por lo que la VRAM adicional es despreciable.
- La VRAM real la determina el modelo base Qwen4-35B-A3B: en cuantización de 4 bits se estima del orden de 20-24 GB, y en 8 bits del orden de 35-40 GB (estimación orientativa, no confirmada en la información disponible).
- GPU recomendadas: A100 80 GB o H100 para el modelo base en precisión alta; RTX 4090 (24 GB) o RTX PRO 6000 (96 GB) para cuantizaciones de 4 bits.
- Cabe en GPU de consumo (RTX 4090, 3090) solo con cuantización de 4 bits del modelo base; en FP16 no cabe.
- Despliegue: llama.cpp (`llama-server` con `--lora-scaled`), Ollama (usando el fichero `qwen4_turkce_lora_v4_birlesik.gguf` por la fusión de `attn_qkv_gate`) y, presumiblemente, vLLM o TGI con el adaptador en formato PEFT, aunque no se documenta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Turkish-LoRA | Adaptador de 50,1 M sobre base de 35B (A3B) | no disponible | Ajuste ortográfico y gramatical del turco | Apache 2.0 | Hugging Face, GGUF |
| Qwen4-35B-A3B (base) | 35B (A3B) | no disponible | Modelo generalista multilingüe | Apache 2.0 (según base) | Hugging Face |
| Adaptadores LoRA turcos genéricos | Variable | no disponible | Ajuste general de idioma | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- El adaptador puede inventar reglas ortográficas al justificar una corrección; según la model card, este comportamiento se reduce de forma notable cuando se usa con la herramienta y el texto de la guía de la TDK.
- Las excepciones del apóstrofo (nombres propios con sufijo derivativo como "Türkçenin" y nombres de instituciones como "Türkiye Büyük Millet Meclisine") siguen confundiéndose en ocasiones.
- A escala 1,0 se observó un bucle de repetición en una de las preguntas de la prueba; la escala recomendada es 0,8.
- El adaptador está orientado solo al turco; no mejora el rendimiento en otros idiomas y podría degradar ligeramente capacidades del modelo base fuera del turco.
- Riesgo de alucinación inherente al modelo base, no eliminado por el adaptador.
- Los datos de entrenamiento no se publican, lo que limita la auditoría del ajuste; parte de los datos se generó con IA y se filtró, con posible sesgo de los generadores (Qwen4 local y Google Gemini).
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B antes de desplegarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente.
- El número de parámetros registrado (50,1 M) corresponde al adaptador, no al modelo base; no debe interpretarse como el tamaño del modelo completo.

## Enlaces

- Hugging Face: https://huggingface.co/tech006/Qwen4-35B-A3B-Turkish-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guía ortográfica de la TDK: https://yazim.tdk.gov.tr
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Diccionario ortográfico turco: https://huggingface.co/datasets/asimokby/Turkish-Spelling-Dictionary

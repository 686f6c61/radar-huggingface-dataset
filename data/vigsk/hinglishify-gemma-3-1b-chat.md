# vigsK/hinglishify-gemma-3-1b-chat

## Resumen

`vigsK/hinglishify-gemma-3-1b-chat` es un ajuste fino (fine-tuning con LoRA) del modelo `google/gemma-3-1b-it` orientado a transliteración bidireccional entre escritura romanizada (Hinglish, con grafías abreviadas de chat) y escritura devanagari del hindi. No traduce: transforma los caracteres preservando las palabras originales. El autor lo presenta explícitamente como un experimento (run E) y no como el modelo final de su proyecto, que es `hinglishify-gemma-3-1b` (run C).

El modelo parte de la arquitectura `gemma3_text` de 1 000 millones de parámetros de Google y la adapta mediante un segundo pase de entrenamiento con tasa de aprendizaje 1e-4 sobre datos de Dakshina enriquecidos con variantes de ortografía de chat generadas por reglas. Su relevancia radica en que las herramientas habituales de transliteración fallan con formas abreviadas típicas de mensajería (`kl`, `rhe`, `bdhiya`); este ajuste reduce la tasa de error de palabras en mensajes de chat de 33,7 a 21,8 respecto al run C.

Se distribuye en dos formatos dentro del mismo repositorio: pesos fusionados en safetensors (4,1 GB) y el adaptador LoRA aislado (104 MB) en la subcarpeta `lora/`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `gemma3_text` (modelo base `google/gemma-3-1b-it`) con ajuste LoRA fusionado |
| Parametros totales | 1 000 millones (por el modelo base indicado; recuento no verificado en la model card) |
| Parametros activos | No aplica: no es un modelo MoE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el ejemplo oficial carga en `float32` |
| Idiomas soportados | Hindi (`hi`); la transliteración opera sobre textos romanizados en Hinglish |
| Licencia | Gemma Terms of Use (con restricciones de uso de la sección 3.2 y Prohibited Use Policy) |
| Formato de pesos | Safetensors (pesos fusionados) y adaptador LoRA/Peft (`lora/`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer decoder-only `gemma3_text` de `google/gemma-3-1b-it`, un modelo denso de 1 000 millones de parámetros de la familia Gemma 3 de Google. Sobre él se aplica un adaptador LoRA entrenado por el autor (`vigsK`) y posteriormente fusionado en los pesos, de modo que el repositorio contiene una única copia de los pesos modificados. El ejemplo de inferencia del autor fuerza `attn_implementation="eager"` porque la implementación de atención por defecto producía respuestas incorrectas en algunos lotes sobre una GPU Kaggle T4.

Según la model card, el entrenamiento realizado para este run E es un pase adicional sobre el estado final del run C con la mitad de tasa de aprendizaje (1e-4). A cada frase de entrenamiento Roman → Hindi que admite forma abreviada se le añade una segunda copia con ortografía de chat generada mediante reglas (por ejemplo, `nahi` → `nhi`, `karta` → `krta`), manteniendo la respuesta en devanagari sin variaciones. El corpus de partida es la parte hindi del dataset Dakshina (Google Research), formado por pares de transliteración sobre texto de Wikipedia. No hay información sobre entrenamiento con RLHF o DPO. En el repositorio se incluye además `word_counts.json`, derivado del texto hindi de Wikipedia de Dakshina y licenciado bajo CC BY-SA 4.0, que el código de evaluación usa para desambiguar hasta cuatro candidatos en palabras romanizadas sueltas.

## Capacidades

- Transliteración Roman → Hindi: convierte texto romanizado en grafía devanagari entre las etiquetas de conversación del modelo (`Roman to Hindi: ...`).
- Transliteración Hindi → Roman: genera la lectura romanizada de texto en devanagari (`Hindi to Roman: ...`).
- Robustez ante grafías abreviadas de chat: maneja formas como `sb bdhiya`, `kya kr rhe ho` o `kl mil rhe h`.
- Generación de texto conversacional y seguimiento de plantilla de chat (`apply_chat_template` con el formato de Gemma 3).
- Decodificación determinista recomendada por el autor (`do_sample=False`, `top_k=None`, `top_p=None`, `max_new_tokens=200`).
- Distribución como adaptador LoRA independiente compatible con `peft` sobre el modelo base original.
- Compatible con `transformers` y con endpoints de text-generation-inference.
- No realiza traducción: solo cambia los caracteres de escritura.
- No dispone de tool calling, visión, audio ni modo de razonamiento explícito documentados.

## Casos de uso

- Normalización de mensajes de chat para búsqueda y análisis: convertir transcripciones de conversaciones en Hinglish romanizado a devanagari para aplicarles índices léxicos, stemming o búsqueda en hindi; el modelo está entrenado precisamente con abreviaturas de mensajería.
- Preprocesado para pipelines de NLP en hindi: transliterar entradas romanizadas antes de pasarlas a un modelo de clasificación o análisis de sentimiento entrenado en devanagari, evitando dos vocabularios distintos.
- Accesibilidad y entrada de voz: convertir lo que un usuario dicta o escribe en teclado latino a devanagari para correos, formularios o mensajes renderizados en un entorno que exige escritura hindi.
- Limpieza de corpus multilingües: unificar registros de Hinglish a devanagari en la construcción de datasets, con el `word_counts.json` del repositorio como apoyo para desambiguar palabras sueltas.
- Componente de un sistema conversacional en marathi/hindi principiante: el flujo puede recibir texto romanizado del usuario y devolver la respuesta en devanagari, aunque el modelo en sí no genera respuestas semánticas, solo translitera.
- Demostración y evaluación de un comparador de modelos: el autor ofrece un Space público con las dos variantes para contrastar el run C y el run E sobre mensajes reales de chat antes de fijar una versión.
- Generación de pares de datos sintéticos: usar el modelo para producir formas romanizadas de textos en devanagari y ampliar datasets de transliteración en dirección inversa.

## Benchmarks y rendimiento

Las siguientes métricas provienen de la model card del autor. Se ignoran mayúsculas y puntuación. Los conjuntos de chat son pequeños y construidos por el autor.

| Roman → Hindi | Modelo final (run C) | Este modelo (run E) |
|---|---|---|
| 30 mensajes de chat tal como se escriben, tasa de error de palabras ↓ | 33,7 | **21,8** |
| Los mismos mensajes con ortografía limpia, tasa de error de palabras ↓ | **9,4** | 9,9 |
| 20 mensajes cortos nuevos, tasa de error de palabras ↓ | 37,5 | **20,8** |
| 508 frases de validación, tasa de error de palabras ↓ | 17,9 | **17,1** |
| 500 palabras de validación, coincidencia exacta ↑ | **48,8** | 46,8 |

Ejemplos cualitativos recogidos en la model card:

| Entrada | Respuesta correcta | Modelo final | Este modelo |
|---|---|---|---|
| `kya kr rhe ho` | क्या कर रहे हो | क्या क्र रहे हो | क्या कर रहे हो |
| `sb bdhiya` | सब बढ़िया | एसबी भदिया | सब बढ़िया |
| `mt kr yr` | मत कर यार | एमटी के आरवाई | मत कर रेल (incorrecto) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial carga en `float32`; con un modelo denso de 1 000 millones de parámetros esto supone aproximadamente 4 GB solo de pesos, más la activación de la ventana de contexto. En `bfloat16`/`float16` el peso se reduce a unos 2 GB. El valor de `float32` se deduce del tamaño del repositorio (4,1 GB) y del número de parámetros del modelo base, no de una medición del autor.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para `float32`; el autor verificó inferencia en una Kaggle T4 (16 GB) forzando atención `eager`.
- Compatibilidad con GPU de consumo: cabe holgadamente en RTX 3060 12 GB, RTX 4060 Ti 16 GB y superiores; en tarjetas de 8 GB conviene usar `bfloat16`.
- Despliegue: `transformers` (ejemplo oficial), `peft` para cargar el adaptador LoRA, y text-generation-inference según las etiquetas del repositorio (`endpoints_compatible`). No se proporcionan instrucciones para llama.cpp, GGUF, Ollama ni vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.
- Nota de compatibilidad: es necesario usar `attn_implementation="eager"`; la implementación por defecto produjo respuestas erróneas en algunos lotes en una T4.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Tasa de error de palabras en chat (30 mensajes) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `vigsK/hinglishify-gemma-3-1b-chat` (run E, este modelo) | 1 000 M | Transliteración Roman ↔ Hindi | 21,8 | Gemma Terms of Use | Hugging Face, Space de demo, GitHub |
| `vigsK/hinglishify-gemma-3-1b` (run C, modelo final del autor) | 1 000 M | Transliteración Roman ↔ Hindi | 33,7 | Gemma Terms of Use | Hugging Face |
| `google/gemma-3-1b-it` (modelo base) | 1 000 M | Generación de texto conversacional general | No evaluado en esta tarea | Gemma Terms of Use | Hugging Face |

No se dispone en la información proporcionada de otros modelos comparables de transliteración Hinglish–hindi con métricas publicadas. Respecto al modelo base, la mejora se obtiene a costa de especializar el modelo en la tarea y no hay datos sobre una posible degradación de capacidades generales.

## Limitaciones y advertencias

- Es un experimento (run E) y no fue puntuado en el conjunto de prueba, según la propia model card. El autor recomienda evaluar también el run C.
- Los conjuntos de chat usados para medir son pequeños (30 y 20 mensajes) y no se recogieron de conversaciones reales; se construyeron tras observar los fallos del run C.
- Las abreviaturas ambiguas siguen fallando: `kha h tu?` se interpretó como खा (comer) en lugar de कहाँ (dónde).
- Las palabras en inglés y los términos raros se transliteran con frecuencia de forma incorrecta.
- Solo soporta hindi: no está entrenado para otras lenguas ni para mezclar inglés en la salida.
- Conviene escribir el texto romanizado en minúsculas, porque así se generó el entrenamiento.
- El ejemplo oficial no reproduce completamente la demo: esta aplica dos correcciones adicionales del código de GitHub (evitar signos diacríticos duplicados consecutivos y usar `word_counts.json` para elegir entre cuatro respuestas en palabras sueltas).
- Riesgo de error característico de la tarea: no es traducción, de modo que un fallo de transliteración puede alterar el significado de la frase sin producir avisos.
- Licencia Gemma Terms of Use: incluye restricciones de uso de la sección 3.2 y la Prohibited Use Policy, aplicables también a los pesos modificados. Al usar el adaptador LoRA se necesita acceso a `google/gemma-3-1b-it`.
- `word_counts.json` está licenciado bajo CC BY-SA 4.0 como obra derivada del texto de Wikipedia de Dakshina; su uso en producción implica obligaciones de atribución y compartición.
- No hay información sobre la ventana de contexto del modelo base tal como se configura en este ajuste, ni sobre latencia o cuantización compatible.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/vigsK/hinglishify-gemma-3-1b-chat
- Modelo final del autor (run C): https://huggingface.co/vigsK/hinglishify-gemma-3-1b
- Modelo base: https://huggingface.co/google/gemma-3-1b-it
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/kv590/hinglishify
- Código y evaluación (GitHub): https://github.com/vigsK/hinglishify
- Dataset Dakshina: https://github.com/google-research-datasets/dakshina
- Términos de uso de Gemma: https://gemma.ai/resources/terms
- Política de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/

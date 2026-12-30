# tismaxxing/Qwen3.8-9B-Local-Max

## Resumen

Qwen3.8-9B-Local-Max es un ajuste fino (finetune) del modelo empero-ai/Qwen3.8-9B-Distill, a su vez derivado de Qwen/Qwen3.5-9B con 9.197.093.888 parámetros y ventana de contexto no especificada en la información disponible. Lo publica el usuario tismaxxing en Hugging Face y está especializado en un nicho muy concreto: responder preguntas sobre ejecución local de IA (si un modelo cabe en una GPU, tamaños de fichero GGUF, autoría de modelos y comandos para herramientas como Ollama o llama.cpp).

El modelo se distribuye en formato GGUF preparado para llama.cpp, con un proyector de visión separado (mmproj en BF16) que habilita entrada de imagen y texto. Su relevancia actual es que ejemplifica el patrón de fine-tuning pequeño y muy vertical para asistentes técnicos de escritorio: 9.197 millones de parámetros, licencia Apache-2.0, sin paso de "thinking" previo (responde directamente sin etiquetas think) y compatible con endpoints estándar. El autor lo entrenó y convirtió a GGUF con Unsloth, y lo publicó el 21 de diciembre de 2026 con una actualización el 30 de diciembre del mismo año.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | transformer con componente de visión (family qwen3_5, proyector multimodal mmproj) |
| Parámetros totales | 9.197.093.888 (aproximadamente 9,2 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q4_K_M (fichero principal) y proyector de visión BF16; el repo ocupa 26,1 GB en total |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector mmproj en GGUF BF16 |

## Arquitectura y entrenamiento

El modelo es un transformador multimodal de la familia Qwen3.5, entrenado en dos etapas: primero empero-ai/Qwen3.8-9B-Distill a partir de Qwen/Qwen3.5-9B, y después este finetune sobre el anterior. El ajuste y la conversión a GGUF se realizaron con la herramienta Unsloth. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

El autor describe el material de entrenamiento como listas de modelos y tamaños de fichero reales de Hugging Face, documentación oficial de las aplicaciones, decenas de notas de velocidad de otros equipos y respuestas cotidianas del modelo base para mantener el chat general. El resultado es un modelo que responde directamente sin paso de razonamiento previo: la model card indica explícitamente que no emite etiquetas think, lo que ahorra tokens de salida pero limita el rendimiento en tareas que requieren razonamiento extendido.

## Capacidades

- Generación de texto conversacional en inglés, en formato de preguntas y respuestas directas.
- Entrada de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj en BF16.
- Estimación de tamaños de fichero GGUF a partir del número de parámetros del modelo.
- Identificación de autores y familias de modelos, así como de requisitos de GPU.
- Recomendación de comandos de ejecución para llama.cpp, Ollama y otras herramientas locales (con las salvedades que se indican más abajo).
- Separación de modelos por VRAM de tarjeta gráfica (compatibilidad tarjeta-modelo).
- Conocimiento general básico heredado del modelo base (preguntas de cultura general, aritmética simple).
- No permite paso de razonamiento explícito: no hay modo "thinking".
- No hay evidencia de soporte de tool calling ni de razonamiento de múltiples pasos, más allá de lo heredado del modelo base, que no se documenta.

## Casos de uso

- Asistente de configuración de IA local: pregunta al modelo si un GGUF de X mil millones de parámetros cabe en tu tarjeta gráfica o qué cuantización deberías descargar. Es su caso de uso principal, validado por el benchmark propio del autor (91 % en el test principal).
- Consulta rápida de tamaños de descarga antes de bajarse un modelo: el modelo estima el tamaño según parámetros y cuantización, aunque el autor advierte que las estimaciones pueden desviarse si el nombre no indica el tamaño.
- Identificación de autoría de modelos: útil para saber quién publica un checkpoint antes de decidir si confiar en él.
- Sistema de ayuda integrado en un cliente de chat local (por ejemplo, una app que envuelva llama.cpp): se puede usar como asistente de soporte en la propia interfaz para recordar comandos y rutas de modelos.
- Procesado de capturas de pantalla: gracias al proyector de visión, se le puede pasar una imagen de una interfaz (por ejemplo, la pantalla de propiedades de una GPU o una carpeta de modelos) y pedir que describa qué ve.
- Pruebas de concepto de la familia Qwen3.5 multimodal en cuantización Q4_K_M: sirve para evaluar en hardware de consumo si la calidad de cuantización de 4 bits es suficiente antes de comprometerse con despliegues mayores.
- Filtro previo de preguntas de usuario en un foro o canal de soporte: clasifica y responde preguntas repetidas sobre tamaños y compatibilidad de GPU antes de que las atienda una persona.

## Benchmarks y rendimiento

El autor publica un test de elección múltiple propio sobre ejecución local de IA, comparando todos los modelos como Q4_K_M sin paso de razonamiento previo.

| Modelo | Test principal | Test final |
|---|---|---|
| Local Max | 171 de 188 (91 %) | 92 de 140 (66 %) |
| Qwen3.8 9B Distill (modelo base) | 125 de 188 (66 %) | 64 de 140 (46 %) |
| Qwen3.5 9B | 125 de 188 (66 %) | 61 de 140 (44 %) |
| Qwen3 8B | 110 de 188 (59 %) | 57 de 140 (41 %) |
| DeepSeek R1 0528 Qwen3 8B | 101 de 188 (54 %) | 43 de 140 (31 %) |
| Mistral 7B v0.3 | 93 de 188 (49 %) | 44 de 140 (31 %) |
| Llama 3.1 8B | 84 de 188 (45 %) | 37 de 140 (26 %) |

Caveats declarados por el autor: el test es suyo, entrenó el modelo sobre esos temas y no sobre otros, así que la comparación está sesgada a favor de Local Max. El test principal se usó para comprobar cada ronda de entrenamiento, por lo que el test final (preguntas nuevas ejecutadas una sola vez tras concluir el entrenamiento) es el más representativo. El entrenamiento incluyó 90 preguntas de quiz general para practicar la respuesta de una sola letra. No es un test de inteligencia general. Todos los modelos se ejecutaron como Q4_K_M y sin paso de razonamiento previo, lo que penaliza a modelos diseñados para pensar primero, como DeepSeek R1. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- En cuantización Q4_K_M la estimación habitual para un modelo de ~9,2 B es de aproximadamente 5-6 GB de pesos más overhead de contexto y KV cache; el tamaño exacto del fichero no está disponible en la información proporcionada.
- El repo completo ocupa 26,1 GB, pero la mayor parte corresponde a las variantes y al proyector BF16; para inferencia normal solo hace falta el GGUF Q4_K_M y, si se usan imágenes, el mmproj BF16.
- Cabe en tarjetas de consumo como RTX 4090 (24 GB) con holgura, y probablemente en tarjetas de 8-12 GB en cuantizaciones más bajas que el autor no publica en esta ficha; para Q4_K_M el mínimo razonable está en torno a 8 GB.
- GPU de centro de datos recomendadas (A100, H100) no aportan ventaja específica a este modelo orientado a escritorio, pero vLLM o TGI pueden servirlo con el formato correcto.
- Opciones de despliegue documentadas: llama.cpp mediante `llama-cli` (texto) y `llama-mtmd-cli` (imágenes) con la bandera `--jinja`; también es posible usar Ollama y servidores compatibles con endpoints, según los tags del repo.
- Latencia y throughput estimados: el autor indica que el modelo no tiene medidas de velocidad reales y que debería decir cómo medirlas en tu propio equipo. No hay cifras disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-9B-Local-Max | 9,2 B | no disponible | 91 % / 66 % | Apache-2.0 | GGUF, Hugging Face |
| empero-ai/Qwen3.8-9B-Distill | ~9 B (no confirmado) | no disponible | 66 % / 46 % | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B | ~9 B | no disponible | 66 % / 44 % | Apache-2.0 (no confirmado en la información) | Hugging Face |
| Qwen3 8B | ~8 B | no disponible | 59 % / 41 % | Apache-2.0 (no confirmado) | Hugging Face |
| Llama 3.1 8B | ~8 B | no disponible | 45 % / 26 % | no disponible | Hugging Face |

La comparación con alternativas solo es significativa en el dominio restringido del test del autor; para tareas generales no hay datos que permitan comparar de forma honesta.

## Limitaciones y advertencias

- Sesgo de dominio: el modelo está entrenado sobre un conjunto muy específico de temas (tamaños de modelos, autoría, GPUs, comandos locales) y el propio autor advierte que es débil en preguntas difíciles de otros temas.
- Riesgo de alucinación en nombres y cifras: puede equivocarse al atribuir la autoría de modelos reales y al estimar tamaños de fichero cuando el nombre no indica el tamaño; en chat normal acertó 30 de 45 tamaños de fichero en su propia evaluación.
- Comandos peligrosos: el autor documenta que, al preguntar cómo mover modelos de Ollama a otra unidad, el modelo respondió con `ollama rm` en 10 de 12 intentos, comando que borra el modelo. Debe revisarse siempre cualquier comando antes de ejecutarlo.
- Estimaciones incorrectas de tamaño: los tamaños de fichero son aproximaciones calculadas a partir del número de parámetros y deberían contrastarse con la página de descarga real.
- Supuestos erróneos de memoria: asume 1,5 GB para un chat normal; documentos largos requieren más memoria.
- Falta de medidas de velocidad: no dispone de cifras reales de rendimiento y puede inventar velocidades si se le insiste; el system prompt sugerido por el autor incluye la instrucción de no inventar cifras.
- Fecha de conocimiento: los datos del modelo llegan hasta el 22 de diciembre de 2026; modelos y actualizaciones posteriores no se conocen.
- Idioma: solo inglés declarado en la model card; no se garantiza calidad en castellano.
- Sin paso de razonamiento: el modelo responde directamente sin etiquetas think, lo que puede empeorar tareas de razonamiento complejo.
- Licencia Apache-2.0: permite uso comercial sin restricciones adicionales conocidas, siempre que se mantengan los avisos de licencia y atribución.
- No hay verificación independiente de las afirmaciones del autor en los resultados de búsqueda proporcionados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tismaxxing/Qwen3.8-9B-Local-Max
- Modelo base (distill): https://huggingface.co/empero-ai/Qwen3.8-9B-Distill
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-9B
- Herramienta de entrenamiento y conversión (Unsloth): https://github.com/unslothai/unsloth
- Guía de Ollama sobre ubicación de modelos: https://docs.ollama.com/faq#where-are-models-stored
- Resultado de búsqueda no relacionado con el modelo: https://secure.mscspain.com/schedule.html

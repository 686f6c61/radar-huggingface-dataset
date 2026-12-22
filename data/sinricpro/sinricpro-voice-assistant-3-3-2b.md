# sinricpro/sinricpro-voice-assistant-3.3-2b

## Resumen

SinricPro Voice Assistant 3.3 2B es un modelo multimodal de extremo a extremo (audio y texto de entrada, texto y voz de salida) afinado por SinricPro a partir de LiquidAI/LFM3-Audio-2B. Su propósito es actuar como asistente de voz para domótica: recibe una orden hablada o escrita, invoca herramientas (tool calling) para controlar y consultar dispositivos y puede sintetizar la respuesta en voz. Resuelve el problema de encadenar reconocimiento de voz, comprensión de intención, selección de dispositivo y ejecución de acciones en un único modelo de 2B parámetros, sin pipeline externo de ASR ni NLU.

El modelo tiene 1.977.548.032 parámetros (aproximadamente 2B) en formato safetensors, con un repositorio de 4,1 GB y pesos de 3,96 GB en bf16. La longitud de contexto no está documentada en la información disponible. Está entrenado y evaluado únicamente en inglés y se distribuye bajo licencia LFM 1.0 (etiquetada como "other" en el Hub), con una versión GGUF Q8_0 separada para llama.cpp.

Es relevante ahora porque demuestra que un modelo de 2B puede cubrir la cadena completa de un asistente de voz domótico con precisión reportada del 90,2 % en un conjunto de 7.596 casos (texto, voz limpia y voz con ruido), ejecutable en una GPU de consumo como la RTX 3060 con unos 5 GB de VRAM en pico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 Audio (any-to-any, audio y texto); detalles internos no disponibles |
| Parametros totales | 1.977.548.032 (aproximadamente 2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (pesos principales); GGUF Q8_0 en el repositorio hermano |
| Idiomas soportados | inglés únicamente (otros idiomas no probados) |
| Licencia | LFM 1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | safetensors (transformers, custom_code); GGUF Q8_0 en repo separado |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-Audio-2B, un modelo any-to-any con codificador de audio y decodificador de voz. Según la model card, la arquitectura, el tamaño y el codificador de audio son idénticos al modelo base: el ajuste fino solo modificó los pesos LoRA del modelo de lenguaje, que se fusionaron en el fichero final. No se detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

El ajuste fino está orientado a las convenciones de SinricPro: conjunto de herramientas de dispositivos, prompt con la lista de dispositivos, reglas para peticiones ambiguas (actuar si solo encaja un dispositivo, preguntar en caso contrario), confirmación ante nombres parecidos ("Did you mean the Kitchen Light?"), rechazo de preguntas ajenas a la domótica, respuesta "Sorry, I didn't catch that." ante ruido o silencio sin orden, y gestión de peticiones temporizadas mediante una herramienta `schedule_action_tool` que debe implementar el integrador. El decodificador de voz no se reentrenó: la respuesta hablada se genera como texto y después se sintetiza.

## Capacidades

- Reconocimiento de voz y comprensión de órdenes habladas o escritas en inglés, con robustez parcial frente a ruido y voces de fondo.
- Control de dispositivos: encendido/apagado, brillo, color y temperatura de color, termostatos y modos de aire acondicionado, ventiladores, persianas, cerraduras, puertas de garaje.
- Control de televisores y altavoces: volumen, silencio, reproducción, canal, entrada y ecualizador.
- Consulta de estado: temperatura, calidad del aire, movimiento, consumo energético e historial de dispositivos.
- Ejecución de escenas existentes por nombre; no permite crear, modificar ni borrar escenas por voz.
- Gestión de ambigüedad: actúa cuando solo un dispositivo encaja y pregunta en caso contrario; no adivina qué puerta desbloquear.
- Confirmación ante nombres aproximados de dispositivo y sugerencia de alternativas del mismo tipo o habitación cuando el dispositivo es desconocido.
- Peticiones temporizadas mediante `schedule_action_tool` (implementada por el usuario), con pregunta de AM/PM cuando la hora es ambigua; rechaza condiciones y automatizaciones.
- Flujo "I'm leaving home": pide confirmación antes de apagar todo y cerrar; una despedida termina la sesión.
- Tool calling / function calling con el conjunto de herramientas de SinricPro.
- Respuesta hablada mediante el decodificador de voz del modelo base.
- Descarte de conversación de fondo, ruido o silencio sin orden, y rechazo de preguntas no relacionadas con la domótica.

## Casos de uso

- Asistente de voz doméstico en tiempo real: el modelo recibe audio del micrófono, identifica el dispositivo y la acción, invoca la herramienta correspondiente y devuelve una confirmación hablada. Es adecuado porque integra ASR, NLU y tool calling en 2B parámetros, con latencia mediana de unos 1,8 s en una RTX 3060.
- Control por voz de iluminación y climatización: órdenes como cambiar brillo, color o temperatura de color, o ajustar termostato y modo de aire acondicionado, con verificación del ID exacto del dispositivo en la llamada a herramienta.
- Automatización de escenas existentes: el usuario dice "run Movie Night" y el modelo resuelve la escena por nombre y lanza la herramienta; encaja en instalaciones donde las escenas ya están definidas en SinricPro.
- Consultas de diagnóstico y estado: preguntas como "why did my porch light go offline?" o sobre consumo energético e historial, resueltas mediante herramientas de consulta sin requerir reglas adicionales.
- Integración en altavoces y televisiones: control de volumen, silencio, reproducción, canal, entrada y ecualizador mediante tool calling, con la ventaja de que el mismo modelo atiende voz y texto.
- Despliegue en hardware de consumo: una versión GGUF Q8_0 (unos 3 GB de VRAM) permite ejecutar solo tool calling en llama.cpp en equipos con GPU modesta, útil para prototipos y dispositivos de borde.
- Gestión de peticiones temporizadas: "lock the door at 11" o "turn it off in 20 minutes" se traducen en llamadas a `schedule_action_tool`, que el integrador conecta a su planificador.

## Benchmarks y rendimiento

Evaluación propia de SinricPro sobre 2.540 casos, cada uno en texto, voz limpia y voz con ruido (7.596 evaluaciones). Un caso se considera correcto solo si las llamadas a herramienta son correctas, incluido el ID exacto del dispositivo, o si la respuesta contiene los hechos correctos.

| Modelo | Global | Texto | Voz limpia | Voz con ruido |
|---|---|---|---|---|
| Este modelo | 90,2 % | 92,9 % | 90,5 % | 87,1 % |
| LFM3-Audio-2B (base) | 39,5 % (test anterior de 2.185 casos) | no disponible | no disponible | no disponible |

Robustez ante interferencias (240 clips por nivel, sintéticos):

| Condición | Correcto | Acción errónea |
|---|---|---|
| Limpio | 89,2 % | 7,5 % |
| Ruido blanco, 10 / 5 / 0 dB SNR | 86,7 % / 84,6 % / 76,2 % | 9,6 % / 11,7 % / 18,3 % |
| Voces de fondo, 15 / 10 / 5 / 0 dB | 87,9 % / 84,2 % / 80,0 % / 54,6 % | 7,9 % / 10,8 % / 13,8 % / 27,9 % |

Clips sin orden: de 40 clips con dos o tres personas hablando, 3 dispararon una llamada a herramienta (una terminó la sesión); de 40 clips de ruido y 40 de silencio, ninguno lo hizo.

Áreas más débiles reportadas: peticiones que el asistente no puede realizar (58 %), "everything except ..." (64 %), listar todos los dispositivos (67 %), elegir entre tipos de dispositivo (72 %), entrada poco clara (76 %), despedidas con formulaciones inusuales y small talk (79 %). A 0 dB de relación señal-ruido con voces de fondo, el modelo falla aproximadamente la mitad de las veces. La versión GGUF Q8_0 obtuvo 90,3 % en el mismo test, pero solo realiza tool calling sin respuesta hablada.

## Requisitos de hardware

- Pesos: 3,96 GB en bf16 (2B parámetros); repositorio completo de 4,1 GB.
- VRAM en inferencia con `transformers`: aproximadamente 5 GB en pico, medido en una RTX 3060 de 12 GB (versión anterior del modelo, con tool calling y respuesta hablada).
- Versión GGUF Q8_0: unos 3 GB de VRAM según la model card.
- GPU probadas: RTX 3060 y RTX 3090. No se ha probado en CPU, Apple silicon ni AMD; `example.py` usa `.to("cuda")`.
- Latencia: mediana de aproximadamente 1,8 s y percentil 95 de 2 s para respuestas con voz (40 casos, versión anterior).
- Opciones de despliegue: `transformers` con `custom_code` para el modelo completo; llama.cpp con GGUF Q8_0 para la variante solo de tool calling. No se mencionan vLLM, TGI ni Ollama.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SinricPro Voice Assistant 3.3 2B | 1,98B | no disponible | Asistente de voz domótico con tool calling y salida de voz | LFM 1.0 | Hugging Face (safetensors y GGUF Q8_0) |
| LiquidAI/LFM3-Audio-2B | 2B | no disponible | Modelo base any-to-any de audio y texto, multilingüe | LFM 1.0 | Hugging Face |
| SinricPro Voice Assistant 3.3 2B GGUF | 1,98B (Q8_0) | no disponible | Misma variante, solo tool calling sin voz | LFM 1.0 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés: el ajuste fino se hizo en inglés y otros idiomas no están probados, aunque el modelo base sea multilingüe.
- Los resultados (90,2 %) proceden de un test generado con plantillas, voz sintética y voces de fondo sintéticas; no refleja usuarios reales, micrófonos reales ni televisores reales.
- A 0 dB de relación señal-ruido con conversación de fondo, la tasa de acierto cae al 54,6 % y la de acción errónea sube al 27,9 %.
- Puntos débiles medidos: peticiones no soportadas (58 %), "everything except ..." (64 %), listado de todos los dispositivos (67 %), elección entre tipos de dispositivo (72 %), entrada poco clara (76 %), small talk (79 %).
- En 40 clips con varias personas hablando, 3 provocaron llamadas a herramienta no deseadas, una de ellas terminando la sesión.
- El decodificador de voz no se reentrenó; en un ajuste fino temprano, la confirmación hablada tras tool calling empeoró el WER de 6,1 % a 10,5 % (no remedido en la versión 3.3).
- La herramienta `schedule_action_tool` debe implementarla el integrador; el modelo no programa acciones por sí mismo.
- No crea, modifica ni borra escenas; rechaza condiciones y automatizaciones.
- Licencia LFM 1.0 (etiquetada como "other" en el Hub): es necesario revisar los términos del fichero LICENSE antes de un uso comercial.
- Solo probado en CUDA (RTX 3060 y RTX 3090); el soporte en CPU, Apple silicon y AMD no está verificado.
- Riesgo de alucinación en nombres de dispositivo: el modelo mitiga con preguntas de confirmación, pero el integrador debe validar los IDs devueltos antes de ejecutar acciones sobre cerraduras o puertas de garaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinricpro/sinricpro-voice-assistant-3.3-2b
- Versión GGUF Q8_0: https://huggingface.co/sinricpro/sinricpro-voice-assistant-3.3-2b-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- SinricPro: https://sinric.pro
- Caso de estudio de Accenture sobre Best Buy (resultado de búsqueda, no relacionado con este modelo): https://www.accenture.com/en/case-studies/ai-data/best-buy-humanizes-customer-experience-genai

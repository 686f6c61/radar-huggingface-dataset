# ombhojane/aear-instant-350M

## Resumen

aear instant (350M) es un modelo de lenguaje de 350 millones de parámetros desarrollado por el usuario ombhojane, obtenido mediante fine-tuning de LiquidAI/LFM2.5-350M. Su propósito es convertir comandos de voz en inglés en llamadas a funciones ejecutables por un teléfono Android, resolviendo el problema de la automatización on-device con latencia baja y sin conexión a servicios en la nube. Emplea la arquitectura LFM2 del modelo base y una ventana de contexto no especificada en la información disponible.

El modelo destaca por su eficiencia: el archivo cuantizado a 4 bits ocupa 219 MB y procesa un comando en aproximadamente 0,6 segundos en la CPU de un teléfono de gama media. En la evaluación held-out de 141 comandos en inglés alcanza un 92,2 % de exact match, frente al 1,4–40,4 % de modelos genéricos de hasta 2B parámetros evaluados con few-shot.

Es relevante ahora porque demuestra que un modelo de 350M especializado y con decodificación restringida por gramática puede superar a modelos mucho mayores en una tarea concreta de function calling en el borde, habilitando asistentes de voz privados y sin dependencia de red.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LFM2 (fine-tune de LiquidAI/LFM2.5-350M) |
| Parámetros totales | 354.483.968 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 (GGUF); safetensors en precisión original |
| Idiomas soportados | inglés (en) |
| Licencia | lfm1.0 (other) |
| Formato de pesos | safetensors, GGUF |
| Tamaño del repositorio | 0,9 GB |
| Tamaño del archivo Q4_0 | 219 MB |
| Funciones soportadas | 29 (timer, reminder, alarm, call, message, navigate, etc.) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-350M, un transformer de la familia LFM2 de Liquid AI, y se ha ajustado mediante fine-tuning supervisado para la tarea de mapear comandos en inglés a llamadas de función con argumentos estructurados. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación principal no reside en la arquitectura sino en el pipeline de inferencia: el modelo se entrena con un único system prompt y se despliega con decodificación restringida por una gramática GBNF (`instant.gbnf`), temperatura 0 y decodificación greedy. Esta combinación garantiza que la salida sea siempre una llamada de función válida del conjunto de 29 funciones definidas, con como máximo tres llamadas por línea. El autor reporta que la precisión en el teléfono es idéntica a la del portátil en los tres conjuntos de test, lo que indica que la cuantización Q4_0 no degrada la exactitud en esta tarea.

## Capacidades

- Generación de llamadas a función estructuradas a partir de comandos de voz en inglés, con argumentos como hora, día, duración, nombre de contacto o etiqueta.
- Soporte de 29 funciones de automatización del teléfono: temporizadores, recordatorios, alarmas, llamadas, mensajes, control multimedia, linterna, calendario, notificaciones, navegación, búsqueda web, noticias, clima, notas, preferencias y pagos.
- Salida multi-llamada: hasta tres llamadas por línea, lo que permite tareas compuestas.
- Ejecución on-device en CPU de Android mediante llama.cpp sobre JNI, sin GPU ni conexión a red.
- Decodificación restringida por gramática que garantiza salidas sintácticamente válidas.
- Capacidad de gestionar tareas multi-paso dentro de una app o de los ajustes del teléfono mediante la función `in_app`.
- No dispone de capacidades de visión, audio nativo ni modo de razonamiento extendido (thinking mode) según la información disponible.
- Multilingüe limitado: solo inglés.

## Casos de uso

- Asistente de voz para alarmas y temporizadores: el modelo convierte "wake me up at six thirty tomorrow" en `alarm(at="6:30", day="tomorrow")` con 0,57 s de latencia mediana, adecuado para interacción por voz en tiempo real.
- Recordatorios contextuales: a partir de "remind me to call mum in an hour", genera `reminder(text, in)` rellenando solo los argumentos proporcionados por el usuario, lo que reduce errores en dispositivos sin teclado.
- Automatización de mensajería y llamadas: `message(to, text, app)` y `call(name)` permiten dictar y enviar mensajes o iniciar llamadas desde comandos de voz, integrándose en la app de teléfono.
- Control de medios y ajustes del dispositivo: `media(action)`, `volume(level, change)` y `torch(state)` habilitan control manos libres de reproducción, volumen y linterna.
- Tareas multi-paso en apps de terceros: `in_app(app, task)` permite pedir "order a coffee on Swiggy" o "change a setting", delegando la secuencia de pasos a la capa de automatización del teléfono.
- Consultas de información actual: `search(query)`, `news(topic)` y `weather(place, day)` convierten peticiones habladas en consultas web estructuradas que la app resuelve contra APIs.
- Asistente de accesibilidad: al ejecutarse íntegramente en CPU con 378 MB de memoria PSS, puede integrarse en dispositivos de gama media para usuarios con movilidad reducida sin depender de la nube.
- Privacidad en el borde: al no requerir conexión, los comandos de voz no salen del dispositivo, lo que lo hace apto para entornos con requisitos de confidencialidad.

## Benchmarks y rendimiento

Exact match: la función y todos los argumentos son correctos. Todos los modelos son GGUF 4-bit, llama.cpp, decodificación greedy, restringidos por la misma gramática, una ejecución cada uno.

| Modelo | Configuración | Params | Archivo | Exact match held-out % (n=141) | Función correcta % | Exact match desarrollo % (n=230) |
|---|---|---|---|---|---|---|
| aear instant | fine-tuned | 350M | 219 MB | 92,2 | 93,6 | 96,5 |
| Qwen3.5 2B | few-shot | 2B | 1215 MB | 40,4 | 68,1 | 46,1 |
| Qwen3.5 0.8B | few-shot | 0,8B | 507 MB | 31,2 | 55,3 | 38,7 |
| LFM3 1.7B | few-shot | 1,7B | 1100 MB | 28,4 | 38,3 | 33,0 |
| LFM2.5-1.2B | few-shot | 1,2B | 696 MB | 27,7 | 45,4 | 32,2 |
| Llama 3.2 1B | few-shot | 1,2B | 773 MB | 25,5 | 47,5 | 28,7 |
| Qwen3 0.6B | few-shot | 0,6B | 382 MB | 24,8 | 44,7 | 27,0 |
| Gemma 3 1B | few-shot | 1B | 722 MB | 18,4 | 35,5 | 16,1 |
| LFM2.5-350M | few-shot | 350M | 219 MB | 14,9 | 25,5 | 19,6 |
| SmolLM2 360M | few-shot | 360M | 230 MB | 14,9 | 34,0 | 21,3 |
| Gemma 3 270M | few-shot | 270M | 242 MB | 6,4 | 22,0 | 11,3 |
| FunctionGemma 270M | few-shot | 270M | 242 MB | 1,4 | 3,5 | 2,2 |
| LFM2.5-350M | zero-shot | 350M | 219 MB | 6,4 | 12,1 | 6,5 |

Datos adicionales reportados por el autor:

| Medida | Valor |
|---|---|
| Conjunto difícil (240 comandos) | 90,8 % exact match |
| Desarrollo tras TTS y reconocimiento de voz | 87,0 % |
| Intervalo de Wilson al 95 % (held-out) | 87–96 % |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso principal; el modelo se ejecuta en CPU. En GPU, el archivo Q4_0 de 219 MB requiere menos de 1 GB de memoria.
- GPU recomendadas: no se especifican; cualquier GPU consumer moderna (RTX 3060 o superior) puede ejecutarlo con holgura, pero el diseño objetivo es CPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos móviles: el archivo Q4_0 ocupa 219 MB y la app con el modelo cargado consume 378 MB de PSS.
- Opciones de despliegue: llama.cpp (llama-server con `--grammar-file instant.gbnf`), integración JNI en Android, y potencialmente Ollama u otros runners compatibles con GGUF.
- Latencia y throughput medidos en OPPO CPH2667 (MediaTek MT6835), Android 16, CPU, 2 hilos, Q4_0: prefill 210 tokens/s, decodificación 24 tokens/s con gramática, latencia extremo a extremo mediana 0,57 s y percentil 90 de 1,47 s. Tokens de prompt por comando: 39 de mediana (24 en caché); tokens de salida: 11 de mediana.

## Comparativa con modelos similares

| Modelo | Params | Archivo Q4 | Exact match held-out % | Licencia | Enfoque |
|---|---|---|---|---|---|
| aear instant | 350M | 219 MB | 92,2 | lfm1.0 | Fine-tune especializado + gramática |
| LFM2.5-350M (base) | 350M | 219 MB | 14,9 (few-shot) / 6,4 (zero-shot) | lfm1.0 | Modelo general |
| Qwen3.5 0.8B | 0,8B | 507 MB | 31,2 | no disponible | Modelo general few-shot |
| FunctionGemma 270M | 270M | 242 MB | 1,4 | no disponible | Especializado en function calling |
| SmolLM2 360M | 360M | 230 MB | 14,9 | no disponible | Modelo general few-shot |

La comparativa muestra que el fine-tuning específico y la decodificación restringida aportan una ventaja de más de 50 puntos porcentuales sobre el modelo base y de más de 60 sobre modelos genéricos de tamaño similar, a costa de especializarse en un dominio muy concreto y un único idioma.

## Limitaciones y advertencias

- Especialización extrema: el modelo solo genera llamadas de las 29 funciones definidas y con el system prompt exacto de entrenamiento; fuera de ese formato su utilidad es prácticamente nula.
- Solo inglés: no soporta otros idiomas, lo que limita su despliegue en mercados no anglófonos.
- Dependencia de la gramática: sin el archivo `instant.gbnf` y temperatura 0, la calidad de salida puede degradarse; el autor indica que se entrenó con un único prompt.
- Sesgos de los datos de evaluación: los tests se escribieron en estilo de inglés indio de peticiones telefónicas y no son grabaciones de usuarios reales, por lo que la generalización a otras variedades y acentos está por validar.
- Riesgo de alucinación en argumentos: aunque la gramática restringe la sintaxis, los valores de los argumentos (horas, nombres, etiquetas) pueden ser incorrectos; el 92,2 % de exact match implica un 7,8 % de fallo en el conjunto held-out.
- Restricciones de licencia: licencia lfm1.0 (other), heredada de LiquidAI; es necesario revisar los términos para uso comercial y redistribución.
- Contexto no documentado: se desconoce la longitud máxima de contexto, lo que limita la planificación de conversaciones multi-turno largas.
- Madurez: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, y fue creado en diciembre de 2026; no hay evidencia de uso en producción a escala.
- Dependencia de la capa de ejecución: el modelo solo produce la llamada; la app debe implementar la ejecución real de cada función y gestionar permisos y errores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ombhojane/aear-instant-350M
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-350M
- Artículo técnico del autor: https://omisaur.app/aear
- Archivo de gramática: https://huggingface.co/ombhojane/aear-instant-350M/blob/main/instant.gbnf
- Tests de evaluación: https://huggingface.co/ombhojane/aear-instant-350M/tree/main/eval

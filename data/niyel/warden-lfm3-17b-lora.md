# niyel/warden-lfm3-17b-lora

## Resumen

Warden LFM3-1.7B LoRA es un adaptador LoRA de bajo rango publicado por el usuario niyel sobre el modelo base LiquidAI/LFM3-1.7B. Su proposito es convertir peticiones habladas o escritas en una unica llamada de herramienta estructurada en JSON para Warden, un asistente de voz local-first que opera un portatil con Windows. Es el modelo de accion de un diseno de dos modelos, pensado para las decisiones que el modelo pequeno de 350M no deberia tomar por si solo.

El adaptador no es un modelo generalista: es un especialista en function calling con un catalogo de 57 herramientas en diez grupos (aplicaciones y ventanas, ajustes del sistema, archivos, web, control de pantalla y equipo, mensajeria, productividad, memoria, codigo y seguridad), mas `ask_user`, `cancel` y `reply`. El catalogo esta aprendido en los pesos, de modo que el system prompt se mantiene corto y cacheable. Devuelve un solo objeto JSON `{"tool": ..., "args": {...}}` o un plan ordenado `{"steps": [...]}` para entre dos y cuatro acciones.

La relevancia actual es acotada: se trata de una version v1, privada, entrenada una sola vez y evaluada sobre un conjunto de validacion reservado, sin fusionar, sin convertir a GGUF y sin medir latencia en el portatil objetivo. Su interes tecnico esta en el planteamiento de destilacion de function calling sobre un modelo de 1.7B y en las cifras de acierto reportadas, no en una disponibilidad de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 32, alpha 64) sobre LiquidAI/LFM3-1.7B; arquitectura del modelo base no detallada en la informacion disponible |
| Parametros totales | 1.700 millones en el modelo base; adaptador con 32,2 millones de parametros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; los ejemplos de entrenamiento se filtraron a 1.024 tokens (66 ejemplos quedaron fuera por excederlo) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; no hay GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | ingles (en la practica, segun el autor; algunas peticiones de prueba en portugues se manejaron mal) |
| Licencia | lfm1.0 (licencia del modelo base LiquidAI/LFM3-1.7B) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA de rango 32 y alpha 64, sin dropout, aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj`, `out_proj`, `w1`, `w2` y `w3` del modelo base en fp16. Se usan learning rate 2e-4 con decaimiento coseno, 2 epocas, batch efectivo de 16 y checkpointing de activaciones, con la perdida calculada solo sobre los tokens de respuesta. El entrenamiento completo requirio unos 84 minutos en una T4 gratuita y la perdida final de entrenamiento fue de aproximadamente 0,037 (cayo de 0,10 a 0,05 al inicio de la segunda epoca, lo que el autor atribuye en parte a memorizacion).

El conjunto de datos consta de 15.870 ejemplos, de los que se usaron 15.804: 7.941 ejemplos de comando unico (unos 145 por herramienta) generados con gpt-oss-120b a partir de dieciseis personas de usuario con distintos dialectos y estilos de dictado; 3.929 ejemplos estilo JARVIS con planes multi-paso, seguimientos dependientes de turnos anteriores, rutinas guardadas y eventos del sistema; y 4.000 ejemplos abiertos convertidos (25% de la mezcla) procedentes de xLAM function-calling 60K, NVIDIA When2Call, NousResearch Hermes function-calling v1 y Glaive function-calling v2. Cada ejemplo se valido contra el esquema JSON de su herramienta y se eliminaron duplicados y valores no mencionados en la peticion. Aproximadamente un cuarto de la mezcla incluia una lista de herramientas dentro del prompt para que el modelo pueda leer herramientas no vistas durante el entrenamiento, con menor fiabilidad. Las etiquetas de entrenamiento no fueron verificadas por un segundo modelo en la v1.

## Capacidades

- Generacion de llamadas de herramienta en JSON estricto: un unico objeto `{"tool": ..., "args": {...}}` por peticion.
- Planificacion multi-paso: planes ordenados de entre dos y cuatro acciones en un solo objeto `{"steps": [...]}`.
- Function calling sobre un catalogo aprendido de 57 herramientas en diez grupos, mas las herramientas especiales `ask_user`, `cancel` y `reply`.
- Seguimiento conversacional limitado: soporta hasta tres turnos anteriores en el prompt para resolver referencias dependientes del contexto.
- Lectura de herramientas no vistas en entrenamiento cuando se incluyen en el prompt, con fiabilidad reducida.
- Manejo de rutinas guardadas y eventos del sistema dentro del estilo JARVIS del conjunto de entrenamiento.
- Generacion de texto conversacional basica heredada del modelo base (pipeline text-generation).
- No dispone de vision, audio nativo ni modo de razonamiento explicito; el autor indica que el modo thinking se desactiva en la plantilla de chat durante entrenamiento y evaluacion.

## Casos de uso

- Asistente de voz local en Windows: el adaptador traduce una orden dictada como "pon una alarma en diez minutos" a `{"tool": "set_timer", "args": {"seconds": 600}}`, que el runtime de Warden valida y ejecuta. Es adecuado porque el catalogo de herramientas esta en los pesos y el prompt puede cachearse.
- Automatizacion de tareas de escritorio: apertura de aplicaciones, ajuste de brillo, gestion de archivos o control de ventanas mediante llamadas estructuradas, siempre que el runtime aplique los niveles de permiso (acciones destructivas y envios de mensajes requieren confirmacion).
- Encadenamiento de acciones en una sola peticion: peticiones como "abre Spotify y baja el brillo" se resuelven con un plan de dos pasos, util para macros y rutinas personales.
- Seguimientos conversacionales en un asistente: el modelo acepta hasta tres turnos previos para resolver referencias como "hazlo otra vez" o "y ahora el otro", aunque esta es una de sus areas mas debiles (76,7% de acierto en herramienta).
- Enrutado de comandos en pipelines de automatizacion con LLM: dado un esquema de herramientas propio, el adaptador puede clasificar la intencion del usuario y emitir la llamada correspondiente, con validacion obligatoria contra el esquema JSON.
- Prototipado de asistentes de productividad y mensajeria: las herramientas de mensajeria, productividad y memoria permiten construir flujos de recordatorios, notas y comunicaciones, con la advertencia de que el modelo puede inventar valores (el autor documenta un caso de direccion de correo inventada).
- Base para investigacion en destilacion de function calling: el par de modelos 350M y 1.7B y el conjunto de validacion reservado permiten estudiar el efecto del tamano en la precision de seleccion de herramienta y argumentos.

## Benchmarks y rendimiento

Evaluacion sobre un conjunto reservado de 1.135 peticiones escritas por Qwen 3.8 27B con personas no usadas en entrenamiento, conservando solo aquellas en las que un segundo modelo eligio independientemente la misma herramienta o secuencia, y eliminando lo presente en entrenamiento:

| Tipo | Ejemplos | Herramienta correcta | Todo exactamente correcto |
|---|---|---|---|
| Comandos unicos | 893 | 93,8% | 68,3% |
| Seguimientos | 133 | 76,7% | 57,9% |
| Planes | 109 | 81,7% | 48,6% |
| **Global** | **1.135** | **90,7%** | **65,2%** |

Comparativa con el modelo de 350M completamente ajustado sobre el mismo conjunto: aproximadamente 85% de herramienta correcta y 58% de exactitud total. En comandos unicos el 1.7B falla la herramienta la mitad de las veces (6,2% frente a 12,4%). En seguimientos no mejora (76,7% frente a 80,5%, diferencia dentro del ruido con 133 ejemplos). De las 395 respuestas no exactas, 289 eligieron la herramienta correcta y solo difirieron en un argumento. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1.700 millones de parametros en fp16 ocupa aproximadamente 3,4 GB de pesos; el adaptador anade unos 64 MB (32,2 millones de parametros en fp16). Con overhead de activaciones y cache KV, cabe en torno a 4-6 GB de VRAM en fp16.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, RTX 4060, RTX 4090) es suficiente para el modelo base en fp16; una T4 gratuita basto para el entrenamiento del adaptador en 84 minutos.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 8 GB o mas; con cuantizacion del modelo base a 4 bits cabria en GPUs de 4 GB, aunque no se han publicado conversiones GGUF de este adaptador.
- Opciones de despliegue: PEFT + transformers (carga del adaptador sobre LiquidAI/LFM3-1.7B), vLLM o TGI con soporte de adaptadores LoRA; llama.cpp y Ollama requeririan fusionar el adaptador y convertir a GGUF, algo que el autor indica que aun no se ha hecho.
- Latencia y throughput: no disponibles; el autor senala explicitamente que no se ha medido la latencia en el portatil objetivo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Function calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Warden LFM3-1.7B LoRA | 1.700 M (base) + 32,2 M (adaptador) | no disponible | Especializado, 57 herramientas, 90,7% herramienta correcta en su test | lfm1.0 | v1 privada, 0 descargas |
| Warden 350M (mencionado por el autor) | 350 M | no disponible | Especializado, ~85% herramienta correcta en el mismo test | no disponible | no disponible |
| LiquidAI/LFM3-1.7B (modelo base) | 1.700 M | no disponible | Generico, sin especializacion en el catalogo de Warden | lfm1.0 | Publico en Hugging Face |

No se dispone de datos de benchmarks estandar ni de comparaciones con otros adaptadores de function calling en la informacion proporcionada.

## Limitaciones y advertencias

- No es una capa de seguridad: alrededor del 9% de las elecciones de herramienta son incorrectas. El runtime debe validar cada llamada contra los esquemas y aplicar niveles de permiso; nunca ejecutar la salida sin comprobar.
- Los seguimientos y los planes son las areas mas debiles (76,7% y 81,7% de herramienta correcta), y sus conjuntos de prueba son pequenos (133 y 109 ejemplos).
- Errores frecuentes documentados: preguntar cuando deberia actuar, adivinar cuando deberia preguntar (el autor cita un caso de direccion de correo inventada), confundir herramientas parecidas (click y type, remember y remind) e ignorar restricciones explicitas como "sin calculadora, hazlo en codigo".
- Idioma: solo ingles en la practica; algunas peticiones de prueba en portugues se manejaron deficientemente.
- Sesgo del conjunto de prueba: las etiquetas fueron acordadas por dos modelos profesor, por lo que el conjunto se inclina hacia sus juicios y mide mejor la consistencia y la generalizacion a nuevas formulaciones que la verdad.
- Las etiquetas de entrenamiento no fueron verificadas por un segundo modelo en la v1 (solo el conjunto de prueba).
- La perdida de entrenamiento bajo (0,037) puede reflejar memorizacion parcial, segun el propio autor.
- Licencia lfm1.0: es necesario revisar los terminos del modelo base LiquidAI/LFM3-1.7B antes de cualquier uso comercial; la model card no detalla restricciones adicionales.
- Estado v1 privada: no fusionada, sin GGUF, sin benchmarks de latencia y con 0 descargas; no es apta para produccion sin validacion adicional.
- El uso de los conjuntos de datos xLAM, When2Call, Hermes y Glaive obliga a respetar sus atribuciones (CC-BY-4.0 y Apache-2.0).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niyel/warden-lfm3-17b-lora
- Modelo base LiquidAI/LFM3-1.7B: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Dataset xLAM function-calling 60K: https://huggingface.co/datasets/Salesforce/xlam-function-calling-60k
- Dataset NVIDIA When2Call: https://huggingface.co/datasets/nvidia/When2Call
- Dataset NousResearch Hermes function-calling v1: https://huggingface.co/datasets/NousResearch/hermes-function-calling-v1
- Dataset Glaive function-calling v2: https://huggingface.co/datasets/glaiveai/glaive-function-calling-v2

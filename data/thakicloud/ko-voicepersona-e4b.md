# ThakiCloud/KO-VoicePersona-E4B

## Resumen

KO-VoicePersona-E4B es un ajuste fino (LoRA) de nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 publicado por ThakiCloud, orientado a construir la capa de "persona hablada" en asistentes de voz en coreano. El modelo recibe texto ya transcrito (no hace ASR) y genera la respuesta que diria la persona, en frases cortas aptas para TTS (maximo 90 caracteres, numeros y terminos en ingles escritos foneticamente) o bien una llamada a herramienta (`emote`, `move`, `lookup`, `calendar_lookup`).

La propuesta relevante es que el modelo combine retencion de registro (해요체 o 합니다체) con uso disciplinado de herramientas: los datos de calendario y hechos deben provenir del resultado de una tool, y el modelo se entrena para decir que no ha encontrado un dato en lugar de inventarlo. Es una "research preview" v1.0.0, con apenas 1.557 descargas y sin likes, destinada a investigacion sobre modelos pequenos en dispositivo, no a produccion cerrada.

El modelo no incorpora reconocimiento ni sintesis de voz, y no ha sido evaluado dentro de un bucle real de ASR y TTS. El autor recomienda colocarlo detras de una capa propia de seguridad y de un sistema de voz propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA sobre Nemotron-3.5-Bolt-E4B (tag del modelo: gemma4, nemotron) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (tres ficheros GGUF publicados, cuantizacion con imatrix); adaptador PEFT en `adapter/`; fusión en BF16 |
| Idiomas soportados | Coreano (ko) |
| Licencia | OpenMDW-1.1 (`other`), enlace: https://openmdw.ai/license/1-1/ |
| Formato de pesos | safetensors (adaptador PEFT y fusion BF16), GGUF |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 y se publica como adaptador LoRA entrenado sobre el mismo, ademas de una version fusionada en BF16 y tres ficheros GGUF. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF, DPO u otras etapas de alineamiento; esos datos no estan disponibles.

Lo que si se especifica es el diseno de entrenamiento en cuanto a comportamiento: una llamada por turno del asistente, con el prompt de sistema definiendo la persona (nombre, registro, reglas de longitud y forma hablada, reglas de herramientas) y los esquemas de herramientas pasados a traves de la plantilla de chat (`tools=` en `apply_chat_template`), no escritos en el texto del prompt. Las herramientas son `emote`, `move`, `lookup` y `calendar_lookup`. El modelo debe emitir o bien una o dos frases cortas en coreano (sin digitos ni letras latinas, hasta 90 caracteres) o bien una llamada a herramienta; tras anadir el resultado, responde de nuevo. Tambien se indica que la plantilla de chat se usa con las etiquetas think desactivadas (`enable_thinking=False`).

## Capacidades

- Generacion de texto conversacional en coreano, con registro controlado (해요체 o 합니다체) segun la persona definida en el prompt de sistema.
- Formato de salida orientado a TTS: maximo 90 caracteres, una o dos frases, numeros y terminos en ingles escritos de forma fonetica en hangul.
- Tool calling / function calling con cuatro herramientas declaradas: `emote`, `move`, `lookup` y `calendar_lookup`.
- Flujo de agentes de un paso con realimentacion: emite la llamada, se ejecuta la herramienta, se anade el mensaje de herramienta y el modelo responde con la frase hablada.
- Abstencion ante datos desconocidos: instruido para decir que no ha encontrado un hecho o una hora en lugar de inventarlo.
- Capacidad de re-preguntar cuando el texto transcrito parece corrupto (fallo de ASR).
- No incluye vision, audio ni reconocimiento o sintesis de voz: es un modelo de lenguaje que consume transcripcion ya existente.

## Casos de uso

- Capa de persona en un asistente de voz domestico: se situa un ASR delante y un TTS detras; el modelo recibe la transcripcion y devuelve una respuesta de una o dos frases, en coreano, con longitud limitada a 90 caracteres, lo que reduce la latencia y el coste del TTS.
- Control de expresiones y movimientos de un avatar o robot: mediante las herramientas `emote` y `move` el modelo puede desacoplar la parte verbal de la parte no verbal, util en mascotas virtuales o robots sociales.
- Consulta de agenda por voz: `calendar_lookup` se usa para obtener las horas reales y el modelo solo puede enunciarlas si aparecen en el resultado, lo que evita que invente citas o fechas.
- Consulta de hechos con evidencia: `lookup` permite que el modelo conteste con datos recuperados y se abstenga ("no lo he encontrado") cuando el resultado no contiene la informacion, util en asistentes de empresa con base documental propia.
- Investigacion sobre modelos coreanos pequenos en dispositivo: sirve como punto de partida para estudiar retencion de persona y uso de herramientas en modelos pequenos ejecutables en local, con versiones GGUF para pruebas en CPU o portatiles.
- Punto de partida para fine-tuning propio de una persona: el autor indica que puede reutilizarse con otro prompt de persona y otro conjunto de herramientas.
- Evaluacion comparativa interna: util para montar una bateria de pruebas de registro, llamadas a herramienta y abstenion antes de adoptar una solucion comercial, aunque el propio autor advierte que sus tests no usan voz real de usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El unico dato de evaluacion que figura en la model card es interno y no estandarizado: sobre un conjunto independiente pequeno, el modelo obtiene 57 llamadas a herramienta correctas de 73 turnos, frente a 52 de un adaptador v2 anterior, y supera tambien al modelo base Bolt en tool calling y retencion de rol. El autor aclara que no se calculo intervalo de confianza, por lo que el margen frente a v2 no esta verificado.

## Requisitos de hardware

- No se publican cifras de VRAM ni requisitos oficiales; el recuento de parametros del repositorio esta sin verificar y no debe usarse para inferir el tamano de los pesos ni la VRAM.
- El repositorio ocupa 35,7 GB e incluye adaptador PEFT, fusion en BF16 y tres ficheros GGUF; la huella de inferencia dependera de la variante elegida (adaptador sobre base, fusion BF16 o GGUF).
- Se distribuyen ficheros GGUF con imatrix, lo que habilita despliegue en CPU o en GPU de consumo mediante llama.cpp o herramientas compatibles; la cuantizacion concreta de cada fichero no se detalla en la informacion disponible.
- Opciones de despliegue: Transformers con PEFT (`PeftModel.from_pretrained` sobre el base en bfloat16 con `device_map="auto"`), y llama.cpp/Ollama u otros runners compatibles con GGUF. No se mencionan integraciones verificadas con vLLM o TGI.
- Incluye `inference_example.py` con el flujo completo y los cuatro esquemas de herramientas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tarea | Idioma | Base y licencia | Disponibilidad |
|---|---|---|---|---|
| KO-VoicePersona-E4B | Respuestas de persona hablada y llamadas a herramienta (research preview) | ko | Nemotron-3.5-Bolt-E4B-BF16, OpenMDW-1.1 | Hugging Face, adaptador PEFT + BF16 + GGUF |
| MetisRCA-E4B | Causa raiz de incidentes a partir de runbooks y observaciones, o abstenerse | en | Mismo base, OpenMDW-1.1 | Hugging Face, misma estructura de ficheros |
| FleetWorker-E4B | Titulo de tarea a etiqueta de proyecto | en, ko | Mismo base, OpenMDW-1.1 | Hugging Face, misma estructura de ficheros |
| Nemotron-3.5-Bolt-E4B-BF16 (base) | Modelo generalista del que derivan los tres | No disponible | Licencia del base | Hugging Face |

Los tres especialistas de ThakiCloud comparten base, licencia y layout de ficheros, por lo que la comparacion es directa en terminos de despliegue; difieren en tarea, idioma y comportamiento esperado. No se dispone de comparativa con modelos externos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Es una research preview (v1.0.0-preview): los tests no usan voz real de usuario y el modelo no ha sido evaluado dentro de un bucle real de ASR y TTS.
- Las respuestas genericas tienden a repetirse, y los argumentos de las llamadas a herramienta no siempre son exactos.
- Riesgo de alucinacion persistente: aunque el entrenamiento instruye a abstenerse cuando el resultado de la herramienta no contiene el dato, no hay garantia formal de que no se inventen horas, fechas o cifras.
- Solo coreano (ko); no se declara soporte multilingue ni de otros idiomas.
- Formato de salida muy restringido (sin digitos ni letras latinas): no es adecuado para tareas que requieran cifras literales, codigo o identificadores.
- Licencia OpenMDW-1.1 (`other`): deben revisarse las condiciones de uso comercial y de redistribucion en el enlace de la licencia antes de integrarlo en un producto.
- No incluye ASR ni TTS: es necesario aportar ambos componentes y gestionar la latencia total del bucle.
- Recomendacion explicita del autor: desplegarlo detras de una capa de seguridad propia y con evaluacion adicional antes de cualquier uso real.
- El recuento de parametros del repositorio figura sin verificar; no debe usarse para dimensionar infraestructura.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/KO-VoicePersona-E4B
- Tarjeta en coreano: https://huggingface.co/ThakiCloud/KO-VoicePersona-E4B/blob/main/MODEL_CARD.ko.md
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Coleccion ThakiCloud Bolt E4B Specialists: https://huggingface.co/collections/ThakiCloud/thakicloud-bolt-e4b-specialists-6ade97db98b0258cb49447a0
- Coleccion Thaki Speech — Korean Voice AI: https://huggingface.co/collections/ThakiCloud/thaki-speech-korean-voice-ai-asr-tts-voice-command-6adbf55ee3bd2eea8d503227
- Modelo hermano MetisRCA-E4B: https://huggingface.co/ThakiCloud/MetisRCA-E4B
- Modelo hermano FleetWorker-E4B: https://huggingface.co/ThakiCloud/FleetWorker-E4B

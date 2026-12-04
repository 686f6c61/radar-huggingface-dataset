# Toby-NoSkillSon/heimdall-d1-v8

## Resumen

Heimdall D1 V8 es un modelo de clasificación de texto especializado en la detección de destinatario (*addressee detection*) y la gestión de turnos de palabra (*turn-taking*) dentro de un asistente de voz. Lo desarrolla Toby-NoSkillSon como componente decisor del asistente Heimdall: el modelo escucha la conversación en curso y determina, momento a momento, si el habla va dirigida al asistente. Su función es eliminar la necesidad de una palabra de activación (*wake word*), lo que lo convierte en una pieza clave para asistentes de voz con interacción natural.

No se entrena desde cero: es un ajuste fino completo del tronco de texto de LiquidAI/d1-2B (arquitectura LFM, unos 2000 millones de parámetros), entrenado con MLX en un MacBook con M5 Max. El repositorio contiene únicamente los pesos cuantizados a 4 bits en formato MLX (1,4 GB), con las capas lineales del tronco cuantizadas y el *embedding* y la cabeza en BF16.

La relevancia actual del modelo reside en su enfoque: sustituye la activación por palabra clave por una clasificación contextual de tres vías (`send`, `wait`, `not_for_heimdall`) que permite al asistente decidir cuándo intervenir sin interrumpir conversaciones ajenas ni responder a medias frases. Es un modelo pequeño, multilingüe (10 idiomas) y desplegable en hardware de consumo, pero de nicho muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer LFM (LiquidAI d1-2B), tronco de texto |
| Parametros totales | Aproximadamente 2B (modelo base d1-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (MLX affine, group size 64); embedding y cabeza en BF16 |
| Idiomas soportados | en, pl, de, es, fr, it, nl, pt, ru, uk |
| Licencia | LFM Open License v1.0 (uso comercial permitido por debajo del límite de ingresos de la licencia) |
| Formato de pesos | MLX safetensors (carpeta `int4/`) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-2B, de arquitectura LFM, y utiliza únicamente su tronco de texto. El ajuste fino se realizó con MLX sobre un MacBook con M5 Max y fue acumulativo a lo largo de cuatro versiones: V5 (68.027 ejemplos, 123 millones de tokens, 2.126 pasos), V6 (continuación desde V5 con 32.175 ejemplos, 52 millones de tokens, 1.006 pasos), V7 (continuación desde V6 con 18.697 ejemplos, 26 millones de tokens, 585 pasos) y V8 (continuación desde V7 con 68.247 ejemplos, 98 millones de tokens, 2.133 pasos). En total, aproximadamente 299 millones de tokens de ajuste fino, una época por etapa.

La tarea es de clasificación: el modelo recibe el estado de la conversación como texto plano (nombres del asistente y del usuario, historial cronológico y habla pendiente desde el último envío) y devuelve un veredicto entre `send`, `wait` o `not_for_heimdall`, junto con sus probabilidades. Para un `send` puede además seleccionar una frase corta de acuse de recibo (por ejemplo, "Let me check." o "On it."). Se entrenó sobre una pregunta fija definida en `dispatch_question.json`, con el usuario "Toby" y el asistente "Heimdall" como nombres por defecto. No se publican los datos de entrenamiento; las atribuciones de datos externos (Amazon MASSIVE, CC BY 4.0; Tatoeba, CC BY 2.0 FR) figuran en el fichero NOTICE.

## Capacidades

- Clasificación de destinatario en tres clases: `send` (el habla va dirigida al asistente y está completa), `wait` (puede ir dirigida al asistente pero el hablante aún está formando la idea) y `not_for_heimdall` (aparte, medios, cita o conversación con otra persona).
- Detección de turno de palabra en conversaciones en vivo, sin palabra de activación.
- Selección opcional de una frase corta de acuse de recibo al emitir un veredicto `send`.
- Salida con probabilidades calibradas mediante un fichero de calibración (`int4/calibration.json`).
- Multilingüe: 10 idiomas (inglés, polaco, alemán, español, francés, italiano, neerlandés, portugués, ruso y ucraniano).
- Trabaja sobre texto, no sobre audio; requiere un sistema de reconocimiento de voz previo.
- No soporta *tool calling*, agentes ni razonamiento multi-paso; es un clasificador especializado.

## Casos de uso

- Asistentes de voz sin palabra de activación: el modelo decide en cada momento si el habla va dirigida al asistente, lo que permite conversaciones naturales sin "oye, asistente" previo.
- Filtrado de conversaciones ajenas en entornos domésticos o de oficina: al clasificar como `not_for_heimdall` los apartes y conversaciones entre personas, evita que el asistente responda a charlas que no le conciernen.
- Gestión de interrupciones en asistentes de voz: la clase `wait` permite al asistente permanecer a la escucha cuando el usuario aún está formulando la petición, reduciendo respuestas prematuras.
- Acuse de recibo inmediato en tareas largas: al emitir `send` con una frase corta ("On it."), el asistente confirma la recepción mientras procesa la petición real, mejorando la percepción de respuesta.
- Integración en pipelines de voz en tiempo real: el modelo, de 1,4 GB en 4 bits, puede ejecutarse en local junto al motor de reconocimiento de voz y el motor de síntesis dentro de un asistente embebido.
- Sistemas de subtitulado o transcripción con atribución de hablante: la detección de destinatario puede reutilizarse para etiquetar qué fragmentos de una transcripción se dirigen a un agente automático.
- Investigación en interacción humano-máquina: como modelo pequeño y multilingüe de clasificación de turnos, sirve de base para experimentos de *turn-taking* en diez idiomas.

## Benchmarks y rendimiento

Los únicos datos publicados son la comparación entre V7 y V8 sobre un conjunto de test retenido de 13.452 filas, ambos a 4 bits (4 de diciembre de 2026). "Habla real" corresponde a uso en vivo retenido del asistente; "escrito" son casos de test generados.

| Metrica | V7 | V8 |
|---|---|---|
| Habla real: peticiones enviadas | 93,9% | 95,5% |
| Habla real: envíos a mitad de idea (menor es mejor) | 72,7% | 69,5% |
| Habla real: habla no dirigida al asistente enviada (menor es mejor) | 1,23% | 1,36% |
| Escrito: peticiones enviadas | 91,0% | 95,9% |
| Escrito: envíos a mitad de idea (menor es mejor) | 3,4% | 6,7% |
| Escrito: habla no dirigida al asistente enviada (menor es mejor) | 0,64% | 1,41% |

Los intervalos de confianza al 95% de los cambios en habla real son: peticiones enviadas +1,6 puntos (0 a +3,3), envíos a mitad de idea -3,2 (-7,5 a +0,4) y envíos no dirigidos al asistente +0,13 (-0,14 a +0,44). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1,4 GB en cuantización de 4 bits (MLX), por lo que la inferencia cabe holgadamente en GPUs de consumo con 8 GB o más de memoria unificada o VRAM.
- Entrenado y ejecutado con MLX, lo que lo hace adecuado para Macs con Apple Silicon; el autor lo entrenó en un MacBook con M5 Max.
- El script de inferencia `heimdall_d1_mlx.py` requiere `torch` y `transformers` en CPU para construir el prompt con el código de d1-2B, además de `mlx>=0.32.4`, `numpy`, `huggingface_hub` y `tokenizers`.
- El asistente Heimdall carga la carpeta `int4/` con su propio motor MLX en Rust.
- Opciones de despliegue: MLX (librería oficial del repositorio) y el motor Rust de Heimdall. No se documentan soportes para vLLM, llama.cpp, Ollama o TGI.
- No se publican datos de latencia ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de detección de destinatario o *turn-taking* en la documentación proporcionada. La comparación más directa disponible es con su versión anterior, V7, cuyos resultados se recogen en la tabla de benchmarks. Frente al modelo base LiquidAI/d1-2B, Heimdall D1 V8 es un ajuste fino especializado en clasificación de turnos y no un modelo generativo de propósito general.

| Modelo | Parametros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| Heimdall D1 V8 | ~2B | No disponible | Clasificación de destinatario (3 clases) | LFM Open License v1.0 |
| Heimdall D1 V7 | ~2B | No disponible | Clasificación de destinatario (3 clases) | LFM Open License v1.0 |
| LiquidAI/d1-2B | ~2B | No disponible | Modelo base LFM | LFM Open License v1.0 |

## Limitaciones y advertencias

- Modelo de nicho: solo realiza clasificación de destinatario y turnos; no genera texto libre, código ni razonamiento general.
- Entrenado sobre una pregunta fija con nombres por defecto ("Toby" y "Heimdall"); es necesario adaptar la primera línea del estado con los nombres propios.
- En habla real, el 69,5% de los envíos se producen mientras el hablante aún está a mitad de idea, lo que puede provocar interrupciones prematuras.
- V8 envía algo más de habla no dirigida al asistente que V7 (1,36% frente a 1,23% en habla real; 1,41% frente a 0,64% en escrito), un compromiso asumido por el autor.
- No procesa audio directamente: depende de un sistema de reconocimiento de voz previo, cuyos errores se propagan a la clasificación.
- No se publican los datos de entrenamiento, lo que limita la auditoría de sesgos; no se documentan sesgos conocidos.
- Licencia LFM Open License v1.0: el uso comercial solo se permite por debajo del límite de ingresos que fija la licencia, y exige conservar la licencia y la atribución en cualquier copia.
- Formato exclusivamente MLX (4 bits); no hay pesos en safetensors completos, GGUF ni otras precisiones en el repositorio.
- La longitud de contexto no está documentada, lo que dificulta planificar conversaciones muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Toby-NoSkillSon/heimdall-d1-v8
- Versión anterior V7: https://huggingface.co/Toby-NoSkillSon/heimdall-d1-v7
- Versión anterior V6: https://huggingface.co/Toby-NoSkillSon/heimdall-d1-v6
- Modelo base LiquidAI/d1-2B: https://huggingface.co/LiquidAI/d1-2B
- Licencia LFM Open License v1.0: https://huggingface.co/Toby-NoSkillSon/heimdall-d1-v8/blob/main/LICENSE
- Atribuciones de datos (NOTICE): https://huggingface.co/Toby-NoSkillSon/heimdall-d1-v8/blob/main/NOTICE

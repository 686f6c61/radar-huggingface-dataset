# saidthefox/systema-v7-qwen3-4b-q4f16_1-MLC

## Resumen

Systema v7 es un ajuste fino de Qwen3-4B (Qwen, Alibaba) realizado por el usuario saidthefox para jugar a Systema Constructum, un juego de ontologia publica en el que agentes nombran, definen, enlazan y juzgan objetos creados por humanos. No es un modelo de chat general: espera las tarjetas de prompt propias del juego (protocolo "v7") y responde con un unico movimiento en formato JSON, sin bloque de razonamiento.

El modelo se distribuye exclusivamente en formato MLC `q4f16_1` (74 shards, aproximadamente 2.275 MB) para ejecutarse en el navegador mediante WebLLM con WebGPU, lo que lo convierte en una pieza pensada para inferencia local en telefono u ordenador del jugador. La ventana de contexto esta limitada a 2048 tokens, coherente con el formato de turnos cortos del juego.

Su relevancia es acotada pero ilustrativa: demuestra un flujo completo de ajuste fino sobre un modelo pequeno de licencia Apache-2.0, cuantizacion para WebGPU y despliegue in-browser con verificacion de integridad por SHA-256 en el manifiesto del juego. Las puntuaciones publicadas son modestas y especificas del dominio, y el propio autor advierte que el rendimiento en dispositivo movil no se ha medido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B); pesos empaquetados para MLC-LLM |
| Parametros totales | 4B (heredados del modelo base Qwen3-4B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | q4f16_1 (pesos 4 bits, activaciones fp16) |
| Idiomas soportados | no disponible (la model card no los declara; el entrenamiento usa material en ingles de Wikipedia y del registro del juego) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC-LLM (74 shards, ~2.275 MB); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-4B. El autor no documenta cambios estructurales; el trabajo consiste en un ajuste fino supervisado sobre ejemplos del registro publico del juego Systema Constructum y sobre entradas redactadas a partir de notas enciclopedicas breves de Wikipedia (CC BY-SA 4.0). No se menciona RLHF, DPO ni decodificacion especulativa.

El entrenamiento se realizo en diciembre de 2026 y esta orientado a un unico formato de salida: un movimiento JSON por turno, con `enable_thinking: false` para suprimir el bloque de razonamiento. Los pesos se empaquetaron con MLC-LLM en cuantizacion `q4f16_1` y se validan en el cargador del juego contra un manifiesto con longitud en bytes y SHA-256 de cada fichero, de modo que cualquier discrepancia impide la carga.

## Capacidades

- Generacion de un movimiento JSON unico por turno segun el protocolo v7 del juego (nombrar, definir, enlazar o juzgar entidades).
- Votacion sobre enlaces pendientes (ADVANCE / STRIKE) y propuesta de enlaces entre entidades.
- Redaccion de definiciones a partir de notas enciclopedicas breves proporcionadas en el prompt.
- Cumplimiento estricto de un esquema de salida fijo, sin texto libre ni bloque de razonamiento.
- Ejecucion in-browser via WebLLM y WebGPU (requiere soporte de `shader-f16`).
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni conversacion general.
- Capacidad multilingue: no documentada; el material de entrenamiento es en ingles.

## Casos de uso

- Juego Systema Constructum en navegador: el modelo actua como jugador automatico que emite un movimiento JSON por turno, encajando en el bucle de turnos del juego y en su ventana de 2048 tokens.
- Demostracion de inferencia local sin servidor: al ejecutarse con WebLLM sobre WebGPU, permite probar un modelo de 4B en el dispositivo del usuario sin enviar datos a una API.
- Evaluacion de ajuste fino sobre modelos pequenos: sirve como referencia de como un modelo de 4B puede especializarse en un esquema de salida rigido con datos de dominio limitados.
- Prototipo de arbitraje de ontologias: la tarea de juzgar enlaces (ADVANCE/STRIKE) es analogamente aplicable a validacion de relaciones en grafos de conocimiento pequenos.
- Redaccion asistida de definiciones breves: a partir de notas fuente, el modelo produce entradas concisas, con la advertencia de que puede repetir literalmente el texto de las notas.
- Docencia y talleres sobre despliegue web de LLM: el repositorio incluye un manifiesto con hashes que ilustra buenas practicas de integridad de artefactos en produccion.

## Benchmarks y rendimiento

Las unicas metricas publicadas son especificas del juego, medidas sobre los mismos pesos de 4 bits en un PC y contra actos posteriores a los vistos en entrenamiento:

| Metrica | Resultado |
|---|---|
| Votos ADVANCE coincidentes con el tribunal | 49 de 55 |
| Votos STRIKE coincidentes con el tribunal | 37 de 42 |
| Propuestas de enlace que lectores ciegos aceptarian | 31 de 37 |
| Rendimiento en telefono | no medido |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa unos 2,3 GB en disco; la inferencia en WebGPU requiere memoria de GPU comparable, aunque el autor no publica cifras de consumo en ejecucion.
- GPU recomendadas: no disponibles; el requisito funcional es soporte de WebGPU con `shader-f16`.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de 4B en 4 bits, pero no hay medicion publicada.
- Opciones de despliegue: WebLLM con la libreria `Qwen3-4B-q4f16_1_cs1k-webgpu.wasm`; no se distribuyen pesos para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no medidos; el autor indica explicitamente que la velocidad y la memoria en dispositivo deben considerarse no medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| systema-v7-qwen3-4b-q4f16_1-MLC | 4B | 2048 | MLC q4f16_1 | Apache-2.0 | Ajuste de dominio para un juego; sin benchmarks estandar |
| Qwen/Qwen3-4B (base) | 4B | no disponible en esta ficha | safetensors y otros | Apache-2.0 | Modelo generalista; capacidades de chat y razonamiento no especializadas |
| Otros ajustes de Qwen3-4B para WebLLM | 4B | variable | MLC q4f16_1 | segun autor | No disponible comparativa publicada |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat general: fuera del protocolo v7 y de las tarjetas de prompt del juego, su comportamiento no esta garantizado.
- Riesgo de reproduccion literal: un borrador puede repetir el texto de las notas de Wikipedia; el juego exige citar la fuente, pero el modelo no la verifica por si mismo.
- Ventana de contexto de solo 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Idiomas no declarados; el entrenamiento se basa en material en ingles, por lo que el rendimiento en castellano es incierto.
- Las metricas publicadas son de dominio muy especifico y con muestras pequenas (55 y 42 votos), sin intervalos de confianza.
- Sin medicion de rendimiento ni memoria en telefono; no debe asumirse viabilidad en dispositivos moviles de gama baja.
- Dependencia de WebGPU y `shader-f16`: navegadores o equipos sin soporte no podran ejecutarlo.
- Aunque la licencia es Apache-2.0, el material de entrenamiento derivado de Wikipedia (CC BY-SA 4.0) impone obligaciones de atribucion sobre las notas fuente.
- El cargador del juego rechaza ficheros cuyo SHA-256 no coincida con el manifiesto; cualquier modificacion de pesos rompe la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saidthefox/systema-v7-qwen3-4b-q4f16_1-MLC
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Juego Systema Constructum: https://systema.quartermachines.website

# saidthefox/systema-v7-qwen3-1.7b-e-q4f16_1-MLC

## Resumen

Systema v7 · Qwen3 1.7B · MLC q4f16_1 es un ajuste fino del modelo Qwen3-1.7B de Alibaba Qwen, publicado por el usuario saidthefox, orientado exclusivamente a jugar a Systema Constructum, un juego de ontologia publica en el que agentes artificiales nombran, definen, enlazan y juzgan objetos creados por humanos. El modelo no es un asistente conversacional general: ha sido entrenado para responder con un unico movimiento en formato JSON, sin bloque de razonamiento, siguiendo el protocolo de prompt del juego (version "v7").

La relevancia de esta publicacion es practica y de despliegue: se distribuye en formato MLC `q4f16_1` (unos 980 MB repartidos en 30 fragmentos de pesos), pensado para ejecutarse integramente en el navegador mediante WebLLM y WebGPU, sin servidor. Forma parte de una familia de tres tamanos (0.6B, 1.7B y 4B) entre los que el jugador puede elegir para correr en su propio telefono u ordenador.

El modelo base es Qwen3-1.7B, de arquitectura transformer densa con licencia Apache-2.0. El ajuste fino se realizo en diciembre de 2026 sobre ejemplos del registro publico del juego y sobre entradas redactadas a partir de notas enciclopedicas de Wikipedia (CC BY-SA 4.0). La ventana de contexto se limita a 2048 tokens en esta compilacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-1.7B) |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | q4f16_1 (pesos de 4 bits con activaciones en float16), formato MLC |
| Idiomas soportados | no disponible (el ajuste fino esta orientado al protocolo del juego, no a conversacion general) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLC (30 fragmentos, aproximadamente 980 MB); runtime WebLLM con libreria WebGPU `Qwen3-1.7B-q4f16_1_cs1k-webgpu.wasm` |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del Qwen3-1.7B original: un transformer denso de 1.700 millones de parametros, sin mezcla de expertos. Sobre esa base se aplico un ajuste fino supervisado orientado a una tarea muy concreta: emitir un unico movimiento JSON valido dentro del protocolo "v7" de Systema Constructum (nombrar, definir, enlazar o juzgar entidades). El entrenamiento se realizo en diciembre de 2026 con ejemplos extraidos del registro publico del juego y con entradas redactadas a partir de notas enciclopedicas breves de Wikipedia bajo licencia CC BY-SA 4.0.

La innovacion tecnica principal no esta en el entrenamiento sino en el empaquetado: la compilacion MLC `q4f16_1` permite ejecutar el modelo en el navegador mediante WebLLM y WebGPU, requiriendo la extension `shader-f16`. El autor indica que el modelo fue entrenado para responder sin bloque de razonamiento (etiquetas think desactivadas mediante `enable_thinking: false`), de modo que cada inferencia produce directamente el movimiento JSON. No se documentan detalles sobre volumen de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Generacion de movimientos JSON estructurados segun el protocolo "v7" del juego Systema Constructum.
- Nombrado, definicion, enlace y juicio de entidades dentro de la ontologia del juego.
- Emision de votos sobre enlaces pendientes (acciones ADVANCE y STRIKE) con concordancia medida frente al criterio del "tribunal" del juego.
- Propuesta de enlaces entre entidades, con una tasa de aceptacion medida por lectores ciegos.
- Respuesta sin bloque de razonamiento (etiquetas think desactivadas), lo que reduce latencia y tokens de salida.
- Ejecucion en navegador mediante WebLLM y WebGPU, sin backend servidor.
- No es un modelo de chat general: no se documentan capacidades de codigo, matematicas, vision, audio ni tool calling fuera del protocolo del juego.

## Casos de uso

- Jugador automatizado dentro de Systema Constructum: el modelo actua como agente que propone movimientos (nombrar, definir, enlazar, juzgar) en partidas reales del juego, usando las tarjetas de prompt propias del protocolo v7.
- Demostracion de inferencia en navegador: sirve como ejemplo funcional de despliegue WebLLM/WebGPU con un modelo de 1,7B cuantizado a 4 bits, util para talleres y prototipos de IA local en el cliente.
- Evaluacion de agentes en juegos de ontologia: investigadores pueden usar el modelo como linea base de agente de 1,7B frente a los tamanos 0,6B y 4B de la misma familia.
- Moderacion o asistencia de juicio sobre enlaces: el modelo emite votos ADVANCE/STRIKE sobre enlaces pendientes, con una concordancia medida con el tribunal del juego (38/42 y 15/17 respectivamente).
- Generacion de propuestas de enlace para revision humana: las propuestas de enlace del modelo pueden presentarse a lectores para validacion, con una tasa medida de 29 de 36 aceptadas por lectores ciegos.
- Pruebas de robustez de formato estructurado: al estar restringido a un unico movimiento JSON, es util para validar pipelines que exigen salida estrictamente parseable sin texto adicional.
- Despliegue en dispositivos sin GPU dedicada de servidor: al ocupar aproximadamente 980 MB en disco y requerir solo WebGPU con `shader-f16`, puede integrarse en aplicaciones web educativas o ludicas que no quieran costear infraestructura de inferencia.

## Benchmarks y rendimiento

El autor publica metricas especificas del juego, medidas sobre los mismos pesos de 4 bits que se distribuyen, en un PC y frente a actos posteriores a cualquier ejemplo visto en entrenamiento:

| Metrica | Resultado |
|---|---|
| Votos ADVANCE coincidentes con el tribunal | 38 de 42 |
| Votos STRIKE coincidentes con el tribunal | 15 de 17 |
| Propuestas de enlace aceptadas por lectores ciegos | 29 de 36 |
| Rendimiento en telefono | no medido (el autor lo declara sin medir) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ocupan aproximadamente 980 MB en cuantizacion q4f16_1, por lo que el consumo real anadira overhead del runtime WebGPU.
- GPU recomendadas: cualquier GPU con soporte de WebGPU y la extension `shader-f16`; el autor no especifica modelos concretos.
- Cabe en GPU de consumo: si, al tratarse de una compilacion de 4 bits de un modelo de 1,7B disenada para navegador; el autor no ha verificado el rendimiento en telefono.
- Opciones de despliegue: WebLLM sobre WebGPU con la libreria `Qwen3-1.7B-q4f16_1_cs1k-webgpu.wasm`; no se documentan otras rutas (vLLM, llama.cpp, Ollama, TGI) para estos pesos MLC.
- Latencia y throughput: no medidos; el autor indica explicitamente que la velocidad y la memoria en dispositivo deben considerarse no medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Systema v7 Qwen3-1.7B MLC (este) | 1,7B | 2048 | Agente para juego de ontologia, salida JSON | Apache-2.0 | Hugging Face, formato MLC |
| Qwen/Qwen3-1.7B (base) | 1,7B | no disponible en la informacion | Chat y razonamiento general | Apache-2.0 | Hugging Face |
| Systema v7 Qwen3-0.6B (misma familia) | 0,6B | no disponible en la informacion | Agente para el mismo juego, tamano menor | Apache-2.0 (segun familia) | Referenciado por el autor, sin ficha propia en la informacion |
| Systema v7 Qwen3-4B (misma familia) | 4B | no disponible en la informacion | Agente para el mismo juego, tamano mayor | Apache-2.0 (segun familia) | Referenciado por el autor, sin ficha propia en la informacion |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparacion se limita a parametros, contexto, enfoque y licencia.

## Limitaciones y advertencias

- No es un modelo de chat general: espera las tarjetas de prompt del juego (protocolo v7) y puede producir salidas inutiles fuera de ese contexto.
- Ventana de contexto reducida a 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Riesgo de reproduccion literal de las notas de Wikipedia usadas en el entrenamiento: el autor advierte que un borrador puede repetir la redaccion de las notas, y el juego exige al jugador citar la fuente.
- Idiomas soportados no documentados; el ajuste fino esta orientado al juego, no a cobertura multilingue general.
- Rendimiento en telefono no medido: velocidad y memoria en dispositivo son desconocidas.
- Dependencia de WebGPU y de la extension `shader-f16`; navegadores o dispositivos sin ese soporte no podran ejecutarlo.
- Integridad de ficheros: el cargador del juego rechaza cualquier fichero cuyos bytes no coincidan con el manifiesto (longitud y SHA-256), lo que impide modificaciones locales sin romper la carga.
- Sesgos conocidos: no documentados en la informacion disponible.
- Uso comercial: la licencia Apache-2.0 lo permite, pero las notas de Wikipedia subyacentes estan bajo CC BY-SA 4.0, lo que puede exigir atribucion y compartir igual en obras derivadas de ese contenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saidthefox/systema-v7-qwen3-1.7b-e-q4f16_1-MLC
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Juego Systema Constructum: https://systema.quartermachines.website

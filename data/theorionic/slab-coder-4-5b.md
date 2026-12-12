# theorionic/slab-coder-4.5b

## Resumen

slab-coder-4.5b es un modelo de lenguaje preentrenado para generacion y completado de codigo desarrollado por TheOrionic, un laboratorio de investigacion que lo publica como modelo de investigacion y no como producto. Su rasgo distintivo es la sustitucion del bloque feed-forward en dos de sus capas por una memoria entrenada: un router selecciona 4 slabs (tablas de 4.096 filas de claves y valores) por token y el token atiende sobre esas filas. Esa memoria no almacena texto, sus filas son parametros aprendidos.

El modelo combina un backbone transformer compacto de 0,93B parametros con 3,62B parametros de memoria, hasta un total de 4,5B. Tiene 24 capas y anchura 1.792 con 14 cabezas, 8 capas de memoria y 3.072 slabs en total. Se entreno sobre 419B tokens con una ventana de contexto de 4.096 tokens.

Es relevante ahora por dos motivos: propone una alternativa arquitectonica al MoE clasico para escalar capacidad sin escalar computo por token de la misma forma, y demuestra inferencia en CPU con 8 GB de RAM y sin GPU mediante su propio motor, mpengine, escrito en Rust. No es un modelo de Transformers ni funciona con las herramientas habituales del ecosistema; requiere mpengine y pesos en formato msgpack de Flax. No es un modelo de chat: completa texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con backbone compacto y memoria entrenada (slab memory) en 2 capas; router top-4 sobre slabs de 4.096 filas clave-valor |
| Parametros totales | 4,5B (0,93B backbone + 3,62B memoria) |
| Parametros activos | no disponible (router selecciona 4 slabs por token; el autor no publica el computo activo) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | int8 (q8) documentado en mpengine; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (principal); datos de entrenamiento incluyen un 2% de hindi |
| Licencia | Apache 2.0 |
| Formato de pesos | msgpack (parametros Flax); tokenizer en tokenizer.json; config en model.config.json |

## Arquitectura y entrenamiento

La arquitectura mantiene un backbone transformer de 24 capas y anchura 1.792 con 14 cabezas de atencion. En dos capas, el bloque feed-forward se reemplaza por una memoria compuesta por slabs: tablas de 4.096 filas de claves y valores entrenadas. Para cada token, un router elige 4 slabs y el token atiende sobre sus filas. En total hay 8 capas de memoria y 3.072 slabs. La memoria no contiene texto recuperable, sus filas son parametros, lo que la distingue de enfoques de retrieval o memoria externa.

El entrenamiento uso 419B tokens con una composicion aproximada del 68% codigo, 20% ingles, 10% matematicas y 2% hindi, extraidos de datasets publicos. Se filtraron documentos que declaran una identidad de modelo y documentos solapados con benchmarks conocidos de codigo y matematicas. El autor indica una unica ejecucion de entrenamiento con una sola semilla. No se documenta RLHF, DPO ni ninguna fase de ajuste posterior; es un modelo estrictamente preentrenado. El calculo se realizo con Cloud TPUs de Google a traves del programa TPU Research Cloud.

## Capacidades

- Completado de texto y codigo en modo greedy o con temperatura; no es un modelo conversacional.
- Generacion de codigo en Python y otros lenguajes presentes en los datos de entrenamiento, verificado por el autor con una completion correcta de Python.
- Razonamiento basico de matematicas, con un 10% de matematicas en el corpus de entrenamiento.
- Comprension y generacion en ingles; presencia residual de hindi por el 2% del corpus.
- Inferencia en CPU sin GPU mediante mpengine, con conversion a int8.
- Lectura parcial de slabs (`--slab-rows 32`) para reducir memoria, aunque el modelo no fue entrenado para ello y la perdida resultante no se ha medido.
- No dispone de soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Autocompletado de codigo en editores: el modelo completa a partir de un prefijo como `def fibonacci(n):` con 4.096 tokens de contexto, adecuado para completar funciones y bloques dentro de un fichero.
- Generacion de codigo en entornos con recursos limitados: al ejecutarse en CPU con 8 GB de RAM y sin GPU, sirve para prototipos en portatiles o servidores sin acelerador.
- Investigacion sobre arquitecturas de memoria: sirve como banco de pruebas para estudiar el enrutado top-4 sobre slabs y comparar con MoE clasico, dado que el autor publica pesos y configuracion.
- Generacion de tests unitarios a partir de firmas de funciones, aprovechando el sesgo hacia codigo del corpus (68%).
- Traduccion de fragmentos de codigo entre lenguajes presentes en los datos, en tareas de una sola pasada sin dialogo.
- Experimentos de destilacion o fine-tuning sobre una base con licencia Apache 2.0 y pesos abiertos, util para laboratorios que quieran adaptar un modelo pequeno a un dominio concreto.
- Evaluacion de motores de inferencia alternativos: mpengine permite medir throughput en CPU y comparar con llama.cpp u otros motores en tareas de completado.

## Benchmarks y rendimiento

Resultados publicados por el autor con su propio harness, decodificacion greedy y primer intento:

| Modelo | HumanEval | MBPP |
|---|---|---|
| slab-coder-4.5b | 30,5 | 36,8 |
| Qwen2.5-Coder-1.5B base (aprox. 13 veces mas tokens de entrenamiento) | 39,6 | 53,0 |

Perdida en held-out: 1,333 (entropia cruzada, nats por token). El autor no publica resultados de MMLU, GSM8K ni otros benchmarks. En la prueba de inferencia en CPU documentada, con 8 GB de RAM, sin GPU y cuantizacion int8 (8,3 GB escritos), la velocidad fue de aproximadamente 1 token/s en un test sin optimizar.

## Requisitos de hardware

- VRAM estimada: no disponible como requisito de GPU; el autor documenta ejecucion en CPU con 8 GB de RAM tras conversion a int8 (8,3 GB en disco).
- GPU recomendadas: no disponibles; el autor no publica requisitos de GPU ni resultados en aceleradores.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 u otras; el camino soportado es CPU.
- Despliegue: exclusivamente mediante mpengine (Rust, compilado con `cargo build --release`); no compatible con vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de Transformers.
- Latencia y throughput: aproximadamente 1 token/s en CPU sin optimizar, segun el autor; sin datos para GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| slab-coder-4.5b | 4,5B (0,93B backbone + 3,62B memoria) | 4.096 | 30,5 | 36,8 | Apache 2.0 | Pesos en HF, motor mpengine |
| Qwen2.5-Coder-1.5B base | 1,5B | 32.768 | 39,6 | 53,0 | Apache 2.0 | Pesos en HF, ecosistema Transformers |
| Alternativas de 4-7B para codigo | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con Qwen2.5-Coder-1.5B base es la unica publicada por el autor; conviene interpretarla con cautela porque el harness es propio y el modelo de referencia usa aproximadamente 13 veces mas tokens de entrenamiento. No se dispone de comparaciones con modelos de tamano equivalente.

## Limitaciones y advertencias

- Modelo de investigacion con una sola ejecucion de entrenamiento y una sola semilla; los conjuntos de test son pequenos y los resultados tienen alta varianza.
- Sin entrenamiento ni evaluacion de seguridad: las salidas pueden ser incorrectas, inseguras u ofensivas.
- Riesgo de alucinacion en codigo: puede generar APIs inexistentes o fragmentos sintacticamente validos pero incorrectos; requiere validacion y tests.
- No es un modelo de chat; usarlo en un pipeline conversacional produce resultados pobres sin ajuste previo.
- Contexto limitado a 4.096 tokens, insuficiente para repositorios grandes o conversaciones largas.
- Cobertura idiomatica casi exclusivamente en ingles; el castellano no esta representado en el corpus.
- La lectura parcial de slabs (`--slab-rows 32`) no fue entrenada y su perdida no se ha medido; puede degradar la calidad de forma impredecible.
- Dependencia de un motor propio (mpengine) sin integracion con el ecosistema Transformers, lo que complica el despliegue en produccion.
- Los datos de entrenamiento provienen de datasets publicos; el autor recomienda verificar que sus terminos encajen con el uso previsto, aunque la licencia del modelo sea Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/theorionic/slab-coder-4.5b
- Motor de inferencia mpengine: https://github.com/theorionic/mpengine

# Xylolabs/gpt-oss-20b-tt-model

## Resumen

Xylolabs/gpt-oss-20b-tt-model es un bundle de despliegue que empaqueta el modelo openai/gpt-oss-20b para ejecutarse sobre aceleradores Tenstorrent Blackhole. No se trata de un modelo nuevo ni de un fine-tune con pesos propios: el repositorio contiene los scripts, kernels y configuracion necesarios para servir el modelo base de OpenAI en hardware Tenstorrent, con los pesos cargados directamente desde el repositorio Xylolabs/gpt-oss-20b-Tenstorrent-Tensix. El modelo base es un transformer de tipo mezcla de expertos (MoE) de 20 mil millones de parametros desarrollado por OpenAI bajo licencia Apache 2.0.

La relevancia de este bundle es que demuestra la portabilidad del modelo gpt-oss-20b a hardware no convencional (aceleradores de inferencia de Tenstorrent, no GPU NVIDIA), exponiendolo mediante un servidor HTTP compatible con la API de OpenAI. Esto permite integrar el modelo en stacks existentes sin cambiar el cliente, y ofrece una alternativa de despliegue de bajo consumo energetico: el perfil de un chip reporta 59,5 W y 0,470 J/token en decodificacion.

El repositorio esta pensado para entornos Linux x86_64 con al menos un chip Blackhole (P150) o dos chips (P300 en TP2). La implementacion usa ttnn 0.83.0, tensix-runner y tensix-kernels, y esta orientada a inferencia de un solo usuario (max_num_seqs: 1), con contexto por defecto de 4.352 tokens. Es una pieza de infraestructura para quien quiera evaluar o desplegar gpt-oss-20b en hardware Tenstorrent, no una variante del modelo con capacidades distintas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer (modelo base openai/gpt-oss-20b); bundle de despliegue para Tenstorrent Blackhole |
| Parametros totales | 20 mil millones (modelo base) |
| Parametros activos | no disponible en la informacion proporcionada |
| Longitud de contexto | 4.352 tokens (perfil por defecto p150); longitud nativa del modelo base no disponible |
| Tipos de cuantizacion | bfp4-packed (perfil por defecto) y bfp8-packed (perfil alternativo en p300) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | pesos cargados desde Xylolabs/gpt-oss-20b-Tenstorrent-Tensix (revision 6d2411575a78); no se almacenan copias en este repo |

## Arquitectura y entrenamiento

El modelo base openai/gpt-oss-20b es un transformer con arquitectura de mezcla de expertos (MoE) de 20 mil millones de parametros totales. Este repositorio no entrena ni modifica el modelo: su aportacion es el stack de ejecucion. Concretamente, integra tensix-runner y tensix-kernels sobre ttnn 0.83.0 para ejecutar el modelo en chips Tenstorrent Blackhole, con un servidor HTTP compatible con la API de OpenAI por delante. Los pesos se descargan desde el repositorio Xylolabs/gpt-oss-20b-Tenstorrent-Tensix, que conserva la licencia upstream Apache 2.0.

La innovacion tecnica del bundle esta en el empaquetado de pesos y la gestion de memoria: usa cuantizacion bfp4-packed por defecto (con bfp8-packed como alternativa en el perfil de dos chips) y construye caches locales de MoE en el primer arranque. La decodificacion es greedy sobre dispositivo para salida determinista, y los parametros de sampling distintos de stop y max_tokens caen a greedy. El bundle incluye un instalador que provisiona SFPI 7.96.0 dentro del entorno virtual si la toolchain del host difiere. No se proporcionan datos sobre el dataset de entrenamiento ni sobre fases de RLHF/DPO, ya que corresponden al modelo base y no se detallan en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base openai/gpt-oss-20b, servido mediante API compatible con OpenAI.
- Soporte de tool calling: el quickstart incluye el comando `tt-model check --tools`, lo que confirma soporte de function calling en el servidor.
- Servicio HTTP compatible con OpenAI: permite integrar el modelo en clientes y pipelines existentes que hablen el protocolo de OpenAI.
- Despliegue en hardware Tenstorrent: ejecucion en un chip Blackhole P150 o en dos chips P300 en paralelo de tensor (TP2).
- Decodificacion determinista: modo greedy en dispositivo para reproducibilidad.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada (la model card no lo menciona).

## Casos de uso

- Evaluacion de hardware Tenstorrent: desplegar gpt-oss-20b en un chip Blackhole P150 para medir latencia, throughput y consumo energetico reales antes de comprometer una flota de aceleradores. El bundle ya incluye los comandos de arranque y comprobacion.
- Servicio de inferencia interno con API OpenAI: montar un endpoint compatible con OpenAI para equipos que ya usan ese protocolo, sin reescribir clientes. Adecuado para cargas de un solo usuario o baja concurrencia, dado el limite max_num_seqs: 1.
- Prototipado de agentes con tool calling: usar `tt-model check --tools` y el endpoint para validar flujos de function calling en un entorno de bajo consumo energetico (59,5 W en el perfil p150).
- Despliegue en entornos con restricciones energeticas: el perfil de un chip reporta 0,470 J/token, lo que resulta atractivo para inferencia en ubicaciones con presupuesto termico o electrico limitado.
- Investigacion en portabilidad de modelos: comparar el rendimiento de gpt-oss-20b en bfp4 frente a bfp8 (151,60 vs 125,66 tok/s en p300) para estudiar el compromiso entre precision y velocidad en aceleradores dedicados.
- Pruebas de integracion continua de servidores de inferencia: el ciclo `tt-model pull`, `serve`, `check` y `stop` permite automatizar pruebas de humo del endpoint en pipelines de CI sobre hardware real.
- Generacion de texto por lotes de baja concurrencia: tareas de resumen o redaccion donde el encolado secuencial de peticiones es aceptable y se prioriza el consumo energetico sobre el throughput agregado.

## Benchmarks y rendimiento

| Perfil | ISL | OSL | Usuarios | TTFT (ms) | Prefill (tok/s) | Decode (tok/s/u) | Potencia (W) | Energia (J/tok) | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 709,4 | 721,8 | 123,38 | 59,5 | 0,470 | 1 chip, bfp4-packed (tg512 steady: 126,55; d4096: 118,86) |
| p300 | 512 | 128 | 1 | 445,4 | 1.149,7 | 151,60 | 110,2 | 0,705 | 2 chips TP2, bfp4-packed (tg512 steady: 156,27; d4096: 144,76) |
| p300 | 512 | 128 | 1 | 480,5 | 1.065,6 | 125,66 | 105,1 | 0,860 | 2 chips TP2, bfp8-packed (d4096: 115,11) |

Medido en hardware Blackhole p300c (TT-QuietBox 2, TDP de 125 W por chip de serie), batch 1, decodificacion trazada simple (MTP desactivado), ttnn 0.83.0 de serie y telemetria de potencia hwmon a 4 Hz. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son de rendimiento de inferencia, no de exactitud.

## Requisitos de hardware

- Acelerador: al menos un chip Tenstorrent Blackhole P150; dos chips en placa P300 para el perfil TP2 (`-- --chips 2`).
- Sistema operativo: Linux x86_64.
- Driver: TT-KMD >= 2.11; SFPI 7.96.0 se provisiona automaticamente durante la instalacion si la toolchain del host difiere.
- Memoria: no se especifica VRAM ni capacidad de memoria del chip en la informacion disponible; el contexto por defecto es de 4.352 tokens.
- Consumo: 59,5 W en perfil p150 de un chip y 110,2 W en p300 de dos chips (bfp4), segun las mediciones reportadas.
- Despliegue: mediante la herramienta `tt-model` (tt-model-manager), con comandos `pull`, `serve`, `check` y `stop`; servidor HTTP compatible con OpenAI en el puerto indicado (ejemplo: 20000).
- Throughput: 123,38 tok/s por usuario en p150 y 151,60 tok/s por usuario en p300 (bfp4); TTFT de 709,4 ms y 445,4 ms respectivamente.
- No cabe en GPU de consumo: el bundle esta atado a hardware Tenstorrent Blackhole, no a CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gpt-oss-20b-tt-model (este) | 20B (MoE, modelo base) | 4.352 tokens (perfil por defecto) | 123-151 tok/s por usuario segun perfil | apache-2.0 | Bundle para Tenstorrent Blackhole |
| openai/gpt-oss-20b (modelo base) | 20B (MoE) | no disponible en la informacion proporcionada | no disponible en la informacion proporcionada | apache-2.0 | Hugging Face, pesos originales |
| Xylolabs/gpt-oss-20b-Tenstorrent-Tensix | 20B (MoE, modelo base) | no disponible | no disponible | apache-2.0 | Pesos convertidos para Tenstorrent |

La comparativa se limita a las variantes del mismo modelo base porque la informacion proporcionada no incluye datos de modelos alternativos de la misma categoria. No se dispone de cifras de calidad comparables.

## Limitaciones y advertencias

- Servicio de un solo usuario: `max_num_seqs: 1`; las peticiones concurrentes se encolan secuencialmente, lo que limita el throughput agregado en produccion.
- Contexto reducido por defecto: 4.352 tokens en el perfil p150, muy por debajo de la ventana nativa del modelo base (no disponible en esta informacion).
- Sampling limitado: la decodificacion greedy en dispositivo hace que los parametros de sampling distintos de stop y max_tokens caigan a greedy, lo que reduce el control sobre la generacion.
- Arranque costoso: el primer lanzamiento construye caches locales de MoE y compila kernels TT-NN; las nuevas longitudes de prompt se compilan una vez en cache, lo que puede introducir latencia en el primer uso.
- Dependencia de hardware y driver: requiere Linux x86_64, al menos un chip Blackhole y TT-KMD >= 2.11; no es desplegable en GPU convencionales.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion proporcionada; se heredan los del modelo base openai/gpt-oss-20b.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los pesos convertidos en sus respectivos repositorios.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta; tratarlo como material de evaluacion, no como solucion endurecida para produccion.

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/gpt-oss-20b-tt-model
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Pesos para Tenstorrent: https://huggingface.co/Xylolabs/gpt-oss-20b-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/33fb2f45478940447d86a5ce7ddaa5bba17bba4f
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels/tree/6385cd04b0e6105575896bd787c81e85d2a00515
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager

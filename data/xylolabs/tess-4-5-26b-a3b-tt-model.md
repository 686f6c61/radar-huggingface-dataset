# Xylolabs/Tess-4.5-26B-A3B-tt-model

## Resumen

Tess-4.5-26B-A3B-tt-model es un paquete de despliegue publicado por Xylolabs que adapta el modelo de lenguaje Tess-4.5-26B-A3B (autor migtissera) para ejecutarse sobre hardware Tenstorrent Blackhole, en concreto en una unica chip P150. No se trata de un modelo nuevo entrenado desde cero, sino de un bundle de inferencia con pesos precompilados y scripts que permiten servir el modelo mediante un servidor HTTP compatible con la API de OpenAI, usando el stack `tensix-runner`, `tensix-kernels` y `ttnn==0.83.0`.

El modelo subyacente es un transformer de mezcla de expertos (MoE) con 26 000 millones de parametros totales y 3 000 millones activos por token, segun se desprende de la nomenclatura A3B. La relevancia de este bundle radica en que demuestra la ejecucion de un MoE de ese tamano en aceleradores Tenstorrent con cuantizacion bfp4, un nicho alternativo a las GPU convencionales.

Conviene advertir de entrada que el propio autor desaconseja servir este bundle en su estado actual: la version fijada de `tensix-runner` intercambia las matrices gate y up de cada experto, lo que provoca respuestas degeneradas que repiten una misma frase. El codigo fuente del runner ya contiene la correccion, pero las instrucciones de arranque no se publicaran hasta que un bundle corregido pase una prueba en chip.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (segun nomenclatura del modelo base; detalles no disponibles) |
| Parametros totales | 26B (segun nomenclatura "26B" del ID) |
| Parametros activos | 3B (segun nomenclatura "A3B" del ID) |
| Longitud de contexto | 1280 tokens (limite de `max_model_len` en el servidor del bundle) |
| Tipos de cuantizacion | bfp4 (Block Floating Point de 4 bits, formato nativo de Tenstorrent) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (scripts y manifiesto del bundle); pesos bajo licencia del modelo base (apache-2.0) |
| Formato de pesos | Pesos en directorio `bfp4/` (52,16 GB), cargados desde Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix (revision `2b944e84baa8`) |

## Arquitectura y entrenamiento

El modelo base, migtissera/Tess-4.5-26B-A3B, es un transformer de mezcla de expertos con 26B de parametros totales y 3B activos. La informacion disponible no detalla el numero de capas, el numero de expertos ni el regimen de entrenamiento. El bundle de Xylolabs menciona un grafo de decodificacion MoE de 40 capas con 4 bucles, lo que sugiere 40 capas en el modelo base, aunque no se especifica como se reparte esa estructura entre expertos y atencion.

El trabajo de Xylolabs se centra en la adaptacion al hardware: pesos cuantizados a bfp4, kernels TT-NN compilados para Blackhole, un buffer de traza en dispositivo de 256 MiB para el grafo de decodificacion MoE y un servidor HTTP compatible con OpenAI con `max_num_seqs = 1`. En el primer arranque se empaquetan caches locales de MoE y se compilan los kernels TT-NN por cada longitud de prompt. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto autoregresiva mediante servidor HTTP compatible con la API de OpenAI.
- Ejecucion de un modelo MoE de 26B con 3B activos por token sobre una unica chip Blackhole P150.
- Inferencia con cuantizacion bfp4 nativa de Tenstorrent.
- Servicio de peticiones individuales (`max_num_seqs = 1`) hasta 1280 tokens de longitud total.
- No se dispone de informacion sobre tool calling, uso de agentes, capacidades multilingues, vision ni modos de razonamiento extendido.
- El bundle no es funcional en su estado actual: las respuestas repiten una frase por el intercambio de las matrices gate y up en el runner fijado.

## Casos de uso

- Evaluacion de hardware Tenstorrent en laboratorio: el bundle permite medir rendimiento real de un MoE de 26B sobre una chip P150 sin escribir kernels propios, usando el servidor OpenAI-compatible.
- Pruebas de concepto de cuantizacion bfp4: util para comparar la calidad de las respuestas frente a pesos en precision reducida sobre GPU, una vez corregido el runner.
- Benchmarking energetico: al estar medido en QuietBox 2 con 180 W TDP, sirve para estimar consumo por token (8,694 J/tok medidos) en escenarios de investigacion de eficiencia energetica.
- Investigacion de alternativas a GPU en inferencia: permite estudiar el comportamiento de un MoE con 3B activos en un acelerador no convencional, apropiado por su bajo consumo y su API estandar.
- Integracion en pipelines de pruebas internas: el servidor HTTP compatible con OpenAI facilita enchufar el modelo a clientes existentes sin cambios de codigo, aunque con una sola peticion simultanea.
- Validacion de compilacion de grafos MoE: el bundle documenta la compilacion de kernels TT-NN por longitud de prompt, util para equipos que desarrollan su propio stack sobre ttnn.
- No es adecuado para produccion en su estado actual por el fallo conocido de las matrices de expertos.

## Benchmarks y rendimiento

El bundle publica una medicion de rendimiento sobre QuietBox 2 (4x Blackhole `p300c`, 180 W TDP, `ttnn==0.83.0`):

| Perfil | ISL | OSL | Usuarios | TTFT | pp | tg | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 121904.8 | 4.2 | 4.83 | 43.1 | 8.694 | 1 chip, bfp4 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix para divergencia KL y precision de answer-check.

## Requisitos de hardware

- Hardware objetivo: una chip Tenstorrent Blackhole P150; las mediciones se realizaron en QuietBox 2 con 4x Blackhole p300c y 180 W TDP.
- Pesos: 52,16 GB en formato bfp4, cargados en dispositivo.
- Memoria adicional: buffer de traza en dispositivo de 256 MiB para el grafo de decodificacion MoE de 40 capas x 4 bucles.
- Limitaciones de memoria: `max_model_len = 1280` y `max_num_seqs = 1` por las restricciones del grafo compilado.
- No es ejecutable en GPU consumer (RTX 4090, etc.) con este bundle: los pesos estan en bfp4 y los kernels son TT-NN para Tenstorrent.
- Despliegue: servidor HTTP compatible con OpenAI mediante `tensix-runner` y `tensix-kernels`, con stack `ttnn==0.83.0`; no se indica soporte de vLLM pese a la etiqueta, ni de llama.cpp, Ollama o TGI.
- Latencia y throughput medidos (1 usuario, ISL 512, OSL 128): TTFT de 121 904,8, pp de 4,2, tg de 4,83 y 8,694 J/tok.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Tess-4.5-26B-A3B-tt-model | 26B totales, 3B activos | 1280 en este bundle | Apache-2.0 | Hugging Face, no servir en estado actual |
| migtissera/Tess-4.5-26B-A3B | 26B totales, 3B activos | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix | 26B totales, 3B activos | no disponible | Apache-2.0 | Hugging Face (pesos bfp4, 52,16 GB) |

No se dispone de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El bundle no debe servirse en su estado actual: el runner fijado intercambia las matrices gate y up de cada experto y las respuestas repiten una misma frase.
- Solo admite una peticion simultanea (`max_num_seqs = 1`) y un maximo de 1280 tokens de contexto total.
- La primera ejecucion empaqueta caches locales de MoE y compila kernels TT-NN por cada longitud de prompt, lo que anade latencia de arranque.
- Requiere hardware Tenstorrent Blackhole exclusivamente; no es portable a GPU ni CPU con este bundle.
- Los pesos estan en bfp4, cuantizacion agresiva de 4 bits, con el riesgo de perdida de calidad asociado; no se publican metricas de calidad en la informacion disponible.
- No hay datos de sesgos, idiomas soportados ni evaluaciones de alucinacion.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Blackhole y Tensix son marcas de Tenstorrent.
- Licencia Apache-2.0 para scripts y manifiesto; los pesos siguen la licencia del modelo base (apache-2.0).

## Enlaces

- Hugging Face del bundle: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-tt-model
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Pesos Tenstorrent Tensix: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-Tenstorrent-Tensix
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq

# Tileward-Inc/Tileward-Qwen3.8-27B-TWX4

## Resumen

Tileward-Qwen3.8-27B-TWX4 es una version comprimida mediante el esquema de cuantizacion propietario TWX4 del modelo Qwen3.8-27B de Qwen, publicada en Hugging Face por Tileward-Inc. El repositorio actua como ficha tecnica y punto de contacto: los pesos no estan disponibles publicamente, segun indica la propia model card, que remite a una reunion con un ingeniero de la empresa para discutir el build.

La propuesta de Tileward es ofrecer una compresion de 31,0 GB que, segun sus mediciones sobre AgentBench OS (tareas Linux en contenedor real, ejecutadas en una GPU de 80 GB), iguala en la practica al modelo sin comprimir: 43,7 % de tareas completadas frente a 45,1 %, con solo un 7 % mas de tokens de prompt. Es relevante ahora porque la carrera por reducir el coste de inferencia de modelos de 27B se ha desplazado de las cuantizaciones estandar (FP8, NVFP4) a formatos de menor precision; este build compite directamente con el FP8 de Qwen y con builds ternarios como Bonsai 2 27B.

La arquitectura subyacente, los parametros activos, la longitud de contexto y los idiomas soportados corresponden al modelo base Qwen3.8-27B y no se detallan en la informacion disponible de este repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.8-27B; tipo de transformer no detallado en la informacion) |
| Parametros totales | 27B (segun denominacion del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | TWX4 (esquema propietario de Tileward); tamano del build: 31,0 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | no disponible (los pesos no se publican en el repositorio) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del Qwen3.8-27B de Qwen, realizada por Tileward con su formato TWX4. No es un reentrenamiento: la model card no menciona cambios en los datos de entrenamiento, en el proceso de RLHF/DPO ni en el preentrenamiento del modelo base. La innovacion declarada es el propio esquema de compresion TWX4, que produce un artefacto de 31,0 GB.

Los datos publicados sobre el comportamiento del build provienen de evaluaciones de agente, no de descripcion de arquitectura: en AgentBench OS, con dos ejecuciones de 142 tareas Linux en contenedor real y la misma configuracion sobre una tarjeta de 80 GB, el modelo sin comprimir completo 64 + 64 tareas (45,1 %), el FP8 propio de Qwen 60 + 65 (44,0 %), este TWX4 61 + 63 (43,7 %) y el build ternario Bonsai 2 27B 57 + 64 (42,6 %). El coste de la compresion se mide en tokens de prompt: el build ternario consume un 28 % mas que el modelo sin comprimir, mientras que TWX4 consume un 7 % mas. Tileward tambien afirma que su build es un 8,5 % mas pequeno que el NVFP4 de NVIDIA, dato que aparece en el titulo de su articulo de investigacion y no en la tabla de resultados.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen3.8-27B, sin cambios funcionales declarados por el compresor.
- Ejecucion de tareas de agente en bucle: es la capacidad que la model card evalua explicitamente, con tareas Linux reales en contenedor (AgentBench OS) y una tasa de exito cercana a la del modelo sin comprimir.
- Soporte de tool calling y function calling: no se detalla en la informacion disponible de este repositorio; debe verificarse en la ficha de Qwen/Qwen3.8-27B.
- Capacidades multilingues: no disponibles en la informacion proporcionada (el campo de idiomas no viene relleno).
- Capacidades de vision, audio o modo de pensamiento: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes autonomos de operacion de sistemas: el build esta evaluado precisamente en tareas Linux dentro de contenedores reales, con un 43,7 % de tareas completadas frente al 45,1 % del modelo sin comprimir. Encaja en agentes tipo terminal o DevOps que ejecutan comandos y verifican resultados en un entorno controlado.
- Inferencia en una unica GPU de 80 GB con margen para el contexto: el artefacto ocupa 31,0 GB, de modo que cabe con holgura junto con la cache KV y el overhead del servidor en tarjetas A100/H100 de 80 GB, lo que permite servir el 27B en un solo nodo sin repartir pesos.
- Reduccion de coste en despliegues self-hosted: al ocupar 31,0 GB frente a los pesos sin comprimir de un 27B, se reduce la memoria reservada por instancia y se pueden colocar mas instancias o mas longitud de contexto en el mismo hardware.
- Evaluacion comparativa de cuantizaciones: es un candidato util para equipos que ya sirven Qwen3.8-27B en FP8 y quieren medir el intercambio entre ahorro de memoria (7 % mas de tokens de prompt) y calidad en su propia carga de trabajo de agente.
- Pipelines de generacion de codigo y tareas de larga duracion multi-paso: el modelo mantiene el comportamiento del base en bucles de agente, lo que resulta adecuado para tareas encadenadas con herramientas donde se prima el tiempo total de ejecucion sobre el coste por token.
- Pruebas de concepto en entorno de investigacion: las referencias publicadas de Tileward sobre que hereda la compresion y sobre el impacto en el comportamiento permiten usar este build como caso de estudio al analizar degradacion por cuantizacion extrema.
- Nota practica: cualquier uso en produccion requiere negociar el acceso con Tileward, ya que los pesos no estan publicados en el repositorio.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son los de AgentBench OS (dos ejecuciones de 142 tareas Linux en contenedor real, mismo surtido de tareas y ajustes, sobre una GPU de 80 GB):

| Build | Tareas completadas (dos ejecuciones de 142) | Tasa | Tamano | Tokens de prompt vs. sin comprimir |
|---|---|---|---|---|
| Qwen3.8-27B sin comprimir | 64 + 64 | 45,1 % | no disponible | referencia |
| Build FP8 de Qwen | 60 + 65 | 44,0 % | no disponible | no disponible |
| Tileward-Qwen3.8-27B-TWX4 | 61 + 63 | 43,7 % | 31,0 GB | +7 % |
| Bonsai 2 27B (ternario) | 57 + 64 | 42,6 % | 7,2 GB | +28 % |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible. Tileward afirma ademas que el build es un 8,5 % mas pequeno que el build NVFP4 de NVIDIA, sin cifra de rendimiento asociada en los datos proporcionados.

## Requisitos de hardware

- VRAM para inferencia: 31,0 GB solo en pesos; hay que anadir cache KV y overhead del runtime, por lo que una GPU de 40-48 GB es el minimo practico y una de 80 GB permite contexto amplio.
- GPU recomendadas: A100 80 GB o H100 80 GB segun la evaluacion publicada (que se ejecuto en una unica tarjeta de 80 GB); GPUs de 48 GB como L40S o A6000 quedan justas.
- GPU de consumo: no cabe en tarjetas de 24 GB (RTX 4090) con el artefacto del anuncio; el modelo base admitiria cuantizaciones adicionales, pero no hay datos sobre el formato TWX4 en consumer.
- Opciones de despliegue: no disponibles; el repositorio no publica pesos ni instrucciones de carga, por lo que no se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI y TWX4 es un formato propietario.
- Latencia y throughput: no disponibles; la model card solo informa del porcentaje de tareas completadas y del consumo adicional de tokens de prompt (+7 %).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en AgentBench OS | Tamano de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tileward-Qwen3.8-27B-TWX4 | 27B | no disponible | 43,7 % | 31,0 GB | Apache-2.0 | pesos no publicados |
| Qwen3.8-27B sin comprimir | 27B | no disponible | 45,1 % | no disponible | Apache-2.0 | publico en Hugging Face |
| Build FP8 de Qwen | 27B | no disponible | 44,0 % | no disponible | Apache-2.0 | publico en Hugging Face |
| Bonsai 2 27B (ternario) | 27B | no disponible | 42,6 % | 7,2 GB | no disponible | no disponible en los datos |

## Limitaciones y advertencias

- Los pesos no estan publicados en el repositorio; la propia model card remite a agendar una reunion con un ingeniero, de modo que el modelo no es descargable ni reproducible a partir de esta ficha.
- TWX4 es un formato de cuantizacion propietario y no se documenta el formato de pesos ni las herramientas de carga; la portabilidad frente a vLLM, llama.cpp, Ollama o TGI es desconocida.
- Degradacion medida: 43,7 % frente a 45,1 % de tareas completadas es una diferencia pequena en 142 tareas por ejecucion, con solo dos ejecuciones y sin intervalo de confianza publicado; la incertidumbre estadistica no se detalla.
- Coste oculto de la compresion: un 7 % mas de tokens de prompt que el modelo sin comprimir, lo que encarece y alarga las ejecuciones de agente.
- Sesgos conocidos, riesgos de alucinacion y comportamiento por idioma no estan documentados en la informacion proporcionada; al heredar el comportamiento del base, aplican los del Qwen3.8-27B, que conviene consultar en su ficha.
- No hay resultados en benchmarks estandar (MMLU, HumanEval, GSM8K); la unica evidencia es una evaluacion de agente del propio autor, lo que limita la comparacion independiente.
- Licencia Apache-2.0 heredada del modelo base, sin restricciones adicionales declaradas por Tileward; aun asi, el acceso practico a los pesos queda sujeto a la empresa.
- Las cifras de comparacion con NVFP4 y el resto de builds proceden de materiales de Tileward y no se acompanan de resultados de terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tileward-Inc/Tileward-Qwen3.8-27B-TWX4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Sitio del autor: https://tileward.com
- Como se midio cada cifra: https://tileward.com/research/a-smaller-qwen3-8-27b/#builds
- Articulo sobre el build frente a NVFP4: https://tileward.com/research/a-smaller-qwen3-8-27b/
- Articulo sobre que hereda la compresion: https://tileward.com/research/what-compression-inherits/
- Investigacion de Tileward: https://tileward.com/research/
- Contacto con un ingeniero: https://calendar.app.google/hg2DzFTxKJgwFWm19

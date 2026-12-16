# scratchery/gpt-oss-20b-OptiQ-4bit

## Resumen

`scratchery/gpt-oss-20b-OptiQ-4bit` es una cuantizacion mixta de 4 bits en formato MLX del modelo `openai/gpt-oss-20b` de OpenAI, un transformer MoE de 24 capas con 32 expertos (4 activos por token) y attention sinks. El modelo original se distribuye de forma nativa en MXFP4, por lo que una recuantizacion uniforme a 4 bits acumula error sobre pesos que ya estan en el suelo de 4 bits. Esta version aplica OptiQ, un metodo de cuantizacion guiado por sensibilidad que asigna anchos de bit por capa (4 u 8 bits) bajo un presupuesto de bits objetivo.

El resultado es un checkpoint de 11 GB en disco con 5,03 bits por peso de media (33 capas a 4 bits y 88 a 8 bits), pensado para ejecutarse en Apple Silicon mediante `mlx-lm` con el paquete `mlx-optiq`. Frente a una linea base uniforme de 4 bits construida con los mismos pesos, el autor reporta una mejora de 18,03 puntos en una puntuacion agregada de seis benchmarks, con la ganancia mas pronunciada en recuperacion multi-salto de contexto largo (HashHop: 78,0 frente a 19,0).

La relevancia practica es doble: permite ejecutar un modelo de razonamiento de OpenAI en hardware Apple sin GPU dedicada, y documenta un caso claro de por que la cuantizacion uniforme de un modelo ya cuantizado en 4 bits degrada capacidades de atencion de largo alcance. Este repositorio de `scratchery` es, ademas, una redistribucion con los shards safetensors realineados a 16 bytes y con los ficheros `LICENSE` y `USAGE_POLICY` del modelo original incluidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (24 capas, 32 expertos, 4 activos por token, attention sinks) |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; no se infiere del tamano) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (el modelo base se describe con soporte de retrieval multi-salto de contexto largo, sin cifra) |
| Tipos de cuantizacion | Mixta 4/8 bits por capa (OptiQ); 5,03 bits por peso de media; pesos ya cuantizados, sin cuantizacion de KV-cache |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), shards alineados a 16 bytes |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer de mezcla de expertos con 24 capas, 32 expertos y 4 expertos activos por token, con attention sinks en el mecanismo de atencion. Se distribuye nativamente en MXFP4, es decir, sus expertos ya estan almacenados a 4 bits. El checkpoint de este repositorio no reentrena ni ajusta el modelo: es una cuantizacion posterior de los pesos.

La innovacion tecnica del checkpoint es el metodo OptiQ: en lugar de aplicar un ancho de bit uniforme, mide la sensibilidad a cuantizacion de cada capa y resuelve una asignacion de anchos de 4 u 8 bits bajo un presupuesto de bits (formulacion de mochila). La asignacion resultante es de 33 capas a 4 bits y 88 capas a 8 bits, con 5,03 bits por peso efectivos. El autor reporta que el checkpoint ocupa 11 GB en disco y unos 11,6 GB residentes en ejecucion. No se cuantiza la KV-cache porque `mlx-lm` no soporta su ruta de SDP cuantizada con attention sinks; la cuantizacion de pesos no se ve afectada. El modelo se carga en `mlx-lm` estandar como un modelo `gpt_oss` convencional, sin necesidad de kernels personalizados.

## Capacidades

- Generacion de texto y razonamiento en modo "thinking": el modelo usa el formato de respuesta harmony, con un canal `analysis` previo a un canal `final`.
- Control del esfuerzo de razonamiento mediante el parametro `reasoning_effort` con los valores `low`, `medium` y `high`.
- Codigo: el autor reporta 82,9 de pass@1 en HumanEval.
- Matematicas: 83,0 en GSM8K.
- Seguimiento de instrucciones: 61,9 en IFEval en modo estricto.
- Function calling: 70,5 en BFCL (simple), lo que indica soporte de llamadas a herramientas.
- Recuperacion multi-salto en contexto largo: 78,0 en HashHop.
- Capacidades multilingues: limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni agentes multi-paso mas alla de lo implicito en el razonamiento y el function calling.

## Casos de uso

- Asistente de codigo local en un Mac: el checkpoint se carga con `mlx-lm` y se usa para generacion y revision de codigo sin salir del equipo; los 82,9 de HumanEval y los 11,6 GB residentes lo hacen viable en un portatil Apple Silicon con suficiente memoria unificada.
- Automatizacion de llamadas a herramientas: con 70,5 en BFCL (simple), el modelo puede actuar como planificador que emite llamadas a funciones en un pipeline de agentes, leyendo la respuesta del canal `final` tras el razonamiento.
- Resolucion de problemas matematicos paso a paso: GSM8K de 83,0 y modo de razonamiento configurable permiten ajustar el coste de inferencia segun la dificultad del problema.
- Recuperacion sobre documentos largos: HashHop de 78,0 indica que la cuantizacion mixta preserva la precision de atencion de largo alcance, adecuada para preguntas multi-salto sobre corpus extensos.
- Servicio local con API compatible con OpenAI: `optiq serve --model ...` expone el modelo para integrarlo en aplicaciones existentes que ya hablan el protocolo de OpenAI, sin nube.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia reproducible para comparar cuantizacion uniforme frente a mixta sobre un modelo ya cuantizado en 4 bits.
- Prototipado de agentes con control de coste: `reasoning_effort="low"` reduce el numero de tokens de razonamiento en tareas simples, mientras que `high` se reserva para tareas complejas.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor y comparan el checkpoint OptiQ-4bit con una linea base uniforme de 4 bits construida a partir de los mismos pesos. No se han publicado resultados frente al modelo base sin cuantizar en la informacion disponible.

| Benchmark | OptiQ-4bit | Uniforme-4 | Diferencia |
|---|---|---|---|
| MMLU (5-shot) | 54,7 | 38,0 | +16,7 |
| GSM8K | 83,0 | 74,3 | +8,7 |
| IFEval (estricto) | 61,9 | 55,3 | +6,7 |
| BFCL (simple) | 70,5 | 59,5 | +11,0 |
| HumanEval (pass@1) | 82,9 | 76,8 | +6,1 |
| HashHop (recuperacion multi-salto) | 78,0 | 19,0 | +59,0 |
| Puntuacion agregada (media de seis) | 71,84 | 53,81 | +18,03 |

## Requisitos de hardware

- Memoria residente: aproximadamente 11,6 GB en ejecucion y 11 GB en disco, segun el autor.
- Hardware objetivo: Apple Silicon con memoria unificada; el checkpoint es MLX y no esta pensado para CUDA.
- Cabe en equipos Apple con 16 GB de memoria unificada o mas, dejando margen para el sistema y el contexto; con 32 GB o mas el margen es amplio.
- No hay datos de VRAM para GPU NVIDIA porque el formato MLX no se ejecuta en CUDA; para ese caso habria que usar el modelo base o una cuantizacion GGUF equivalente, no disponible en esta informacion.
- Despliegue: `mlx-lm` con `mlx-optiq` instalado (`pip install -U mlx-optiq "mlx-lm @ git+https://github.com/ml-explore/mlx-lm.git"`), y servidor con `optiq serve`, que expone una API compatible con OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scratchery/gpt-oss-20b-OptiQ-4bit | No disponible (MoE, 24 capas, 32 expertos) | No disponible | Agregado 71,84 en seis benchmarks | Apache 2.0 | Hugging Face, formato MLX |
| mlx-community/gpt-oss-20b-OptiQ-4bit | No disponible | No disponible | Mismo checkpoint de origen (revision 01ca7c69) | Apache 2.0 | Hugging Face, formato MLX |
| openai/gpt-oss-20b | No disponible | No disponible | No disponible en esta informacion | Apache 2.0 | Hugging Face, formato original MXFP4 |
| Cuantizacion uniforme 4-bit del mismo modelo | No disponible | No disponible | Agregado 53,81 en seis benchmarks | Apache 2.0 | Construida por el autor como linea base |

## Limitaciones y advertencias

- Solo soporta ingles segun la model card; no hay datos de rendimiento en otros idiomas.
- Riesgo de aluhinacion no cuantificado en la informacion disponible; es un modelo de razonamiento y conviene validar sus salidas en produccion.
- La cuantizacion mixta reduce precision respecto al modelo base sin cuantizar; los benchmarks publicados comparan contra una linea base uniforme de 4 bits, no contra el original.
- No hay cuantizacion de KV-cache, por lo que el consumo de memoria crece con la longitud de contexto.
- El checkpoint es especifico de MLX y Apple Silicon; no es portable a CUDA ni a llama.cpp sin conversion.
- La licencia Apache 2.0 permite uso comercial, pero el autor incluye el `USAGE_POLICY` del modelo original, que debe revisarse antes de desplegar en produccion.
- El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del checkpoint.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/scratchery/gpt-oss-20b-OptiQ-4bit
- Checkpoint de origen: https://huggingface.co/mlx-community/gpt-oss-20b-OptiQ-4bit
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Herramienta de cuantizacion: https://mlx-optiq.com
- Documentacion del metodo: https://mlx-optiq.com/docs/
- Catalogo de cuantizaciones OptiQ: https://mlx-optiq.com/models
- Repositorio de mlx-lm: https://github.com/ml-explore/mlx-lm

# netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit

## Resumen

Nemotron-Labs Dory 2.0 4B LayerFit TCQ MLX 2.5bit es una cuantizacion a 2,5 bits del modelo base nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 de NVIDIA, publicada por NetProjects (Paris Michalas) para su ejecucion en Macs con Apple Silicon mediante la libreria MLX. El modelo base es un transformer "looped" de 4B parametros: ejecuta un bloque compartido de 24 capas de una a cuatro veces por token, por lo que un unico checkpoint permite intercambiar velocidad por precision sin cargar un segundo modelo. La arquitectura combina capas recurrentes Gated DeltaProduct con seis capas de atencion, y NVIDIA valido contextos de hasta 256K tokens.

La aportacion de esta ficha respecto al BF16 original es la cuantizacion: LayerFit TCQ (trellis-coded quantization) codifica pesos en grupos a lo largo de un trellis a 2,5 bits por peso, con proyecciones de compuerta a 8 bits, embeddings y capa de salida a 3 bits, y todo el mecanismo del bucle (condicionamiento, entrada/salida, actualizacion de estado y adaptadores) a 8 bits. El resultado es un repo de 1,55 GB que segun el autor mantiene un KL de 0,192 frente al BF16 en documentos y codigo fuera de muestra, con un 80,7% de coincidencia en el siguiente token a 2 loops.

Su relevancia actual es practica: permite ejecutar un modelo de razonamiento y tool calling, con modo de pensamiento activado por defecto y hasta 256K de contexto, en equipos Apple Silicon con 2,2 GB de memoria pico, cuando el BF16 no cubre esa ventana y las cuantizaciones de 3 bits convencionales degradan mucho la distribucion de salida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer: bloque compartido de 24 capas con capas recurrentes Gated DeltaProduct y 6 capas de atencion, ejecutado de 1 a 4 veces por token |
| Parametros totales | 4B (modelo base); recuento del repo sin verificar |
| Parametros activos | no disponible (no es MoE; el bloque compartido se reutiliza en cada pasada del loop) |
| Longitud de contexto | Hasta 256K tokens validados por NVIDIA (en los pesos cuantizados no se especifica una ventana distinta) |
| Tipos de cuantizacion | 2,5 bits TCQ (trellis-coded quantization, mixed-precision) para matrices principales; 8 bits para proyecciones de compuerta recurrentes y mecanismo del bucle; 3 bits para embeddings y capa de salida |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (campo `license: other` con `license_name: openmdw-1.1`) |
| Formato de pesos | safetensors (biblioteca MLX; codigo personalizado `dory2_tcq.py` incluido en el repo) |

## Arquitectura y entrenamiento

El modelo base es un transformer con diseno looped: un bloque de 24 capas compartido que se recorre entre una y cuatro veces por token. Dentro del bloque se alternan capas recurrentes Gated DeltaProduct (una variante de estado recurrente lineal) con seis capas de atencion clasica, un hibrido pensado para manejar contextos largos de hasta 256K tokens con coste subcuadratico en la mayoria de las capas. El numero de loops se elige en tiempo de ejecucion: 1 para maxima velocidad, 2 por defecto (recomendacion de NVIDIA), y 3 o 4 cuando prima la precision.

Sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no hay informacion disponible en la documentacion proporcionada. La innovacion tecnica destacable de esta version es la cuantizacion LayerFit TCQ: codifica las matrices de pesos principales a 2,5 bits a lo largo de un trellis ponderado por la importancia de cada entrada medida en texto de muestra, y el decodificador `dory2_tcq.py` descomprime los pesos en la GPU dentro de la propia operacion de multiplicacion. En un modelo looped, cada peso del bloque compartido participa en todas las pasadas, por lo que el autor redondea cada peso teniendo en cuenta como lo usan los loops de 2 y 4 vueltas. El mecanismo del bucle (condicionamiento de loop, entrada y salida de loop, actualizacion de estado y adaptadores por capa) se mantiene en 8 bits. La receta completa esta en `layerfit-recipe.json`.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`), con modo de pensamiento activado por defecto antes de responder.
- Razonamiento matematico: el autor del modelo base reporta 94,6 en AIME25 a cuatro loops.
- Razonamiento sobre repositorios y tareas de ingenieria de software: 65,5 en SWE-bench Verified a cuatro loops (datos de NVIDIA citados en la model card).
- Tool calling y function calling: la model card confirma que las llamadas a herramientas funcionan en esta build.
- Ajuste en tiempo de ejecucion del equilibrio velocidad/precision mediante el numero de loops (1 a 4), sin cambiar de checkpoint.
- Contexto largo de hasta 256K tokens validados por NVIDIA, adecuado para documentos extensos y sesiones multi-turno.
- Capacidades multilingues: no disponible (no se declaran idiomas soportados).
- Etiquetas think: el modelo piensa antes de responder por defecto, segun la model card.
- Ejecucion local en Apple Silicon con MLX; no hay soporte de vision ni audio documentado.

## Casos de uso

- Agente de razonamiento local en Mac: con `DORY2_LOOPS=4` el modelo aplica razonamiento multi-paso antes de actuar; encaja en flujos de agentes donde el usuario prioriza precision sobre latencia y dispone de un M-series con al menos 4 GB dedicados al modelo.
- Asistente de programacion con tool calling: la build mantiene llamadas a herramientas correctas (verificado por el autor en la tabla comparativa) y puede integrarse en un servidor MLX local para editar codigo, ejecutar comandos o consultar APIs mediante function calling.
- Analisis de documentos extensos: la ventana de 256K tokens validada por NVIDIA permite cargar repositorios medianos o informes largos completos en una sola pasada, algo inviable en un 4B BF16 casero por memoria.
- Atencion al cliente automatizada multirrol: conversaciones multi-turno con temperatura 1.0 y top-p 0.95 (valores sugeridos por el autor) y contexto largo, desplegando el modelo con `mlx-lm.server` en una maquina Apple Silicon como backend privado sin salida a nube.
- Prototipado de pipelines de razonamiento en desarrollo: comparar 1, 2, 3 y 4 loops con el mismo checkpoint permite medir el coste/beneficio de cada opcion antes de fijar una configuracion de produccion.
- Evaluacion de cuantizacion de modelos looped: investigadores que estudian compresion extrema pueden reproducir la receta LayerFit TCQ (`layerfit-recipe.json` y `dory2_tcq.py`) y comparar con las builds 2-bit, 3-bit, 4-bit, 6-bit y 8-bit del mismo autor.
- Entorno educativo o de demostracion offline: 1,55 GB de descarga y 2,2 GB de memoria pico permiten ejecutar un modelo de razonamiento en un portatil Apple Silicon sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks del modelo cuantizado en la informacion disponible. Los unicos datos de rendimiento proporcionados son del modelo base (NVIDIA: 94,6 en AIME25 y 65,5 en SWE-bench Verified a cuatro loops) y las metricas de fidelidad frente al BF16 medidas por el autor en un MacBook Pro M5 Max (128 GB) el 23 de diciembre de 2026 sobre 8.192 posiciones de documentos y codigo fuera de muestra:

| Metrica | 2 loops | 4 loops |
|---|---|---|
| Mismo siguiente token que BF16 | 80,7% | 81,2% |
| KL frente a BF16 (menor es mejor) | 0,192 | 0,189 |
| Velocidad (una peticion, 128 tokens) | 103 tok/s | no disponible |
| Memoria pico | 2,2 GB | no disponible |
| Tamano del repo | 1,55 GB | — |

Comparacion con las otras builds del mismo autor (todas con valores del autor):

| Build | Tamano | Mismo siguiente token, 2 loops | KL, 2 loops | Velocidad (2 loops) | Memoria pico |
|---|---|---|---|---|---|
| 8-bit | 4,39 GB | 98,3% | 0,002 | 77 tok/s | 5,1 GB |
| 6-bit | 3,41 GB | 96,3% | 0,006 | 88 tok/s | 4,1 GB |
| 4-bit LayerFit | 2,40 GB | 90,1% | 0,051 | 116 tok/s | 3,1 GB |
| 3-bit LayerFit TCQ | 1,75 GB | 85,2% | 0,114 | 103 tok/s | 2,4 GB |
| 3-bit LayerFit | 1,91 GB | 79,7% | 0,258 | 129 tok/s | 2,6 GB |
| 3-bit simple | 1,92 GB | 74,4% | 0,334 | no disponible | no disponible |
| 2,5-bit LayerFit TCQ (esta build) | 1,55 GB | 80,7% | 0,192 | 103 tok/s | 2,2 GB |
| 2-bit LayerFit TCQ | 1,36 GB | 75,2% | 0,350 | 107 tok/s | 2,0 GB |
| 2-bit simple | 1,43 GB | 37,4% | 2,417 | no disponible | no disponible |

## Requisitos de hardware

- VRAM/memoria unificada: 2,2 GB de memoria pico durante la generacion en una peticion de 128 tokens (medido en MacBook Pro M5 Max, 128 GB). Con ventanas de 256K hay que anadir el espacio del KV cache y del estado recurrente, no cuantificado en la informacion disponible.
- GPU: exclusivamente Apple Silicon (M1 en adelante; el autor no publica requisitos minimos de chip, solo las mediciones en M5 Max). No se soporta CUDA/ROCm con esta build.
- En GPU consumer x86: no aplica para MLX. Para llama.cpp existen GGUF del mismo autor, enlazados desde la model card.
- Despliegue: `mlx-lm` (fijado a `mlx-lm==0.32.2` en el ejemplo del autor), con `--trust-remote-code` para cargar el decodificador `dory2_tcq.py`, y servidores MLX mediante la variable de entorno `DORY2_LOOPS`.
- Latencia y throughput: 103 tok/s a 2 loops en M5 Max (una peticion, 128 tokens generados). No hay datos de latencia ni de throughput con lotes concurrentes ni con otras configuraciones de chip.
- Nucleo de ejecucion en Python: `load(..., model_config={"n_recurrent_loops": 4}, trust_remote_code=True)`; el cambio de loops entre peticiones exige `model.set_loops(n)` y crear una cache de prompt nueva.
- Descarga: 1,55 GB de pesos y 1,6 GB de tamano total del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| Esta build (NetProjects, 2,5-bit TCQ) | 4B | 256K (base) | 2,5 bits TCQ, mixta | openmdw-1.1 | 80,7% de coincidencia de siguiente token con BF16; 103 tok/s en M5 Max | MLX, Apple Silicon |
| Build 3-bit LayerFit TCQ 4B | 4B | 256K (base) | 3 bits TCQ | openmdw-1.1 | 85,2% de coincidencia; 103 tok/s; 1,75 GB | MLX, Apple Silicon |
| Build 4-bit LayerFit 4B | 4B | 256K (base) | 4 bits mixta | openmdw-1.1 | 90,1% de coincidencia; 116 tok/s; 2,40 GB | MLX, Apple Silicon |
| Build 6-bit MLX (recomendada por el autor) | 4B | 256K (base) | 6 bits | openmdw-1.1 | 96,3% de coincidencia; 88 tok/s; 3,41 GB | MLX, Apple Silicon |
| Modelo base NVIDIA Dory 2.0 4B BF16 | 4B | 256K | BF16 | openmdw-1.1 | AIME25 94,6 y SWE-bench Verified 65,5 a 4 loops | Hugging Face (NVIDIA) |
| GGUF de NetProjects | 4B | 256K (base) | no disponible | openmdw-1.1 | no disponible | llama.cpp |

Alternativas ajenas al ecosistema (otros modelos de 4B) no se han documentado en la informacion proporcionada: no disponible.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits introduce una divergencia medible: 80,7-81,2% de coincidencia en el siguiente token con BF16 y KL de 0,192-0,189, claramente peor que la build 6-bit (96,3%, KL 0,006) o la 4-bit (90,1%, KL 0,051). Los datos de benchmarks de razonamiento (AIME25, SWE-bench) corresponden al modelo base, no a esta build; el autor solo confirma que las builds respondieron a una pregunta de matematicas y realizaron una llamada correcta a una herramienta.
- Las proyecciones de compuerta recurrentes, embeddings, capa de salida y mecanismo del bucle estan a 8 o 3 bits; el resto a 2,5 bits, por lo que el error se concentra en las matrices principales.
- Las metricas de velocidad y memoria se midieron en un M5 Max de 128 GB; no hay datos para chips M1, M2 o M3 ni para lotes concurrentes.
- El modelo base es de NVIDIA y esta build es una cuantizacion no oficial de un tercero (NetProjects), sin afiliacion con NVIDIA.
- Licencia openmdw-1.1 (`license: other`): antes de uso comercial hay que revisar los terminos del enlace de licencia; la model card no detalla restricciones.
- Requiere ejecucion con codigo personalizado (`--trust-remote-code` / `dory2_tcq.py`): debe auditarse el codigo antes de desplegarlo en entornos controlados.
- La cuantizacion no admite configuracion de ventana distinta de la del modelo base; con 256K de contexto, el consumo real de memoria excede ampliamente los 2,2 GB medidos en generacion corta.
- Idiomas soportados: no disponible; no se garantiza el rendimiento en castellano.
- Riesgo de alucinacion propio de un modelo de 4B, agravado por la compresion a 2,5 bits; el modo de pensamiento activado por defecto aumenta la longitud de las respuestas y requiere `--max-tokens` amplio (el ejemplo del autor usa 4096).
- Bibliotecas fijadas: el autor recomienda `mlx-lm==0.32.2`; otras versiones pueden incompatibilizar el decodificador integrado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2.5bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Explicacion de LayerFit TCQ: https://github.com/internet-projects/layerfit#layerfit-tcq-175-to-4-bits
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Build 8-bit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Build 6-bit (recomendada): https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-4bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-3bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-MLX-3bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-LayerFit-TCQ-MLX-2bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Dory2.0-4B-GGUF
- Autor (NetProjects): https://netprojects.com

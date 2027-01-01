# Omega-Factory/Granite-4.2-30B-Turbo-GGUF

## Resumen

Granite-4.2-30B-Turbo-GGUF es una recuantizacion en formato GGUF del modelo denso ibm-granite/granite-4.2-30b (29.276.770.304 parametros), publicada por Omega-Factory. El repositorio distribuye tres variantes comprimidas con llama.cpp: Q8_0 (31,11 GB), Q4_K_M (17,63 GB, recomendada) y Q2_K (11,79 GB), todas derivadas de los pesos BF16 originales de 58,56 GB. El modelo base es un transformer denso de 64 capas con anchura FFN de 32.768, ventana de contexto de 131.072 tokens y licencia Apache 2.0.

La propuesta de valor es reducir la huella de 58,56 GB a 17,63 GB (-69,9 %) manteniendo la precision: la variante Q4_K_M obtiene 92,40 % en ARC-MC, 92,00 % en GSM8K y 77,00 % en MATH-500, frente a 93,40 %, 92,20 % y 75,60 % del BF16. En la comparativa pareada contra el GGUF oficial de IBM (Q4_K_M), la version de Omega-Factory gana +1,27 pp en el agregado de 1.500 items. Es relevante para despliegues locales y en servidor con llama.cpp, Ollama o llama-server, donde el modelo completo en BF16 no cabe en GPUs de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (dense), 64 capas, FFN de 32.768 |
| Parametros totales | 29.276.770.304 (~29,28 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q8_0, Q4_K_M (recomendada), Q2_K; generacion con imatrix |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es la recuantizacion de ibm-granite/granite-4.2-30b (revision `9e668ce1c538`), un transformer denso de 29,28 B de parametros con 64 capas y FFN de anchura 32.768, sin recorte de dimensiones segun la model card del repositorio. El contexto nativo es de 131.072 tokens. Omega-Factory no ha entrenado el modelo: ha aplicado cuantizacion con llama.cpp (con matrices de importancia, imatrix) sobre los pesos BF16 publicados por IBM, verificando la paridad de la plantilla de chat (`chat_template.jinja`, SHA-256 `f0ba43f7...`) entre el formato Hugging Face y la plantilla embebida en el GGUF.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos, la composicion de datos ni si hubo fases de RLHF o DPO; esos detalles pertenecen a la documentacion del modelo base y no se incluyen en este repositorio. Cada archivo GGUF esta vinculado por SHA-256 a su evaluacion pareada correspondiente en la pagina de release de Omega Factory, con N=500 items por benchmark (1.500 en total), temperatura 0 y semilla 42.

## Capacidades

- Generacion de texto conversacional en ingles (`conversational`, pipeline `text-generation`).
- Razonamiento matematico y aritmetico: GSM8K 92,00 % y MATH-500 77,00 % en Q4_K_M.
- Razonamiento de conocimiento general: ARC-MC 92,40 % en Q4_K_M.
- Contexto largo de hasta 131.072 tokens, util para documentos extensos y conversaciones multi-turno.
- Plantilla de chat embebida en el GGUF con paridad verificada respecto al modelo base (PASS).
- Compatibilidad con endpoints y `llama-server`, lo que habilita uso como API local.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada en ingles: con 131.072 tokens de contexto, el modelo puede mantener conversaciones multi-turno con historial extenso y documentacion de producto adjunta sin truncar.
- Asistente de resolucion de problemas matematicos: los resultados de GSM8K (92 %) y MATH-500 (77 %) lo hacen adecuado para tutoria y verificacion de ejercicios en ingles, desplegado con `llama-server` y temperatura 0,0 para respuestas deterministas.
- Generacion aumentada por recuperacion (RAG) sobre documentacion larga: el contexto de 131.072 tokens permite insertar muchos fragmentos recuperados, y la cuantizacion Q4_K_M reduce el coste de memoria a 17,63 GB en disco.
- Evaluacion y prototipado en estaciones de trabajo con una sola GPU: la variante Q4_K_M ocupa 17,63 GB en disco y exige unos 25.345 MiB de VRAM segun la medicion del autor en H200, viable en GPUs de 24 GB con offload parcial o en GPUs de 48 GB.
- Servicio de inferencia local self-hosted: `llama-server -hf Omega-Factory/Granite-4.2-30B-Turbo-GGUF:Q4_K_M -ngl 99 --port 8080` expone una API compatible con endpoints sin depender de servicios en la nube.
- Despliegue con restricciones de memoria muy estrictas: la variante Q2_K de 11,79 GB permite ejecutar el modelo en hardware donde Q4_K_M no cabe, a costa de una caida de -5,80 pp en MATH-500.
- Experimentacion con Ollama: el repo es consumible directamente con `ollama run hf.co/Omega-Factory/Granite-4.2-30B-Turbo-GGUF:Q4_K_M`, util para pruebas rapidas en portatiles y equipos de desarrollo.

## Benchmarks y rendimiento

Precision por variante sobre el modelo base BF16 (datos del autor):

| Variante | Tamano en disco | Compresion | ARC-MC | GSM8K | MATH-500 | Estado |
|---|---:|---:|---:|---:|---:|---|
| Base-BF16 | 58,56 GB | 1,00x | 93,40 % | 92,20 % | 75,60 % | Referencia |
| Q8_0 | 31,11 GB | 1,88x | 93,00 % (-0,40 pp) | 92,60 % (+0,40 pp) | 77,60 % (+2,00 pp) | Casi sin perdida |
| Q4_K_M | 17,63 GB | 3,32x | 92,40 % (-1,00 pp) | 92,00 % (-0,20 pp) | 77,00 % (+1,40 pp) | Recomendada |
| Q2_K | 11,79 GB | 4,97x | 92,00 % (-1,40 pp) | 90,80 % (-1,40 pp) | 69,80 % (-5,80 pp) | No recomendada |

Comparativa pareada frente al GGUF oficial de IBM (Q4_K_M, N=500 por benchmark, temp=0, seed=42, ctx=32768, llama.cpp `1e03720e2f07`, 1x NVIDIA H200):

| Benchmark | Omega Factory | IBM GGUF oficial | Delta | IC 95 % | Resultado |
|---|---:|---:|---:|---:|---|
| ARC-MC | 92,40 % | 92,60 % | -0,20 pp | [-2,15, +1,73] | Gana el peer |
| GSM8K | 92,00 % | 90,60 % | +1,40 pp | [-0,52, +3,49] | Gana Omega Factory |
| MATH-500 | 77,00 % | 74,40 % | +2,60 pp | [-0,15, +5,48] | Gana Omega Factory |
| Pooled (1.500 items) | 87,13 % | 85,87 % | +1,27 pp | no disponible | Gana Omega Factory |

Velocidad medida en un unico host (NVIDIA H200, una peticion a la vez, prompt fijo, 128 tokens, 5 ensayos, llama.cpp):

| Archivo | Tokens/s medianos |
|---|---:|
| Q4_K_M | 91,9 (91,6 en el benchmark pareado) |
| Q8_0 | 78,7 |
| Q2_K | 135,6 |

Throughput de prompt reportado para Q4_K_M: 924,3 tok/s; decodificacion 91,6 tok/s en H200.

## Requisitos de hardware

- VRAM medida por el autor para Q4_K_M: 25.345 MiB (24,75 GiB) en NVIDIA H200; el peer oficial de IBM consume 26.177 MiB.
- Tamano en disco por variante: Q2_K 11,79 GB, Q4_K_M 17,63 GB, Q8_0 31,11 GB. El tamano en disco no equivale a VRAM: la cache KV depende de backend, batch y longitud de contexto.
- GPUs recomendadas para Q4_K_M: H200 o H100 (medicion oficial). En GPUs de 24 GB (RTX 4090, A10G) cabe con offload parcial de capas o cuantizaciones mas baja; en GPUs de 48 GB o A6000/RTX 6000 Ada cabe con mayor holgura.
- Q2_K (11,79 GB) es la opcion para GPUs de 16 GB con offload minimo o CPU+GPU mixta, con penalizacion de precision en MATH-500 (-5,80 pp).
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama y cualquier runtime compatible con GGUF; no se documentan recetas para vLLM o TGI.
- Flags recomendados: `-ngl 99 -fa on` (offload completo con Flash Attention).
- Latencia y throughput medidos: 91,9 tok/s de decodificacion y ~924 tok/s de prompt con Q4_K_M en H200, a una peticion concurrente; los valores para otros equipos no estan disponibles.
- Parametros de muestreo: temperatura 0,0 y seed 42 para evaluacion determinista; temperatura 1,0 y top_p 0,95 para chat interactivo (valores por defecto del modelo base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Q4_K_M, pooled) | Licencia | Formato |
|---|---|---:|---:|---|---|
| Omega-Factory Granite-4.2-30B-Turbo-GGUF | 29,28 B | 131.072 | 87,13 % (ARC-MC/GSM8K/MATH-500) | Apache 2.0 | GGUF |
| ibm-granite granite-4.2-30b-GGUF (oficial) | 29,28 B | 131.072 | 85,87 % (mismo pool) | Apache 2.0 | GGUF |
| ibm-granite/granite-4.2-30b (BF16) | 29,28 B | 131.072 | 93,40 / 92,20 / 75,60 % | Apache 2.0 | safetensors |

Diferencia clave entre las dos versiones GGUF: Omega-Factory ocupa 92,9 MB menos en disco, consume 832 MiB menos de VRAM en la medicion pareada, decodifica 3,6 tok/s mas rapido y gana 1,27 pp en el promedio de los tres benchmarks; en ARC-MC el resultado es indistinguible dentro del intervalo de confianza. No se dispone de comparativas con otros modelos de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se declara soporte para ingles (`language: en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion inherente a un modelo de 29 B en tareas abiertas; los benchmarks son de opcion multiple y matematicas, no de generacion libre verificable.
- La variante Q2_K pierde 5,80 pp en MATH-500 respecto a BF16 y el propio autor la marca como "Below target band (Not Recommended)".
- El throughput medido corresponde a una unica maquina (H200), un unico prompt y una peticion concurrente; no es extrapolable a otros backends, batches o contextos.
- La cache KV a 131.072 tokens puede disparar el consumo de VRAM muy por encima de los 25.345 MiB medidos con contexto de 32.768; hay que perfilado el pico de memoria en el despliegue real.
- El repositorio ocupa 168,2 GB en total porque aloja tres variantes y artefactos asociados; descargar solo el archivo cuantizado requerido.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento explicito; no asumir estas capacidades a partir del modelo base.
- Aunque la licencia es Apache 2.0 (permite uso comercial), la responsabilidad de validar el comportamiento en produccion recae en el integrador; no hay garantias de precision del proceso de cuantizacion por parte de IBM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Omega-Factory/Granite-4.2-30B-Turbo-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-30b
- Model card verificada: https://omega-factory.ai/models/granite-4-2-30b-turbo-gguf-v1
- Benchmarks y recibos: https://omega-factory.ai/models/granite-4-2-30b-turbo-gguf-v1
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

# TensorFold/Ergo-TFQ-Balanced

## Resumen

`Ergo-TFQ-Balanced` es una cuantizacion del modelo Amazon Ergo, un transformer de tipo Mixture-of-Experts (MoE) desarrollado por Amazon FMR. El checkpoint original en BF16 ocupa 2,2 TB y cuenta con 1,1 billones de parametros totales con 55 000 millones activos, 64 capas, 256 expertos enrutados mas un experto compartido y una ventana de contexto de 1 millon de tokens. Esta version, publicada por TensorFold, reduce el peso en disco a 426,4 GiB aplicando cuantizacion TFQ V2 a 3,0 bits por peso exclusivamente sobre las matrices de los expertos enrutados, manteniendo el resto de tensores en BF16/F32 nativo.

El interes practico del checkpoint es que cabe en una unica estacion de trabajo con 512 GB de memoria unificada, algo que ni el BF16 original (2,2 TB) ni la cuantizacion MXFP4 oficial de Amazon (583,1 GiB) permiten. Segun las mediciones del autor, supera ligeramente a la MXFP4 oficial en acuerdo Top-1 global (95,891 % frente a 95,868 %) y en los dominios de codigo, matematicas y chat, aunque empeora en prosa.

La relevancia del modelo radica en la combinacion de escala (1,1 T de parametros con solo 55 B activos), contexto de 1 M de tokens y un formato de cuantizacion que hace viable su despliegue local en hardware de gama alta para tareas de generacion de codigo y conversacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 256 expertos enrutados + experto compartido, 64 capas, atencion GQA con QK-norm |
| Parametros totales | 1,1 T (23 219 175 168 segun safetensors del repo cuantizado; discrepancia con la model card, ver limitaciones) |
| Parametros activos | 55 B |
| Longitud de contexto | 1 000 000 tokens |
| Tipos de cuantizacion | TFQ V2 a 3,0 bits por peso en expertos enrutados; resto en BF16/F32 nativo. Existe version oficial MXFP4 del modelo base |
| Idiomas soportados | Ingles (en) |
| Licencia | Amazon Ergo Open Weight License (amazon-ergo-open-weight-license) |
| Formato de pesos | safetensors (tensores no MoE) + formato propietario `.tffp5` (shards MoE TFQ) + tablas `pw_v5_tables.bin` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 64 capas y 256 expertos enrutados por capa mas un experto compartido, con atencion de tipo GQA y normalizacion QK. La capa 0 es densa (FFN tradicional) y las capas 1 a 63 contienen las matrices de expertos. La ventana de contexto alcanza 1 000 000 de tokens. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada.

La cuantizacion es la innovacion tecnica central de este checkpoint. TFQ V2 aplica una calibracion secuencial por experto con Hessian-LDLQ-H y codificacion trellis Viterbi de 65 536 estados, seguida de una segunda etapa de propagacion Hessiana calculada sobre las activaciones del `up_proj` ya cuantizado, y un pulido de coordenadas en dos pasadas ponderado por Hessiana. La calibracion usa 393 216 tokens (384 x 1024) de prosa, codigo, matematicas y chat, disjuntos del conjunto de evaluacion. Los 63 shards MoE fueron verificados con checksum XXH64 (63/63 OK). Los tensores no enrutados (embeddings, atencion, normas, capa 0 densa, routers, expertos compartidos y `lm_head`) permanecen en BF16/F32 sin tocar.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1 M de tokens.
- Generacion de codigo: el autor reporta un Top-1 del 98,16 % frente al BF16 en el dominio de codigo, el mejor resultado entre las variantes cuantizadas.
- Razonamiento matematico: Top-1 del 96,68 % en el dominio de matematicas.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline es exclusivamente text-generation.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de codigo en produccion: el modelo obtiene el mejor resultado por dominio en codigo (Top-1 98,16 %, PPL 2,4785) entre las variantes cuantizadas, por lo que es adecuado para autocompletado, generacion de funciones y refactorizacion en pipelines de desarrollo.
- Asistentes de programacion con contexto de repositorio completo: la ventana de 1 M de tokens permite cargar ficheros y documentacion extensos en una sola pasada sin trocear, algo relevante para tareas de comprension de bases de codigo grandes.
- Razonamiento matematico asistido: con Top-1 del 96,68 % en el dominio de matematicas, sirve para resolver problemas paso a paso, verificar derivaciones y generar explicaciones de ejercicios.
- Atencion al cliente automatizada: el contexto largo permite mantener conversaciones multi-turno con historial extenso y documentacion de producto embebida, con un Top-1 del 95,08 % en el dominio de chat.
- Despliegue local en estacion de trabajo de 512 GB: al caber en memoria unificada con ~85 GiB libres para cache KV, permite ejecutar un modelo de 1,1 T de parametros en hardware propio sin cluster, util para laboratorios de investigacion con recursos limitados.
- Evaluacion e investigacion de cuantizacion: el checkpoint y las herramientas TFQ permiten reproducir y comparar metodologias de cuantizacion (TFQ frente a MXFP4) sobre un modelo de escala frontier con metricas KL y Top-1 publicadas.
- Procesamiento de documentos largos en ingles: la ventana de 1 M tokens facilita resumen y extraccion de informacion sobre contratos, informes o articulos extensos, aunque con la advertencia de que el dominio de prosa es el punto debil de esta cuantizacion.

## Benchmarks y rendimiento

Evaluacion sobre 65 472 tokens de prediccion estrictamente reservados (64 x 1024) en cuatro dominios, comparando log-probabilidades FP64 sobre el vocabulario completo de 262 144 tokens contra el BF16 original y la MXFP4 oficial.

| Modelo | Tamano en disco | Cabe en 512 GB | KL global | Top-1 global | Top-5 global | PPL global | Delta PPL vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Amazon-FMR/Ergo-bf16 (Gold) | 2 200 GiB | No | 0,000000 | 100,00 % | 100,00 % | 2,94176 | — |
| Amazon-FMR/Ergo (MXFP4 oficial) | 583,1 GiB | No | 0,027034 | 95,868 % | 99,881 % | 2,95855 | +0,571 % |
| TensorFold/Ergo-TFQ-Balanced (3,0 bpw) | 426,4 GiB | Si | 0,030438 | 95,891 % | 99,881 % | 2,97439 | +1,109 % |

Desglose por dominio frente al BF16 Gold:

| Dominio | Metrica | Ergo-TFQ-Balanced | MXFP4 oficial | Gold BF16 |
|---|---|---:|---:|---:|
| Codigo | KL / Top-1 / PPL | 0,008076 / 98,16 % / 2,4785 | 0,008528 / 97,89 % / 2,4791 | 2,4822 |
| Matematicas | KL / Top-1 / PPL | 0,021595 / 96,68 % / 2,3321 | 0,025894 / 96,13 % / 2,3418 | 2,3217 |
| Chat | KL / Top-1 / PPL | 0,029807 / 95,08 % / 5,0602 | 0,036908 / 94,32 % / 5,0424 | 5,0567 |
| Prosa | KL / Top-1 / PPL | 0,062273 / 93,65 % / 2,6760 | 0,036808 / 95,13 % / 2,6172 | 2,5699 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son metricas de fidelidad de cuantizacion, no de capacidad absoluta.

## Requisitos de hardware

- VRAM/memoria estimada: 426,4 GiB para los pesos; el autor indica que caben en una estacion con 512 GB de memoria unificada dejando ~85 GiB para cache KV.
- GPU recomendadas: no se especifican modelos concretos; el checkpoint esta pensado para memoria unificada de 512 GB (Apple Silicon de gama alta) o configuraciones multi-GPU con suficiente VRAM agregada. Las GPU consumer (RTX 4090 con 24 GB) no pueden alojar el modelo completo.
- Cabe en consumer GPU: no, ni siquiera en configuraciones multi-GPU convencionales de consumo; requiere hardware de estacion de trabajo o servidor.
- Opciones de despliegue: el formato propietario `.tffp5` solo es compatible con el runtime TensorFold (`tensorfold serve TensorFold/Ergo-TFQ-Balanced`), con backends Apple Silicon (Metal), NVIDIA (CUDA) y Vulkan. No es compatible con vLLM, llama.cpp, Ollama ni TGI en el momento de publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Tamano en disco | Licencia | Cabe en 512 GB |
|---|---|---|---:|---|---:|
| TensorFold/Ergo-TFQ-Balanced | 1,1 T / 55 B | 1 M | 426,4 GiB | Amazon Ergo Open Weight | Si |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1 T / 55 B | 1 M | 583,1 GiB | Amazon Ergo Open Weight | No |
| Amazon-FMR/Ergo-bf16 | 1,1 T / 55 B | 1 M | 2 200 GiB | Amazon Ergo Open Weight | No |

No se dispone de informacion sobre otros modelos de escala comparable (por ejemplo, alternativas MoE de otros laboratorios) en la documentacion proporcionada para establecer una comparativa cruzada.

## Limitaciones y advertencias

- Discrepancia en el recuento de parametros: la model card declara 1,1 T de parametros totales, mientras que los metadatos safetensors del repo indican 23 219 175 168 parametros. Esta inconsistencia debe verificarse antes de dimensionar infraestructura.
- El rendimiento en prosa es peor que la MXFP4 oficial: KL de 0,062273 frente a 0,036808, y Top-1 de 93,65 % frente a 95,13 %. Para tareas de generacion de texto general, la MXFP4 oficial es preferible si hay memoria suficiente.
- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El formato `.tffp5` es propietario y solo funciona con el runtime TensorFold, lo que limita la portabilidad y crea dependencia de un ecosistema joven.
- Licencia Amazon Ergo Open Weight: es necesario revisar `LICENSE.md` para confirmar las condiciones exactas de uso comercial, que no se detallan en la informacion proporcionada.
- Riesgo de alucinacion inherente a modelos de esta escala; no se han publicado evaluaciones de factualidad ni de sesgos.
- No se han publicado benchmarks de capacidad (MMLU, HumanEval, GSM8K) que permitan validar el rendimiento absoluto del modelo, solo metricas de fidelidad de cuantizacion.
- El modelo base tiene 0 descargas y 7 likes en el momento de la consulta, lo que indica escasa validacion por parte de la comunidad.
- La calibracion cubre prosa, codigo, matematicas y chat, pero no dominios especializados (legal, medico, cientifico), donde la fidelidad de cuantizacion podria degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Ergo-TFQ-Balanced
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Version MXFP4 oficial: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento de Amazon Ergo: https://www.aboutamazon.com/amazon-ergo
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Herramientas TFQ: https://github.com/ashhart/TFQ
- Licencia: https://huggingface.co/TensorFold/Ergo-TFQ-Balanced/blob/main/LICENSE.md

# TassP0lar/Qwen3.6-35B-A3B-Loop64

## Resumen

Qwen3.6-35B-A3B-Loop64 es un modelo experimental de tipo transformer MoE con bucle (looped transformer) desarrollado por el usuario TassP0lar sobre la base de `unsloth/Qwen3.6-35B-A3B-NVFP4`. El modelo conserva los 40 niveles fisicos y los 35B parametros totales del modelo original (con 256 expertos enrutados por capa), pero reorganiza el calculo en un esquema encode-think-decode de 64 niveles virtuales: un preludio de 12 capas, un nucleo recurrente de 24 capas que se ejecuta dos veces y una coda de 4 capas. La innovacion principal es que el segundo pase del nucleo recurrente puede activar expertos distintos de los del primer pase, ampliando los parametros unicos consultados por token de aproximadamente 3.0B a entre 4.5B y 5.9B sin incrementar la memoria de los pesos base.

El modelo incorpora varias modificaciones arquitectonicas sobre el Qwen3.6 base: un puente manifold-constrained hyper-connection (mHC) con mezcla doblemente estocastica Birkhoff-Sinkhorn, la actualizacion de las 30 capas de atencion lineal Gated DeltaNet a la variante GDN-2 (arXiv:2605.22791) con puertas de borrado y escritura por canal, aislamiento de estado hibrido con comparticion recursiva de KV por pase, y atencion dispersa latente destilada (D-LSA) para contextos de hasta 1M de tokens con YaRN.

El modelo se encuentra en fase de entrenamiento multi-etapa. Segun la model card, las etapas s0, s1, s3 y s2 estan completadas, mientras que la etapa de RL (s4_v2_rl) figura como pendiente. La ultima etapa sincronizada es `s6c_fuse_a_evo_gentle_esft_rl` en el paso 16. Es, por tanto, un artefacto de investigacion en evolucion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (encode-think-decode), hibrido entre atencion completa y Gated DeltaNet-2 lineal |
| Parametros totales | 35B |
| Parametros activos | Aproximadamente 3.0B por token en el primer pase; hasta 4.5B-5.9B unicos consultados con re-enrutamiento en el segundo pase |
| Longitud de contexto | 1M tokens (mediante YaRN y D-LSA) |
| Tipos de cuantizacion | NVFP4 en el modelo base; no se detallan otras variantes en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repo 141.7 GB) |

## Arquitectura y entrenamiento

El modelo parte de una arquitectura Qwen3.6 MoE con 40 capas fisicas, 35B parametros totales y 256 expertos enrutados por capa, con un top-8 por defecto. Sobre esa base se aplica una reestructuracion en bucle: el preludio (capas 0-11) se ejecuta una vez, el nucleo recurrente (capas 12-35) se ejecuta dos veces y la coda (capas 36-39) se ejecuta una vez, dando 64 niveles virtuales de profundidad. Las 30 capas de atencion lineal Gated DeltaNet se actualizan a GDN-2, que anade puertas de borrado (`b_t`) y escritura (`w_t`) por canal y decaimiento por canal (`g_t <= 0`), paralelizadas con chunkwise WY sobre Tensor Cores y con identidad bit-exacta en el paso 0. Las capas de atencion completa del nucleo comparten KV del primer pase y buckets D-LSA, de modo que el contexto de 1M tokens no multiplica la memoria KV.

El entrenamiento se organiza en etapas secuenciales documentadas en el historial de commits de Hugging Face. La etapa `s1_loop_a6b` alcanzo 1000 pasos con LM loss de 0.7498, una ganancia de profundidad (`L_d1 - L_d2`) de 0.0609 y una tasa de re-enrutamiento en el segundo pase de 0.848. La etapa `s3_v2_long_1m_lsa` completo 600 pasos con loss de 1.5056 y ganancia de profundidad de 0.0873. La etapa `s2_v2_joint_bptt` completo 600 pasos con loss de 5.0757, ganancia de profundidad de 0.0053 y tasa de re-enrutamiento de 0.878. La etapa de RL con GRPO (`s4_v2_rl`) figura como pendiente. La etapa mas reciente sincronizada es `s6c_fuse_a_evo_gentle_esft_rl` en el paso 16. Los tags incluyen GRPO, lo que indica uso previsto de aprendizaje por refuerzo, aunque no se detallan los datasets ni la composicion del corpus de entrenamiento.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con un modo de profundidad configurable (`gen.depth(2)`) que activa los 64 niveles virtuales y el re-enrutamiento dinamico de expertos.
- Razonamiento matematico y resolucion de problemas simbolicos, segun el ejemplo de la model card (resolucion de ecuaciones diofanticas).
- Recuperacion y procesamiento de contextos muy largos, hasta 1M tokens, mediante YaRN y atencion dispersa latente destilada.
- Mayor diversidad de expertos consultados por token en el segundo pase, lo que en teoria mejora la cobertura de conocimiento sin coste adicional de memoria de pesos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible de forma explicita; el diseno de bucle sugiere razonamiento iterativo, pero no se documenta una API de agentes.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.
- Modo de pensamiento explicito con etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre transformers con bucle: el modelo sirve como banco de pruebas para estudiar el efecto de la profundidad virtual y el re-enrutamiento de expertos entre pases, con metricas de ganancia de profundidad ya instrumentadas en la model card.
- Analisis de documentos extensos: con 1M tokens de contexto y comparticion KV por pase, puede procesar corpus largos (expedientes, codigo base, informes) sin multiplicar la memoria KV.
- Razonamiento matematico y simbolico: el ejemplo de resolucion de ecuaciones cubicas con 2048 tokens de generacion ilustra su uso en tareas de razonamiento estructurado.
- Experimentos de eficiencia MoE: permite comparar el coste de activar entre 3.0B y 5.9B parametros unicos por token frente a un MoE estatico equivalente.
- Evaluacion de atencion lineal hibrida: las capas GDN-2 con puertas por canal permiten estudiar el equilibrio entre atencion completa y lineal en tareas de recuperacion de largo alcance.
- Prototipado de decodificacion con control de profundidad: la API `gen.depth(n)` facilita comparar calidad y latencia con uno o dos pases del nucleo recurrente.
- Fine-tuning sobre tareas especificas: al ser Apache 2.0 y estar construido sobre un base Qwen3.6, puede adaptarse con ESFT o RL (GRPO) a dominios concretos, aunque el estado de entrenamiento incompleto lo hace arriesgado para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas de entrenamiento:

| Etapa | Estado | Paso | LM loss | Ganancia de profundidad | Tasa de re-enrutamiento pase 2 |
|---|---|---|---|---|---|
| s0_probe | completada | 0 | no disponible | no disponible | no disponible |
| s1_loop_a6b | completada | 1000/1000 | 0.7498 | 0.0609 | 0.848 |
| s3_v2_long_1m_lsa | completada | 600/600 | 1.5056 | 0.0873 | no disponible |
| s2_v2_joint_bptt | completada | 600/600 | 5.0757 | 0.0053 | 0.878 |
| s4_v2_rl | pendiente | 0 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 141.7 GB en formato NVFP4, por lo que la inferencia en precision completa requiere al menos dos GPU de 80 GB (A100/H100) o una H200 de 141 GB. Con cuantizaciones adicionales no documentadas, el requisito podria reducirse, pero no hay datos publicados.
- GPU recomendadas: H100 80 GB, H200 141 GB o A100 80 GB en configuracion multi-GPU. El modelo base NVFP4 esta pensado para aceleradores con soporte de FP4 (por ejemplo, Blackwell).
- GPU de consumo: no cabe en GPUs consumer (RTX 4090 de 24 GB, RTX 5090 de 32 GB) en su formato actual; se requeriria cuantizacion agresiva no documentada.
- Opciones de despliegue: la model card solo documenta carga mediante `transformers` con la libreria `qloop` (`load_qloop_from_hub`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, y es probable que no soporten las modificaciones de bucle y re-enrutamiento sin adaptaciones.
- Latencia y throughput: no disponible. El segundo pase del nucleo recurrente duplica el calculo de 24 capas, por lo que la latencia esperada es sustancialmente mayor que la de un MoE estatico de 35B con 3B activos.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-Loop64 | 35B | ~3.0B (hasta 4.5B-5.9B unicos) | 1M | Apache 2.0 | Experimental, entrenamiento incompleto |
| unsloth/Qwen3.6-35B-A3B-NVFP4 (base) | 35B | ~3B | no disponible | Apache 2.0 | Modelo base publicado |
| Qwen3-30B-A3B | 30B | ~3B | 128K-256K (segun variante) | Apache 2.0 | Produccion |
| DeepSeek-V3 | 671B | 37B | 128K | Licencia propia | Produccion |

La comparativa con el base es la mas directa: Loop64 anade profundidad virtual y re-enrutamiento de expertos a costa de duplicar el calculo del nucleo recurrente y de un estado de entrenamiento no finalizado. Frente a MoE de tamano similar en produccion, carece de benchmarks publicados y de soporte en frameworks de inferencia estandar.

## Limitaciones y advertencias

- Modelo en fase de investigacion: la etapa de RL (`s4_v2_rl`) esta pendiente y la ultima etapa sincronizada lleva solo 16 pasos, por lo que la calidad final no esta garantizada.
- Sin benchmarks publicados: no hay resultados de MMLU, HumanEval, GSM8K ni similares que permitan evaluar su rendimiento real.
- Sin datos de sesgos ni de alucinacion: no se documenta ninguna evaluacion de seguridad, sesgo o factualidad.
- Idiomas soportados no disponibles: no se puede confirmar el soporte multilingue mas alla del heredado del base.
- Requiere la libreria `qloop` para cargar el modelo; no es compatible de forma directa con vLLM, llama.cpp, Ollama o TGI, lo que limita su despliegue en produccion.
- Coste computacional elevado: el segundo pase del nucleo recurrente duplica el calculo de 24 capas, con la latencia asociada.
- Licencia Apache 2.0 permite uso comercial, pero el estado experimental y la falta de garantias desaconsejan su uso en produccion sin validacion exhaustiva.
- El modelo base es una cuantizacion NVFP4, lo que puede introducir perdida de precision respecto al Qwen3.6 original.
- El contexto de 1M tokens depende de YaRN y D-LSA; no se documenta la degradacion de calidad a longitudes extremas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TassP0lar/Qwen3.6-35B-A3B-Loop64
- Modelo base: https://huggingface.co/unsloth/Qwen3.6-35B-A3B-NVFP4
- Paper Gated DeltaNet-2: arXiv:2605.22791 (referenciado en la model card)
- Repositorio o documentacion de la libreria `qloop`: no disponible en la informacion proporcionada

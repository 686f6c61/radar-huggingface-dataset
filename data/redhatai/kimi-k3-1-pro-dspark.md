# RedHatAI/Kimi-K3.1-Pro-DSpark

## Resumen

Kimi-K3.1-Pro-DSpark es un modelo borrador (draft model) para decodificacion especulativa sobre el modelo objetivo moonshotai/Kimi-K3.1-Pro, publicado por RedHatAI en colaboracion con el equipo Speculators de vLLM. No es un modelo generativo autonomo: su funcion es proponer bloques de tokens que el modelo objetivo verifica en una sola pasada, reduciendo la latencia de inferencia sin alterar la distribucion de salida.

Se trata de un transformer denso de 5 capas con 2.479.976.577 parametros (aproximadamente 2,5B en BF16), atencion grouped-query con ventana deslizante de 2.048 tokens en cada capa, y un bloque de borrador de 7 tokens por pasada. Consume los hidden states de 5 capas del modelo objetivo (ids 76, 80, 84, 88 y 92) y comparte el embedding y el LM head con este.

Su relevancia actual radica en que permite acelerar la inferencia de un modelo de contexto muy largo (hasta 1.048.576 tokens) manteniendo un coste de atencion y de cache KV constante gracias a la ventana deslizante de 2.048 tokens, lo que lo hace util en despliegues de produccion con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 5 capas (draft model para decodificacion especulativa, tipo DSpark) |
| Parametros totales | 2.479.976.577 (aproximadamente 2,5B, BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens; cada capa del draft atiende solo a los ultimos 2.048 |
| Tipos de cuantizacion | No disponible (checkpoint publicado en BF16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria speculators, custom_code) |

Especificaciones adicionales del modelo borrador:

| Componente | Valor |
|---|---|
| Capas | 5 capas decoder densas |
| Atencion | Grouped-query attention con ventana deslizante de 2.048 tokens en todas las capas |
| Cabeceras | 96 query heads, 16 KV heads, head dim 64 |
| Hidden size / FFN | 7168 / 14336 |
| Entrada | Hidden states de 5 capas del modelo objetivo (ids 76, 80, 84, 88, 92) |
| Bloque de borrador | 7 tokens por pasada forward |
| Cabeceras de salida | Markov head (rango 512), confidence head; embedding y LM head compartidos con el objetivo |
| Tamano del repo | 5,0 GB |

## Arquitectura y entrenamiento

El modelo sigue el esquema DSpark de decodificacion especulativa: un decoder denso de 5 capas que recibe los hidden states de cinco capas intermedias del modelo objetivo y propone 7 tokens por pasada forward. Cada capa utiliza grouped-query attention con 96 cabeceras de consulta, 16 de clave-valor y dimension de cabeza 64, con una ventana deslizante de 2.048 tokens que mantiene fijo el coste de atencion y el tamano de la cache KV independientemente de la longitud de contexto. La salida combina una Markov head de rango 512 y una confidence head, y reutiliza el embedding y el LM head del modelo objetivo.

El entrenamiento se realiza con la libreria Speculators del proyecto vLLM. La configuracion publicada indica: secuencia total de 32.768 tokens, hasta 8.192 anchors, funcion de perdida combinada `ce: 0.1` y `tv: 1.8`, optimizador Muon con learning rate 0,003 y weight decay 0,0, scheduler coseno con warmup del 5 %, 3 epocas, block size de 7, atencion causal, muestreo desde anchor, decaimiento dflash con gamma 4,0 y ponderacion de perdida por posicion con decaimiento exponencial fijo. La Markova head es de tipo vanilla con rango 512 y la confidence head esta habilitada con alpha 1,0. No se especifican en la informacion disponible el numero total de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de tokens borrador para decodificacion especulativa: propone bloques de 7 tokens por pasada que el modelo objetivo verifica.
- Aceleracion de inferencia del modelo objetivo Kimi-K3.1-Pro sin modificar la distribucion de salida (muestreo probabilistico con rechazo por bloque).
- Soporte de contexto largo: ventana deslizante de 2.048 tokens por capa, compatible con contextos de hasta 1.048.576 tokens en el modelo objetivo.
- Integracion nativa con vLLM mediante `--speculative-config` con metodo `dspark`.
- Cabecera de confianza (confidence head) para estimar la fiabilidad de los tokens propuestos.
- Cabecera Markov de rango 512 para modelar dependencias entre tokens del bloque borrador.
- No es un modelo de proposito general: no genera texto de forma autonoma, no soporta tool calling, agentes, vision ni audio por si mismo.

## Casos de uso

- Servicio de inferencia de Kimi-K3.1-Pro en produccion: desplegar el modelo objetivo con vLLM y este draft model como `--speculative-config` permite reducir la latencia por token generado manteniendo la calidad de salida del modelo objetivo.
- Atencion al cliente automatizada de alto volumen: con un modelo objetivo de contexto largo, el borrador acelera las respuestas multi-turno; en SPEED-Bench la aceptacion agrupada es de 3,269 tokens por paso, con 3,035 en humanidades y 3,480 en QA.
- Generacion de codigo asistida: en HumanEval la longitud de aceptacion es 4,660 y en MBPP 4,376, lo que reduce el coste de generacion en asistentes de codigo que usan Kimi-K3.1-Pro como backend.
- Razonamiento matematico y STEM: en GSM8K la longitud de aceptacion alcanza 5,566 y en MATH-500 4,445; en SPEED-Bench STEM es 3,187 y en Math 3,203, util en pipelines de resolucion de problemas con verificacion paso a paso.
- Procesamiento de documentos largos y RAG: la ventana deslizante de 2.048 tokens mantiene constante el coste de atencion del draft aunque el contexto crezca; en SPEED-Bench RAG la aceptacion es 4,289, la mas alta de las categorias evaluadas.
- Tareas agénticas y de ingenieria de software: en SWE-bench Pro la longitud de aceptacion es 3,302, adecuado para bucles multi-paso donde cada token cuenta en latencia.
- Despliegue con tensor parallelism en 8 GPUs: la configuracion de servicio publicada usa `--tensor-parallel-size 8`, `--max-model-len 65536`, `--max-num-seqs 128` y `--max-num-batched-tokens 8192`, pensada para clusters de produccion.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el checkpoint sirve como referencia reproducible para medir tasas de aceptacion por posicion (del 79 % en la posicion 1 al 17 % en la posicion 7, agrupado).

## Benchmarks y rendimiento

Metrica: longitud de aceptacion = 1 + tokens borrador aceptados / borradores (incluye el token bonus). Porcentajes de aceptacion por posicion sobre el total de pasos de verificacion.

| Benchmark | Prompts | Max tokens | Longitud de aceptacion | Pos. 1 | Pos. 2 | Pos. 3 | Pos. 4 | Pos. 5 | Pos. 6 | Pos. 7 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| GSM8K | 1.319 | 1.024 | 5,566 | 91 % | 82 % | 72 % | 64 % | 56 % | 49 % | 43 % |
| HumanEval | 164 | 1.024 | 4,660 | 86 % | 71 % | 59 % | 49 % | 40 % | 34 % | 28 % |
| MBPP | 974 | 1.024 | 4,376 | 84 % | 68 % | 55 % | 44 % | 35 % | 28 % | 23 % |
| MATH-500 | 500 | 2.048 | 4,445 | 84 % | 69 % | 56 % | 45 % | 37 % | 30 % | 24 % |
| SPEED-Bench low entropy | 302 | 1.536 | 3,619 | 78 % | 58 % | 42 % | 31 % | 23 % | 17 % | 13 % |
| SPEED-Bench coding | 80 | 4.096 | 4,159 | 81 % | 64 % | 50 % | 40 % | 32 % | 27 % | 22 % |
| MT-Bench | 80 | 1.024 | 3,393 | 76 % | 54 % | 38 % | 27 % | 20 % | 14 % | 11 % |
| SWE-bench Pro | 642 | 2.048 | 3,302 | 75 % | 53 % | 37 % | 26 % | 18 % | 13 % | 9 % |
| AIME 2026 | 30 | 4.096 | 3,429 | 77 % | 56 % | 40 % | 28 % | 20 % | 14 % | 10 % |
| Pooled | — | — | 3,864 | 79 % | 61 % | 46 % | 35 % | 27 % | 21 % | 17 % |

Aceptacion en SpeedBench (max tokens 4.096 en todas las categorias):

| Categoria | Conversaciones | Llamadas al modelo | Longitud de aceptacion | Aceptacion del borrador |
|---|---:|---:|---:|---:|
| Coding | 80 | 89 | 4,0957 | 44,22 % |
| Humanities | 80 | 88 | 3,0354 | 29,08 % |
| Math | 80 | 98 | 3,2025 | 31,46 % |
| QA | 80 | 80 | 3,4800 | 35,43 % |
| RAG | 80 | 105 | 4,2890 | 46,99 % |
| Reasoning | 80 | 190 | 3,5954 | 37,08 % |
| STEM | 80 | 86 | 3,1874 | 31,25 % |
| Writing | 80 | 84 | 2,8243 | 26,06 % |
| Multilingual | 80 | 80 | 4,0903 | 44,15 % |
| Summarization | 80 | 80 | 4,1758 | 45,37 % |
| Roleplay | 80 | 158 | 3,0310 | 29,01 % |
| Pooled | 880 | 1.138 | 3,2690 | 32,41 % |

Ajustes de evaluacion: servidor con `--speculative-config` de metodo `dspark`, `num_speculative_tokens: 7`, muestreo del borrador probabilistico y rechazo por bloque; cliente con chat completions, temperatura 1,0, top_p 0,95 y el conjunto de test completo por benchmark. La informacion sobre aceptacion en contexto largo esta truncada en la model card disponible, por lo que no se incluyen esos datos.

## Requisitos de hardware

- VRAM del draft model: aproximadamente 5 GB en BF16 para los 2,48B de parametros (el repo ocupa 5,0 GB). Cabe en una GPU consumer de 8 GB o superior, aunque en la practica se co-localiza con el modelo objetivo.
- GPU recomendadas: el despliegue publicado usa tensor parallelism de 8 GPUs para el modelo objetivo; el draft se sirve junto a el. No se especifica el modelo de GPU concreto.
- Cabe en GPU consumer: si, el draft aislado cabe en GPUs de 8 GB o mas; el modelo objetivo Kimi-K3.1-Pro, no.
- Opciones de despliegue: vLLM con la libreria Speculators (unica ruta documentada); no se mencionan llama.cpp, Ollama ni TGI.
- Parametros de servicio publicados: `--max-model-len 65536`, `--max-num-seqs 128`, `--max-num-batched-tokens 8192`, `--gpu-memory-utilization 0.90`, `--load-format fastsafetensors`, `--reasoning-parser kimi_k3`, `--no-enable-prefix-caching`, `--per-request-spec-decode-metrics summary`.
- Latencia y throughput: no se publican cifras absolutas de latencia o tokens por segundo; el rendimiento se expresa como longitud de aceptacion (3,864 agrupada en la evaluacion general, 3,269 en SpeedBench).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---:|---|---|---|---|
| RedHatAI/Kimi-K3.1-Pro-DSpark | Draft model DSpark para Kimi-K3.1-Pro | 2,48B | 1.048.576 (ventana 2.048) | No disponible | Hugging Face, 653 descargas, 4 likes | Aceptacion agrupada 3,864 |
| Inferact/Kimi-K3.1-Pro-DSpark-preview | Draft model DSpark (version previa) | No disponible | No disponible | No disponible | Hugging Face (referenciado en la model card) | No disponible |
| moonshotai/Kimi-K3.1-Pro | Modelo objetivo | No disponible | 1.048.576 | No disponible | Hugging Face (referenciado) | No disponible |

El checkpoint actual sustituye explicitamente a Kimi-K3.1-Pro-DSpark-preview, por lo que la comparativa natural es frente a su predecesor; no se han publicado en la informacion disponible datos de rendimiento de la version preview ni de otros draft models comparables.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo objetivo Kimi-K3.1-Pro y la libreria Speculators no produce texto utilizable.
- Licencia no disponible en la informacion proporcionada; no se puede confirmar si permite uso comercial. Conviene verificar la licencia del modelo base y del checkpoint antes de desplegarlo en produccion.
- Idiomas soportados no disponibles.
- La longitud de aceptacion cae con la posicion: del 79 % en la posicion 1 al 17 % en la posicion 7 (agrupado), y en tareas de baja entropia o escritura creativa la aceptacion es menor (Writing 2,824 en SpeedBench, MT-Bench 3,393).
- La evaluacion se realizo con ajustes concretos (temperatura 1,0, top_p 0,95, muestreo probabilistico y rechazo por bloque); otros ajustes pueden alterar la tasa de aceptacion.
- Requiere `trust_remote_code: true` y codigo personalizado (`custom_code`), lo que implica revisar el codigo antes de ejecutarlo en entornos sensibles.
- El despliegue publicado desactiva el prefix caching (`--no-enable-prefix-caching`) y la verificacion adaptativa (`enable_adaptive_verification: false`), lo que condiciona el rendimiento real.
- La seccion de aceptacion en contexto largo de la model card esta truncada en la informacion disponible; no se pueden confirmar los datos de rendimiento a 1M de tokens.
- El modelo depende de los hidden states de capas concretas del objetivo (ids 76, 80, 84, 88 y 92); cualquier cambio en el modelo base invalida el draft.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/Kimi-K3.1-Pro-DSpark
- Version previa: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark-preview
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Libreria Speculators (vLLM): https://github.com/vllm-project/speculators
- Documentacion de entrenamiento de Speculators: https://docs.vllm.ai/projects/speculators/en/latest/user_guide/tutorials/train/

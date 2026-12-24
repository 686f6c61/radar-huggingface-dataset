# tahamajs/qwen-2.5-0.5b-adasplash-attention-wikitext2

## Resumen

`qwen-2.5-0.5b-adasplash-attention-wikitext2` es un checkpoint experimental publicado por el usuario `tahamajs` dentro del proyecto NeuralOps Attention Surgery Zoo de Hoosha AI. Se trata de un Qwen2.5-0.5B (494 millones de parametros, 24 capas de decoder, dimension oculta 896, 14 cabezas de consulta y 2 de clave/valor) al que se han sustituido quirurgicamente 18 de sus 24 bloques de atencion (proporcion 3:1) por el operador `adasplash_attention` de la libreria NeuralOps, seguido de una destilacion de conocimiento en dos etapas sobre WikiText-2.

El objetivo del checkpoint no es ofrecer un modelo de produccion, sino servir como referencia controlada para comparar arquitecturas de atencion subcuadraticas frente a la atencion softmax GQA nativa del modelo base. Los numeros publicados por el autor dejan claro el coste de la intervencion: la perplejidad en la particion de validacion de WikiText-2 baja de 470.312,09 tras la sustitucion quirurgica a 251,72 despues de la destilacion, frente a los 15,38 del profesor original (`Qwen/Qwen2.5-0.5B`).

Es relevante ahora porque documenta, con telemetria reproducible y hardware de consumo (una RTX 3090 de 24 GB), el impacto real de reemplazar atencion cuadratica por operadores de complejidad lineal o subcuadratica y de recuperar capacidad mediante destilacion de representaciones ocultas, un patron cada vez mas habitual en las lineas de investigacion sobre atencion eficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal autoregresivo con 3:1 hibrido: 18/24 capas con `adasplash_attention` y 6/24 capas con GQA softmax nativa de Qwen2 |
| Parametros totales | 494 M (heredados de `Qwen/Qwen2.5-0.5B`); el autor no publica el recuento exacto tras la sustitucion |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B soporta 32.768 tokens, segun su model card original) |
| Tipos de cuantizacion | No disponible; los artefactos se distribuyen en FP16 completo (1021,37 MB) mas un adaptador |
| Idiomas soportados | Ingles (campo `language: en`); el README del modelo base declara soporte multilingue, pero esta ficha solo declara ingles |
| Licencia | MIT |
| Formato de pesos | Tensores PyTorch/safetensors en FP16 completo (1021,37 MB) mas un adaptador; libreria de carga `neuralops` |
| Modelo base | `Qwen/Qwen2.5-0.5B` |
| Dimensiones del bloque | `D=896`, `H_q=14`, `H_kv=2`, `d_h=64`, RoPE con theta = 1.000.000 |
| Repo total | 1,6 GB |
| Descargas / likes | 220 / 0 (a fecha de actualizacion del 23 de diciembre de 2026) |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B` y aplica una cirugia determinista de atencion con ratio `hybrid_3_1`. Las capas con indices `[0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22]` sustituyen su atencion original por `AdaSplashAttention`, un operador con entmax-alpha y radio local de splash, envuelto en `QwenAttentionAdapter`; las capas `[3, 7, 11, 15, 19, 23]` conservan la GQA softmax preentrenada para mantener cabezas de induccion y anclajes de recuperacion global. Cada capa transplantada hereda exactamente las matrices `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una unica `o_proj` (sin proyecciones duplicadas) y expansion de las 2 cabezas KV a 14 cabezas. El operador soporta generacion causal autoregresiva, GQA y RoPE, y dispone de despacho de kernels en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento consiste en una destilacion de conocimiento por representaciones ocultas en dos etapas ejecutada sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`) con longitud de secuencia 512, `batch_size=8`, `grad_accum=4` y una unica NVIDIA GeForce RTX 3090 de 24 GB mediante cacheado offline de representaciones (0 MB de VRAM dedicada al profesor). La etapa 1 (30% del presupuesto, 95 pasos) congela embeddings, MLPs y `lm_head` y entrena solo modulos de atencion y layer norms con pesos maestros FP32, AMP en FP16 con `GradScaler` y AdamW (`lr=2.0e-4`, `weight_decay=0.01`, recorte de gradiente 1.0), minimizando una funcion que combina el error cuadratico medio por capas con 0,25 veces la distancia coseno entre estados ocultos del estudiante y del profesor. La informacion disponible sobre la etapa 2 y sobre el numero total de tokens procesados no esta detallada en el extracto proporcionado.

## Capacidades

- Generacion de texto causal autoregresiva en ingles, heredada del modelo base Qwen2.5-0.5B.
- Conversacion multi-turno y estilo conversacional (`pipeline_tag: text-generation`, tag `conversational`).
- Soporte de Grouped-Query Attention y Rotary Position Embedding en las capas transplantadas.
- Operador de atencion subcuadratica con entmax-alpha y radio local de splash, con kernels acelerados (CUDA y Triton) y respaldo en PyTorch.
- Funcionamiento como artefacto de investigacion para comparar arquitecturas de atencion bajo un protocolo controlado.
- Capacidades de tool calling, agentes, razonamiento multi-paso, vision o audio: no disponibles en la informacion proporcionada; no se declaran.

## Casos de uso

- Estudio comparativo de arquitecturas de atencion: el checkpoint existe precisamente para medir el efecto de sustituir atencion softmax GQA por entmax-splash, usando la perplejidad en WikiText-2 (251,72) contra el profesor (15,38) como referencia reproducible.
- Investigacion sobre destilacion de representaciones ocultas: sirve como caso de exito de recuperacion tras una intervencion quirurgica que dejo la perplejidad en 470.312,09, reduciendola un 99,95%.
- Validacion de la libreria NeuralOps y del adaptador `QwenAttentionAdapter`: permite comprobar la carga de pesos FP16, el despacho CUDA/Triton/PyTorch y la expansion de cabezas KV de 2 a 14.
- Pruebas de kernel y rendimiento en GPU de consumo: al caber en una RTX 3090 de 24 GB con pesos FP16 de unos 1 GB, es util para verificar kernels subcuadraticos sin infraestructura de centro de datos.
- Integracion en pipelines de evaluacion tipo Attention Zoo: se puede registrar en el leaderboard de Hoosha AI junto al resto de variantes y contrastar telemetria cruda del dataset `Hooshaai/neuralops-results`.
- Prototipado didactico de atencion hibrida: el patron 3:1 con anclajes GQA en las capas `[3, 7, 11, 15, 19, 23]` se puede reutilizar como punto de partida para experimentos de reemplazo parcial en modelos pequenos.
- Evaluacion de la degradacion por capa: comparar capas transplantadas y capas nativas permite analizar donde se concentra la perdida de calidad en modelos de menos de 500 millones de parametros.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card y en la telemetria de destilacion. La metrica se mide en la particion de validacion de WikiText-2 (`wikitext-2-raw-v1`) con longitud de secuencia 512.

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax exacta |
| Perplejidad del estudiante tras la cirugia, sin destilar | 470.312,09 | Tras transplantar 18 de 24 capas |
| Perplejidad del estudiante tras destilacion (valor publicado, `verified: false`) | 251,72 | Metrica "WikiText-2 Post-KD Perplexity" |
| Delta absoluto de perplejidad | -470.060,37 | Cambio logrado con la destilacion |
| Reduccion relativa de perplejidad | 99,95% | Recuperacion respecto al pico posterior a la cirugia |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en FP16 para los pesos (1021,37 MB declarados) mas overhead de activaciones y del adaptador; en cuantizacion de 8 o 4 bits seria inferior, aunque el autor no distribuye pesos cuantizados.
- GPU recomendadas: el autor valida la destilacion y la evaluacion en una NVIDIA GeForce RTX 3090 de 24 GB; el modelo cabe holgadamente en cualquier GPU de consumo con 4 GB o mas de VRAM.
- Opciones de despliegue: la libreria declarada es `neuralops`, con despacho CUDA/Triton/PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles; no se han publicado mediciones de tokens por segundo ni de latencia por token.
- Requisitos del profesor en destilacion: el protocolo de cacheado offline de representaciones permite destilar con 0 MB de VRAM dedicada al modelo profesor en una unica RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (validacion) | Atencion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-adasplash-attention-wikitext2` | 494 M | No disponible | 251,72 (autor, no verificado) | Hibrida 3:1: AdaSplash + GQA | MIT | Hugging Face, 220 descargas |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | 32.768 tokens (segun su model card) | 15,38 | GQA softmax nativa | Apache 2.0 (segun su model card) | Hugging Face, ampliamente usado |
| `Qwen/Qwen2.5-1.5B` | 1.500 M | 32.768 tokens (segun su model card) | No disponible en esta informacion | GQA softmax nativa | Apache 2.0 (segun su model card) | Hugging Face |
| Variantes del Attention Zoo de Hoosha AI | 494 M (misma base) | No disponible | No disponible en esta informacion | Otros operadores de atencion | MIT | Leaderboard de Hoosha AI |

La comparacion directa relevante es con el profesor: el estudiante conserva el mismo numero de parametros pero multiplica la perplejidad por aproximadamente 16,4 (251,72 frente a 15,38), lo que indica que la ventaja de eficiencia del operador no se traduce en calidad comparable en este checkpoint.

## Limitaciones y advertencias

- Perplejidad muy degradada: 251,72 frente a los 15,38 del modelo base, un factor de unas 16 veces; el checkpoint no es apto para tareas de generacion en produccion.
- La metrica de perplejidad declarada en el `model-index` figura con `verified: false`, es decir, no ha sido verificada de forma independiente.
- No se han publicado evaluaciones de calidad generativa, razonamiento, codigo, matematicas ni seguridad; solo existe la medicion de perplejidad en WikiText-2.
- Riesgo alto de alucinacion y de texto incoherente derivado de la degradacion de perplejidad y de la cirugia de atencion.
- Solo se declara idioma ingles; no hay evidencia de comportamiento multilingue en este checkpoint.
- Longitud de contexto no documentada para el checkpoint destilado; la destilacion se realizo con secuencias de 512 tokens, por lo que el comportamiento mas alla de esa longitud no esta verificado.
- Restricciones de licencia: MIT, lo que permite uso comercial, pero la licencia del modelo base Qwen2.5-0.5B (Apache 2.0 segun su model card) y las condiciones del proyecto NeuralOps deben respetarse conjuntamente.
- Dependencia de la libreria `neuralops` para cargar el checkpoint quirurgico; no se documenta exportacion a GGUF ni compatibilidad con motores de inferencia estandar.
- El protocolo de destilacion y la arquitectura se describen de forma parcial en la informacion disponible; la etapa 2 y el detalle de datos de entrenamiento no se detallan.
- El repositorio no tiene likes ni verificacion comunitaria, hecho que refuerza la necesidad de tratarlo como artefacto experimental.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-adasplash-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de `AdaSplashAttention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/fast_kernels/adasplash_attention.py
- Leaderboard Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Metricas crudas: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext

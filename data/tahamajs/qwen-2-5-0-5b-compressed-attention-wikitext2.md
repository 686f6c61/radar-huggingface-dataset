# tahamajs/qwen-2.5-0.5b-compressed-attention-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-compressed-attention-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atencion por un operador de atencion comprimida basado en descomposicion en valores singulares truncada (SVD), seguido de una destilacion de conocimiento en dos etapas sobre WikiText-2. Lo publica el usuario tahamajs dentro del proyecto NeuralOps Attention Surgery Zoo, un banco de pruebas controlado para comparar arquitecturas de atencion subcuadraticas en modelos causales pequenos.

El modelo mantiene el esqueleto de Qwen2.5-0.5B (arquitectura Qwen2, 24 capas, dimension oculta 896, 14 cabezas de consulta y 2 de clave-valor con GQA, RoPE con theta de 1.000.000) y conserva 6 capas de atencion softmax nativa como anclas. Su interes no es el rendimiento absoluto, sino servir como evidencia empirica de que un transplante de atencion de este tipo puede recuperarse mediante destilacion: la perplejidad pasa de 340.984,77 tras la cirugia a 95,76 despues de la destilacion, frente a la linea base del profesor de 15,38.

Es relevante para investigadores que estudian atencion subcuadratica, cirugia de atencion y destilacion de representaciones ocultas en modelos compactos, y para equipos que quieran evaluar el coste real (en calidad) de reemplazar atencion softmax por operadores comprimidos antes de escalar a modelos mayores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con atencion hibrida 3:1 (18 capas de atencion comprimida por SVD + 6 capas de GQA softmax nativa) |
| Parametros totales | 501.827.200 (segun metadatos del Hub); 494 M indicados en la model card para la base |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la evaluacion se realizo con longitud de secuencia 512 |
| Tipos de cuantizacion | No disponible; el autor publica pesos en FP16 completo (957,20 MB) mas un adaptador |
| Idiomas soportados | Ingles (etiqueta `en` en la model card) |
| Licencia | MIT |
| Formato de pesos | Safetensors (FP16 completo mas adaptador) |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B` (494 M de parametros, 24 capas, D=896, Hq=14, Hkv=2, dh=64, GQA, RoPE con theta=1.000.000). NeuralOps aplica una ratio de cirugia determinista `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] (18 de 24, 75%) usan `compressed_attention` envuelta en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] (6 de 24, 25%) conservan la atencion GQA softmax preentrenada para mantener el enrutamiento contextual global y los anclajes de recuperacion. Cada capa transplantada hereda exactamente los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una unica `o_proj` sin duplicar y expansion de cabezas KV de 2 a 14. El operador `CompressedAttentionLayer` implementa atencion multi-cabeza comprimida mediante SVD truncada y dispone de despacho de kernel en tres niveles (CUDA, Triton y PyTorch).

El entrenamiento posterior consiste en una destilacion de conocimiento de representaciones ocultas en dos etapas, realizada con la arquitectura de cacheado offline de representaciones de NeuralOps (seccion 21.1 de la documentacion) sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 0 MB de VRAM ocupados por el profesor. La etapa 1 fue una alineacion de subespacio con backbone congelado (30% del presupuesto, 76 pasos), entrenando solo los modulos de atencion (`self_attn`) y las normalizaciones de capa (`layernorm`), con embeddings, MLPs y `lm_head` congelados. Los datos de entrenamiento y evaluacion son `Salesforce/wikitext` (`wikitext-2-raw-v1`), con las metricas registradas en `Hooshaai/neuralops-results`.

## Capacidades

- Generacion de texto causal autorregresiva en ingles.
- Conversacion multiturno (pipeline `text-generation` con etiquetas `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del checkpoint base Qwen2.5-0.5B, aunque no verificadas en esta variante.
- Soporte de causalidad y de GQA en el operador de atencion reemplazado, con RoPE conservado.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento extendido, vision ni audio.

## Casos de uso

- Investigacion comparativa de atencion subcuadratica: el checkpoint forma parte del Attention-Zoo Leaderboard y permite medir perplejidad en WikiText-2 frente a otras variantes de cirugia (lineal, SVD, hibridas) con la misma receta de destilacion.
- Reproduccion de experimentos de cirugia de atencion: el autor documenta el reparto exacto de capas (18/24 transplantadas y 6/24 nativas) y los tensores heredados del profesor, lo que permite reproducir el transplante sobre Qwen2.5-0.5B.
- Estudio de destilacion de representaciones ocultas: la cache offline de representaciones del profesor permite destilar en una RTX 3090 de 24 GB sin cargar el profesor en VRAM, util como caso practico para entornos con recursos limitados.
- Linea base de perplejidad para ablaciones: el valor de 95,76 en la validacion de WikiText-2 (secuencia 512, batch 8, grad_accum 4) sirve como referencia para calibrar cuantas capas pueden reemplazarse antes de degradar la calidad.
- Pruebas de integracion de la libreria NeuralOps: el modelo se carga con `library_name: neuralops` y ejerce los operadores `CompressedAttentionLayer`, el despacho CUDA/Triton/PyTorch y el `QwenAttentionAdapter`.
- Docencia sobre compromisos de eficiencia y calidad: la progresion de perplejidad (15,38 del profesor, 340.984,77 tras el transplante y 95,76 tras destilar) ilustra cuantitativamente el coste de reemplazar atencion softmax en un modelo de 0,5 B.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados por terceros). Evaluacion sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`, split de validacion) con longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en una NVIDIA GeForce RTX 3090 de 24 GB.

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia de GQA softmax causal |
| Perplejidad zero-shot del estudiante tras el transplante | 340.984,77 | Inmediatamente despues de sustituir 18/24 capas |
| Perplejidad del estudiante tras la destilacion | 95,76 | Metrica oficial del `model-index`; no verificada |
| Delta absoluto de perplejidad | -340.889,02 | Cambio logrado por la destilacion |
| Reduccion relativa de perplejidad | 99,97% | Recuperacion desde el pico posterior a la cirugia |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,1 GB y los pesos FP16 completos pesan 957,20 MB, por lo que la inferencia en FP16 necesita aproximadamente 1 GB de pesos mas el coste de actuaciones y cache KV.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para FP16 en secuencias cortas; el autor uso una RTX 3090 de 24 GB para la destilacion.
- Cabe en GPU de consumo: si, en practicamente todas las GPU de consumo recientes (por encima de 2-4 GB de VRAM).
- Opciones de despliegue: la libreria nativa es NeuralOps, con despacho CUDA, Triton y PyTorch. La model card no documento la compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y no se publican formatos GGUF. Al ser un checkpoint Qwen2 con adaptador y capas custom, la carga con transformadores estandar requeriria reimplementar los modulos `CompressedAttentionLayer` y `QwenAttentionAdapter`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 (val) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| `tahamajs/qwen-2.5-0.5b-compressed-attention-wikitext2` | 501.827.200 (metadatos Hub) | No disponible (evaluado a 512) | 95,76 tras destilacion | MIT | Hugging Face, 390 descargas, 2 likes |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | No disponible en la informacion | 15,38 | No disponible en la informacion | Hugging Face |
| Otras variantes del Attention Surgery Zoo | No disponible | No disponible | No disponible | MIT (proyecto NeuralOps) | Leaderboard `Hooshaai/Attention-Zoo-Leaderboard` |

No se han encontrado en la informacion proporcionada otros modelos comparables fuera del universo Qwen2.5-0.5B y el propio banco de pruebas de NeuralOps.

## Limitaciones y advertencias

- Degradacion de calidad marcada: la perplejidad tras la destilacion (95,76) multiplica por mas de seis la del profesor (15,38); el modelo no es apto para tareas de produccion que requieran la calidad del Qwen2.5-0.5B original.
- Sesgos desconocidos: no se documenta evaluacion de sesgos, toxicidad ni seguridad en la informacion disponible.
- Riesgo de alucinacion: alto por su tamano (0,5 B) y por la degradacion de perplejidad; no hay evaluaciones de fidelidad factual.
- Limitaciones de contexto e idioma: solo se declara ingles; la evaluacion se hizo a 512 tokens y no se especifica la longitud maxima de contexto efectiva tras el transplante de atencion.
- Dependencia de la libreria NeuralOps: los pesos requieren los modulos personalizados `CompressedAttentionLayer` y `QwenAttentionAdapter`; no hay formatos GGUF ni integracion documentada con runtimes de inferencia de terceros.
- Restricciones de licencia: MIT permite uso comercial, pero la licencia se enlaza al repositorio GitHub de NeuralOps; no se detalla la licencia del checkpoint base Qwen2.5-0.5B, que debe verificarse antes de un uso comercial.
- Caveat de evaluacion: los benchmarks son declarados por el autor, no verificados, y se limitan a perplejidad en WikiText-2; no hay evaluaciones de tareas ni de latencia real.
- Acoplamiento a un dataset concreto: la destilacion se hizo sobre WikiText-2, por lo que el modelo puede estar adaptado a ese dominio.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-compressed-attention-wikitext2
- Leaderboard Attention Zoo: https://huggingface.co/spaces/Hooshaai/Attention-Zoo-Leaderboard
- Dataset de resultados: https://huggingface.co/datasets/Hooshaai/neuralops-results
- Dataset de evaluacion: https://huggingface.co/datasets/Salesforce/wikitext
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `CompressedAttentionLayer`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/compressed_attention.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE

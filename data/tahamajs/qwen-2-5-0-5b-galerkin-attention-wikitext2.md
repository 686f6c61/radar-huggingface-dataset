# tahamajs/qwen-2.5-0.5b-galerkin-attention-wikitext2

## Resumen

Este repositorio contiene un checkpoint experimental de `Qwen/Qwen2.5-0.5B` en el que se han sustituido 18 de las 24 capas de atencion del decoder (disposicion hibrida 3:1) por el operador `galerkin_attention` (`GalerkinAttention`), una atencion de proyeccion Petrov-Galerkin de familia lineal incluida en la libreria NeuralOps. Tras la cirugia de atencion, el modelo se sometio a una destilacion de conocimiento en dos etapas sobre representaciones ocultas utilizando el conjunto WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`).

El modelo base Qwen2.5-0.5B tiene 494 M de parametros, 24 capas, dimension oculta D=896, 14 cabezas de consulta y 2 cabezas KV con GQA, y RoPE con theta=1.000.000. La motivacion del experimento es evaluar si una atencion subcuadratica/lineal puede sustituir a la atencion softmax nativa en un modelo causal pequeno sin destruir la capacidad de recuperacion de contexto, manteniendo 6 capas ancla con GQA original (indices 3, 7, 11, 15, 19 y 23).

El resultado medido es una perplejidad de 153,16 en la particion de validacion de WikiText-2 tras la destilacion, frente a una linea base del profesor de 15,38 y una perplejidad cero-shot de 295.128,06 inmediatamente despues del transplante. Es, por tanto, un artefacto de investigacion sobre atencion lineal, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2) con atencion hibrida: 18/24 capas con `galerkin_attention` (Petrov-Galerkin, familia lineal) y 6/24 capas con GQA softmax nativa |
| Parametros totales | 535.364.224 (metadatos del Hub); el modelo base declara 494 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; evaluado a longitud de secuencia 512 |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1021,18 MB, mas adaptador) |
| Idiomas soportados | Ingles (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B`: 24 bloques de decoder con D=896, H_q=14, H_kv=2 y d_h=64, GQA y RoPE con theta=1.000.000. Sobre esa base se aplica una "cirugia de atencion" determinista con ratio `hybrid_3_1`: las capas 0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21 y 22 usan `galerkin_attention` envuelta en `QwenAttentionAdapter`, mientras que las capas 3, 7, 11, 15, 19 y 23 conservan la atencion GQA softmax preentrenada como anclas de enrutamiento contextual global. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una unica `o_proj` y expansion de cabezas KV de 2 a 14. El operador soporta enmascaramiento causal autoregresivo y GQA, y dispone de despacho de kernels en tres niveles (CUDA / Triton / PyTorch).

El entrenamiento consistio en una destilacion de conocimiento en dos etapas sobre WikiText-2, ejecutada con la arquitectura de cacheado offline de representaciones de NeuralOps en una NVIDIA GeForce RTX 3090 de 24 GB, sin VRAM de profesor en GPU. La etapa 1 (30 % del presupuesto, 124 pasos) congela el backbone y alinea el subespacio entrenando solo modulos de atencion y normalizaciones, con AdamW (lr=2.0e-4, weight_decay=0.01, grad clipping 1.0), pesos maestros en FP32 con AMP FP16 y GradScaler, y una perdida combinada de MSE por capa mas 0,25 por (1 - coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70 % del presupuesto, 285 pasos) realiza destilacion de representaciones de extremo a extremo; la model card no detalla la funcion objetivo completa de esta segunda etapa.

## Capacidades

- Generacion de texto causal autoregresiva en ingles.
- Conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la perplejidad resultante.
- Soporte de tool calling / function calling: no disponible de forma verificada en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma verificada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Capacidades especiales: atencion lineal subcuadratica en 18 de 24 capas, con despacho de kernels CUDA/Triton/PyTorch; no se declaran modos de pensamiento, vision ni audio.

## Casos de uso

- Investigacion en atencion lineal y operadores neurales: el checkpoint permite medir el impacto de sustituir atencion softmax por `galerkin_attention` en un modelo causal pequeno, comparando la perplejidad post-destilacion (153,16) con la linea base del profesor (15,38) en WikiText-2.
- Estudio de cirugia de atencion y destilacion: sirve como referencia reproducible de un protocolo de transplante 3:1 con herencia de proyecciones y destilacion en dos etapas, util para disenar experimentos similares en otros modelos Qwen.
- Prototipado de kernels CUDA/Triton: al exponer un despacho de tres niveles, es un banco de pruebas para validar implementaciones de atencion lineal y su integracion con GQA y RoPE.
- Evaluacion de escalado subcuadratico: permite analizar el coste/calidad de la atencion lineal a longitud de secuencia 512 y extrapolar hipotesis para contextos mayores.
- Docencia y formacion: ejemplo practico de hibridacion de capas de atencion y de metricas de perplejidad antes y despues de la destilacion (295.128,06 frente a 153,16).
- Generacion de texto en ingles de baja exigencia: puede usarse en demos y pruebas de integracion con la libreria NeuralOps, siempre que se acepte la calidad reducida frente al modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card, medidos en la particion de validacion de WikiText-2 (`wikitext-2-raw-v1`) a longitud de secuencia 512 (batch_size=8, grad_accum=4) en una RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Referencia GQA softmax causal exacta |
| Perplejidad cero-shot del estudiante tras el transplante | 295.128,06 | Inmediatamente despues de sustituir 18/24 capas |
| Perplejidad del estudiante tras destilacion | 153,16 | Tras destilacion en dos etapas de estados ocultos |
| Delta absoluto de perplejidad | -294.974,90 | Cambio logrado mediante destilacion |
| Reduccion relativa de perplejidad | 99,95 % | Recuperacion desde el pico cero-shot |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en FP16 ocupan aproximadamente 1,02 GB (1021,18 MB), por lo que la inferencia cabe holgadamente en GPUs de 4-6 GB; con cuantizacion a 8 o 4 bits (no publicada) el requisito seria menor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor uso una NVIDIA GeForce RTX 3090 de 24 GB para la destilacion.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o equivalentes.
- Opciones de despliegue: la libreria declarada es `neuralops`, con despacho de kernels CUDA/Triton/PyTorch. No se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el operador `galerkin_attention` no es estandar.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-galerkin-attention-wikitext2` | 535 M (494 M base) | No disponible (evaluado a 512) | 153,16 (post-KD) | MIT | Hugging Face, libreria `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | No disponible en la informacion | 15,38 | Apache 2.0 (segun modelo base; no confirmado en la informacion) | Hugging Face, transformers |
| Alternativas de 0,5 B con atencion lineal | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La perplejidad post-destilacion (153,16) es aproximadamente diez veces la del profesor (15,38), lo que indica una degradacion sustancial de la calidad del lenguaje.
- El checkpoint es un artefacto de investigacion sobre atencion lineal; no esta validado para uso en produccion.
- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen2.5-0.5B.
- Riesgo de alucinacion: elevado, coherente con la perplejidad medida.
- Limitaciones de contexto e idioma: solo ingles declarado; no se especifica longitud de contexto maxima y la evaluacion se limita a 512 tokens.
- Restricciones de licencia: MIT para este checkpoint; el modelo base Qwen2.5-0.5B tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveat de despliegue: requiere la libreria `neuralops` y el operador `galerkin_attention`; no es un checkpoint compatible con pilas estandar de transformers sin adaptacion.
- La model card esta truncada en la descripcion de la etapa 2 de destilacion, por lo que el protocolo completo no es verificable.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-galerkin-attention-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion de `galerkin_attention`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/linear/galerkin_attention.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext

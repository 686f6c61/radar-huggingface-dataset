# tahamajs/qwen-2.5-0.5b-fused-svd-kernel-wikitext2

## Resumen

`qwen-2.5-0.5b-fused-svd-kernel-wikitext2` es un checkpoint experimental derivado de `Qwen/Qwen2.5-0.5B` en el que el autor (tahamajs) ha sustituido 18 de las 24 capas de atención del decoder por el operador `FusedSVDKernelAttention` de la librería NeuralOps, un módulo de atención lineal basado en SVD y kernel fusionado con despacho a tres niveles (CUDA, Triton y PyTorch). Las 6 capas restantes conservan la atención GQA softmax original de Qwen2 como anclas de recuperación contextual, configurando una topología híbrida 3:1.

Tras la cirugía, el modelo se sometió a una destilación de conocimiento en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), entrenando únicamente módulos de atención y normalizaciones de capa. El resultado es un modelo de 533,3 M de parámetros con licencia MIT cuyo propósito no es la producción, sino servir como banco de pruebas reproducible para investigar atención subcuadrática en modelos causales compactos.

Su relevancia es metodológica: documenta con telemetría detallada el colapso de perplejidad tras la cirugía (821.427,41) y la recuperación parcial mediante destilación (364,46), frente a la línea base del profesor (15,38). Es decir, demuestra el procedimiento y sus límites, no un modelo listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only híbrido: 18/24 capas con `FusedSVDKernelAttention` (atención lineal SVD-kernel) y 6/24 con GQA softmax nativa de Qwen2 |
| Parametros totales | 533.299.840 (metadatos del Hub); la model card cita 494 M para el modelo base |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base Qwen2.5-0.5B soporta hasta 32.768 tokens, pero la model card no declara contexto efectivo tras la cirugía) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16 completo, 1017,23 MB, más adaptador) |
| Idiomas soportados | Inglés (`en` en la model card); sin evaluación multilingüe |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16 completo + adaptador) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-0.5B` (24 capas, dimensión oculta D=896, 14 cabezas de consulta, 2 cabezas KV, dimensión por cabeza d_h=64, RoPE con theta=1.000.000). La cirugía sustituye las capas de atención en los índices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] por `FusedSVDKernelAttention` envuelto en un `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] mantienen la atención GQA softmax preentrenada. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con expansión de cabezas KV de 2 a 14 y una única proyección de salida sin duplicar. El adaptador gestiona RoPE y el soporte GQA.

La destilación se ejecutó en una RTX 3090 (24 GB) con caché offline de representaciones y 0 MB de VRAM ocupada por el profesor. La etapa 1 (30 % del presupuesto, 129 pasos) congela embeddings, MLP y `lm_head`, y entrena solo atención y layernorm con AdamW (lr=2,0e-4, weight decay 0,01, clipping 1,0) y pesos maestros FP32 con AMP FP16, minimizando MSE por capa más 0,25·(1 − coseno) entre estados ocultos del estudiante y del profesor. La etapa 2 (70 % del presupuesto, 296 pasos) hace destilación extremo a extremo sobre los 24 flujos residuales con lr=6,0e-5 y peso de coseno 0,50. El dataset de entrenamiento y evaluación es WikiText-2 en su split de validación, con longitud de secuencia 512, batch 8 y acumulación de gradiente 4.

## Capacidades

- Generación de texto causal autorregresiva en inglés.
- Atención lineal subcuadrática en el 75 % de las capas, con despacho de kernel a tres niveles (CUDA, Triton, PyTorch).
- Soporte de GQA y RoPE mediante adaptador.
- Capacidad de recuperación contextual preservada en las 6 capas ancla con atención softmax.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento, visión ni audio.
- No se documenta capacidad multilingüe más allá del inglés declarado.

## Casos de uso

- Investigación en atención subcuadrática: el checkpoint sirve como referencia reproducible para comparar operadores de atención lineal frente a softmax en modelos causales de 0,5 B, con topología y telemetría de destilación completamente documentadas.
- Banco de pruebas de cirugía de atención: permite validar pipelines de sustitución de capas (por ejemplo, con `attention-surgery` de NeuralOps) y medir el impacto de distintas ratios híbridas sobre la perplejidad.
- Estudio de destilación por representaciones: la curva de perplejidad pre-KD (821.427,41) y post-KD (364,46) sirve para calibrar protocolos de alineación de subespacios y funciones de pérdida MSE+coseno.
- Evaluación de kernels fusionados: útil para medir el rendimiento de `FusedSVDKernelAttention` en CUDA, Triton y PyTorch sobre un modelo real de 533 M de parámetros.
- Docencia y divulgación: ejemplo didáctico de cómo una intervención arquitectónica agresiva degrada un modelo preentrenado y cómo la destilación recupera solo una fracción del rendimiento.
- Línea base negativa en benchmarks: al tener una perplejidad de 364,46 frente a 15,38 del profesor, sirve como cota inferior para detectar mejoras en futuras variantes de atención lineal.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card, medidos en WikiText-2 (`wikitext-2-raw-v1`, split de validación) a longitud de secuencia 512, batch 8, acumulación de gradiente 4, sobre RTX 3090 de 24 GB:

| Metrica | Valor | Notas |
|---|---:|---|
| Perplejidad del profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Línea base GQA softmax exacta |
| Perplejidad del estudiante pre-KD (zero-shot) | 821.427,41 | Inmediatamente tras transplantar 18/24 capas |
| Perplejidad del estudiante post-KD | 364,46 | Tras destilación de representaciones en 2 etapas |
| Delta absoluto de perplejidad | −821.062,95 | Cambio logrado mediante destilación |
| Reducción relativa de perplejidad | 99,96 % | Recuperación desde el pico post-cirugía |

El resultado post-KD (364,46) sigue siendo más de 23 veces superior a la perplejidad del profesor (15,38), lo que confirma que la recuperación es parcial y que el checkpoint no es apto para generación de calidad en producción.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos más overhead de activaciones y caché KV; en torno a 1,5-2 GB en la práctica.
- En cuantización de 8 bits cabría en unos 0,6 GB y en 4 bits en unos 0,35 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; la destilación se realizó en una RTX 3090 de 24 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en Apple Silicon con suficiente memoria unificada.
- Opciones de despliegue: la librería `neuralops` es la vía natural para cargar el operador `FusedSVDKernelAttention`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, y el formato safetensors con adaptador propio probablemente requiera conversión para esos motores.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplejidad WikiText-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `tahamajs/qwen-2.5-0.5b-fused-svd-kernel-wikitext2` | 533,3 M | No disponible | 364,46 (post-KD) | MIT | Hugging Face, librería `neuralops` |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494 M | Hasta 32.768 tokens | 15,38 (línea base del autor) | Apache 2.0 | Hugging Face, amplio soporte en vLLM, llama.cpp, Ollama |
| `Qwen/Qwen2.5-0.5B-Instruct` | 494 M | Hasta 32.768 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, amplio soporte |

El checkpoint objeto de esta ficha es un derivado experimental del profesor; la comparativa relevante es frente a su propio modelo base, ya que no se dispone de datos de otros modelos con atención lineal comparable en el mismo rango de tamaño.

## Limitaciones y advertencias

- Perplejidad post-KD de 364,46 frente a 15,38 del profesor: la calidad de generación es muy inferior y el modelo no es adecuado para uso en producción.
- Entrenado y evaluado exclusivamente sobre WikiText-2 en inglés; no hay evidencia de generalización a otros dominios ni idiomas.
- Riesgo elevado de alucinación y de texto incoherente derivado de la degradación de la atención.
- La cirugía afecta al 75 % de las capas; las 6 capas ancla mitigan parcialmente la pérdida, pero no la eliminan.
- Requiere la librería `neuralops` para cargar el operador `FusedSVDKernelAttention`; no se documenta compatibilidad con motores de inferencia estándar.
- No se han publicado evaluaciones de sesgos, seguridad ni robustez.
- Licencia MIT permisiva para uso comercial, pero el modelo base Qwen2.5-0.5B tiene licencia Apache 2.0, que conviene verificar en cascada.
- No se documenta longitud de contexto efectiva tras la cirugía; no asumir los 32.768 tokens del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-fused-svd-kernel-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/svd/fused_svd_kernel.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext

# tahamajs/qwen-2.5-0.5b-alibi-wikitext2

## Resumen

`tahamajs/qwen-2.5-0.5b-alibi-wikitext2` es un checkpoint derivado de `Qwen/Qwen2.5-0.5B` en el que se han sustituido quirúrgicamente 18 de las 24 capas de atención del decoder (disposición híbrida 3:1) por el operador `ALiBiAttention` de la librería NeuralOps, seguido de una destilación de conocimiento en dos etapas sobre WikiText-2. Lo publica el usuario `tahamajs` dentro del proyecto NeuralOps "Attention Surgery Zoo", una iniciativa de investigación sobre atención subcuadrática y sustitución de operadores en modelos preentrenados.

El modelo conserva la arquitectura base Qwen2.5-0.5B (24 capas, dimensión oculta 896, 14 cabezas de consulta y 2 de clave/valor con GQA, cabeza de 64 dimensiones) y los pesos originales de proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` en cada capa transplantada, con expansión de cabezas KV de 2 a 14. El resultado es un modelo de 535.364.224 parámetros en formato safetensors FP16 (aproximadamente 1,3 GB de repositorio) con licencia MIT.

Su relevancia es fundamentalmente experimental: sirve como referencia reproducible de cómo un operador de atención con sesgo lineal (ALiBi) puede sustituir a la atención softmax con RoPE en un modelo compacto, y documenta el coste de perplexidad de esa operación (95,07 PPL tras destilación frente a 15,38 del profesor original en WikiText-2). No es un modelo pensado para producción generalista, sino para estudiar extrapolación de longitud, eficiencia de atención y protocolos de destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder Qwen2 con 18/24 capas sustituidas por ALiBiAttention (hibrido 3:1) y 6/24 capas nativas con GQA softmax; RoPE gestionado por adaptador |
| Parametros totales | 535.364.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no declara ventana; el entrenamiento y la evaluacion usan secuencia de 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (segun metadatos de la model card); el resto no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (FP16, aproximadamente 1021,18 MB de pesos completos mas adaptador) |

## Arquitectura y entrenamiento

La arquitectura parte de `Qwen/Qwen2.5-0.5B` (494M parametros, 24 capas, D=896, Hq=14, Hkv=2, d_h=64). Sobre esa base se aplica una "cirugia" determinista con ratio `hybrid_3_1`: las capas con indices [0, 1, 2, 4, 5, 6, 8, 9, 10, 12, 13, 14, 16, 17, 18, 20, 21, 22] (18 de 24, 75%) usan `ALiBiAttention` envuelta en `QwenAttentionAdapter`, mientras que las capas [3, 7, 11, 15, 19, 23] (6 de 24, 25%) conservan la atencion softmax GQA preentrenada como anclas de enrutamiento contextual y recuperacion. ALiBi aplica un sesgo aditivo por cabeza `bias[h, i, j] = -slope_h * (i - j)` en modo causal y `-slope_h * |i - j|` en bidireccional, sin embeddings posicionales, lo que favorece la extrapolacion de longitud. Cada capa transplantada hereda los tensores `q_proj`, `k_proj`, `v_proj` y `o_proj` del profesor, con una unica `o_proj` y expansion de cabezas KV de 2 a 14. El despacho de kernels es de tres niveles: CUDA, Triton y PyTorch.

El entrenamiento consistio en destilacion de representaciones ocultas en dos etapas sobre WikiText-2 (`Salesforce/wikitext`, `wikitext-2-raw-v1`), ejecutada en una NVIDIA GeForce RTX 3090 de 24 GB con cacheado offline de representaciones del profesor (0 MB de VRAM del profesor). La etapa 1 (30% del presupuesto, 116 pasos) congela embeddings, MLPs y `lm_head` y entrena solo modulos de atencion y layer norms con AdamW (lr=2.0e-4, weight decay 0.01, grad clipping 1.0), pesos maestros FP32 con AMP FP16 y `GradScaler`, minimizando `MSE + 0.25 * (1 - cos(h_s, h_t))` capa a capa. La etapa 2 (70% del presupuesto, 267 pasos) hace destilacion end-to-end de representaciones con `MSE + 0.50 * (1 - cos(h_s, h_t))` y lr=6.0e-5. No se documenta RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva causal en ingles.
- Razonamiento y generacion de codigo heredados del modelo base Qwen2.5-0.5B, aunque degradados por la perdida de perplexidad tras la sustitucion de atencion.
- Soporte de conversacion multi-turno segun el pipeline declarado (`text-generation`, tag `conversational`).
- Atencion con sesgo lineal (ALiBi) sin embeddings posicionales, orientada a extrapolacion de longitud.
- Manejo de Grouped-Query Attention en las capas transplantadas mediante adaptador.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion sobre atencion subcuadratica: permite comparar empiricamente el efecto de sustituir atencion softmax con RoPE por ALiBi en un modelo de 0,5B, usando la PPL de WikiText-2 (95,07) frente al profesor (15,38) como linea base reproducible.
- Estudio de protocolos de destilacion: el repositorio documenta dos etapas con hiperparametros concretos (116 y 267 pasos, funciones de perdida MSE mas coseno), util como referencia para replicar o variar el esquema en otros modelos.
- Pruebas de extrapolacion de longitud: al no usar embeddings posicionales, el operador ALiBi es candidato para experimentos de generalizacion a secuencias mas largas que las 512 tokens usadas en entrenamiento.
- Benchmarking de kernels: el despacho CUDA/Triton/PyTorch de NeuralOps permite medir rendimiento de implementaciones de atencion en una RTX 3090, que es el hardware declarado por el autor.
- Educacion y divulgacion: ejemplo didactico de "cirugia de atencion" con herencia de pesos `q_proj`/`k_proj`/`v_proj`/`o_proj` y expansion GQA, documentado paso a paso.
- Base para experimentos de recuperacion de calidad: el salto de PPL de 1.347.292,33 (zero-shot tras la cirugia) a 95,07 (tras destilacion) sirve como caso de estudio de cuanto puede recuperarse con destilacion de representaciones frente a fine-tuning completo.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni pipelines de agentes: la degradacion de perplexidad (mas de 6 veces el profesor) y la falta de documentacion de tool calling lo desaconsejan.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados):

| Metrica | Valor | Notas |
|---|---|---|
| Profesor (`Qwen/Qwen2.5-0.5B`) | 15,38 | Perplexidad causal softmax GQA de referencia |
| Estudiante zero-shot tras cirugia (pre-KD) | 1.347.292,33 | Inmediatamente tras transplantar 18/24 capas |
| Estudiante destilado (post-KD) | 95,07 | Tras destilacion de representaciones en dos etapas |
| Delta absoluto de perplexidad | -1.347.197,26 | Cambio logrado por destilacion |
| Reduccion relativa de PPL | 99,99% | Recuperacion desde el pico post-cirugia |

Evaluado en WikiText-2 (`wikitext-2-raw-v1`), split de validacion, longitud de secuencia 512, `batch_size=8`, `grad_accum=4`, en NVIDIA GeForce RTX 3090 24GB. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1,1 GB de pesos mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU con 4 GB o mas.
- GPU recomendadas: el autor declara entrenamiento en NVIDIA GeForce RTX 3090 24GB; para inferencia basta una RTX 3060, RTX 4060, RTX 4090 o cualquier A100/H100.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas con 4 GB o mas de VRAM.
- Opciones de despliegue: la model card declara la libreria `neuralops` con despacho CUDA/Triton/PyTorch; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el operador ALiBi personalizado probablemente requiera el codigo de NeuralOps para cargarse.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/qwen-2.5-0.5b-alibi-wikitext2` | 535.364.224 | no disponible (entrenado a 512) | 95,07 | MIT | Hugging Face, 85 descargas |
| `Qwen/Qwen2.5-0.5B` (profesor) | 494M | 32.768 tokens (segun documentacion de Qwen2.5) | 15,38 | Apache 2.0 (segun Qwen) | Hugging Face |
| `Qwen/Qwen2.5-1.5B` | 1.500M aprox. | 32.768 tokens (segun documentacion de Qwen2.5) | no disponible en esta informacion | Apache 2.0 (segun Qwen) | Hugging Face |

La comparativa directa relevante es contra el profesor: el estudiante ALiBi tiene 41 millones de parametros mas (por la expansion de cabezas KV y adaptadores) y una perplexidad 6,2 veces mayor en WikiText-2. No se dispone de datos para comparar con otros modelos de atencion subcuadratica de tamano similar.

## Limitaciones y advertencias

- Degradacion severa de calidad: la PPL de 95,07 frente a 15,38 del profesor implica que el modelo produce texto notablemente menos coherente y fluido; no es apto para uso en produccion sin evaluacion adicional.
- Riesgo alto de alucinacion y de generacion incoherente, especialmente en secuencias largas o fuera del dominio de WikiText-2, que es el unico corpus de destilacion documentado.
- La destilacion se hizo exclusivamente sobre WikiText-2 (ingles, dominio enciclopedico); no hay evidencia de generalizacion a otros dominios ni a conversacion real, pese al tag `conversational`.
- Solo se declara ingles como idioma; el comportamiento multilingue no esta documentado.
- El contexto maximo no esta declarado; el entrenamiento y la evaluacion usan 512 tokens, por lo que no hay garantia de calidad a longitudes mayores aunque ALiBi extrupe en teoria.
- Dependencia de la libreria `neuralops` y de sus kernels CUDA/Triton: no es un checkpoint estandar de `transformers`, lo que complica el despliegue en stacks habituales.
- Licencia MIT en el codigo del proyecto, pero el modelo base Qwen2.5-0.5B tiene su propia licencia (Apache 2.0 segun Qwen); conviene revisar ambas antes de uso comercial.
- Los resultados de benchmarks estan declarados por el autor con `verified: false`; no hay verificacion independiente.
- Repositorio con muy baja adopcion (85 descargas, 0 likes) y sin documentacion de soporte ni mantenimiento.
- La model card aparece truncada en la informacion proporcionada (etapa 2 de destilacion incompleta), por lo que algunos hiperparametros finales no son verificables.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/qwen-2.5-0.5b-alibi-wikitext2
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion ALiBiAttention: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/modern/alibi.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext

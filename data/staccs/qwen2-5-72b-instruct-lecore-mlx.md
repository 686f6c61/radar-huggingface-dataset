# staccs/Qwen2.5-72B-Instruct-lecore-mlx

## Resumen

Qwen2.5-72B-Instruct-lecore-mlx es una cuantización de precisión mixta en formato MLX del modelo Qwen/Qwen2.5-72B-Instruct, publicada por el usuario staccs dentro de su flota de builds "QwenCoin" y generada con su motor propio TensorFold. No es un modelo nuevo ni un reentrenamiento: se trata exclusivamente de una compresión del checkpoint original de 72.706 millones de parámetros, pensada para ejecutarse en Apple Silicon mediante mlx-lm. El resultado ocupa 26,80 GB de pesos en seis shards safetensors, con un ancho de bits efectivo de 2,948 bpw.

El interés técnico de esta ficha está en el método de asignación de bits: en lugar de aplicar una cuantización uniforme de 3 bits, cada tensor lineal del decodificador recibió un ancho de bits (2, 3 o 4) elegido por medición de daño en la distribución de siguiente token (divergencia KL frente a fp16) sobre un conjunto de calibración con texto, código, SQL y markdown. El histograma resultante reparte 295 tensores a 2 bits, 174 a 3 bits y 91 a 4 bits, con embeddings a 4 bits y lm_head a 6 bits.

Es relevante ahora porque demuestra que una cuantización guiada por medición puede reducir un modelo de 72B a menos de 27 GB manteniendo un MMLU de 82,1 % en subconjunto, aunque con una degradación notable en GSM8K frente a una cuantización uniforme de 3 bits. El modelo base Qwen2.5-72B-Instruct es un transformer denso con 128K tokens de contexto nominal, licencia Qwen y entrenamiento con RLHF/DPO.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), derivado de Qwen2.5-72B-Instruct |
| Parametros totales | 72.706.203.648 (72,7B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens nominales en el modelo base; el ejemplo de uso del repo emplea 8.192 tokens de KV |
| Tipos de cuantizacion | MLX affine de precisión mixta (leCore Unicron): 2, 3 y 4 bits por tensor lineal, grupo 64; embeddings 4 bits, lm_head 6 bits; 2,948 bpw efectivos |
| Idiomas soportados | en (declarado en la model card); el modelo base soporta multilingüe amplio, aunque esta ficha no lo certifica |
| Licencia | other (Qwen License Agreement del modelo base, con sus términos de uso comercial) |
| Formato de pesos | safetensors MLX (6 shards, 26,80 GB); existe build GGUF separada de 78,41 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-72B-Instruct: un transformer decoder-only denso con atención completa, 80 capas y 64 cabezas de atención (8 cabezas KV), dimensiones ocultas de 8.192 y vocabulario de 152.064 tokens. El modelo base fue entrenado por Alibaba con un pipeline que incluye preentrenamiento sobre trillions de tokens multilingües, ajuste supervisado y optimización por preferencias humanas (RLHF/DPO). Esta build no introduce ningún cambio arquitectónico ni de entrenamiento: solo cuantiza los pesos.

La innovación está en el procedimiento de cuantización. Cada tensor lineal del decodificador se cuantizó de forma aislada con MLX affine (grupo 64) a 2, 3 y 4 bits, y se midió el daño como KL(fp16 || cuantizado) sobre las distribuciones de siguiente token en una mezcla de calibración de 3.066 tokens de WikiText-2 train, 1.022 tokens de código Python y una sonda estructurada con prosa, código, SQL y markdown. Partiendo de 4 bits en todas las capas, se aplicó un descenso greedy: en cada paso se elige la bajada de bits con menor daño medido por byte ahorrado hasta que el tamaño predicho encaja en el presupuesto. La conversión final se hizo con `mlx_lm.convert` y un `quant_predicate` por capa. No hubo destilación, poda ni ajuste posterior.

## Capacidades

- Generación de texto conversacional y de instrucciones, heredada del ajuste instructivo del modelo base.
- Razonamiento de múltiples pasos y matemáticas de nivel escolar y competitivo (con la degradación que indican los benchmarks de esta cuantización).
- Generación y comprensión de código en múltiples lenguajes, con perplexity medida en código Python.
- Soporte de tool calling y function calling, propio de la familia Qwen2.5-Instruct.
- Capacidad para flujos de agente con razonamiento multi-paso y uso de herramientas.
- Capacidades multilingües del modelo base (la model card solo declara inglés para esta build).
- Plantilla de chat incluida (`chat_template.jinja`) lista para uso conversacional.
- Sin capacidades de visión ni audio: es un modelo exclusivamente de texto.

## Casos de uso

- Inferencia local en Mac de gama alta: un Mac con 36 GB de memoria unificada puede cargar los 26,80 GB de pesos y generar texto con mlx-lm, previo ajuste de `iogpu.wired_limit_mb`. Es el escenario principal para el que existe esta build.
- Asistente de código en el portátil: con perplexity de 3,5566 en código Python (frente a 2,5563 en bf16) y tool calling, sirve para autocompletado, explicación de funciones y refactorizaciones en un entorno sin GPU dedicada.
- Prototipado de agentes con herramientas: la ventana de contexto del base permite mantener historiales largos de conversación y resultados de herramientas, aunque conviene limitar el KV a 8K–16K en hardware de 36 GB.
- Procesamiento de documentos y resúmenes: la ventana de 128K del base permite ingerir contratos o informes extensos; en la práctica el coste de KV en fp16 (2,50 GiB a 8.192 tokens) obliga a trocear en equipos pequeños.
- Evaluación de técnicas de cuantización: el repo publica el método, el histograma de bits y las métricas de perplejidad, lo que lo convierte en un caso de estudio reproducible para investigadores que comparan precisión mixta frente a cuantización uniforme.
- Generación de SQL y análisis de datos: la sonda de calibración incluye SQL, y el modelo base rinde bien en traducción de lenguaje natural a consultas; útil en pipelines internos de BI.
- Chat de atención al cliente de baja latencia en local: al no requerir red ni GPU de datacenter, encaja en despliegues con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

Datos medidos por el autor con lm-eval-harness 0.4.9 sobre los pesos publicados, dequantizados a bf16 en GPU. MMLU 5-shot sobre las 10 primeras preguntas de cada una de las 57 materias; GSM8K 5-shot sobre los 100 primeros problemas de test (greedy, 320 tokens nuevos, sin plantilla de chat). Son subconjuntos, con un ruido de muestreo estimado de ±2–4 puntos.

| Modelo | MMLU (5-shot) | GSM8K strict | GSM8K flexible |
|---|---|---|---|
| leCore mix (este repo) | 82,1 % | 83,0 % | 75,0 % |
| 3-bit affine uniforme, grupo 64 (simulado) | 84,0 % | 92,0 % | 76,0 % |

Perplejidad en held-out (WikiText-2 test y una porción distinta de código Python, secuencia 512):

| Modelo | Tamano (GB, pesos) | bpw | WikiText-2 ppl (32.704 tok) | Python ppl (8.176 tok) |
|---|---|---|---|---|
| Referencia bf16 | – | 16 | 5,0688 | 2,5563 |
| Este repo (leCore Unicron mix) | 26,80 | 2,948 | 7,8869 | 3,5566 |

No se ejecutaron benchmarks de tareas downstream adicionales.

## Requisitos de hardware

- Pesos: 26,80 GB en safetensors MLX de 3 bits (6 shards). El repo indica 24,96 GiB.
- VRAM/memoria unificada estimada: 27,46 GiB incluyendo KV en fp16 a 8.192 tokens (2,50 GiB), sin contar el estado de atención lineal.
- GPU recomendadas: Apple Silicon con al menos 36 GB de memoria unificada (M2 Max, M3 Max, M4 Max o superiores). También cabe en un Strix Halo de 128 GB con pool HIP medido de 107,87 GiB, aunque el soporte TensorFold para ROCm está en PRs abiertos.
- No cabe en GPUs de consumo de 24 GB: según la tabla del autor, 24 GB es insuficiente; 36 GB es el mínimo viable.
- Despliegue: mlx-lm en Apple Silicon. Las builds GGUF (78,41 GB) permiten llama.cpp en otras plataformas. TensorFold (ROCm, MLX, MPS) está anunciado pero, según el propio autor, ningún checkpoint ha generado tokens todavía a través de él.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-72B-Instruct (base) | 72,7B | 128K | safetensors bf16 (~145 GB) | Qwen License | Hugging Face |
| Este repo (lecore-mlx) | 72,7B | 128K nominal (uso práctico 8K) | MLX safetensors 3-bit (26,80 GB) | Qwen License (other) | Hugging Face |
| Qwen2.5-72B-Instruct-lecore-GGUF | 72,7B | 128K nominal | GGUF (78,41 GB) | Qwen License | Hugging Face |

Frente al base en bf16, esta build reduce el tamaño aproximadamente un 81 % a cambio de subir la perplejidad en WikiText-2 de 5,0688 a 7,8869. Frente a la build GGUF del mismo autor, la MLX es mucho más ligera (26,80 GB frente a 78,41 GB) pero queda restringida a Apple Silicon. No se dispone de datos comparativos con otras cuantizaciones de terceros (por ejemplo, AWQ o GPTQ de la comunidad) en la información proporcionada.

## Limitaciones y advertencias

- Degradación medible en razonamiento matemático: GSM8K strict cae a 83,0 % frente al 92,0 % de una cuantización uniforme de 3 bits simulada, una diferencia de 9 puntos que el método de precisión mixta no compensa.
- MMLU ligeramente inferior a la alternativa uniforme (82,1 % frente a 84,0 %), dentro del ruido de muestreo declarado pero sin ventaja clara.
- La perplejidad en texto sube un 55,6 % respecto a bf16 (5,0688 a 7,8869), lo que anticipa una pérdida de fluidez y precisión en generación larga.
- La model card solo declara inglés; no hay evidencia publicada del rendimiento multilingüe de esta cuantización concreta.
- Ecosistema muy restringido: requiere mlx-lm y Apple Silicon; el soporte TensorFold para ROCm, MLX y MPS sigue en PRs sin validación de generación.
- En Macs de 36 GB hay que elevar el límite de memoria cableada de la GPU (`iogpu.wired_limit_mb`), lo que puede afectar a la estabilidad del sistema.
- El repo incluye un archivo `model-qwencoin-circuits.safetensors` que ningún manifiesto cubre, según el propio autor; conviene no asumir que forma parte del checkpoint funcional.
- Riesgo de alucinación y sesgos heredados del modelo base, no evaluados en esta cuantización.
- La licencia "other" remite al Qwen License Agreement: el uso comercial está permitido bajo sus términos, pero debe revisarse antes de desplegar en producción.
- Solo 149 descargas y 0 likes en el momento de la consulta: es una build de nicho sin validación comunitaria amplia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct/blob/main/LICENSE
- Build GGUF relacionada: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-GGUF
- Build de puertas HRR: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-hrr
- Motor TensorFold: https://github.com/staccDOTsol/TensorFold
- PR de loaders TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Proyecto QwenCoin: https://github.com/staccDOTsol/qwencoin
- Servicio de inferencia del autor: https://aichat.fyi
- Perfil del autor en Hugging Face: https://huggingface.co/staccs
- Perfil del autor en GitHub: https://github.com/staccDOTsol

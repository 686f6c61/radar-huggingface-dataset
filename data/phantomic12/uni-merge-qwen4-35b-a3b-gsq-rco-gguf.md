# phantomic12/Uni-Merge-Qwen4-35B-A3B-GSQ-RCO-GGUF

## Resumen

Uni-Merge-Qwen4-35B-A3B-GSQ-RCO-GGUF es una coleccion de ocho cuantizaciones GGUF no uniformes del modelo inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, un merge derivado del Qwen4-35B-A3B de Qwen. Las builds han sido producidas por el usuario phantomic12 aplicando cuantizacion de precision mixta con GSQ (Gumbel-Softmax Quantization) sobre la cabeza de salida y reutilizando literalmente la asignacion por tensor del release GSQ-RCO de ISTA-DASLab, verificada tensor a tensor (911 tensores en cada build).

Se trata de un modelo MoE de 35.896.231.808 parametros totales con unos 3B activos por token, 256 expertos enrutados (8 activos por token) mas un experto compartido por capa, 40 capas (30 de atencion lineal Gated DeltaNet y 10 de Qwen Sparse Attention, en patron 3:1) y una ventana de contexto de 1M tokens. El objetivo de esta publicacion es facilitar el despliegue en hardware con memoria limitada: el rango de tamanos va de 13,39 GB (IQ2_S, 2,75 bpw) a 20,92 GB (Q4_K_S, 4,50 bpw), con la recomendacion del autor de Q3_K_XL (4,00 bpw, 17,26 GB en GPU) como mejor equilibrio calidad/tamano.

Es relevante ahora porque demuestra que es posible cuantizar un MoE de 35B con ventana de 1M a precisiones de 2,75-4,5 bpw manteniendo un objetivo de distorsion ponderado por la matriz Hessiana en la cabeza de salida, con artefactos de reproducibilidad incluidos (asignaciones por tensor, informes JSON y hashes de calibracion). El pipeline declarado como image-text-to-text, con proyector multimodal `mmproj-F16.gguf` reutilizado del repositorio origen, y licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet de atencion lineal + 10 Qwen Sparse Attention, patron 3:1), 256 expertos enrutados (8 activos/token) + 1 experto compartido por capa, capa MTP |
| Parametros totales | 35.896.231.808 (35,9B); ~34,53B excluyendo embedding de tokens, tabla n-gram y capa MTP |
| Parametros activos | ~3B por token (8 de 256 expertos enrutados + experto compartido) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | GGUF no uniforme: IQ2_S (2,75 bpw), Q2_K_XL (3,00), IQ3_XXS (3,25), IQ3_S (3,50), Q3_K_XXS (3,00), Q3_K (3,50), Q3_K_XL (4,00), Q4_K_S (4,50); embedding de tokens en BF16; tabla n-gram en BF16 o Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal `mmproj-F16.gguf`; tabla n-gram como GGUF de un solo tensor (`per_layer_token_embd.weight`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE hibrido con 40 capas que combina 30 capas de atencion lineal Gated DeltaNet con 10 capas de Qwen Sparse Attention en patron 3:1. Cada capa dispone de 256 expertos enrutados con 8 activos por token mas un experto compartido. Ademas incorpora una tabla de embedding n-gram de 20B parametros y una capa MTP (multi-token prediction). Los expertos enrutados concentran 32,2B de los 34,5B de pesos que quedan fuera del embedding de tokens, la tabla n-gram y la capa MTP, lo que explica que las cuantizaciones se centren en ellos. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO.

El proceso de cuantizacion de esta publicacion, ejecutado de extremo a extremo por phantomic12 sobre el checkpoint Uni-Merge, consta de cuatro pasos documentados. Primero, conversion del checkpoint fusionado a un unico GGUF BF16 con `convert_hf_to_gguf.py` de llama.cpp, separando la tabla n-gram como GGUF independiente (BF16 y Q8_0) y reutilizando `mmproj-F16.gguf` del repositorio origen. Segundo, cuantizacion con `llama-quantize --imatrix --tensor-type-file <allocation> --token-embedding-type bf16` (llama.cpp b13810), usando una imatrix calculada con `llama-imatrix` sobre 456 chunks de 4096 tokens de FineWeb-Edu (9.007.806 caracteres, sha256 `b711f9fdc1f7bd4b869fd331a7bdfe9c0bb523fca0c12069d53dfd0d7a3af439`). Tercero, refinamiento de la cabeza de salida (`output.weight`, 248.320 x 2048) con Gumbel-Softmax Quantization: se minimiza (w_q - w_ref)^T H (w_q - w_ref) con H = media(x x^T) sobre 16.384 estados ocultos normalizados, con escalas K-quant por fila congeladas, 300 pasos Gumbel por fila, batch igual al chunk de vocabulario, lr 2e-4 coseno y optimizador Lion; por fila se conserva el minimo entre los codigos de llama-quantize, una pasada GPTQ y el resultado GSQ. Cuarto, verificacion con parser GGUF propio: bpw, tamanos, recuento de tensores (911 en todas las builds) y tipos, con 0 tensores faltantes, sobrantes o de tipo incorrecto. La busqueda RCO completa y el GSQ por tensor del pipeline de ISTA no se reejecutaron; solo se modifico la cabeza.

## Capacidades

- Generacion de texto y conversacion multi-turno, con pipeline declarado `image-text-to-text` (entrada de imagen y texto mediante `mmproj-F16.gguf`) y tag `conversational`.
- Razonamiento de contexto largo: ventana de 1M tokens, relevante para documentos extensos y conversaciones prolongadas.
- Procesamiento multimodal imagen-texto al estar disponible el proyector `mmproj-F16.gguf` del repositorio origen.
- Eficiencia de inferencia por diseño MoE: ~3B parametros activos por token frente a 35,9B totales.
- Razonamiento multi-paso y agentes: no confirmado explicitamente en la informacion disponible; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de inferencia.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capa MTP para decodificacion especulativa: presente en la arquitectura, aunque no se detallan metricas de aceleracion.
- Tabla n-gram de 20B parametros como componente auxiliar del modelo base.

## Casos de uso

- Asistente conversacional de contexto largo: con 1M tokens de ventana, el modelo puede mantener hilos de conversacion con historiales extensos o documentos completos adjuntos sin truncado agresivo, gracias tambien a la atencion lineal Gated DeltaNet en 30 de las 40 capas, que reduce el coste cuadratico.
- Analisis de documentos extensos con imagenes: el pipeline `image-text-to-text` y el proyector `mmproj-F16.gguf` permiten alimentar paginas escaneadas o capturas junto con texto, util en revision de contratos o extraccion de datos de informes.
- Despliegue en estaciones de trabajo con una sola GPU de 16-24 GB: las builds IQ2_S (13,39 GB totales, 11,87 GB en GPU) e IQ3_S (16,61 GB totales, 15,10 GB en GPU) caben en GPUs consumer de gama alta o en placas de 16-24 GB, manteniendo el modelo de 35,9B.
- Servidores con memoria restringida para inferencia MoE de bajo coste: con ~3B activos por token y 11,87-19,41 GB en GPU segun build, se puede servir a multiples usuarios en una A100 40GB o H100 80GB con margen para KV cache.
- Reproduccion y auditoria de cuantizaciones: el repositorio incluye las asignaciones por tensor (`tensor-allocation/*.rco-allocation.txt`), los JSON de informes (`reports/`) y `allocations.json`, lo que permite reproducir cada build con `llama-quantize` (hasta el paso 3 de refinamiento de cabeza) y verificar los 911 tensores.
- Investigacion en cuantizacion de precisión mixta: la comparativa entre builds IQ y K a puntos de bpw identicos (Q2_K_XL vs Q3_K_XXS a 3,00 bpw; IQ3_S vs Q3_K a 3,50 bpw) sirve de banco de pruebas para estudiar el efecto de i-quants frente a K-quants en MoE con 256 expertos.
- Evaluacion de compromiso calidad/memoria en produccion: la tabla KL/PPL medida sobre 24 x 4096 tokens permite elegir la build segun presupuesto (por ejemplo, evitar Q3_K_XXS, que mide peor que IQ2_S pese a costar 3,00 bpw).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). El autor si publica metricas propias de cuantizacion: divergencia KL y perplejidad frente al BF16 base sobre un conjunto reservado de 24 x 4096 tokens, con la recomendacion de Q3_K_XL como mejor equilibrio y la advertencia de que Q3_K_XXS mide peor que IQ2_S. Los valores numericos de KL/PPL no se detallan en la informacion proporcionada.

| Build | bpw | En GPU | Tamano total | Observacion |
|---|---|---|---|---|
| IQ2_S | 2,75 | 11,87 GB | 13,39 GB | La mas pequena; cabeza refinada con GSQ |
| Q2_K_XL | 3,00 | 12,95 GB | 14,46 GB | Build IQ |
| Q3_K_XXS | 3,00 | 12,95 GB | 14,46 GB | Outlier KL/PPL peor que IQ2_S segun el autor |
| IQ3_XXS | 3,25 | 14,02 GB | 15,54 GB | Build IQ |
| IQ3_S | 3,50 | 15,10 GB | 16,61 GB | Mejor build en 3,50 bpw segun el autor |
| Q3_K | 3,50 | 15,10 GB | 16,61 GB | Build K |
| Q3_K_XL | 4,00 | 17,26 GB | 18,77 GB | Recomendada como mejor equilibrio calidad/tamano |
| Q4_K_S | 4,50 | 19,41 GB | 20,92 GB | La mayor build K |

## Requisitos de hardware

- VRAM para inferencia (pesos en GPU, sin contar KV cache): 11,87 GB (IQ2_S), 12,95 GB (Q2_K_XL y Q3_K_XXS), 14,02 GB (IQ3_XXS), 15,10 GB (IQ3_S y Q3_K), 17,26 GB (Q3_K_XL), 19,41 GB (Q4_K_S).
- Ademas, el embedding en BF16 ocupa 1,02 GB en GPU, y la tabla n-gram opcional suma 40,96 GB en BF16 o 21,76 GB en Q8_0 (recomendada esta ultima por tamano).
- GPUs recomendadas: A100 40GB, H100 80GB y L40S 48GB permiten servir cualquier build con margen para KV cache; el contexto de 1M tokens incrementa de forma notable la memoria de KV, no cuantificada en la informacion.
- Cabe en GPU consumer: si, las builds IQ2_S e IQ3_S son las candidatas para tarjetas de 16 GB (con margen ajustado en IQ3_S, 15,10 GB de pesos); las builds de 17,26-19,41 GB requieren 24 GB (RTX 3090/4090) para pesos, dejando poco espacio a KV cache.
- Opciones de despliegue: llama.cpp (formato nativo, `llama-quantize` b13810 para reproduccion), Ollama y cualquier runtime compatible con GGUF; vLLM y TGI requieren convertir o usar el modelo base en safetensors, no se menciona soporte directo de GGUF en la informacion.
- Latencia y throughput estimados: no disponibles; solo se conoce el ratio de activacion (~3B activos por token), sin cifras de tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| phantomic12/Uni-Merge-Qwen4-35B-A3B-GSQ-RCO-GGUF (esta ficha) | 35,9B totales, ~3B activos, MoE 256 expertos | 1M tokens | KL/PPL no detallados; Q3_K_XL recomendada | Apache 2.0 | GGUF, 8 builds, repo 27,8 GB |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35,9B (modelo base Qwen4-35B-A3B) | 1M tokens | KL/PPL no detallados | no disponible | GGUF, pipeline GSQ-RCO completo |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35,9B | 1M tokens | no disponible | Apache 2.0 (heredada) | Checkpoint HF (safetensors) |

La diferencia clave entre esta publicacion y la de ISTA-DASLab es que aqui solo se refina con GSQ la cabeza de salida y se reutiliza literalmente la asignacion por tensor de ISTA, mientras que ISTA ejecuto la busqueda RCO completa y el GSQ por tensor. Frente al checkpoint safetensors de inclusionAI, las builds GGUF reducen el peso de 27,8 GB a 13,39-20,92 GB segun precision, a cambio de perdida KL/PPL no cuantificada en la informacion disponible.

## Limitaciones y advertencias

- Calidad de cuantizacion: la build Q3_K_XXS presenta un KL/PPL anómalo, peor que IQ2_S segun el autor, pese a costar 3,00 bpw; se desaconseja en produccion.
- Solo la cabeza de salida ha recibido refinamiento GSQ; el resto de tensores usa cuantizacion estandar con imatrix, con posible perdida adicional en capas intermedias no medida publicamente.
- La imatrix se calculo sobre FineWeb-Edu (dominio ingles, web educativa); el rendimiento en otros idiomas o dominios (codigo, matematicas) puede degradarse mas.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingue.
- Riesgo de alucinacion: inherente a modelos de lenguaje; no hay evaluaciones de fidelidad en la informacion disponible.
- La tabla n-gram (20B parametros) y la capa MTP no estan integradas en el GGUF principal y requieren archivos auxiliares adicionales de 21,76-40,96 GB; sin ellos el modelo pierde esos componentes.
- El contexto de 1M tokens exige memoria de KV muy elevada; la VRAM indicada solo cubre pesos.
- La ventana de 1M y el soporte multimodal dependen tenedor de llama.cpp actualizado; se uso b13810 para generar las builds.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base es un merge de 10 en 1 (General-10in1) cuyo detalle de componentes no se describe; conviene revisar las licencias de los modelos fusionados.
- Repositorio sin descargas ni likes (0/0) en el momento de la consulta: no hay validacion de la comunidad.
- Soporte de tool calling, agentes y multilingue: no confirmado; verificar antes de disenar flujos de produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/phantomic12/Uni-Merge-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base (checkpoint safetensors): https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Release de referencia ISTA-DASLab GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Paper referenciado (tag arxiv:2604.18556): https://arxiv.org/abs/2604.18556
- Paper referenciado (tag arxiv:2605.00649): https://arxiv.org/abs/2605.00649

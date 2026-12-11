# Xylolabs/Pine-1

## Resumen

Pine-1 es un modelo de lenguaje multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Xylolabs, construido como un fine-tune sobre la arquitectura Qwen/Qwen4-35B-A3B. Cuenta con 35B parametros totales y 3B parametros activos por token, desplegados sobre un backbone hibrido de 40 capas que combina Gated DeltaNet y Sparse Attention, al que se anade un codificador de vision y una cabeza nativa de Multi-Token Prediction (MTP). Su licencia Apache-2.0 lo hace directamente utilizable en entornos comerciales.

El modelo esta especializado en razonamiento, generacion de codigo, comprension vision-lenguaje, seguimiento de instrucciones, recuperacion en contexto largo y uso de herramientas multi-turno, con soporte nativo de ingles y coreano. Una de sus innovaciones mas destacadas es la reingenieria del vocabulario: se sustituyen 27.000 entradas CJK de baja frecuencia por 26.992 merges BPE coreanos y 8 helpers UTF-8, lo que reduce un 17,8% el numero de tokens necesarios para texto coreano sin alterar el recuento en ingles ni en codigo.

Con una ventana de contexto de hasta 1.048.576 posiciones y un pipeline de entrenamiento en cuatro fases (CPT, SFT, RLVR y adaptacion MTP), Pine-1 se posiciona como una alternativa eficiente en coste de inferencia (solo 3B activos) frente a modelos densos de tamano similar, manteniendo capacidades de razonamiento competitivas en benchmarks como AIME 2026, GPQA Diamond o LiveCodeBench v6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrido (Gated DeltaNet + Sparse Attention) + codificador de vision + MTP nativo |
| Parametros totales | 35B (56.823.261.843 parametros segun safetensors, incluye embedding n-gram de 20B) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.048.576 posiciones (max position embeddings) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en), coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

Otros datos tecnicos: 40 capas (10 x (3 x Gated DeltaNet + 1 x Sparse Attention)), hidden dimension 2.048, 32 cabezas V / 16 QK en Gated DeltaNet (head dim 128), 16 Q / 2 KV en Sparse Attention (head dim 256), 256 expertos enrutados (8 enrutados + 1 compartido activos, dim 512), vocabulario de 248.320 tokens con LM head no atada.

## Arquitectura y entrenamiento

Pine-1 emplea un backbone hibrido que intercala bloques de Gated DeltaNet (un mecanismo de atencion lineal con estado recurrente) y bloques de Sparse Attention, en una proporcion de 3 a 1 por cada grupo de cuatro capas. Esta combinacion busca reducir el coste computacional en contextos largos manteniendo la capacidad de recuperacion exacta. La capa MoE cuenta con 256 expertos enrutados, de los que se activan 8 mas uno compartido por token, lo que explica que solo 3B parametros esten activos sobre un total de 35B. El vocabulario de 248.320 tokens mantiene el tamano original de Qwen4-35B-A3B pero reemplaza 27.000 entradas CJK de baja frecuencia por merges BPE coreanos y helpers UTF-8, con inicializacion FVT (length-norm-matched) para los embeddings de entrada y las filas del LM head.

El entrenamiento se estructura en cuatro fases. La primera es Continued Pre-Training (CPT) con warmup sobre las filas recicladas y schedule Warmup-Stable-Decay, usando Muon hibrido (Nesterov ortogonalizado por Newton-Schulz con escalado RMS sobre pesos 2D) y AdamW para embeddings, norms y biases, sobre corpus de coreano, ingles, STEM y codigo. La segunda es Supervised Fine-Tuning (SFT) en modos thinking y directo, con tool calling nativo y grounding multi-documento en contexto largo. La tercera es RLVR on-policy con GSPO + CISPO + DAPO hasta 16K de contexto de razonamiento, con penalizacion KL de referencia. La cuarta adapta una cabeza nativa de Multi-Token Prediction con pesos base congelados, logrando tasas de aceptacion de tokens de 79,7% (K=1), 70,5% (K=2) y 63,3% (K=3), lo que habilita decodificacion especulativa nativa.

## Capacidades

- Generacion de texto y razonamiento en modo thinking (con etiquetas think) y modo directo.
- Razonamiento matematico de competicion (AIME, HMMT, MATH-500) y STEM avanzado.
- Generacion y comprension de codigo, incluyendo ejecucion verificable.
- Comprension vision-lenguaje mediante codificador de vision integrado (pipeline image-text-to-text).
- Tool calling / function calling nativo con etiquetas tool_call y rol tool.
- Razonamiento multi-paso y flujos de agentes multi-turno.
- Recuperacion en contexto largo y grounding multi-documento (hasta 1M tokens).
- Capacidades multilingues en ingles y coreano, con tokenizacion optimizada para Hangul.
- Decodificacion especulativa nativa via cabeza MTP.
- Modo de abstencion entrenado explicitamente en RLVR.

## Casos de uso

- Atencion al cliente automatizada en ingles y coreano: el modelo soporta conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentacion de producto en la misma ventana sin truncar.
- Generacion de codigo en produccion: su soporte nativo de tool calling y su rendimiento en LiveCodeBench v6 (41,7%) lo hacen adecuado para integrarse en pipelines de CI/CD que requieran invocar funciones, ejecutar tests y razonar sobre errores.
- Analisis de documentos largos con vision: al combinar codificador de vision y contexto de 1M tokens, puede procesar informes escaneados, tablas y graficos junto con texto de referencia para tareas de QA documental.
- Asistentes de razonamiento matematico y STEM: el modo thinking y el entrenamiento RLVR sobre problemas olimpicos permiten usarlo como tutor o verificador de soluciones paso a paso.
- Agentes autonomos multi-paso: la cabeza MTP y el tool calling nativo reducen la latencia en bucles de agente donde se encadenan llamadas a herramientas y razonamiento intermedio.
- Localizacion y procesamiento de texto coreano: la reingenieria del vocabulario reduce un 17,8% los tokens necesarios para Hangul, lo que abarata tareas de traduccion, resumen y clasificacion en coreano.
- Extraccion de informacion estructurada desde contratos o facturas: el modo de abstencion entrenado y el grounding multi-documento permiten devolver campos con trazabilidad a la fuente.

## Benchmarks y rendimiento

| Categoria | Benchmark | Pine-1 (Full) | Pine-1 (Std) | Qwen4-35B-A3B | Raon-1-mini | Kanana-2-30B-Inst | A.X-3.1 | Gravity-30B-A5B |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Razonamiento | AIME 2026 | 66,7% | 46,7% | 50,0% | 30,0% | 23,3% | 6,7% | 16,7% |
| Razonamiento | HMMT Feb 2026 | 36,4% | - | 27,3% | 18,2% | 15,2% | 6,1% | 0,0% |
| Razonamiento | MATH-500 | 80,8% | - | 78,4% | 74,4% | - | - | - |
| Razonamiento | GPQA Diamond | 74,7% | 67,7% | 70,7% | 54,6% | 49,5% | 41,4% | 44,4% |
| Razonamiento | HLE (Text) | 11,8% | 9,8% | 11,4% | - | - | - | - |
| Razonamiento | GSM8K (EN) | 96,0% | - | 98,0% | 80,0% | 96,0% | 89,0% | 75,0% |
| Codigo | LiveCodeBench v6 | 41,7% | 34,3% | 36,6% | - | - | - | - |
| Codigo | HumanEval+ (pass@1) | 75,6% | 75,0% | 76,2% | 63,4% | 66,5% | 64,0% | 57,9% |
| Codigo | MBPP+ (pass@1) | 76,2% | - | 76,2% | 75,1% | 61,4% | 71,7% | 63,8% |
| Instrucciones | IFEval (EN, Inst/Prompt) | 84,8% / 78,4% | - | 74,3% / 69,0% | 81,7% / 82,3% | - | - | - |
| Instrucciones | IFBench (Inst/Prompt) | 48,0% / 45,0% | 33,4% / 31,3% | 22,1% / 22,0% | 36,6% / 38,0% | - | - | - |

Los datos proceden de la model card del autor; no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 113,7 GB en safetensors (precision original), por lo que en BF16 requiere aproximadamente 114 GB de VRAM. En cuantizacion de 8 bits se estima en torno a 57 GB y en 4 bits alrededor de 29 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: para BF16, un nodo con 2 x H100 80GB o 2 x A100 80GB. Para 8 bits, una H100 80GB o A100 80GB unica. Para 4 bits, una RTX 6000 Ada (48 GB) o A6000 (48 GB).
- Cabe en consumer GPU solo en cuantizaciones agresivas: una RTX 4090 (24 GB) requeriria cuantizacion de 4 bits con offload parcial, con riesgo de latencia elevada.
- Opciones de despliegue: transformers (libreria nativa), vLLM y TGI son las opciones mas razonables para servidor; llama.cpp y Ollama requeririan conversion a GGUF, no publicada por el autor. El tag endpoints_compatible sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles. La cabeza MTP nativa con 79,7% de aceptacion a K=1 puede mejorar el throughput en decodificacion especulativa, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | AIME 2026 | GPQA Diamond | LiveCodeBench v6 |
|---|---|---:|---:|---|---:|---:|---:|
| Pine-1 (Full) | 35B | 3B | 1.048.576 | Apache-2.0 | 66,7% | 74,7% | 41,7% |
| Qwen4-35B-A3B (base) | 35B | 3B | no disponible | no disponible | 50,0% | 70,7% | 36,6% |
| Kanana-2-30B-Inst | 30B | no disponible | no disponible | no disponible | 23,3% | 49,5% | - |
| Gravity-30B-A5B | 30B | 5B | no disponible | no disponible | 16,7% | 44,4% | - |

Pine-1 mejora a su modelo base en razonamiento (AIME 2026, HMMT, GPQA Diamond, LiveCodeBench v6) e instrucciones (IFEval, IFBench), con un ligero descenso en GSM8K (96,0% frente a 98,0%) y HumanEval+ (75,6% frente a 76,2%). Frente a Kanana-2-30B-Inst y Gravity-30B-A5B, la ventaja en razonamiento es amplia.

## Limitaciones y advertencias

- Solo se declaran ingles y coreano como idiomas soportados; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- El vocabulario ha sido modificado respecto al modelo base, por lo que herramientas y tokenizadores calibrados para Qwen4-35B-A3B pueden requerir ajustes.
- No se han publicado cuantizaciones oficiales (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.
- Riesgo de alucinacion inherente a los modelos generativos; el modo de abstencion se entrena en RLVR pero no elimina el problema.
- No hay datos publicos sobre sesgos demograficos, politicos o culturales del modelo.
- La model card no detalla la composicion exacta del dataset de entrenamiento ni las licencias de los datos, lo que dificulta auditar riesgos de contaminacion.
- El repo es de gran tamano (113,7 GB) y el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.
- Los benchmarks son autoinformados por el autor y no estan verificados de forma independiente.
- El tag endpoints_compatible sugiere despliegue gestionado, pero no se detalla el soporte de vLLM, TGI o llama.cpp en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Pine-1
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Web de Xylolabs: https://xylolabs.com/en/
- Perfil de Hugging Face de Xylolabs: https://huggingface.co/Xylolabs
- GitHub de Xylolabs: https://github.com/XylolabsInc
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0

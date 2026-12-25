# superbolt-labs/Qwen4-35B-A3B-NVFP4

## Resumen
Qwen4-35B-A3B-NVFP4 es una cuantización en NVFP4 (punto flotante de 4 bits con escalado por bloques) del modelo Qwen4-35B-A3B de Qwen, realizada por SuperBolt Labs. El modelo base es un Mixture of Experts (MoE) híbrido con 35 mil millones de parámetros totales y 3 mil millones activos, que combina atención lineal mediante Gated DeltaNet (GDN) y atención dispersa, con una ventana de contexto nativa de 1 millón de tokens y 40 capas.

La aportación principal de SuperBolt Labs es un conjunto de cuatro perfiles de precisión NVFP4 (25-28 GiB) calibrados con Hessiano local mediante NVIDIA ModelOpt, orientados a GPUs Blackwell (SM120/SM121/SM100) como la RTX 5090. Su distribución incluye un proceso de verificación KLD sobre cinco dominios disjuntos (coding, chat, long_context, math, tool_use) y 13.479 tokens de evaluación, lo que permite conocer la degradación de calidad de cada perfil respecto al modelo nativo en BF16.

Es relevante porque demuestra que un MoE de 35B con 3B activos y contexto de 1M puede ejecutarse localmente en una GPU de consumo Blackwell con un impacto medible y acotado en perplejidad y KLD, trayendo capacidades de modelos frontera (tool use, razonamiento largo, visión) a hardware doméstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido GDN (atención lineal) + atención dispersa, 40 capas, cuantizado a NVFP4 con ModelOpt |
| Parametros totales | 35B (35 mil millones) |
| Parametros activos | 3B |
| Longitud de contexto | 1M nativo |
| Tipos de cuantizacion | NVFP4 (profiles quality_w4a16, balanced_w4a8, speed_w4a4, autoquant_mixed) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 109.3 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un Mixture of Experts con 35B parámetros totales, 3B activos y 40 capas, que mezcla capas de Gated DeltaNet (atención lineal eficiente) con capas de atención dispersa, lo que le permite sostener un contexto nativo de 1M tokens con un perfil computacional de solo 3B parámetros activos por token.

El repositorio superbolt-labs/Qwen4-35B-A3B-NVFP4 no entrena un modelo nuevo: cuantiza el base a NVFP4 mediante NVIDIA ModelOpt con calibración por Hessiano local. Genera cuatro perfiles (quality_w4a16, balanced_w4a8, speed_w4a4 y autoquant_mixed) con tamaños de 25 a 28 GiB, verificados con KLD frente al BF16 nativo en 13.479 tokens de evaluación distribuidos en cinco dominios disjuntos. Los detalles del entrenamiento del modelo pre-cuantización no constan en la información disponible.

## Capacidades
- Generación de texto y conversaciones multi-turno con 1M de contexto nativo.
- Razonamiento de largo alcance y cadenas largas de pensamiento.
- Generación de código y matemáticas, con evaluación de fidelidad en los dominios coding y math bajo el modelo cuantizado.
- Tool calling y function calling, evaluado como dominio separado en la verificación KLD.
- Capacidades multimodales (pipeline image-text-to-text), por lo que admite entrada conjunta de imágenes y texto.
- Compatible con transformers y con endpoints de despliegue inferidos del tag `endpoints_compatible`.
- Cuantización en NVFP4 orientada a GPUs Blackwell (SM120, SM121, SM100).

## Casos de uso
- **Asistente de código local en una RTX 5090**: el perfil quality_w4a16 (~25 GiB) cabe en 32 GiB de VRAM y mantiene KLD de coding 0,0228 frente al BF16, adecuado para autocompletado y refactorización en IDE con 1M de contexto para repositorios completos.
- **Agentes autónomos con tool use**: el modelo está verificado en el dominio tool_use (KLD 0,0226 en el perfil quality) y puede encadenar llamadas a funciones en flujos multistep donde la ventana de 1M permite mantener el historial completo de una tarea larga.
- **Análisis de documentos extensos**: 1M de tokens nativos permiten ingerir informes, expedientes o bases de código completas en una sola llamada sin troceado ni recuperación, con calidad de long_context medida (KLD 0,0759 en quality).
- **Razonamiento matemático en producción**: el modelo evalúa el dominio math con KLD 0,0421 (perfil quality), por lo que sirve para resolver problemas con pasos intermedios donde el coste energético de un MoE de 3B activos es relevante.
- **Atención al cliente multimodal**: el pipeline image-text-to-text permite procesar capturas y texto en conversaciones con contexto muy largo, útil en soporte técnico con historiales de ticket extensos.
- **Despliegues multi-sesión con concurrencia**: los datos del autor incluyen scaling de concurrencia hasta C=16 en RTX 5090 con desglose de KV cache; con el perfil speed_w4a4 el throughput fino por VRAM es mejor que en perfiles de mayor precisión, útil en servicios con varios usuarios simultáneos.
- **Evaluación offline de modelos**: el repositorio publica recetas (`flare-nvfp4-5090.sh`) para reproducir benchmarks de throughput y KLD, útil como entorno de referencia para investigadores que quieran medir cuantizaciones.

## Benchmarks y rendimiento
Matriz KLD verificada sobre 13.479 tokens de evaluación disjuntos frente al BF16 nativo:

| Perfil | Tamaño | Coding KLD | Tool KLD | Chat KLD | Math KLD | Long-Ctx KLD | Mean KLD | Top-1 | PPL (ref 3.827) | Tier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| main / quality_w4a16 | ~25 GiB | 0,0228 | 0,0226 | 0,0402 | 0,0421 | 0,0759 | 0,0427 | 92,91% | 3,829 | GOLD |
| balanced_w4a8 | ~25 GiB | 0,0217 | 0,0246 | 0,0446 | 0,0428 | 0,0814 | 0,0454 | 92,40% | 3,828 | GOLD |
| speed_w4a4 | ~25 GiB | 0,0333 | 0,0332 | 0,0634 | 0,0590 | 0,1220 | 0,0656 | 91,23% | 3,860 | SILVER |
| autoquant_mixed | ~28 GiB | 0,0486 | 0,0476 | 0,0874 | 0,0720 | 0,1642 | 0,0883 | 89,23% | 3,813 | SILVER |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- **VRAM estimada**: entre 25 y 28 GiB según el perfil (quality y balanced ~25 GiB, speed ~25 GiB, autoquant ~28 GiB). El KV cache añade consumo adicional; los gráficos del autor muestran concurrencia C=1 a C=16 y desglose de KV cache para contextos de 256K a 1M.
- **GPU recomendadas**: NVIDIA Blackwell (SM120, SM121, SM100), en particular RTX 5090 de 32 GiB, tal como se documenta en los benchmarks del autor.
- **¿Cabe en consumer GPU?** Sí, en una RTX 5090 de 32 GiB con el perfil de 25 GiB para contexto moderado; con 1M de contexto habrá que revisar el coste del KV cache.
- **Opciones de despliegue**: Hyperflare, TensorRT-LLM y vLLM en Blackwell; llama.cpp/Ollama/LM Studio no aplican a esta cuantización NVFP4 (existe repo GGUF separado del mismo autor).
- **Latencia y throughput**: se publican gráficos de single-stream y concurrencia, pero los valores numéricos de TTFT, prefill y decode no están disponibles en el texto de la model card; el despliegue referencia Hyperflare con DFlash2 k=7.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| superbolt-labs/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | 1M | NVFP4 (safetensors) | Apache 2.0 | Hugging Face, 145 descargas |
| superbolt-labs/Qwen4-35B-A3B-GGUF | 35B / 3B | 1M | GGUF (SB-Q2_K_XL a Q8_0, 24–55,9 GiB) | Apache 2.0 (hereda base) | Hugging Face |
| superbolt-labs/Qwen4-35B-A3B-MXFP8 | 35B / 3B | 1M | MXFP8 (76 GiB) | Apache 2.0 (hereda base) | Hugging Face |
| superbolt-labs/Qwen4-35B-A3B-EXL3 | 35B / 3B | 1M | EXL3 (2,00–6,00 bpw, 8,6–24,4 GiB) | Apache 2.0 (hereda base) | Hugging Face |

Las alternativas comparables pertenecen al mismo autor y familia; otras cuantizaciones de Qwen4-35B-A3B de terceros no están disponibles en la información proporcionada.

## Limitaciones y advertencias
- La cuantización NVFP4 introduce pérdida de calidad medible: la KLD media sube de 0,0427 (quality) a 0,0883 (autoquant), y long_context es el dominio más degradado (hasta KLD 0,1642).
- NVFP4 requiere GPUs Blackwell (SM120/SM121/SM100); no funciona en arquitecturas anteriores sin conversión adicional.
- Al ser un MoE cuantizado, la memoria efectiva de pesos incluye el KV cache, que en contextos muy largos (1M) puede exigir VRAM adicional no reflejada en el tamaño de los pesos.
- La información disponible no detalla los idiomas soportados; no se puede garantizar calidad multilingüe más allá de lo que declare el modelo base.
- El modelo puede alucinar como cualquier LLM; los perfiles SILVER y autoquant tienen Top-1 de 89–91% sobre BF16, por lo que en tareas sensibles conviene preferir los perfiles GOLD.
- Aunque la licencia del repositorio es Apache 2.0, la disponibilidad comercial efectiva depende también de la licencia del modelo base Qwen4-35B-A3B; verificar en el repositorio oficial antes de uso en producción.
- El número de descargas (145) y likes (0) indica una adopción incipiente; conviene validar resultados en el flujo de producción propio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Colección SuperBolt Labs Qwen4-35B-A3B: https://huggingface.co/collections/superbolt-labs/qwen4-35b-a3b-6b227bb4564af6bdbb6ea5bd
- Repo GGUF: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-GGUF
- Repo MXFP8: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8
- Repo EXL3: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3
- Recetas de despliegue y benchmarks: https://github.com/superbolt-labs/recipes/tree/main/models/qwen/qwen4-35b-a3b
- Script de lanzamiento RTX 5090: https://github.com/superbolt-labs/recipes/blob/main/models/qwen/qwen4-35b-a3b/flare-nvfp4-5090.sh

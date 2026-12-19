# unreal36/Apex-Qwen4-35B-A3B-FP8

## Resumen

Apex-Qwen4-35B-A3B-FP8 es la cuantizacion oficial en FP8 (bloques de 128, formato E4M3) del modelo Apex-Qwen4-35B-A3B, un modelo de lenguaje y vision de tipo Mixture of Experts (MoE) desarrollado por unreal36 (Karl) y derivado de la familia Qwen4. El modelo resuelve el problema de servir un MoE de gran tamano con vision y razonamiento en GPUs Hopper, Ada o Blackwell manteniendo alta precision, ya que las capas lineales de los expertos enrutados se cuantizan a `float8_e4m3fn` con escalas por bloque `[128, 128]`, mientras que atencion, expertos compartidos, hyper-connections, torre de vision, embeddings y capas MTP permanecen en BF16.

El modelo base declara 35B de parametros activos (A3B) y el repo FP8 ocupa 81,5 GB, con 56.823.261.843 parametros totales segun los metadatos del Hub. Soporta contexto largo de hasta 128K tokens (NIAH 100% a 128K), entrada de imagen y texto, tool calling y modo de razonamiento con etiquetas think. Es relevante ahora porque ofrece una ruta de despliegue de alto rendimiento compatible con vLLM y SGLang, con mejoras reportadas sobre el modelo "stock" de Qwen4 en GPQA Diamond, ScreenSpot GUI y AIME 2025.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con torre de vision y capas MTP; cuantizacion FP8 blockwise en expertos enrutados |
| Parametros totales | 56.823.261.843 (metadatos del Hub); el nombre comercial indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | 131072 tokens (128K, segun `--max-model-len` en el quickstart) |
| Tipos de cuantizacion | FP8 E4M3 blockwise `[128, 128]` con `weight_scale_inv`; resto de capas en BF16. Formatos alternativos en repos hermanos: GGUF (Q4_K_M, Q6_K, Q8_0), MLX 4-bit y 8-bit, MXFP8 y NVFP4 (`.basalt`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 81,5 GB); GGUF y MLX en repos separados |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia Qwen4 con capas de expertos enrutados, expertos compartidos, hyper-connections y un modulo MTP (multi-token prediction). Incluye una torre de vision (`model.visual.*`) que habilita el pipeline image-text-to-text. En esta version FP8, solo las capas lineales de los expertos enrutados se cuantizan con bloques `[128, 128]` en `float8_e4m3fn` y escalas inversas `weight_scale_inv`; el resto de componentes se mantiene en BF16 para preservar precision. La cuantizacion es bit-compatible con `Qwen/Qwen4-35B-A3B-FP8`, lo que permite servirla como reemplazo directo en vLLM y SGLang sobre GPUs Hopper, Ada y Blackwell.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El modelo es un ajuste o derivado ("Apex") del modelo base Qwen4-35B-A3B; la model card reporta mejoras frente al modelo stock en varios benchmarks, pero no detalla el procedimiento de entrenamiento o ajuste.

## Capacidades

- Generacion de texto y razonamiento de varios pasos, con modo de razonamiento mediante etiquetas think y parser dedicado (`--reasoning-parser qwen4`).
- Comprension de imagenes y texto (vision-language), con pipeline image-text-to-text y torre de vision en BF16.
- Tool calling y function calling, con soporte en vLLM (`--enable-auto-tool-choice --tool-call-parser qwen4_xml`) y SGLang (`--tool-call-parser qwen4`).
- Razonamiento matematico y resolucion de problemas (AIME 2025, MATH-500 reportados).
- Generacion de codigo y tareas de programacion (MBPP+ reportado).
- Interaccion con interfaces graficas (ScreenSpot GUI Vision).
- Contexto largo de hasta 128K tokens con recuperacion practicamente perfecta (NIAH 100%, 15/15).
- Capacidad de decodificacion especulativa mediante capas MTP.
- Idiomas: solo ingles declarado; la model card menciona una reduccion del 67% en "fugas" de idiomas CJK, lo que sugiere control del cambio de idioma.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 128K tokens, manteniendo el historial completo de la interaccion sin truncar y con tool calling para consultar sistemas internos.
- Agentes de automatizacion de escritorio y GUI: su capacidad en ScreenSpot GUI Vision (73,75%) lo hace adecuado para agentes que interpretan capturas de pantalla y ejecutan acciones sobre interfaces.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests o correccion de errores, con parsers nativos en vLLM y SGLang.
- Asistente de analisis de documentos con imagenes: al aceptar entrada imagen-texto, puede extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Razonamiento matematico y tecnico de nivel avanzado: adecuado para tutoria o resolucion asistida de problemas de matematicas y ciencia, dado su rendimiento reportado en AIME 2025 (56,67%) y MATH-500 (68%).
- Servicio de alto rendimiento en produccion: su cuantizacion FP8 y compatibilidad con vLLM/SGLang permiten desplegarlo con tensor parallelism en GPUs Hopper/Ada/Blackwell para cargas concurrentes con baja latencia.
- Analisis de contexto largo: resumen o extraccion de informacion en documentos de hasta 128K tokens con alta fidelidad de recuperacion (NIAH 100%).

## Benchmarks y rendimiento

Resultados reportados en la model card (comparados con el modelo "stock" de Qwen4):

| Benchmark | Apex-Qwen4-35B-A3B | Stock Qwen4 | Diferencia |
|---|---|---|---|
| GPQA Diamond | 79,80% | 74,24% | +5,56% |
| ScreenSpot GUI Vision | 73,75% | 55,00% | +18,75% |
| AIME 2025 | 56,67% | 50,00% | +6,67% |
| MBPP+ | 78,57% | no disponible | +1,85% |
| MATH-500 | 68,00% | no disponible | +1,60% |
| MMLU-Pro | 79,93% | no disponible | +0,68% |
| 128K Long-Context NIAH | 100,00% (15/15) | no disponible | no disponible |

No se han publicado en la informacion disponible resultados especificos de la version FP8 frente a la version BF16 del propio Apex; la model card remite a los benchmarks del repositorio principal.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo FP8 pesa 81,5 GB, por lo que se necesita al menos ~82 GB de VRAM para cargar los pesos en FP8; con tensor parallelism de 2 GPUs, aproximadamente 41 GB por GPU mas overhead de KV cache.
- GPUs recomendadas: Hopper (H100/H200), Ada (L40S) y Blackwell (B200), segun la model card. El quickstart usa `--tensor-parallel-size 2`.
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en formato FP8 completo; para consumo se ofrecen los formatos GGUF (Q4_K_M, Q6_K, Q8_0) y MLX (4-bit y 8-bit) en repos separados.
- Opciones de despliegue: vLLM y SGLang (soportados oficialmente con parsers de tool calling y razonamiento); GGUF para llama.cpp/Ollama; MLX para Apple Silicon.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Apex-Qwen4-35B-A3B-FP8 | 56,8B totales / 3B activos (metadatos Hub) | 128K | Apache 2.0 | Hugging Face (FP8, GGUF, MLX, BF16) |
| Qwen/Qwen4-35B-A3B-FP8 | 35B (A3B) | no disponible | no disponible | Hugging Face (referencia de compatibilidad) |
| Apex-Qwen4-35B-A3B (BF16) | 56,8B totales / 3B activos | 128K | Apache 2.0 | Hugging Face (repo principal) |
| Apex-Qwen4-35B-A3B-Abliterated | no disponible | no disponible | no disponible | Hugging Face (variante sin censura) |

La comparativa con modelos de otras familias (por ejemplo, otros MoE de ~35B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Idiomas: solo se declara ingles; el uso en castellano u otros idiomas no esta garantizado y puede degradar la calidad.
- Riesgo de alucinacion: como todo LLM, puede generar contenido incorrecto; los benchmarks no eliminan este riesgo en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4 del que deriva.
- La cuantizacion FP8 solo afecta a los expertos enrutados; el resto en BF16 aumenta el uso de memoria respecto a una cuantizacion completa.
- Requiere GPUs Hopper, Ada o Blackwell para el formato FP8; en hardware anterior no es utilizable directamente.
- El modelo tiene 27 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- Las mejoras frente al modelo stock provienen de la model card del autor y no de una evaluacion independiente.
- La variante "Abliterated" existe como repo separado; no debe confundirse con esta version.
- El contexto maximo practico depende de la configuracion de `--max-model-len` y de la memoria disponible para KV cache.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-FP8
- Repositorio principal BF16: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B
- Version GGUF: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-GGUF
- Version MLX: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-MLX
- Variante Abliterated: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated
- Modelo de referencia para compatibilidad FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8

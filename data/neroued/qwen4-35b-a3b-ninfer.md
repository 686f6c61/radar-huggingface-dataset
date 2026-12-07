# neroued/Qwen4-35B-A3B-NInfer

## Resumen

Qwen4-35B-A3B-NInfer es un artefacto de inferencia de un solo fichero para el modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetado por el desarrollador independiente neroued para su motor propietario NInfer. No es un modelo nuevo entrenado desde cero, sino una cuantización y redistribución agresiva del base Qwen4-35B-A3B (licencia Apache 2.0) orientada a ejecutar un modelo MoE multimodal de 35.000 millones de parámetros totales en una única GPU de consumo RTX 5090 de 32 GiB, sin descargar expertos a la CPU.

La relevancia de esta ficha es doble: por un lado documenta el modelo base Qwen4-35B-A3B (arquitectura híbrida MoE con atención dispersa y capa de embeddings n-gram PLE de 20B parámetros), y por otro el trabajo de compresión de neroued, que combina expertos en NVFP4 W4A4 calibrados offline, proyecciones en FP8 con escalado por fila y una tabla PLE paginada en NF4 residente en RAM del host. El resultado es un artefacto de 31,86 GiB que cabe en VRAM de una RTX 5090 junto con el codificador de visión de 27 capas y un modelo borrador especulativo DFlash2 de 5 capas.

El modelo conserva la modalidad image-text-to-text del base, con 256 expertos enrutados (top-8, 3B activos), 40 capas híbridas Gated DeltaNet y Qwen Sparse Attention, y soporta generación de texto, razonamiento, matemáticas y comprensión visual. La ficha se centra en lo que el autor declara en la model card, ya que no hay información pública adicional verificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4MoeForCausalLM: híbrida Gated DeltaNet (30 capas) + Qwen Sparse Attention (10 capas, 2 KV heads × 256 dim, indexer keys comprimidas 4×), 4-stream gated residuals (HC), MoE con 256 expertos enrutados (top-8) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B, top-8 de 256 expertos) |
| Longitud de contexto | no disponible (no declarada en la información proporcionada) |
| Tipos de cuantizacion | NVFP4 W4A4 calibrado (expertos MoE), FP8 E4M3 row-scaled (proyecciones lineales, embedding, head principal), NF4 paginado (tabla PLE n-gram de 10M filas), q8_g32_fp16 / q4_g64_fp16 / q5_g64_fp16 / q6_g64_fp16 / bf16 (borrador DFlash2 y visión) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (fichero único de 31,86 GiB / 34.205.682.944 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas que combina 30 capas de Gated DeltaNet (atención lineal con estado recurrente) y 10 capas de Qwen Sparse Attention con 2 KV heads de 256 dimensiones e indexer keys comprimidas 4×. Sobre este backbone se aplica un MoE con 256 expertos enrutados y top-8 (3B parámetros activos de 35B totales), junto con 4-stream gated residuals (HC) y una tabla de embeddings n-gram PLE de 20B parámetros con 10M filas. El modelo es multimodal image-text-to-text, con un codificador de visión de 27 capas.

El artefacto NInfer no reentrena el modelo: aplica cuantización post-entrenamiento. Los 82 tensores de expertos MoE (40 bancos del Main + 1 del MTP) se almacenan en NVFP4 con formato `batched_block_scale_k16_m128x4_v1` y divisores de activación calibrados offline sobre 272 muestras mixtas (texto, chat y visión, 870.979 tokens por capa), lo que según el autor mejora el NLL de texto retenido en -0,0075 respecto a `A16Only`. Las proyecciones lineales GDN/QSA/HC/shared-expert/MTP, el embedding y el head principal (336 tensores) usan FP8 E4M3 con escalado por fila. La tabla PLE se pagina en 128 shards NF4 (~10,73 GiB) y reside en RAM del host. El artefacto incluye además un modelo borrador especulativo DFlash2 de 5 capas con ventana deslizante causal (W=2048, block=8, ~410 MiB) procedente de RadixArk/Qwen4-35B-A3B-Dflash2, y una cabeza de propuesta Q4 opcional de vocabulario completo (~0,25 GiB).

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat `qwen4.jinja` embebida.
- Razonamiento matemático de alto nivel (resultados declarados en AIME 2025 y AIME 2026).
- Razonamiento científico y de conocimiento experto (GPQA-Diamond).
- Seguimiento de instrucciones complejas (IFBench, con métricas strict y loose).
- Comprensión visual image-text-to-text mediante codificador de visión de 27 capas (MMMU-Pro).
- Procesamiento de imagen y vídeo (configs de processor embebidas en el artefacto).
- Decodificación especulativa nativa mediante borrador DFlash2 de 5 capas y MTP de 1 capa.
- Servido compatible con API de OpenAI y Anthropic a través de NInfer (`ninfer-serve`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Razonamiento matemático asistido: el modelo declara un 96,67 % en AIME 2025 y un 94,44 % en AIME 2026, por lo que es adecuado para tutoría de problemas de competición, verificación de demostraciones y generación de soluciones paso a paso en entornos educativos o de investigación.
- Análisis científico y QA experto: con un 87,12 % en GPQA-Diamond, encaja en asistentes de dominio para revisión de literatura, respuesta a preguntas de posgrado en física, química o biología, y apoyo a laboratorios que necesitan un modelo local sin enviar datos a la nube.
- Despliegue local en estación de trabajo con RTX 5090: el artefacto de 31,86 GiB está dimensionado para caber en 32 GiB de VRAM con la tabla PLE en RAM del host, lo que permite servir un MoE de 35B en hardware de consumo para prototipado, investigación y demos privadas.
- Procesamiento de documentos con imagen: al ser image-text-to-text con codificador de visión de 27 capas y 76,3 % en MMMU-Pro, sirve para extracción de información de capturas, gráficos, diagramas y documentos escaneados en pipelines internos.
- Servicio compatible con OpenAI/Anthropic: mediante `ninfer-serve` se puede exponer el modelo como endpoint HTTP y sustituir llamadas a APIs comerciales en aplicaciones existentes sin reescribir el cliente, útil para equipos que quieren reducir dependencia de proveedores.
- Evaluación comparativa de cuantizaciones: investigadores que estudien el impacto de NVFP4 W4A4 frente a FP8/A16Only pueden usar este artefacto como referencia reproducible, ya que el autor documenta manifiesto, SHA-256 y política de ejecución por tensor.
- Generación de texto con decodificación especulativa: el borrador DFlash2 integrado permite experimentar con aceleración de inferencia en un MoE de 35B sobre una sola GPU, midiendo throughput frente a decodificación autoregresiva estándar.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Métrica | Valor | Configuración |
|---|---|---|---|
| GPQA-Diamond | Mean sample accuracy | 87,12 % | 4 repeticiones, 0-shot, rule |
| AIME 2026 | Mean sample accuracy | 94,44 % | 3 repeticiones, 0-shot, rule |
| AIME 2025 | Mean sample accuracy | 96,67 % | 3 repeticiones, 0-shot, rule |
| IFBench | Prompt-level strict accuracy | 45,67 % | 0-shot, rule |
| IFBench | Prompt-level loose accuracy | 54,33 % | 0-shot, rule |
| MMMU-Pro (standard, 10 opciones) | Accuracy | 76,30 % | 0-shot, rule |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos proceden de NInfer / EvalScope 1.10.0 según el enlace del model-index.

## Requisitos de hardware

- VRAM estimada: el artefacto completo ocupa 31,86 GiB en disco; la tabla PLE (~10,73 GiB) se coloca en RAM del host, por lo que la VRAM necesaria para pesos restantes, codificador de visión, borrador DFlash2 y caché KV debe caber en 32 GiB. El autor afirma que es apto para una RTX 5090 de 32 GiB.
- GPU recomendadas: RTX 5090 (sm_120a, arquitectura Blackwell) es el objetivo declarado. Otras GPU Blackwell con suficiente VRAM podrían funcionar, pero no se documentan en la información disponible.
- Compatibilidad con GPU de consumo: sí, específicamente RTX 5090. No se declara soporte para otras GPU de consumo (p. ej., RTX 4090 con 24 GiB) en la información disponible.
- Opciones de despliegue: NInfer (CLI `ninfer` y servidor `ninfer-serve` con preset `rtx5090-release`). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI; el formato `.ninfer` es propietario y solo lo consume NInfer.
- Latencia y throughput: no disponibles en la información proporcionada. El artefacto incluye decodificación especulativa (DFlash2 + MTP) que el autor presenta como mecanismo de aceleración, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NInfer (este) | 35B | 3B | no disponible | Apache 2.0 | `.ninfer`, solo NInfer, RTX 5090 | Cuantización NVFP4/FP8/NF4 con borrador especulativo |
| Qwen/Qwen4-35B-A3B (base) | 35B | 3B | no disponible | Apache 2.0 | safetensors (presumiblemente), ecosistema estándar | Modelo original sin cuantizar; requiere más VRAM |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | no disponible | Modelo borrador especulativo, integrado en este artefacto |

No se dispone de datos de benchmarks del modelo base ni de otras alternativas en la información proporcionada, por lo que no es posible una comparación cuantitativa de rendimiento. La comparativa se limita a parámetros, licencia y formato de despliegue.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); no deben tomarse como resultados independientes.
- El formato `.ninfer` es propietario y solo lo consume el motor NInfer, lo que limita la portabilidad frente a safetensors/GGUF y ata el despliegue al repositorio de neroued.
- El objetivo de hardware es una única RTX 5090 (sm_120a); no se documenta funcionamiento en otras GPU, y el artefacto depende de kernels específicos de Blackwell.
- La cuantización NVFP4 W4A4 en expertos y FP8 en proyecciones introduce pérdida de precisión respecto al modelo base; el autor reporta una mejora de NLL de -0,0075 frente a `A16Only`, pero no cuantifica la degradación frente al modelo sin cuantizar.
- No se declaran los idiomas soportados, por lo que no se puede garantizar cobertura multilingüe más allá de lo que herede el base.
- No se declara la longitud de contexto efectiva del artefacto; la ventana del borrador DFlash2 es de 2048 tokens, pero no implica el contexto máximo del modelo principal.
- No hay información sobre sesgos, alucinación, tool calling ni comportamiento agéntico; deben evaluarse empíricamente antes de usar en producción.
- La licencia Apache 2.0 permite uso comercial, pero el artefacto redistribuye pesos cuantizados de Qwen4-35B-A3B; conviene verificar los términos del modelo base y del borrador DFlash2 de RadixArk, cuya licencia no se detalla.
- El tamaño del repo (68 GB) incluye más ficheros que el artefacto principal (31,86 GiB); es necesario descargar solo `qwen4_35b_a3b.ninfer` y verificar el SHA-256.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neroued/Qwen4-35B-A3B-NInfer
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo borrador especulativo: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio del motor NInfer: https://github.com/Neroued/ninfer
- Instrucciones de compilación de NInfer: https://github.com/Neroued/ninfer#build
- Resultados de evaluación (JSON): https://github.com/Neroued/ninfer/blob/master/model-cards/Qwen4-35B-A3B-NInfer/evaluation.json
- Manifiesto del artefacto: `artifact-manifest.json` (en el repo de Hugging Face)
- Sumas de verificación: `SHA256SUMS` (en el repo de Hugging Face)
- Configuración de ejemplo para RTX 5090: `examples/configs/rtx5090-qwen4-35b-a3b.toml` (en el repositorio de NInfer)

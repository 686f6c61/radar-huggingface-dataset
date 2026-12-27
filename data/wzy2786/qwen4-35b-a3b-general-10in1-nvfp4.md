# wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4

## Resumen

Qwen4-35B-A3B-General-10in1-NVFP4 es una cuantización calibrada con NVIDIA ModelOpt en formato NVFP4 del modelo fusionado inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1, publicado por el usuario wzy2786. El modelo base es Qwen/Qwen4-35B-A3B, un transformer MoE con 35.000 millones de parámetros totales y 3.000 millones activos (de ahí el sufijo A3B), sobre el que se han fusionado diez especialistas Apache 2.0 (tres modelos completos en BF16 y siete adaptadores PEFT) mediante la técnica sin entrenamiento CalibFlow.

La relevancia de esta versión radica en la compresión: el checkpoint pasa de 113,65 GB en BF16 a 46,88 GB en NVFP4, manteniendo en BF16 íntegro todo lo sensible (atención GDN y QSA, expertos compartidos, routers, hyper-connections, visión, MTP, embeddings y lm_head). La receta reproduce 1:1 la empleada por nvidia/Qwen4-35B-A3B-NVFP4.

El modelo está orientado a despliegue local y en servidor sobre GPU Blackwell (RTX 5090, B200) con vLLM o SGLang, y hereda las mejoras del upstream en razonamiento, código, matemáticas y uso de herramientas frente al Qwen4-35B-A3B original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención GDN y QSA, expertos compartidos, hyper-connections y MTP |
| Parametros totales | 35B (aproximadamente; 35.000 millones) |
| Parametros activos | 3B (aproximadamente; 3.000 millones) |
| Longitud de contexto | 131.072 tokens (según el comando de lanzamiento recomendado con `--max-model-len 131072`) |
| Tipos de cuantizacion | NVFP4 (E2M1) para expertos MoE enrutados con group_size=16 y escalas UE4M3 + FP32; FP8 (E4M3FN) para el embedding N-gram PLE; BF16 para el resto |
| Idiomas soportados | No disponible (la calibración usó prompts multilingües EN/ZH/Code/Math/Agent, pero no se declara la lista oficial) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (7 shards, 124.140 tensores, 46,88 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas de expertos enrutados (`layers.0..39.mlp.experts`), atención híbrida GDN + QSA, expertos compartidos, routers, hyper-connections y un módulo MTP (multi-token prediction). El checkpoint fusionado Uni-Merge 10in1 integra tres modelos BF16 completos y siete adaptadores PEFT mediante CalibFlow, una técnica de fusión sin entrenamiento adicional.

La cuantización NVFP4 se ha calibrado con prompts multidisciplinares (inglés, chino, código, matemáticas y agentes) usando nvidia-modelopt 0.49.0 sobre dos RTX 5090. Solo se cuantifican los expertos MoE enrutados a 4 bits (E2M1) con escala por grupo de 16 elementos en UE4M3 y escala global FP32; el embedding N-gram PLE (tabla de 160M x 128) se comprime a FP8 E4M3FN con escala por tensor FP32 (de 38,15 GiB a 19,07 GiB). El resto de componentes críticos permanece en BF16. No se documenta el volumen de tokens de entrenamiento ni el proceso RLHF/DPO del modelo base en la información disponible.

## Capacidades

- Generación de texto, razonamiento, matemáticas y código heredados por fusión de diez especialistas.
- Capacidad multimodal imagen-texto (pipeline `image-text-to-text`).
- Tool calling y function calling documentados mediante los benchmarks BFCL-v3 y BFCL-v3 Multi-Turn.
- Razonamiento multi-paso y uso de agentes (upstream reporta mejoras en BFCL multi-turno).
- Razonamiento en contextos largos (hasta 131.072 tokens en la configuración recomendada).
- Capacidad multilingüe parcial (EN/ZH observados en calibración y benchmarks).
- Módulo MTP (multi-token prediction) para decodificación acelerada.
- Formato específico NVFP4 orientado a inferencia de baja precisión en GPU Blackwell.

## Casos de uso

- Asistente multimodal local: el modelo procesa imágenes y texto gracias al pipeline image-text-to-text, y puede ejecutarse en dos RTX 5090 con vLLM en modo tensor-parallel-2.
- Atención al cliente con contexto largo: los 131.072 tokens de ventana permiten mantener conversaciones multi-turno extensas con historial completo sin truncamiento.
- Generación de código en producción: heredó mejoras de HumanEval+ (90,9) y LiveCodeBench (50,9) frente al Qwen4-35B-A3B base, y soporta tool calling para integrarse en pipelines de CI/CD.
- Agentes autónomos con herramientas: BFCL-v3 (86,3) y multi-turno (37,8) lo hacen viable para agentes que encadenan llamadas a APIs y navegan varios pasos.
- Resolución de problemas matemáticos y razonamiento estructurado: MATH-500 en 83,0; IFEval en 81,7 para instrucciones estrictas.
- Evaluación en chino o contextos regulatorios chinos: mejoras de +17,4 en SecEval y +16,3 en C-Eval sobre el base.
- Servicios RAG con documentos extensos: la ventana de 128k permite incrustar recuperaciones largas sin fragmentar en exceso.
- Despliegue de bajo presupuesto de VRAM: la cuantización NVFP4 reduce el peso de 113,65 GB a 46,88 GB, habilitando inferencia en configuraciones que no aguantarían la versión BF16.

## Benchmarks y rendimiento

Los benchmarks disponibles corresponden al upstream Uni-Merge 10in1 comparado con el Qwen4-35B-A3B base (no específicamente al NVFP4; el autor indica que conserva el rendimiento).

| Benchmark | Base Qwen4-35B-A3B | Uni-Merge 10in1 | Ganancia |
|---|---:|---:|---:|
| SecEval | 60,6 | 78,0 | +17,4 |
| C-Eval | 59,8 | 76,1 | +16,3 |
| CTI-MCQ | 63,0 | 74,4 | +11,4 |
| IFEval | 76,3 | 81,7 | +5,4 |
| MATH-500 | 79,6 | 83,0 | +3,4 |
| HumanEval+ | 87,8 | 90,9 | +3,1 |
| LiveCodeBench | 48,0 | 50,9 | +2,9 |
| BFCL-v3 Multi-Turn | 35,1 | 37,8 | +2,6 |
| BFCL-v3 | 84,3 | 86,3 | +2,0 |

No se han publicado resultados de benchmarks propios del checkpoint NVFP4 en la información disponible.

## Requisitos de hardware

- VRAM estimada: pesos de 46,88 GB; con overhead de KV cache y activaciones se recomienda al menos 48-64 GB de VRAM total.
- GPU recomendadas: dos RTX 5090 (configuración usada para cuantizar y lanzar el modelo con tensor-parallel-size 2), B200; cualquier GPU Blackwell con soporte NVFP4 (E2M1).
- Cabe en GPU consumer: sí, con dos RTX 5090 en paralelo; una única RTX 5090 de 32 GB no es suficiente para cargar el modelo completo (46,88 GB). GPUs Ampere o Ada no soportan NVFP4 nativamente.
- Opciones de despliegue: vLLM con `--quantization modelopt`, SGLang con `--quantization modelopt_fp4`, y los companion packs Basalt Engine y Strata Engine publicados por el autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-General-10in1-NVFP4 | 35B totales / 3B activos | 131.072 | Apache 2.0 | NVFP4 (safetensors) | Hugging Face |
| inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1 | 35B / 3B | No disponible | Apache 2.0 | BF16 (113,65 GB) | Hugging Face |
| nvidia/Qwen4-35B-A3B-NVFP4 | 35B / 3B | No disponible | No disponible | NVFP4 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B | No disponible | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias

- Es una cuantización NVFP4: aunque el autor afirma mantener el rendimiento, las degradaciones por cuantización de 4 bits en expertos pueden aparecer en tareas de código o razonamiento de cola larga.
- Requiere GPU Blackwell con soporte nativo NVFP4; no es ejecutable en GPU consumer anteriores ni en CPU.
- La lista de idiomas oficial no está declarada; el multilingüismo se infiere del inglés y chino usados en calibración y benchmarks.
- No se han publicado evaluaciones exhaustivas de sesgos en esta versión; hereda los sesgos del Qwen4-35B-A3B y de los diez especialistas fusionados.
- Riesgo de alucinación propio de modelos MoE de 3B parámetros activos con fusión sin entrenamiento; no hay fine-tuning específico tras la fusión.
- El repo reporta 0 descargas y 0 likes al momento de creación, lo que indica que no existe comunidad de feedback ni verificaciones independientes.
- La ficha del modelo se actualizó dos minutos tras su creación; la madurez del artefacto es nula.
- Aunque la licencia es Apache 2.0, los diez especialistas fusionados y el modelo base tienen sus propias licencias que conviene verificar antes de uso comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4
- Modelo base fusionado: https://huggingface.co/inclusionAI/Uni-Merge-Qwen4-35B-A3B-General-10in1
- Arquitectura base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Quantización NVIDIA de referencia: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Toolkit NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Companion pack Basalt: https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Basalt
- Companion pack Strata: https://huggingface.co/wzy2786/Qwen4-35B-A3B-General-10in1-NVFP4-Strata

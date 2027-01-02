# omnigrok/Qwen4-35B-A3B-opencode-nvfp4-merged

## Resumen

`omnigrok/Qwen4-35B-A3B-opencode-nvfp4-merged` es un checkpoint multimodal de tipo imagen-texto-a-texto publicado por el usuario omnigrok el 1 de enero de 2027. Se trata del modelo cuantizado `nvidia/Qwen4-35B-A3B-NVFP4` fusionado con el adaptador LoRA `harness-hub/Qwen4-35B-A3B-opencode-adapted`, orientado a tareas de código y agentes (opencode).

El modelo subyacente es la versión NVFP4 de Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de Alibaba cuantizado por NVIDIA con Model Optimizer. La cuantización reduce el checkpoint de 113,65 GB en BF16 a 46,88 GB, manteniendo los pesos de los expertos enrutados en NVFP4 (W4A4), la tabla de embeddings n-gram de 20,5B parámetros en FP8 E4M3 y el resto en BF16.

Su relevancia radica en combinar una ventana de contexto de hasta 1.048.576 tokens, capacidades multimodales y una especialización en tareas de agente y terminal, todo con licencia Apache 2.0 y soporte en vLLM y SGLang sobre GPU NVIDIA Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4-35B-A3B) |
| Parametros totales | No disponible (el nombre indica 35B; recuento sin verificar) |
| Parametros activos | No disponible (el nombre indica A3B, ~3B activos) |
| Longitud de contexto | Hasta 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos enrutados; FP8 E4M3 en embeddings n-gram; BF16 en el resto |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint de 46,88 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer autorregresivo con arquitectura de mezcla de expertos (MoE) de Qwen, entrenado originalmente por Alibaba. NVIDIA aplicó cuantización post-entrenamiento con Model Optimizer: los pesos y activaciones de los expertos enrutados se cuantizan a NVFP4 (W4A4), la tabla de embeddings n-gram de 20,5B parámetros usa FP8 E4M3 con una escala compartida entre 128 fragmentos, y el resto de pesos en coma flotante permanecen en BF16.

Sobre el checkpoint NVFP4 se ha fusionado el adaptador LoRA `harness-hub/Qwen4-35B-A3B-opencode-adapted`, especializado en el ecosistema opencode para tareas de agente. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. El checkpoint incluye una tabla de embeddings n-gram de 20,5B parámetros, lo que sugiere el uso de técnicas de memoria o recuperación a nivel de n-gramas, aunque el detalle técnico no está documentado en la información disponible.

## Capacidades

- Generación de texto y razonamiento multimodal: entrada de texto e imágenes, salida de texto.
- Razonamiento avanzado y resolución de problemas científicos y matemáticos (evaluado en GPQA Diamond, SciCode).
- Generación y edición de código, con especialización en flujos de agente tipo opencode.
- Soporte de tool calling / function calling (parser `qwen4` disponible en SGLang).
- Soporte de razonamiento multi-paso y agentes, incluidas tareas de terminal (Terminal-Bench 2.1).
- Modo de razonamiento configurable (`reasoning_effort`, incluido `xhigh`).
- Capacidad de seguimiento de instrucciones (IFBench).
- Ventana de contexto muy larga (hasta 1.048.576 tokens) para tareas de recuperación en contexto largo (AA-LCR).

## Casos de uso

- Agentes de código autónomos: el modelo puede ejecutar tareas de edición y depuración de código en entornos tipo terminal, con soporte de tool calling y hasta 1M tokens de contexto para manejar repositorios extensos.
- Asistentes de terminal y DevOps: integración en pipelines de CI/CD o entornos de shell mediante el parser de tool calling de SGLang, con capacidad para tareas de Terminal-Bench.
- Revisión de código y RAG sobre bases de código: la ventana de 1.048.576 tokens permite ingerir múltiples archivos y documentación en una sola pasada sin técnicas de chunking agresivas.
- Atención al cliente multimodal: gestión de conversaciones multi-turno con imágenes adjuntas (capturas, facturas, documentos) gracias a la entrada imagen-texto.
- Análisis de documentos científicos y financieros: razonamiento sobre tablas e imágenes (MMMU-Pro) combinado con contexto largo para informes extensos.
- Sistemas de agentes con razonamiento explícito: uso del modo `reasoning_effort=xhigh` para tareas de planificación multi-paso donde la precisión prima sobre la latencia.
- Automatización de análisis en terminal: interpretación de salidas de comandos y generación de acciones correctivas en entornos Linux.

## Benchmarks y rendimiento

Puntuaciones medias (%), mayor es mejor. Evaluado con temperature=1.0, top_p=0.95, top_k=20, `reasoning_effort=xhigh` y hasta 131.072 tokens nuevos. Baseline: Qwen4-35B-A3B.

| Precisión | GPQA Diamond | AA-LCR | IFBench | SciCode | Terminal-Bench 2.1 | MMMU-Pro |
|---|---|---|---|---|---|---|
| BF16 | 86,53 | 82,41 | 51,90 | 45,58 | 83,71 | 73,66 |
| NVFP4 (NVIDIA) | 86,70 | 82,44 | 52,58 | 46,27 | 85,67 | 73,36 |

La cuantización NVFP4 mantiene o mejora ligeramente las puntuaciones del BF16 en la mayoría de benchmarks, con una ligera caída en MMMU-Pro (73,36 frente a 73,66). No se han publicado resultados de benchmarks específicos del checkpoint fusionado con el adaptador opencode; los datos anteriores corresponden al modelo base `nvidia/Qwen4-35B-A3B-NVFP4`.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 46,88 GB en pesos, por lo que se requiere al menos ~48 GB de VRAM para cargar los pesos, más memoria para KV cache y activaciones. Con KV cache en BF16 y contexto largo, el uso de memoria crece considerablemente.
- GPU recomendadas: NVIDIA Blackwell (GB300) según la model card. La evaluación se realizó con cuatro GB300 en paralelo de expertos.
- Compatibilidad con GPU de consumo: no disponible. El tamaño del checkpoint (46,88 GB) excede la VRAM de las GPU de consumo actuales (RTX 4090 con 24 GB, por ejemplo), por lo que no cabe en una sola GPU consumer.
- Opciones de despliegue: vLLM (con soporte Qwen4 y ModelOpt mixed-precision) y SGLang (imagen `lmsysorg/sglang:dev-cu13` o nightly). Ejemplos de la model card:
  - vLLM: `vllm serve nvidia/Qwen4-35B-NVFP4 --data-parallel-size 4 --enable-expert-parallel --max-model-len 393216`
  - SGLang: `sglang serve --model-path nvidia/Qwen4-35B-A3B-NVFP4 --tp 1 --trust-remote-code --reasoning-parser qwen4 --tool-call-parser qwen4`
- Latencia y throughput estimados: no disponibles.
- Sistema operativo soportado: Linux.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Precisión / formato | Disponibilidad |
|---|---|---|---|---|---|
| omnigrok/Qwen4-35B-A3B-opencode-nvfp4-merged | ~35B (MoE, no verificado) | 1.048.576 | Apache 2.0 | NVFP4 + FP8 + BF16 mixto, safetensors | Hugging Face (0 descargas, recién publicado) |
| nvidia/Qwen4-35B-A3B-NVFP4 | ~35B (MoE, no verificado) | 1.048.576 | Apache 2.0 | NVFP4 + FP8 + BF16 mixto | Hugging Face |
| Qwen/Qwen4-35B-A3B | ~35B (MoE, no verificado) | No disponible | No disponible en la informacion | BF16 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: el modelo base se entrenó con datos de internet que contienen lenguaje tóxico y sesgos societales; puede amplificarlos y producir respuestas inapropiadas ante prompts tóxicos.
- Alucinación: puede generar respuestas inexactas, omitir información clave o incluir texto irrelevante o redundante.
- Idioma: no se dispone de la lista de idiomas soportados; no se garantiza un rendimiento uniforme fuera del inglés.
- Licencia: Apache 2.0 permite uso comercial y no comercial, pero el modelo base Qwen4-35B-A3B tiene su propia model card con términos adicionales que deben revisarse.
- Hardware: requiere GPU NVIDIA Blackwell; no es viable en GPU de consumo ni en entornos sin CUDA.
- Contexto: aunque se declara hasta 1.048.576 tokens, la evaluación se realizó con `max-model-len 393216` en vLLM; el rendimiento real con contextos muy largos no está cuantificado.
- Adaptador fusionado: el checkpoint incluye un LoRA especializado en opencode; su comportamiento fuera de ese dominio no está evaluado de forma independiente.
- Despliegue: requiere versiones específicas de vLLM (con soporte Qwen4 y ModelOpt mixed-precision) o SGLang nightly; no es compatible con llama.cpp, Ollama ni TGI según la información disponible.
- La model card original está truncada en la sección de limitaciones; puede haber advertencias adicionales no incluidas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/omnigrok/Qwen4-35B-A3B-opencode-nvfp4-merged
- Modelo base NVFP4: https://huggingface.co/nvidia/Qwen4-35B-A3B-NVFP4
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Adaptador LoRA: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted
- NVIDIA Model Optimizer: https://github.com/NVIDIA/Model-Optimizer
- vLLM: https://github.com/vllm-project/vllm
- SGLang: https://github.com/sgl-project/sglang
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

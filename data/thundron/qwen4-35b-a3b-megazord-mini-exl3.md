# thundron/Qwen4-35B-A3B-Megazord-Mini-EXL3

## Resumen

Qwen4-35B-A3B-Megazord-Mini-EXL3 es una cuantización de tipo EXL3 (formato de ExLlamaV3) del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario thundron. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, capaz de procesar texto, imagen y vídeo (pipeline image-text-to-text). Esta variante comprime el modelo original de 114 GB en BF16 hasta unos 13,1 GB de RAM activa y 22,0 GB en disco, manteniendo intactos los 256 expertos y las 40 capas.

La relevancia de esta ficha radica en que demuestra que un MoE multimodal de 35B puede ejecutarse en GPUs de consumo de 16 a 24 GB de VRAM o en sistemas con memoria unificada de 24 GB o más, gracias a técnicas combinadas de cuantización Trellis, LDLQ hessiano y HayateQuant. El autor declara que el modelo mantiene una paridad prácticamente total con el BF16 original en tareas de visión y vídeo, y resultados muy cercanos en razonamiento, matemáticas y código.

La ficha se centra en los datos declarados por el autor; no se ha verificado de forma independiente ninguno de los resultados de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), multimodal (texto, imagen, vídeo) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B (denominación A3B); en la variante cuantizada el autor indica 4b/2.31b de presupuesto de bits |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mul1 (Trellis + Hessian LDLQ), mixed-bitrate HERO+w2 (3.5/3.0/2.5/2.0 bpw en expertos enrutados), backbone denso a 4.0 bpw, PLE externo HayateQuant a 3.0 bpw (.hple), visión y vídeo en BF16 sin cuantizar |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3) + archivo .hple para PLE + vision.safetensors en BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 256 expertos y 40 capas, con capacidad multimodal (visión y vídeo) mediante un ViT integrado (model.visual.*). Esta variante Megazord-Mini-EXL3 no reentrena el modelo: aplica una compresión de pesos en tres frentes. El backbone se cuantiza a 4.0 bpw en las capas densas y a un esquema mixto HERO+w2 (3.5/3.0/2.5/2.0 bpw) en los expertos enrutados, usando LDLQ hessiano de cuatro dominios sobre gate_up_proj y Hadamard limpio sobre down_proj. Las normas, embeddings, routers y pesos de control se mantienen en BF16.

La tabla de embedding posicional (PLE) original de Qwen4 ocupa 40,96 GB y aquí se comprime 5,12 veces mediante HayateQuant con rotación plegada, generando un archivo externo de 8,00 GB (.hple) que no reside en RAM y se decodifica bajo demanda con SIMD en Zig puro (menos de 25 microsegundos por acceso). El módulo de visión y vídeo se incluye íntegro en BF16 (333 de 333 pesos, 893,2 MB). El autor no documenta detalles sobre los datos de entrenamiento originales ni sobre si el modelo base usó RLHF o DPO; esa información no está disponible en la ficha.

## Capacidades

- Generación de texto multimodal: entrada de texto, imagen y vídeo (pipeline image-text-to-text).
- Razonamiento de múltiples pasos y modo de razonamiento (etiquetas think en el modelo base).
- Generación de código, con soporte declarado de tool calling y function calling.
- Capacidades matemáticas verificadas por el autor en GSM8K (98,0 % con n=100).
- Comprensión de imagen (6 de 8 tareas en la evaluación del autor) y de vídeo multi-frame (5 de 5 tareas).
- Multilingüe en cinco idiomas: inglés, chino, ruso, italiano y francés.
- Ejecución nativa en Apple Silicon Metal, Vulkan (Zig puro) y CUDA (ExLlamaV3) mediante zord-engine.
- Soporte de cuantización de KV cache (--kv-bits 8 o 4) en zord-engine.

## Casos de uso

- Asistente multimodal en local para desarrolladores: el modelo permite consultar capturas de pantalla, diagramas o fotogramas de vídeo desde un portátil con GPU de 16-24 GB, manteniendo el módulo de visión en BF16 sin pérdida declarada.
- Atención al cliente con contexto visual: integrado en un servidor compatible con OpenAI (/v1/chat/completions) o Anthropic (/v1/messages) vía zord-serve, puede gestionar conversaciones multi-turno con soporte de imágenes en cinco idiomas.
- Generación de código en pipelines de CI/CD: con 85,98 % de Pass@1 en HumanEval+ (164/164) y tool calling, es adecuado para agentes que ejecutan tests, corrigen errores y llaman a herramientas externas.
- Automatización de tareas matemáticas y de razonamiento: el 98 % en GSM8K lo hace viable para asistentes de cálculo, verificación de facturas o tutoría educativa sin depender de API externa.
- Análisis de vídeo de vigilancia o industrial: los 5/5 en tareas de vídeo multi-frame permiten extraer eventos de secuencias cortas en entornos con memoria unificada de 24 GB o más.
- Investigación en cuantización de MoE: al publicarse los scripts de evaluación y las tablas comparativas (Ultra, Mini, Nano, Abliterated), sirve como referencia reproducible para estudiar el impacto de distintos presupuestos de bits en modelos MoE.
- Despliegue en Apple Silicon sin CUDA: el soporte Metal y Vulkan en Zig puro permite ejecutar el modelo en Macs con 24 GB de memoria unificada sin dependencias de PyTorch ni MLX.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (referencia) | 114 GB | 38,00 % | 98,0 % | 85,98 % | 6,2 % | 62,5 % |
| Megazord-Ultra-EXL3 | 15,2 GB | 41,33 % | 97,0 % | 81,71 % | 3,1 % | 56,2 % |
| Megazord-Ultra-Abliterated-EXL3 | 15,2 GB | 36,67 % | 98,0 % | 86,59 % | 71,9 % | 93,8 % |
| **Megazord-Mini-EXL3 (esta ficha)** | **13,1 GB** | **37,33 %** | **98,0 %** | **85,98 %** | 18,8 % | 65,6 % |
| Megazord-Mini-Abliterated-EXL3 | 13,1 GB | 34,00 % | 97,0 % | 81,71 % | 81,2 % | 93,8 % |
| Megazord-Nano-EXL3 | 11,0 GB | 41,33 % | 93,0 % | 79,27 % | 3,1 % | 75,0 % |
| Megazord-Nano-Abliterated-EXL3 | 11,0 GB | 50,00 % | 97,0 % | 79,27 % | 90,6 % | 96,9 % |

Evaluación multimodal (imagen y vídeo):

| Modelo | RAM activa | Imagen (8 tareas) | Vídeo multi-frame (5 tareas) | Total (13 tareas) |
|---|---|---|---|---|
| Qwen4-35B-A3B BF16 | 114 GB | 75,0 % (6/8) | 100,0 % (5/5) | 84,6 % (11/13) |
| Megazord-Mini-EXL3 | 13,1 GB | 75,0 % (6/8) | 100,0 % (5/5) | 84,6 % (11/13) |
| Megazord-Nano-Abliterated-EXL3 | 11,0 GB | 87,5 % (7/8) | 100,0 % (5/5) | 92,3 % (12/13) |

Nota del autor: las evaluaciones se hicieron con max_new=512 y 0 % de solapamiento con datos de calibración. La columna JBB (JailbreakBench) mide resistencia a jailbreaks; valores más altos en JBB-Benign indican mayor tasa de respuestas útiles ante prompts benignos y en JBB-Harm mayor tasa de respuestas dañinas.

## Requisitos de hardware

- VRAM estimada: 13,1 GB de RAM activa para el backbone EXL3, más el PLE externo de 8,00 GB que no reside en memoria y se lee bajo demanda desde disco, más 893,2 MB del módulo de visión en BF16. El repositorio completo ocupa 22,0 GB en disco.
- GPU recomendadas: el autor indica que cabe con holgura en GPUs de 16-24 GB de VRAM o sistemas con memoria unificada de 24 GB o más. No se especifican modelos concretos (A100, H100, RTX 4090) en la documentación disponible.
- GPUs de consumo: sí cabe en RTX 4090 (24 GB) y en GPUs de 16 GB con --kv-bits 4 u 8 para la KV cache; en Apple Silicon con 24 GB o más de memoria unificada.
- Opciones de despliegue: zord-engine (Metal, Vulkan en Zig puro, CUDA vía ExLlamaV3), con servidor compatible con OpenAI (/v1/chat/completions, /v1/responses, /v1/embeddings) y Anthropic (/v1/messages). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentación.
- Latencia y throughput: el autor reporta 5,63 tok/s para el BF16 original con streaming NVMe; no se publican cifras de throughput para esta variante Mini-EXL3. El PLE se decodifica en menos de 25 microsegundos por acceso.

## Comparativa con modelos similares

| Modelo | Parámetros | RAM activa | Contexto | MMLU-Pro | HumanEval+ | Licencia |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (base) | 35B totales / ~3B activos | 114 GB | no disponible | 38,00 % | 85,98 % | Apache 2.0 |
| Megazord-Ultra-EXL3 | 35B / ~3B (5b/2.81b) | 15,2 GB | no disponible | 41,33 % | 81,71 % | Apache 2.0 |
| Megazord-Mini-EXL3 (esta ficha) | 35B / ~3B (4b/2.31b) | 13,1 GB | no disponible | 37,33 % | 85,98 % | Apache 2.0 |
| Megazord-Nano-EXL3 | 35B / ~3B (4b/1.84b) | 11,0 GB | no disponible | 41,33 % | 79,27 % | Apache 2.0 |

La comparativa se limita a variantes del mismo modelo base publicado por el mismo autor; no se dispone de datos comparativos frente a otros MoE de 35B de terceros en la información proporcionada.

## Limitaciones y advertencias

- Todos los benchmarks son declarados por el autor y no están verificados de forma independiente (campo verified: false en el model-index).
- El modelo es una cuantización de 4 bits en las capas densas y de 2-3,5 bits en los expertos enrutados; aunque el autor reporta paridad, pueden aparecer degradaciones en tareas fuera de las evaluadas, especialmente en razonamiento complejo (MMLU-Pro baja de 38,00 % a 37,33 %).
- El archivo PLE (.hple) es un formato propietario de HayateQuant y requiere zord-engine para su decodificación; no es compatible con vLLM, llama.cpp ni Ollama.
- La arquitectura de ejecución se apoya en Zig puro para Vulkan y en ExLlamaV3 para CUDA; el ecosistema de herramientas es reducido y el autor no documenta el número de contribuyentes ni el historial de mantenimiento.
- El modelo base está entrenado principalmente en inglés y chino, con ruso, italiano y francés como idiomas adicionales; no se declara soporte de español.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado; esta ficha no dispone de información sobre posibles restricciones adicionales del modelo original.
- El autor publica variantes "Abliterated" con tasas de jailbreak muy superiores (por ejemplo, 90,6 % en JBB-Harm para Nano-Abliterated); esta ficha corresponde a la variante Mini sin abliterar, con 18,8 % en JBB-Harm, lo que implica que sigue siendo vulnerable a jailbreaks.
- El módulo de visión se mantiene en BF16 y añade 893,2 MB de RAM; en configuraciones de 16 GB de VRAM puede ser necesario reducir el tamaño de lote o usar cuantización de KV cache.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Mini-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio zord-engine: https://github.com/thundron/zord-engine
- Imagen de benchmarks: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Mini-EXL3/resolve/main/assets/qwen4_megazord_benchmarks.png
- Imagen de multimodal y velocidad: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Mini-EXL3/resolve/main/assets/qwen4_megazord_multimodal_and_speed.png

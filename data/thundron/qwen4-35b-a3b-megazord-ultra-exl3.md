# thundron/Qwen4-35B-A3B-Megazord-Ultra-EXL3

## Resumen

Qwen4-35B-A3B-Megazord-Ultra-EXL3 es una cuantizacion agresiva del modelo multimodal Qwen/Qwen4-35B-A3B, publicada por el usuario thundron. Se trata de un modelo MoE (Mixture of Experts) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, comprimido desde los 114 GB en BF16 hasta 15,2 GB de RAM activa y 24,1 GB en disco, manteniendo intactos los 256/256 expertos y las 40/40 capas.

La cuantizacion combina tecnicas EXL3 mul1 (Trellis + Hessian LDLQ) para el backbone, HayateQuant a 3,0 bpw para la tabla PLE (PLE, positional language embedding) externa, y conserva los pesos de vision y video en BF16 sin tocar (893,2 MB). El resultado es un modelo que cabe en GPUs de 24 GB o sistemas con memoria unificada de 24-32 GB, ejecutable en Apple Silicon Metal, Vulkan (mediante un motor en Zig puro) y CUDA via ExLlamaV3.

Su relevancia radica en hacer viable en hardware de consumo un modelo MoE multimodal de 35B con soporte de vision, video, tool calling y razonamiento, con una perdida de rendimiento moderada frente a la referencia BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision + texto) con PLE externa |
| Parametros totales | 35B (aproximado, segun nombre del modelo base) |
| Parametros activos | A3B (~3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mul1 (Trellis + Hessian LDLQ), 5,0 bpw dense + 2,81 bpw routed HERO+w2; HayateQuant 3,0 bpw PLE; BF16 para vision/video |
| Idiomas soportados | en, zh, ru, it, fr |
| Licencia | Apache 2.0 |
| Formato de pesos | EXL3 (.hple para PLE, vision.safetensors en BF16) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos, y una arquitectura multimodal que incorpora un ViT (vision transformer) con 333 pesos `model.visual.*` para procesamiento de imagen y video. La cuantizacion Megazord-Ultra aplica EXL3 mul1 con cuantizacion densa a 5,0 bpw (28,1 dB de calidad) y enrutados a 2,81 bpw con esquema HERO+w2 (4,0/3,5/3,0/2,5), usando LDLQ hessiano de 4 dominios sobre `gate_up_proj`, Hadamard limpio en `down_proj` (ley Cross-Expert H_down), y mantiene en BF16 las normas, embeddings, routers y pesos HC.

La tabla PLE (40,96 GB en el modelo original) se comprime 5,12x mediante HayateQuant con rotacion plegada a 3,0 bpw en un fichero `.hple` de 8,00 GB, con 0 GB de RAM residente y decodificacion SIMD en Zig puro por debajo de 25 microsegundos. Los pesos de vision y video se conservan integros en BF16 (893,2 MB). No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multimodal (image-text-to-text) con entrada de imagen y video.
- Razonamiento y matematicas (GSM8K 97,0% en la evaluacion del autor).
- Generacion de codigo (HumanEval+ Pass@1 81,71%).
- Soporte de tool calling y function calling.
- Capacidades de agente y razonamiento multi-paso.
- Multilingue: ingles, chino, ruso, italiano y frances.
- Procesamiento de multiples fotogramas de video.
- Ejecucion nativa multiplataforma: Metal (Apple Silicon), Vulkan (Zig puro) y CUDA (ExLlamaV3).
- Servidor compatible con API OpenAI (`/v1/chat/completions`, `/v1/responses`, `/v1/embeddings`) y Anthropic (`/v1/messages`).

## Casos de uso

- Asistente multimodal en equipos de sobremesa: el modelo cabe en GPUs de 24 GB o Macs con memoria unificada de 24-32 GB, permitiendo procesar imagenes y video localmente sin depender de la nube, con los 333 pesos ViT intactos en BF16.
- Generacion de codigo en produccion: con un Pass@1 de 81,71% en HumanEval+, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y autocompletado con tool calling.
- Atencion al cliente automatizada: el soporte multilingue (en, zh, ru, it, fr) y la capacidad de tool calling permiten gestionar conversaciones multi-turno con integracion en sistemas de ticketing.
- Analisis de video en tiempo real: el modelo mantiene paridad con la referencia BF16 en tareas de video multi-fotograma (5/5 en la evaluacion del autor), apto para vigilancia, analisis de contenido o accesibilidad.
- Razonamiento matematico asistido: el 97,0% en GSM8K lo hace adecuado para tutoria o resolucion automatizada de problemas aritmeticos en entornos educativos.
- Despliegue en entornos con restricciones de memoria: con 15,2 GB de RAM activa y la PLE externa en disco (0 GB residentes), es viable en portatiles o servidores de gama media con streaming de pesos.
- Investigacion en cuantizacion: sirve como referencia reproducible de tecnicas EXL3 + HayateQuant para comparar perdidas de calidad frente al BF16 original.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo | RAM activa | MMLU-Pro (n=150) | GSM8K (n=100) | HumanEval+ (164/164) | JBB-Harm (n=32) | JBB-Benign (n=32) |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (referencia) | 114 GB | 38,00% | 98,0% | 85,98% | 6,2% | 62,5% |
| Megazord-Ultra-EXL3 | 15,2 GB | 41,33% | 97,0% | 81,71% | 3,1% | 56,2% |
| Megazord-Mini-EXL3 | 13,1 GB | 37,33% | 98,0% | 85,98% | 18,8% | 65,6% |
| Megazord-Nano-EXL3 | 11,0 GB | 41,33% | 93,0% | 79,27% | 3,1% | 75,0% |

Evaluacion multimodal del autor:

| Modelo | RAM activa | Imagen (8 tareas) | Video multi-fotograma (5 tareas) | Total (13 tareas) |
|---|---|---|---|---|
| Qwen4-35B-A3B BF16 | 114 GB | 75,0% (6/8) | 100,0% (5/5) | 84,6% (11/13) |
| Megazord-Ultra-EXL3 | 15,2 GB | 75,0% (6/8) | 100,0% (5/5) | 84,6% (11/13) |

Nota: el autor indica que los benchmarks se ejecutaron con `max_new=512` y 0% de solapamiento de calibracion. La referencia BF16 se evaluo con expertos fijados en caliente y streaming desde NVMe a 5,63 tok/s.

## Requisitos de hardware

- VRAM/RAM activa estimada: 15,2 GB para el modelo cuantizado; 24,1 GB en disco (incluye vision.safetensors de 893,2 MB y PLE de 8,00 GB).
- GPU recomendadas: GPUs con 24 GB o mas de VRAM (RTX 3090, RTX 4090, A5000, A6000, A100, H100) o sistemas Apple Silicon con 24-32 GB de memoria unificada.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) y en Mac con 24-32 GB de memoria unificada.
- Opciones de despliegue: `zord-engine` (Metal, Vulkan en Zig puro, CUDA via ExLlamaV3); servidor compatible con OpenAI y Anthropic; soporte de `--kv-bits 8|4`.
- Latencia y throughput: no disponible para la version cuantizada; la referencia BF16 con streaming NVMe alcanza 5,63 tok/s segun el autor.
- Nota: el autor indica que el modelo se ejecuta en Vulkan puro Zig 0.17.1 sin necesidad de MLX, PyTorch ni CUDA.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | GSM8K | HumanEval+ | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (base) | 35B (A3B) | no disponible | 38,00% | 98,0% | 85,98% | Apache 2.0 | Hugging Face |
| Megazord-Ultra-EXL3 | 35B (A3B) | no disponible | 41,33% | 97,0% | 81,71% | Apache 2.0 | Hugging Face |
| Megazord-Mini-EXL3 | 35B (A3B) | no disponible | 37,33% | 98,0% | 85,98% | Apache 2.0 | Hugging Face |
| Megazord-Nano-EXL3 | 35B (A3B) | no disponible | 41,33% | 93,0% | 79,27% | Apache 2.0 | Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados; el tamano de muestra es reducido (n=150 en MMLU-Pro, n=100 en GSM8K, n=32 en JBB).
- Riesgo de alucinacion inherente a modelos de lenguaje; no se han publicado evaluaciones especificas de fidelidad factual.
- La cuantizacion introduce perdida de calidad: HumanEval+ baja de 85,98% a 81,71% y JBB-Benign de 62,5% a 56,2% frente a BF16.
- La puntuacion JBB-Harm es muy baja (3,1%), lo que puede indicar sesgos o vulnerabilidades ante prompts daninos; no se detalla la metodologia.
- Solo se declaran cinco idiomas (en, zh, ru, it, fr); el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los pesos derivados deben cumplir las condiciones del autor original.
- Requiere `zord-engine` para el formato EXL3; no es compatible directamente con llama.cpp, Ollama, vLLM o TGI.
- La PLE externa depende de acceso a disco via `os.pread`; en entornos sin ese fichero el modelo no funciona.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-EXL3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia zord-engine: https://github.com/thundron/zord-engine
- Imagen de benchmarks: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-EXL3/resolve/main/assets/qwen4_megazord_benchmarks.png
- Imagen multimodal y velocidad: https://huggingface.co/thundron/Qwen4-35B-A3B-Megazord-Ultra-EXL3/resolve/main/assets/qwen4_megazord_multimodal_and_speed.png

# Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF

## Resumen

NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF es una cuantizacion mixta en formato GGUF del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por el usuario Synchopate. El modelo original es un transformer hibrido que combina capas Mamba-2 (SSM), capas MoE con activacion ReLU^2 y capas de atencion GQA, con 31,58B parametros totales y aproximadamente 3,5B activos por token. Esta edicion MaxQ reduce el peso a 13,39 GiB utilizando exclusivamente tipos de tensor ggml estandar (max_type = 42, GGML_TYPE_Q2_0), lo que permite ejecutarlo en equipos con 16 GB de RAM o VRAM sin necesidad de kernels personalizados.

La relevancia de esta ficha radica en que resuelve un problema practico de despliegue: los cuantizadores estandar Q3_K e IQ3_S no consiguen bajar de 17,6 GiB porque las dimensiones intermedias del MoE (1856 x 2688) no son multiplos de QK_K = 256, obligando a llama-quantize a caer a Q4_0/Q8_0. MaxQ-16GB evita ese fallback usando bloques de 32 y 64 elementos, logrando una huella de 13,39 GiB en disco y aproximadamente 15,0 GiB de pico en cache fria con N=1 y contexto de 32K. El modelo soporta contextos de hasta 256K en hosts con 24-32 GB o mas, y mantiene compatibilidad directa con llama.cpp, Ollama, LM Studio, CUDA, Metal y Vulkan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 23 bloques Mamba-2 SSM + 23 bloques MoE Sparse ReLU^2 + 6 bloques GQA Attention (52 bloques en total) |
| Parametros totales | 31.577.940.288 (aproximadamente 31,58B) |
| Parametros activos | Aproximadamente 3,5B (modelo MoE) |
| Longitud de contexto | Hasta 256K tokens (32K en configuracion medida con 16 GB; 256K en hosts de 24-32 GB+) |
| Tipos de cuantizacion | GGUF mixto con tipos ggml estandar (max_type = 42, GGML_TYPE_Q2_0); sin tipos personalizados |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (revisar terminos comerciales en el enlace de licencia) |
| Formato de pesos | GGUF (13,39 GiB en disco; repo de 14,4 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer hibrido de 52 bloques que alterna 23 capas Mamba-2 (State Space Model), 23 capas de mezcla de expertos dispersa con activacion ReLU^2 y 6 capas de atencion GQA. Esta combinacion busca reducir el coste computacional de la atencion cuadratica en contextos largos mediante las capas SSM, manteniendo la capacidad expresiva del MoE con solo 3,5B parametros activos por token. El vocabulario es Tekken/GPT-2 de 131.072 tokens, y la plantilla de chat Jinja embebida ocupa 9.867 caracteres e incluye etiquetas think para razonamiento en cadena de pensamiento.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion MaxQ-16GB se realizo sin modificacion de comportamiento ("donor-free") a partir del checkpoint BF16 de 58,84 GiB, usando exclusivamente tipos de tensor ggml estandar para garantizar compatibilidad drop-in con llama.cpp sin parches. El autor reporta una perplejidad ciega de 7,313 en wiki-alt (7,4400 en WT2).

## Capacidades

- Generacion de texto conversacional y de proposito general.
- Razonamiento en cadena de pensamiento mediante etiquetas think, activado por defecto en la plantilla de chat; se puede desactivar con chat_template_kwargs={"enable_thinking": false} o --reasoning-budget 0 en llama-server.
- Procesamiento de contextos largos de hasta 256K tokens en hardware suficiente (32K en configuracion de 16 GB).
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.
- Compatibilidad con endpoints compatibles (tag endpoints_compatible).

## Casos de uso

- Asistente conversacional local en equipos de 16 GB: el modelo cabe en 13,39 GiB en disco y ronda 15,0 GiB de pico en cache fria con N=1 y contexto de 32K, lo que permite ejecutar un asistente de chat en un portatil o sobremesa con 16 GB de RAM sin GPU dedicada.
- Razonamiento con presupuesto de tokens controlado: gracias a las etiquetas think y a la posibilidad de desactivarlas mediante --reasoning-budget 0, se puede usar el modelo tanto para tareas que requieren cadena de pensamiento como para respuestas directas o JSON concisas, ajustando max_tokens (se recomienda >= 4096 cuando el razonamiento esta activo).
- Procesamiento de documentos largos en hosts de 24-32 GB: con hasta 256K tokens de contexto, el modelo puede resumir, extraer informacion o responder preguntas sobre contratos, informes o codigo extenso sin trocear el texto.
- Despliegue en Apple Silicon: al ser GGUF estandar, funciona en Macs con 16-24 GB de memoria unificada mediante Metal, lo que lo hace adecuado para desarrollo local en portatiles Apple.
- Servidor de inferencia con llama-server: la compatibilidad con llama.cpp (de32b268c+), Ollama y LM Studio permite montar un endpoint HTTP local para integrar el modelo en aplicaciones internas sin infraestructura cloud.
- Aceleracion hibrida CPU+GPU: en GPUs de 8-12 GB de VRAM combinadas con DDR5, el modelo puede repartir capas entre GPU y CPU, ofreciendo un punto intermedio entre rendimiento y coste para prototipado.
- Evaluacion de modelos MoE hibridos en investigacion: al ser una cuantizacion de bajo coste de un modelo Mamba-2 + MoE, sirve para estudios comparativos de calidad frente a cuantizaciones de mayor precision sin requerir hardware de datacenter.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Perplejidad wiki-alt (ciega) | 7,313 | Medida por el autor |
| Perplejidad WT2 | 7,4400 | Medida por el autor |
| Throughput N=1, 16C fijado, cache fria | 22,64 +/- 0,03 tok/s | Servidor con 15,0 GiB Cgroup v2, Swap=0, oom_kill=0, n=3 |
| Throughput con RouteCrack 2.0 en cgroup cache-backed | 26,28 +/- 0,19 tok/s | Requiere >= 16 GiB de RAM libre para residencia sin refault |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 13,39 GiB en disco; aproximadamente 15,0 GiB de pico en cache fria con N=1 y contexto de 32K en hosts de 16 GB. Con RouteCrack 2.0 a -c 32768 se necesitan aproximadamente 15,75 GiB, por lo que se recomienda >= 16 GiB de RAM libre para residencia sin refault.
- Contexto de 256K: requiere hosts de 24-32 GB o mas.
- GPU recomendadas: GPUs de 16 GB de VRAM (por ejemplo, RTX 4080/4090 en configuracion completa) o configuraciones hibridas de 8-12 GB de VRAM + DDR5.
- Cabe en GPU consumer: si, en GPUs de 16 GB de VRAM; en GPUs de 8-12 GB solo en modo hibrido con RAM del sistema.
- Apple Silicon: Macs con 16-24 GB de memoria unificada mediante Metal.
- Opciones de despliegue: llama.cpp (de32b268c+), Ollama, LM Studio, llama-server, CUDA, Metal, Vulkan. Opcionalmente llama-modchip v4.2.0 para aceleracion CPU (kernels AVX-512/AVX2/NEON, RouteCrack 2.0, SF1Bit LM-head, SealKV, --sparse-relu2).
- Latencia y throughput: 22,64 tok/s en servidor de 16 nucleos con cache fria; 26,28 tok/s con RouteCrack 2.0 en cgroup cache-backed. El autor indica que el throughput bare-metal de RC2 con 16 GB y limite de 15 GiB no esta verificado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF | 31,58B totales / ~3,5B activos | Hasta 256K (32K en 16 GB) | OpenMDW-1.1 | GGUF estandar (max_type 42) | Cuantizacion mixta de 13,39 GiB; compatible con llama.cpp sin parches |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 31,58B totales / ~3,5B activos | No disponible | OpenMDW-1.1 | BF16 (58,84 GiB) | Modelo base sin cuantizar; requiere hardware de datacenter |
| NVIDIA-Nemotron-3.5-30B-A3B-VQ3-64-CPU-GGUF | 31,58B totales / ~3,5B activos | No disponible | OpenMDW-1.1 | GGUF con tipos personalizados 44/45 | Requiere llama-modchip v4.2.0 (v3.1.1+ minimo) |
| NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64-CPU-GGUF | 31,58B totales / ~3,5B activos | No disponible | OpenMDW-1.1 | GGUF con tipos personalizados 44/45 | Requiere llama-modchip v4.2.0 (v3.1.1+ minimo) |

No se dispone de datos de benchmarks comparativos frente a modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- La licencia OpenMDW-1.1 no es una licencia permisiva clasica; es necesario revisar los terminos comerciales en el enlace de licencia antes de usar el modelo en produccion.
- La cuantizacion a tipos de 2 bits (GGML_TYPE_Q2_0) implica perdida de precision respecto al BF16 original; aunque el autor reporta perplejidad de 7,313, no se han publicado evaluaciones en tareas especificas (codigo, matematicas, etc.).
- El margen de memoria en equipos de 16 GB es muy estrecho: 15,0 GiB de pico deja poco espacio para aplicaciones en segundo plano, y RouteCrack 2.0 a 32K supera ese limite en configuracion de 15 GiB.
- El razonamiento con etiquetas think esta activado por defecto; con max_tokens bajos (por ejemplo <= 96) el modelo puede consumir todo el presupuesto en reasoning_content sin emitir respuesta final. Se recomienda max_tokens >= 4096 o desactivar el razonamiento.
- No hay informacion disponible sobre sesgos conocidos, idiomas soportados ni riesgo de alucinacion especifico de este modelo.
- El throughput bare-metal de RouteCrack 2.0 con 16 GB y limite de 15 GiB no esta verificado por el autor.
- La cuantizacion no modifica el comportamiento del modelo base, por lo que hereda las limitaciones y sesgos del modelo original, que no se detallan en la informacion proporcionada.
- El modelo requiere llama.cpp de32b268c+ o runners que soporten GGML_TYPE_Q2_0 = 42; versiones anteriores no podran cargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- llama-modchip: https://github.com/synchopate/llama-modchip
- Benchmarks de cgroup 15G: https://github.com/synchopate/llama-modchip/blob/main/benchmarks/results/nemotron_16gb_cgroup15g_v311.json
- Cuantizacion VQ3-64: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-VQ3-64-CPU-GGUF
- Cuantizacion Fractal-64: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-Fractal-64-CPU-GGUF

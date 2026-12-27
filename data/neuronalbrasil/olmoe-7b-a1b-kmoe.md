# neuronalbrasil/OLMoE-7b-a1b-kmoe

## Resumen

OLMoE-7b-a1b-kmoe es una distribucion en formato `.kzm` (Kaz Model) de allenai/OLMoE-1B-7B-0924-Instruct, un modelo de mezcla de expertos (MoE) disperso de 6,9B parametros totales con unos 1,3B parametros activos por token. La version la publica el usuario neuronalbrasil y esta empaquetada y cuantizada de forma nativa para el motor `kaz_ai` y el entorno Architect-Agentic del ecosistema del lenguaje Kaz.

El modelo resuelve el problema de ejecutar un MoE de casi 7B parametros en hardware de consumo sin CUDA, ROCm ni Python, mediante una pila de inferencia basada en Vulkan 1.1 (NVIDIA, AMD, Intel) y CPU AVX2/FMA/F16C, con offload hibrido automatico de capas entre VRAM y RAM. El repositorio ofrece cuatro perfiles de cuantizacion (BF16/F16, KZQ4, KZQ37 y KZQ4S) para ajustar el consumo de memoria entre 4 y 6 GB de VRAM.

Su relevancia radica en la combinacion de licencia Apache-2.0, arquitectura MoE con coste de decodificacion bajo, soporte de inferencia local en un binario de 1,1 MB y utilidades de ajuste fino LoRA/QLoRA sin dependencias de Python. El tamano del repositorio es de 24,2 GB y la model card reporta solo 10 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) disperso, 16 capas, 64 expertos, top-8 activos |
| Parametros totales | 6,9B |
| Parametros activos | ~1,3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16/F16 (16-bit), KZQ4 (4-bit), KZQ37 (~3,7 bpw), KZQ4S (3,5 bpw) |
| Idiomas soportados | ingles (en), portugues (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.kzm` (Kaz Model) nativo, acompanado de `tokenizer.json` (BPE de Hugging Face) |

## Arquitectura y entrenamiento

La arquitectura subyacente es OLMoE, un transformer de mezcla de expertos con 16 capas, 64 expertos por capa y enrutamiento top-8, lo que da 6,9B parametros totales pero solo ~1,3B activos por token. Esta dispersion reduce el coste computacional de decodificacion frente a un modelo denso equivalente, aunque requiere mantener en memoria todos los parametros de todos los expertos. La version base es la variante Instruct de allenai (OLMoE-1B-7B-0924-Instruct), por lo que incorpora ajuste de instrucciones sobre el modelo preentrenado.

En esta release no se ha reentrenado el modelo: se han empaquetado y cuantizado los pesos originales en el formato `.kzm` para el motor `kaz_ai`, con perfiles de cuantizacion que incluyen `imatrix` para re-cuantizacion personalizada. La model card menciona la posibilidad de exportar adaptadores PEFT estandar (`adapter_model.safetensors` y `adapter_config.json`) tras un ajuste LoRA/QLoRA nativo, aunque no se detallan en la informacion disponible los datos de entrenamiento originales de OLMoE (numero de tokens, composicion del dataset ni si hubo RLHF o DPO).

La innovacion destacable en esta distribucion es la pila de ejecucion: un runtime de 1,1 MB en binario unico que usa Vulkan 1.1 para computo en GPU, AVX2/FMA/F16C en CPU y offload hibrido de capas entre VRAM y RAM, sin necesidad de llama.cpp, CUDA, ROCm ni Python. La model card reporta paridad determinista en decodificacion greedy (temperatura 0,0) entre ejecucion full-GPU, hibrida y solo CPU.

## Capacidades

- Generacion de texto y conversacion multichorro (pipeline `text-generation`, `conversational`).
- Razonamiento y respuesta a instrucciones heredados de OLMoE-1B-7B-0924-Instruct.
- Soporte multilingue para ingles y portugues.
- Integracion con servidor compatible con OpenAI (`/v1/chat/completions` con streaming SSE) para conectar SDKs de OpenAI o `curl`.
- Ajuste fino LoRA/QLoRA nativo sin Python ni PyTorch, con exportacion de adaptadores PEFT.
- Ejecucion en modo chat interactivo por terminal (`kaz_ai chat`).
- Despliegue hibrido con control manual del reparto VRAM/CPU mediante variables de entorno (`KAZ_GPU_LAYERS`, `KAZ_VRAM_MB`).
- Entorno grafico Architect-Agentic con chat SSE, sliders de VRAM/GPU, RAG local, busqueda web y adjuntos de documentos e imagenes (segun la model card).
- Soporte de aceleracion en GPU via Vulkan 1.1 (NVIDIA, AMD, Intel) y CPU x86-64 con AVX2.
- Capacidad MoE con enrutamiento top-8 que activa 8 de 64 expertos por token.

No se documenta soporte explicito de tool calling/function calling, vision, audio ni modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Chat local en hardware modesto: el perfil KZQ4S (3,5 bpw) deja el modelo en unos 3,3 GB de VRAM y permite ejecutar un chat interactivo en una GTX 1660 de 6 GB a ~194-208 tok/s de decodificacion, adecuado para prototipos y uso personal sin GPU de datacenter.
- Servidor local compatible con OpenAI: `kaz_ai serve` expone `/v1/chat/completions` con streaming SSE, de modo que aplicaciones existentes que usen el SDK de OpenAI pueden apuntar a `127.0.0.1:8080` sin cambiar codigo.
- Asistentes de oficina y entornos con restricciones de CUDA/ROCm: el runtime no requiere drivers propietarios ni Python, lo que simplifica el despliegue en equipos corporativos con politicas estrictas de software.
- Fine-tuning ligero con LoRA en portatiles o estaciones sin GPU NVIDIA: `kaz_ai lora-train` entrena adaptadores sobre los pesos congelados `.kzm` y exporta PEFT para reutilizacion en otros frameworks.
- Prototipado de agentes con RAG local: el entorno Architect-Agentic incorpora RAG local, busqueda web y adjuntos, util para construir asistentes de consulta sobre documentacion sin salir de la maquina.
- Investigacion y evaluacion de tecnicas MoE: al ser un MoE de 6,9B con 1,3B activos y licencia Apache-2.0, sirve como referencia reproducible para estudiar enrutamiento, cuantizacion KZQ y offload hibrido VRAM/RAM.
- Aplicaciones en portugues: al declarar soporte para `pt` ademas de `en`, encaja en flujos de generacion de contenido y atencion al cliente en portugues con despliegue local.

## Benchmarks y rendimiento

La model card reporta mediciones de inferencia en una NVIDIA GeForce GTX 1660 (6 GB VRAM) con CPU x86-64 AVX2, usando `olmoe-1b-7b-kzq4s.kzm` (16 capas, 64 expertos, top-8):

| Modo | Configuracion | Capas GPU / CPU | VRAM | Prefill (tok/s) | Decode (tok/s) |
|---|---|---|---|---|---|
| Vulkan full-GPU (GEMM por lotes) | `KAZ_GPU=1` | 16 / 0 + head en GPU | ~3,3 GB | 365,0 | ~194-208 |
| Vulkan hibrido (12/16) | `KAZ_GPU_LAYERS=12` | 12 / 4 + head en CPU | ~2,4 GB | 44,7 | 36,5 |
| Vulkan hibrido (limite 1,2 GB) | `KAZ_VRAM_MB=1200` | 6 / 10 + head en CPU | ~1,2 GB | 18,2 | 15,3 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos reportados son exclusivamente de throughput y uso de VRAM en el motor `kaz_ai` v1.8.0-stable, con 0 errores de validacion Vulkan.

## Requisitos de hardware

- VRAM de referencia con el perfil recomendado KZQ4S (3,5 bpw): ~3,3 GB en modo full-GPU, ~2,4 GB en hibrido 12/16 y ~1,2 GB con limite `KAZ_VRAM_MB=1200`.
- Perfiles alternativos: KZQ4 (4-bit) pensado para GPUs de 6 GB; KZQ37 (~3,7 bpw) como punto intermedio; KZQ16 (BF16/F16) como referencia de precision completa y base para LoRA (consumo de VRAM no disponible).
- GPU recomendada segun la model card: cualquier GPU con soporte Vulkan 1.1 (NVIDIA, AMD, Intel); la medicion empirica se hizo en una GTX 1660 de 6 GB. GPU de datacenter como A100 o H100 no se mencionan.
- Cabe en GPU de consumo: si, con los perfiles KZQ4S, KZQ37 y KZQ4 en GPUs de 4-6 GB; con offload hibrido puede reducirse a ~1,2 GB de VRAM apoyandose en RAM.
- Opciones de despliegue: `kaz_ai chat` (interactivo), `kaz_ai serve` (servidor compatible OpenAI con SSE), modo CLI, y entorno grafico Architect-Agentic. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: segun la tabla de benchmarks, hasta ~365 tok/s de prefill y ~194-208 tok/s de decode en full-GPU sobre GTX 1660; 44,7/36,5 tok/s en hibrido 12/16; 18,2/15,3 tok/s con limite de 1,2 GB.
- CPU: x86-64 con AVX2, FMA y F16C para los modos solo CPU o hibridos.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OLMoE-7b-a1b-kmoe (esta release) | 6,9B / ~1,3B | no disponible | Apache-2.0 | `.kzm` para `kaz_ai`, repo de 24,2 GB |
| allenai/OLMoE-1B-7B-0924-Instruct | 6,9B / ~1,3B | no disponible | Apache-2.0 | Peso base oficial en Hugging Face |
| Otros MoE de ~7B (p. ej. familias tipo Mistral/Mixtral) | no disponible | no disponible | no disponible | no disponible |

La comparativa queda limitada a la version base oficial de allenai, que comparte arquitectura, parametros y licencia pero se distribuye en formato estandar de Hugging Face en lugar de `.kzm`. No se dispone de datos de benchmarks de calidad para comparar el rendimiento frente a otros MoE de tamano similar, por lo que no se puede establecer una comparativa de rendimiento cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de OLMoE, hereda los sesgos del modelo base.
- Riesgo de alucinacion: no se cuantifica; como modelo de 6,9B con 1,3B activos, la calidad de razonamiento y factualidad es inferior a la de modelos mas grandes, y no se reportan evaluaciones de calidad.
- Contexto: la longitud de contexto no se especifica en la ficha ni en la model card, por lo que debe consultarse la documentacion de OLMoE antes de usarlo con entradas largas.
- Idiomas: solo se declaran ingles y portugues; no hay soporte declarado para castellano ni otros idiomas.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del formato `.kzm` y del motor `kaz_ai` en el repositorio del proyecto.
- Ecosistema: la inferencia depende del runtime `kaz_ai` y del lenguaje Kaz, con instrucciones de instalacion mediante scripts `curl | bash` o `irm | iex`; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Adopcion muy baja: 10 descargas y 0 likes en el momento de la consulta, lo que implica poca validacion de la comunidad y ausencia de benchmarks de calidad independientes.
- Repositorio de 24,2 GB: el almacenamiento necesario para descargar todos los perfiles es considerable y puede no ser adecuado para entornos con cuotas estrictas.
- Paridad determinista declarada solo en modo greedy (temperatura 0,0); no se informa del comportamiento en muestreo con las distintas configuraciones de offload.
- No se documenta soporte explicito de tool calling, vision ni modo de razonamiento, por lo que no deben asumirse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/neuronalbrasil/OLMoE-7b-a1b-kmoe
- Modelo base oficial: https://huggingface.co/allenai/OLMoE-1B-7B-0924-Instruct
- Sitio del proyecto Kaz: https://kazlang.xyz
- Releases de Kaz (v1.8.0-stable): https://github.com/kazlang/kaz/releases/tag/v1.8.0-stable
- Repositorio de Kaz: https://github.com/kazlang/kaz

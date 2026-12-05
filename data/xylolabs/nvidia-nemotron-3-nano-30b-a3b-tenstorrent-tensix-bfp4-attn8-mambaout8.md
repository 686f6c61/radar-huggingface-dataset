# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8

## Resumen
Este repositorio contiene una cuantización de los pesos de nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, un modelo de mezcla de expertos (MoE) híbrido Mamba-Transformer desarrollado por NVIDIA, adaptada por Xylolabs para su ejecución en aceleradores Tenstorrent Tensix (Wormhole, Blackhole). El modelo original resuelve tareas de razonamiento agéntico y generación de texto con una arquitectura que combina capas de atención con capas Mamba-2 y un total de 31.577.940.288 parámetros, de los cuales solo una fracción se activa por token (A3B, aproximadamente 3 mil millones activos).

La relevancia de esta ficha radica en dos frentes: por un lado, documenta el modelo base de NVIDIA y su arquitectura híbrida orientada a eficiencia; por otro, describe una cuantización de bloque en coma flotante (BFP4/BFP8) pensada específicamente para el hardware Tensix, con un tamaño empaquetado de 18,985 GB frente a los 63,16 GB del checkpoint BF16 original. Es, por tanto, un artefacto de despliegue más que un modelo nuevo, y así debe evaluarse.

La cuantización emplea bfloat4_b para las proyecciones de entrada Mamba-2 y para las proyecciones up/down de expertos enrutados y compartidos, bfloat8_b para atención y salida Mamba-2, y bf16/float32 para el resto. La licencia es la NVIDIA Nemotron Open Model License, no una licencia permisiva genérica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Mamba-Transformer (Mamba-2 + atención), transformer con mezcla de expertos |
| Parametros totales | 31.577.940.288 |
| Parametros activos | aproximadamente 3 mil millones (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) para Tensix; referencia Q4_K_M en llama.cpp; BF16 original |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license (código de herramientas bajo Apache-2.0) |
| Formato de pesos | safetensors con metadatos de cuantización propios (quant4.json, model.safetensors.index.json); pensado para ttnn |

## Arquitectura y entrenamiento
El modelo base es una MoE híbrida que intercala capas Mamba-2 (modelos de espacio de estados) con capas de atención, más una capa de mezcla de expertos con expertos enrutados y compartidos. Esta combinación busca reducir el coste de atención en secuencias largas manteniendo capacidad de razonamiento. El informe técnico citado (arXiv:2512.20848) describe el modelo como "Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning". No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; esos datos deben consultarse en el informe de NVIDIA.

La contribución de Xylolabs es la cuantización BFP para Tensix: una cuantización de bloque en coma flotante con escala compartida por bloque, aplicada selectivamente según la sensibilidad de cada matriz. Las matrices Mamba-2 de entrada y las proyecciones up/down de expertos usan bfloat4_b (4 bits por valor más escala de bloque), mientras que atención y salida Mamba-2 se mantienen en bfloat8_b para preservar calidad. El resto de tensores permanece en bf16/float32. La evaluación de la cuantización reporta una divergencia KL media de 0,0543 frente a BF16 sobre 8.188 posiciones de texto inglés y coreano (WikiText-2 test y Wikipedia en coreano), frente a 0,0407 de la referencia Q4_K_M de llama.cpp; el límite autoimpuesto era 1,5 veces la KL de Q4_K_M.

## Capacidades
- Generación de texto y razonamiento multi-paso, orientado explícitamente a flujos agénticos según el informe técnico del modelo base.
- Mezcla de expertos con activación dispersa: solo una fracción de los 31,6 mil millones de parámetros se computa por token.
- Procesamiento de secuencias largas gracias a las capas Mamba-2, aunque la longitud de contexto exacta no está disponible en la información proporcionada.
- Capacidades multilingües declaradas para inglés, español, francés, alemán, japonés e italiano.
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- No se documenta en esta ficha soporte de tool calling, visión, audio ni modo de razonamiento explícito; debe verificarse en la model card del modelo base de NVIDIA.

## Casos de uso
- Despliegue en aceleradores Tenstorrent: el caso principal de este repositorio es ejecutar el modelo en NPUs Wormhole o Blackhole usando ttnn, con pesos ya empaquetados en bfloat4_b/bfloat8_b y scripts de verificación (`pack_tensix.py`, `verify_grid.py`) para validar el round-trip de las matrices.
- Inferencia de texto en servidores con presupuesto de memoria ajustado: los 18,985 GB empaquetados frente a 63,16 GB en BF16 permiten alojar el modelo en un único dispositivo Tensix con DRAM limitada, manteniendo una KL media de 0,0543.
- Razonamiento agéntico y automatización de tareas: el modelo base está diseñado para razonamiento multi-paso, por lo que encaja en pipelines de agentes que encadenan llamadas y requieren contexto conversacional.
- Generación de texto multilingüe: con soporte declarado para seis idiomas, puede emplearse en sistemas de atención al cliente o generación de contenido en español, francés, alemán, italiano, japonés e inglés.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de BFP4/BFP8 frente a Q4_K_M y BF16 en cargas de texto reales.
- Investigación en hardware alternativo: permite estudiar el comportamiento de MoE híbridas Mamba-Transformer en aceleradores no GPU, comparando latencia y fidelidad numérica con implementaciones CUDA.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato de calidad publicado es la divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4/ (BFP4 + BFP8 selectivo) | 18,985 | 0,0543 |
| Q4_K_M (llama.cpp) | 24,515 | 0,0407 |
| BF16 (original) | 63,16 | 0 |

La KL se midió sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano.

## Requisitos de hardware
- VRAM/DRAM estimada: 18,985 GB para los pesos empaquetados en bfp4/; el checkpoint BF16 completo ocupa 63,16 GB y la referencia Q4_K_M 24,515 GB.
- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal/ttnn.
- Para el quickstart en Transformers se requiere CUDA, Transformers 4.57.6 (no Transformers 5) y mamba-ssm 2.3.2.post1; es decir, el camino de referencia en GPU necesita una GPU NVIDIA con memoria suficiente para el checkpoint BF16 o para una cuantización alternativa.
- No se documenta en la información disponible el comportamiento en GPU de consumo (RTX 4090, etc.) para esta cuantización concreta; el formato bfloat4_b/bfloat8_b es específico de Tensix y no es directamente cargable por llama.cpp.
- Opciones de despliegue: ttnn sobre Tensix; Transformers con `trust_remote_code=True` para el checkpoint; llama.cpp solo para la referencia Q4_K_M del modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/licencia | Notas |
|---|---|---|---|---|
| Este repositorio (Nemotron-3-Nano-30B-A3B BFP4 Tensix) | 31,6 B totales, ~3 B activos | no disponible | safetensors BFP4/BFP8, NVIDIA Open Model License | Optimizado para Tensix; KL 0,0543 |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 31,6 B totales, ~3 B activos | no disponible | safetensors BF16, NVIDIA Open Model License | Referencia de calidad; 63,16 GB |
| Nemotron-3-Nano-30B-A3B Q4_K_M (llama.cpp) | 31,6 B totales, ~3 B activos | no disponible | GGUF, NVIDIA Open Model License | 24,515 GB; KL 0,0407; orientado a CPU/GPU |

No se dispone de datos de benchmarks de tareas para comparar con otras familias (por ejemplo, Qwen o Llama) en la información proporcionada.

## Limitaciones y advertencias
- La cuantización BFP4 introduce una pérdida de calidad medible: KL media de 0,0543 frente a BF16, superior a la de Q4_K_M (0,0407). Aunque está dentro del límite autoimpuesto, no es una copia sin pérdida.
- La evaluación de KL se limita a 8.188 posiciones de inglés y coreano; no cubre los seis idiomas declarados ni tareas de razonamiento o código, por lo que la degradación en esos dominios es desconocida.
- El formato bfloat4_b/bfloat8_b es específico de Tenstorrent Tensix; no es portable a llama.cpp, vLLM ni GPUs convencionales sin reconversión.
- El quickstart exige `trust_remote_code=True` y el checkpoint incluye código de modelo de NVIDIA; debe revisarse antes de habilitarlo en producción.
- Dependencia de versiones concretas: Transformers 4.57.6 (no la 5) y mamba-ssm 2.3.2.post1.
- Licencia NVIDIA Nemotron Open Model License: no es una licencia permisiva estándar; deben revisarse las condiciones para uso comercial y redistribución antes de desplegar.
- No se documentan sesgos conocidos, tasas de alucinación ni longitud de contexto en la información disponible; consúltense en la model card del modelo base.
- El repositorio tiene 161 descargas y 0 likes en el momento de la consulta, lo que indica adopción muy temprana y poca validación comunitaria.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Informe técnico (arXiv): https://arxiv.org/abs/2512.20848
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com

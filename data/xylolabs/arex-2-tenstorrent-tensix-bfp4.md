# Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4

## Resumen

AREX-2-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo multimodal BAAI/AREX-2, desarrollada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix. AREX-2 es a su vez un ajuste fino orientado a agentes del modelo Qwen/Qwen3.8-27B, realizado por el Beijing Academy of Artificial Intelligence (BAAI), con un total de 27.356.728.560 parámetros. El pipeline declarado es image-text-to-text, por lo que el modelo base conserva capacidades de entrada de imagen y texto.

La relevancia de esta ficha radica en que el artefacto publicado no es un modelo nuevo, sino una conversión de pesos a formatos de coma flotante por bloques (block floating point) propios del hardware Tensix: bfloat4_b y bfloat8_b. El repositorio incluye dos carpetas, `bfp4/` y `bfp8/`, con distintos niveles de compresión y de degradación medida frente a BF16 en términos de divergencia KL. Esto lo convierte en un recurso de interés para quien quiera desplegar un modelo de 27B en NPUs de Tenstorrent con requisitos de memoria reducidos.

La licencia es Apache 2.0, heredada del modelo base, y el formato de pesos es safetensors con metadatos de cuantización propios (archivos `quant4.json` e índices de safetensors). No se proporcionan datos sobre idiomas soportados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.8-27B, ajuste fino de agentes BAAI/AREX-2); incluye módulos de atención, DeltaNet y MLP |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4), bfloat8_b (BFP8), BF16, Q4_K_M (llama.cpp) |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos de cuantización Tensix: `quant4.json`, `model.safetensors.index.json`); también disponible Q4_K_M para llama.cpp |

## Arquitectura y entrenamiento

El modelo base AREX-2 se describe en el paper citado como un ajuste fino orientado a agentes auto-mejorables mediante tareas reflexivas de horizonte largo ("Advancing Self-Improving Agents through Long-Horizon Reflective Tasks", arXiv:2609.38288). Parte de Qwen/Qwen3.8-27B, un transformer de 27B parámetros, y la model card menciona explícitamente módulos de atención, DeltaNet y MLP como las capas cuantizadas, lo que sugiere una arquitectura híbrida con componentes de atención lineal tipo DeltaNet junto a atención estándar. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La contribución técnica de esta publicación es la cuantización a formatos block floating point para Tensix. En `bfp4/` se cuantizan atención, DeltaNet y MLP a bfloat4_b, la LM head a bfloat8_b y el resto se mantiene en bf16, con un tamaño empaquetado de 17,596 GB y una divergencia KL media frente a BF16 de 0,03640. En `bfp8/` se cuantizan atención, DeltaNet y MLP a bfloat8_b, con 30,963 GB y KL de 0,00082. La KL se mide sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat. A modo de referencia, Q4_K_M para llama.cpp ocupa 16,547 GB con KL de 0,02480, y BF16 ocupa 53,79 GB.

## Capacidades

- Generación de texto y razonamiento, heredados de Qwen3.8-27B y del ajuste fino de agentes de AREX-2.
- Entrada de imagen y texto (pipeline image-text-to-text), según el pipeline declarado.
- Capacidades de agente y razonamiento multi-paso, dado que AREX-2 se entrena específicamente para tareas reflexivas de horizonte largo.
- Ejecución sobre NPUs Tenstorrent Tensix mediante ttnn, con empaquetado de matrices a bfloat4_b y bfloat8_b.
- Compatibilidad con transformers para inferencia en GPU (carga en bfloat16 con `AutoModelForCausalLM`).
- Compatibilidad con llama.cpp a través de la variante Q4_K_M.
- Soporte multilingüe: no disponible en detalle; la evaluación KL incluye inglés y coreano.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en NPUs Tenstorrent: el modelo está empaquetado específicamente para Tensix con ttnn, de modo que se puede ejecutar en hardware Tenstorrent usando el demo `models/demos/qwen38_27b_qb2/demo/text_demo.py` de tt-metal v0.81.1, con la configuración de precisión `baseline`.
- Inferencia con memoria reducida en GPU: la carpeta `bfp4/` ocupa 17,6 GB empaquetados, lo que permite cargar el modelo en GPUs de 24 GB o en configuraciones multi-GPU con `device_map="auto"` y menor huella que BF16 (53,79 GB).
- Experimentación con cuantización block floating point: los scripts `pack_tensix.py` y `verify_grid.py` permiten empaquetar y verificar matrices, útiles para investigación sobre el impacto de BFP4/BFP8 en la calidad.
- Agentes autónomos de horizonte largo: el ajuste fino de AREX-2 está orientado a tareas reflexivas multi-paso, adecuado para pipelines de agentes que requieran planificación y revisión iterativa.
- Procesamiento de documentos con imagen y texto: al declarar pipeline image-text-to-text, puede emplearse en tareas de comprensión de capturas, diagramas o documentos escaneados combinados con instrucciones textuales.
- Evaluación comparativa de precisión: la métrica KL publicada permite comparar la degradación de BFP4, BFP8 y Q4_K_M frente a BF16 en inglés y coreano, útil para decidir el formato según tolerancia a error.
- Prototipado con llama.cpp: la variante Q4_K_M (16,547 GB) permite ejecutar el modelo en entornos de CPU/GPU con llama.cpp sin depender de ttnn.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta divergencia KL frente a BF16:

| Formato | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|
| bfp4 | 17,596 | 0,03640 |
| bfp8 | 30,963 | 0,00082 |
| Q4_K_M (llama.cpp) | 16,547 | 0,02480 |
| BF16 | 53,79 | 0 |

La KL se calcula sobre 16.240 posiciones de WikiText-2 test y Wikipedia en coreano, en texto plano y con plantilla de chat.

## Requisitos de hardware

- VRAM estimada: BF16 requiere aproximadamente 53,79 GB; bfp8 unos 30,96 GB; bfp4 unos 17,6 GB; Q4_K_M unos 16,55 GB. Estas cifras son tamaños empaquetados y no incluyen overhead de activaciones ni de caché KV.
- GPU recomendadas: para BF16, A100 80 GB o H100; para bfp4 y Q4_K_M, GPUs de 24 GB como RTX 4090 o A6000 podrían alojar los pesos, aunque el overhead adicional debe validarse.
- Cabe en GPU consumer: bfp4 y Q4_K_M son los candidatos más plausibles en GPUs de 24 GB; bfp8 y BF16 no caben en consumer de forma holgada.
- Opciones de despliegue: transformers (carga en bfloat16), ttnn sobre Tenstorrent Tensix con tt-metal v0.81.1, llama.cpp mediante Q4_K_M.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AREX-2-Tenstorrent-Tensix-BFP4 (este) | 27,36B | no disponible | BFP4, BFP8, BF16, Q4_K_M | Apache 2.0 | Hugging Face, 198 descargas |
| BAAI/AREX-2 (base) | 27,36B | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (origen) | 27B | no disponible | BF16 y otras | no disponible | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,03640 frente a BF16, superior a la de Q4_K_M (0,02480) y muy superior a BFP8 (0,00082); puede degradar la calidad en tareas sensibles.
- La evaluación de la cuantización solo cubre inglés y coreano; el comportamiento en castellano no está verificado.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto en la información disponible.
- El modelo está empaquetado para Tensix y requiere tt-metal v0.81.1 y ttnn para su ejecución nativa en NPU; fuera de ese stack debe usarse la ruta transformers o llama.cpp.
- El repositorio ocupa 106 GB en total al incluir varias carpetas de formatos; conviene descargar solo la carpeta necesaria con `--include`.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE` con los cambios y la atribución correspondiente.
- No se dispone de información sobre tool calling, modo thinking ni longitud de contexto, lo que limita la planificación de despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2609.38288
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com

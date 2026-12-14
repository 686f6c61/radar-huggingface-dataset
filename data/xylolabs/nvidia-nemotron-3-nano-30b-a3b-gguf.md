# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por NVIDIA, distribuido en formato GGUF cuantizado por Xylolabs para su uso con llama.cpp. El modelo cuenta con 31.577.940.288 parametros totales (aproximadamente 31,6 mil millones) y, segun la nomenclatura "A3B", activa alrededor de 3 mil millones de parametros por token, lo que lo hace especialmente adecuado para inferencia eficiente en hardware de consumo. La arquitectura combina capas de atencion con Mamba2, segun indican las etiquetas del repositorio.

Esta ficha se centra en la version cuantizada Q4_K_M publicada por Xylolabs, que reduce el peso de los pesos originales en BF16 a 22,422 GB, manteniendo el tokenizador y la plantilla de chat originales. El repositorio incluye ademas un fichero de matriz de importancia (imatrix.gguf) para mejorar la calidad de la cuantizacion. El modelo esta orientado a generacion de texto conversacional y soporta los idiomas ingles y coreano segun los metadatos del Hub.

La relevancia actual de esta publicacion radica en que permite ejecutar un modelo MoE de 30B con activacion de 3B en GPUs de consumo como la RTX 4090 o la RTX 3090, con una ventana de contexto de hasta 32K tokens, algo impensable para un modelo denso de ese tamano. La licencia es la NVIDIA Nemotron Open Model License, que es distinta de las licencias open source tradicionales y debe revisarse antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) e integracion de Mamba2 (segun etiquetas del repositorio) |
| Parametros totales | 31.577.940.288 (aproximadamente 31,6B) |
| Parametros activos | Aproximadamente 3B (indicado por el sufijo "A3B" del nombre; no se detalla el numero exacto en la informacion disponible) |
| Longitud de contexto | 32K tokens (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | Q4_K_M (unico fichero de pesos publicado); incluye imatrix.gguf para cuantizacion con matriz de importancia |
| Idiomas soportados | Ingles (en) y coreano (ko) |
| Licencia | NVIDIA Nemotron Open Model License (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (llama.cpp); el modelo base esta en BF16 safetensors |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo emplea una arquitectura de mezcla de expertos (MoE) con componentes de Mamba2, aunque no se detalla la proporcion exacta de capas de atencion frente a capas de estado espacio (SSM) ni el numero de expertos por capa. El sufijo "A3B" sugiere que se activan aproximadamente 3 mil millones de parametros por token, lo que reduce el coste computacional de la inferencia en comparacion con un modelo denso de 30B.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card del modelo base enlaza a colecciones de datasets de pre-entrenamiento y post-entrenamiento de NVIDIA, y a dos articulos en arXiv (2512.20848 y 2512.20856), pero no se incluyen sus contenidos. La cuantizacion Q4_K_M publicada por Xylolabs reporta una divergencia KL media de 0,0103575 (dos textos) y un acuerdo top-1 del 95,363% en datos retenidos respecto a los pesos BF16, lo que indica una perdida de calidad muy contenida.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat original incluida en el GGUF.
- Razonamiento y respuesta a instrucciones en ingles y coreano.
- Ejecucion local mediante llama.cpp con soporte de la flag `--jinja` para plantillas de chat.
- Capacidad de descarga parcial de expertos a CPU (`--n-cpu-moe`) para ajustar el modelo a VRAM limitada.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido (thinking mode); deben verificarse en la model card del modelo base.
- No se detallan capacidades de agentes o razonamiento multi-paso en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en estacion de trabajo: con 22,4 GB en Q4_K_M, el modelo cabe en una RTX 4090 o RTX 3090 de 24 GB y permite mantener conversaciones multi-turno con hasta 32K tokens de contexto sin depender de la nube.
- Despliegue en servidor con llama-server: la model card documenta el uso de `llama-server` con `--n-cpu-moe 52` para descargar expertos a CPU, lo que permite servir el modelo en equipos con menos VRAM que la necesaria para cargarlo completo en GPU.
- Procesamiento de documentos largos en ingles o coreano: la ventana de 32K tokens permite resumir o extraer informacion de contratos, informes o articulos sin truncar el contenido.
- Generacion de texto en aplicaciones de escritorio o integradas: al ser un GGUF compatible con llama.cpp, puede integrarse en herramientas de escritorio, plugins de editores o asistentes locales sin infraestructura de servidor.
- Prototipado e investigacion en entornos con una sola GPU: investigadores que necesiten evaluar un MoE de 30B con activacion de 3B pueden hacerlo en una H100 de 80 GB o en configuraciones de 2 x 24 GB, segun la tabla de hardware de la model card.
- Traduccion y generacion bilingue ingles-coreano: el modelo declara soporte para ambos idiomas, lo que lo hace util para tareas de traduccion o atencion al cliente en esos mercados, siempre que se valide la calidad real.
- Fine-tuning o experimentacion sobre la version BF16: el repositorio enlaza al modelo base en BF16, que puede servir como punto de partida para ajuste fino antes de cuantizar de nuevo.

## Benchmarks y rendimiento

La model card de la cuantizacion incluye datos de calidad de cuantizacion frente a los pesos BF16, pero no resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Xylolabs Q4_K_M |
|---|---|
| Tamano | 22,422 GB |
| WikiText-2 KL | 0,009271 |
| WikiText-2 top-1 | 95,534% |
| Held-out KL | 0,011444 |
| Held-out top-1 | 95,363% |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22,4 GB para el fichero Q4_K_M completo; con descarga de expertos a CPU (`--n-cpu-moe 52`) puede ejecutarse en GPUs de 24 GB con contexto de 32K.
- GPU recomendadas segun la model card: RTX 4090 / RTX 3090 (24 GB, con offload), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090, con contexto de 32K y posible offload de expertos.
- Equipos con memoria unificada: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB).
- Opciones de despliegue: llama.cpp (version cd959ba o posterior), `llama-cli` y `llama-server`; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables de la misma categoria (MoE de aproximadamente 30B con activacion de aproximadamente 3B), por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B (Q4_K_M, Xylolabs) | 31,6B | aprox. 3B | 32K | NVIDIA Nemotron Open Model License | GGUF |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia NVIDIA Nemotron Open Model License no es una licencia open source estandar; es imprescindible revisar sus terminos antes de cualquier uso comercial o redistribucion.
- El modelo solo declara soporte para ingles y coreano; el rendimiento en castellano no esta garantizado y debe evaluarse empiricamente.
- La cuantizacion Q4_K_M introduce una divergencia respecto a BF16 (KL de 0,011444 en datos retenidos, top-1 del 95,363%), aceptable para la mayoria de usos pero no despreciable en tareas de alta precision.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion proporcionada; deben asumirse los riesgos habituales de los modelos de lenguaje.
- La model card no documenta capacidades de tool calling, agentes ni vision; no deben asumirse en produccion sin validacion previa.
- El contexto maximo documentado es de 32K tokens; superarlo puede degradar la calidad o provocar errores.
- La version cuantizada depende de una version concreta de llama.cpp (cd959ba o posterior); versiones anteriores pueden no cargar correctamente el modelo o la plantilla de chat.
- El repositorio tiene 0 likes y unas 1.623 descargas en el momento de la consulta, lo que indica una adopcion limitada y poca validacion comunitaria.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-GGUF
- Modelo base en BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Model card del modelo base (version concreta): https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16/blob/bf77c3174f68ad409e1c2aa60daeb46e32d1c606/README.md
- Articulo arXiv 2512.20848: https://arxiv.org/abs/2512.20848
- Articulo arXiv 2512.20856: https://arxiv.org/abs/2512.20856
- Pagina de desarrollador de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Demo en NVIDIA Build: https://build.nvidia.com/nvidia/nemotron-3-nano-30b-a3b
- Coleccion de datasets de pre-entrenamiento: https://huggingface.co/collections/nvidia/nemotron-pre-training-datasets
- Coleccion de datasets de post-entrenamiento: https://huggingface.co/collections/nvidia/nemotron-post-training-v3
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Repositorio de llama.cpp (version cd959ba): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq

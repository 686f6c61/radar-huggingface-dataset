# Xylolabs/AREX-2-Tensix-BFP4

## Resumen

AREX-2-Tensix-BFP4 es una distribución cuantizada del modelo multimodal BAAI/AREX-2, un ajuste fino orientado a agentes que el Beijing Academy of Artificial Intelligence (BAAI) construyó sobre Qwen/Qwen3.8-27B. La publica Xylolabs con el objetivo de ejecutar el modelo en las NPU Tensix de Tenstorrent, un acelerador alternativo a las GPU convencionales. El modelo base resuelve tareas de razonamiento de largo horizonte y de agente (tareas reflexivas multi-paso), y esta variante traslada esas capacidades al ecosistema tt-metal/ttnn mediante cuantización en bloque de coma flotante (block floating point, BFP).

El repositorio contiene dos formatos en carpetas separadas: `bfp4/`, que cuantiza atención, DeltaNet y MLP a bfloat4_b y deja el resto en bf16, y `bfp8/`, con esos mismos módulos en bfloat8_b. El modelo tiene 27.356.728.560 parámetros (unos 27,36 mil millones) según los pesos en safetensors, y el repo completo ocupa 106 GB, aunque cada carpeta empaquetada pesa bastante menos (17,6 GB la BFP4 y 31,0 GB la BFP8).

La relevancia actual está en que demuestra que un modelo de ~27B con arquitectura híbrida (atención más DeltaNet) puede cuantizarse a 4 bits en bloque y ejecutarse en hardware Tensix con una degradación de calidad medida y acotada (KL medio de 0,03640 frente a BF16 en BFP4). Es, por tanto, una pieza útil para quien evalúe despliegues en NPU de Tenstorrent y no solo en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y capas DeltaNet (heredada de Qwen3.8-27B) |
| Parametros totales | 27.356.728.560 (~27,36 B) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) en atención, DeltaNet y MLP; LM head en bfloat8_b; resto en bf16. También existe referencia Q4_K_M en llama.cpp |
| Idiomas soportados | No disponible (la evaluación KL usa inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos `quant4.json` / índice de shards para Tensix) |

## Arquitectura y entrenamiento

El modelo base AREX-2 parte de Qwen3.8-27B y lo afina el BAAI para tareas de agente de largo horizonte con reflexión, según el paper "AREX-2: Advancing Self-Improving Agents through Long-Horizon Reflective Tasks" (arXiv:2609.38288). La arquitectura de Qwen3.8-27B combina capas de atención con capas DeltaNet, un mecanismo de estado lineal recurrente que reduce el coste de contexto largo frente a la atención cuadrática pura. El pipeline declarado es image-text-to-text, de modo que el modelo acepta entradas de imagen y texto.

Esta variante de Xylolabs no reentrena el modelo: aplica cuantización post-entrenamiento en formato block floating point (BFP), el formato nativo de las NPU Tensix. Cada bloque de valores comparte un exponente y los elementos se almacenan con mantisa reducida (4 u 8 bits), lo que encaja con el diseño de tile de tt-metal. La cuantización se aplica selectivamente a atención, DeltaNet y MLP, mientras que el LM head se mantiene en bfloat8_b y el resto de tensores en bf16 para preservar calidad. El repo incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar matrices y verificar el round-trip contra DRAM del dispositivo.

## Capacidades

- Generación de texto y razonamiento multi-paso, orientado a tareas de agente de largo horizonte.
- Procesamiento de imagen y texto (pipeline image-text-to-text).
- Razonamiento reflexivo y auto-mejora, según el enfoque del paper de AREX-2.
- Capacidad de código y matemáticas heredada del modelo base (no se detallan métricas).
- Soporte de plantilla de chat (`apply_chat_template`) para conversaciones multi-turno.
- Ejecución en NPU Tensix mediante ttnn, con formatos bfloat4_b y bfloat8_b.
- Compatibilidad con transformers para inferencia en GPU/CPU usando los pesos cuantizados.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el modelo está empaquetado para tt-metal v0.81.1 y se ejecuta con el demo `qwen38_27b_qb2`, lo que permite servir un modelo de ~27B en NPU sin GPU.
- Evaluación de cuantización BFP4 frente a BF16: los scripts de verificación y las métricas KL permiten medir la pérdida de calidad antes de adoptar 4 bits en producción.
- Agentes autónomos con reflexión: el ajuste de AREX-2 sobre tareas de largo horizonte lo hace adecuado para pipelines de agente que planifican y revisan sus pasos.
- Asistentes multimodales: al aceptar imagen y texto, sirve para tareas de descripción, extracción de información o respuesta sobre documentos escaneados.
- Prototipado en hardware de bajo consumo: la carpeta BFP4 (17,6 GB empaquetados) reduce el espacio en DRAM frente a los 53,79 GB en BF16.
- Investigación en formatos block floating point: el repo documenta el mapeo tensor a tile y la verificación de round-trip, útil para estudiar cuantización en NPU.
- Generación de código asistida en entornos con restricciones de GPU, apoyándose en la compatibilidad con transformers y llama.cpp (Q4_K_M).

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL medio frente a BF16 |
|---|---|---|
| bfp4 | 17,596 | 0,03640 |
| bfp8 | 30,963 | 0,00082 |
| BF16 (base) | 53,79 | 0 |
| Q4_K_M (llama.cpp) | 16,547 | 0,02480 |

La métrica KL cubre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM: la carpeta BFP4 ocupa 17,6 GB empaquetados y la BFP8 31,0 GB; el repo completo son 106 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent con tt-metal v0.81.1 y ttnn.
- GPU: no se especifican GPU recomendadas; la inferencia vía transformers con `device_map="auto"` requiere memoria suficiente para los pesos en bf16 (el repo completo pesa 106 GB).
- Consumer GPU: no confirmado; la versión Q4_K_M (16,5 GB) podría caber en GPUs de 24 GB, pero no se documenta en la información disponible.
- Despliegue: ttnn/tt-metal (Tensix), transformers (GPU/CPU) y llama.cpp para el formato Q4_K_M.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia |
|---|---|---|---|---|
| AREX-2-Tensix-BFP4 | 27,36 B | No disponible | BFP4/BFP8 para Tensix | Apache 2.0 |
| BAAI/AREX-2 (BF16) | 27,36 B | No disponible | safetensors bf16 | Apache 2.0 |
| Qwen/Qwen3.8-27B | ~27 B | No disponible | safetensors | No disponible |

La comparativa se limita al modelo base y su origen, ya que no se dispone de datos de rendimiento ni de otros modelos cuantizados para Tensix en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una degradación medible (KL 0,03640 frente a BF16), mayor que Q4_K_M (0,02480) y muy superior a BFP8 (0,00082); conviene validar la calidad en la tarea concreta antes de producción.
- La evaluación de calidad solo cubre inglés y coreano; el comportamiento en castellano no está verificado.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de contexto del modelo base en la información disponible.
- El despliegue en Tensix depende de una versión concreta de tt-metal (v0.81.1) y del demo `qwen38_27b_qb2`; cambios de versión pueden romper la compatibilidad.
- El repo completo ocupa 106 GB y las descargas parciales requieren usar `--include` para no bajar ambos formatos.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el archivo `NOTICE` con los cambios respecto al modelo base.
- Los scripts de empaquetado y verificación son de Xylolabs bajo la misma licencia; su corrección en hardware distinto al validado no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tensix-BFP4
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo origen de Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper: https://arxiv.org/abs/2609.38288
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix/blob/main/LICENSE

# Xylolabs/AREX-2-Tensix-BFP4

## Resumen

AREX-2-Tensix-BFP4 es una cuantización de precisión reducida del modelo multimodal BAAI/AREX-2, un fine-tune orientado a agentes desarrollado por el Beijing Academy of Artificial Intelligence (BAAI) sobre Qwen/Qwen3.8-27B. Esta variante, publicada por Xylolabs, empaqueta los pesos en formatos de coma flotante por bloques (BFP4 y BFP8) compatibles con las NPU Tensix de Tenstorrent a través de las pilas tt-metal y ttnn, con el objetivo de ejecutar un modelo de 27.356.728.560 parámetros en hardware de inferencia alternativo a las GPU convencionales.

El repositorio incluye dos carpetas de pesos: `bfp4/`, que cuantiza atención, DeltaNet y MLP a bfloat4_b manteniendo el resto en bf16 (17,596 GB empaquetados, KL media de 0,03640 frente a BF16), y `bfp8/`, que cuantiza esas mismas capas a bfloat8_b (30,963 GB, KL media de 0,00082). La divergencia KL se midió sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), tanto en texto plano como con la plantilla de chat.

La relevancia de esta ficha radica en que demuestra un flujo de despliegue de un modelo de ~27B con capacidades de agente y multimodalidad sobre aceleradores Tensix, con scripts de empaquetado (`pack_tensix.py`, `verify_grid.py`) y una demo de generación de texto sobre tt-metal v0.81.1. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con capas de atención, DeltaNet y MLP (derivada de Qwen3.8-27B); cuantización block floating point para Tensix |
| Parametros totales | 27.356.728.560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atención, DeltaNet y MLP; bfloat8_b en LM head; resto bf16) y BFP8 (bfloat8_b en atención, DeltaNet y MLP; resto bf16) |
| Idiomas soportados | no disponible (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con empaquetado Tensix (ttnn bfloat4_b / bfloat8_b); índice `model.safetensors.index.json` y metadatos `quant4.json` |

## Arquitectura y entrenamiento

El modelo base BAAI/AREX-2 es un fine-tune de Qwen/Qwen3.8-27B orientado a tareas de agente de horizonte largo, según el artículo "AREX-2: Advancing Self-Improving Agents through Long-Horizon Reflective Tasks" (arXiv:2609.38288). La arquitectura combina capas de atención con capas DeltaNet y MLP, y el pipeline declarado es image-text-to-text, lo que implica capacidades multimodales de entrada imagen-texto. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO en el modelo base.

La contribución de esta variante es exclusivamente de cuantización y empaquetado: Xylolabs aplica un esquema de block floating point (bfloat4_b y bfloat8_b) sobre atención, DeltaNet y MLP, deja el LM head en bfloat8_b para el formato BFP4 y mantiene el resto de tensores en bf16. El repositorio incluye scripts para empaquetar matrices en formato Tensix (`pack_tensix.py`, con opción `--device` para verificar el round-trip por DRAM del dispositivo) y para validar la rejilla de cuantización (`verify_grid.py`). La fidelidad de la cuantización se mide con divergencia KL frente a BF16 sobre 16.240 posiciones.

## Capacidades

- Generación de texto y conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Entrada multimodal imagen-texto según el pipeline declarado (`image-text-to-text`).
- Razonamiento orientado a agentes y tareas de horizonte largo, heredado del fine-tune AREX-2 sobre Qwen3.8-27B.
- Ejecución en NPU Tensix de Tenstorrent mediante ttnn, con pesos empaquetados en bfloat4_b y bfloat8_b.
- Verificación de fidelidad numérica de la cuantización mediante scripts incluidos y comparación KL documentada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la evaluación KL cubre inglés y coreano.
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el formato BFP4 permite cargar los 27.356 millones de parámetros en 17,596 GB empaquetados sobre NPU Tensix, útil en entornos donde no se dispone de GPU NVIDIA y se quiere evitar la dependencia de CUDA.
- Inferencia de agentes con requisitos de memoria ajustados: la variante BFP4 reduce el peso a aproximadamente un 64 % del tamaño de BFP8 (17,596 GB frente a 30,963 GB), lo que facilita alojar el modelo en un solo acelerador o en un nodo de memoria limitada.
- Evaluación de calidad de cuantización: los valores de KL media (0,03640 en BFP4 y 0,00082 en BFP8) permiten elegir el formato según el presupuesto de error aceptable en una aplicación concreta, por ejemplo BFP8 para tareas sensibles a la fidelidad y BFP4 para prototipado.
- Investigación en aceleradores alternativos: los scripts `pack_tensix.py` y `verify_grid.py` sirven como referencia para portar otros modelos de la familia Qwen a Tensix y validar el empaquetado BFP contra BF16.
- Asistentes multimodales en inglés y coreano: la evaluación KL sobre WikiText-2 y Wikipedia en coreano respalda el uso en aplicaciones de texto en esos idiomas, con la cautela de que no se documentan métricas de calidad downstream.
- Generación de texto por lotes en pipelines de investigación: la demo `text_demo.py` sobre tt-metal v0.81.1 permite ejecutar generación con longitud y tokens configurables (`--length 128 --generate 128`) para experimentos reproducibles.
- Integración en flujos de transformers: la carga vía `AutoModelForCausalLM` con `dtype="bfloat16"` y `device_map="auto"` permite usar el modelo en entornos Python estándar antes de trasladarlo a Tensix.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 17,596 | 30,963 |
| KL media frente a BF16 | 0,03640 | 0,00082 |
| Posiciones evaluadas | 16.240 | 16.240 |
| Corpus de evaluacion | WikiText-2 test y Wikipedia coreano, texto plano y plantilla de chat | WikiText-2 test y Wikipedia coreano, texto plano y plantilla de chat |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El repositorio remite a `BENCHMARKS.md` para la comparación completa, no incluida en los datos proporcionados.

## Requisitos de hardware

- VRAM / memoria de acelerador: 17,596 GB para el formato BFP4 empaquetado y 30,963 GB para BFP8; el repositorio completo ocupa 106,0 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent mediante tt-metal (probado con la versión v0.81.1) y ttnn; requiere abrir dispositivo con `ttnn.open_device` y asignar tensores a `DRAM_MEMORY_CONFIG`.
- GPU convencionales: no se documenta compatibilidad con CUDA; la carga en transformers se realiza con `device_map="auto"` y `dtype="bfloat16"`, pero el empaquetado BFP está pensado para Tensix.
- Cabe en GPU de consumo: no disponible; no se especifican requisitos para GPU de consumo como RTX 4090.
- Opciones de despliegue: transformers (carga y generación de texto), ttnn/tt-metal (ejecución en Tensix), scripts `pack_tensix.py` y `verify_grid.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-Tensix-BFP4 | 27.356.728.560 | no disponible | BFP4/BFP8 para Tensix; safetensors | Apache 2.0 | Hugging Face (198 descargas) |
| BAAI/AREX-2 (base) | no disponible en la informacion | no disponible | BF16 (presumiblemente); transformers | no disponible en la informacion | Hugging Face |
| Qwen/Qwen3.8-27B (modelo origen) | ~27B por denominacion | no disponible | BF16; transformers y ecosistema Qwen | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; la única comparación cuantitativa disponible es la divergencia KL de las cuantizaciones frente a BF16.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,03640 frente a BF16, unas 44 veces superior a la de BFP8 (0,00082); puede degradar tareas sensibles a la precisión numérica.
- No se han publicado métricas de calidad downstream (razonamiento, código, matemáticas) para ninguna de las dos variantes; la evaluación se limita a divergencia KL sobre texto en inglés y coreano.
- El modelo está empaquetado específicamente para NPU Tensix de Tenstorrent; el uso en GPU NVIDIA u otros aceleradores no está documentado y puede requerir conversión adicional.
- La información sobre sesgos, alucinación y comportamiento en producción del modelo base AREX-2 no está disponible en los datos proporcionados.
- No se documentan los idiomas soportados oficialmente; la cobertura de evaluación se limita a inglés y coreano, por lo que el rendimiento en castellano no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar `NOTICE` para conocer los cambios introducidos por Xylolabs respecto al modelo base.
- El repositorio tiene 198 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- El despliegue en Tensix requiere una instalación de tt-metal v0.81.1 compilada según su documentación y variables de entorno específicas (`MODEL_WEIGHTS_DIR`, `QWEN_PRECISION_CONFIG=baseline`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/AREX-2-Tensix-BFP4
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Modelo origen: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Artículo AREX-2: https://arxiv.org/abs/2609.38288
- Benchmarks completos (referenciados en la model card): BENCHMARKS.md dentro del repositorio del modelo
- Licencia: https://huggingface.co/Xylolabs/AREX-2-Tenstorrent-Tensix/blob/main/LICENSE
- Demo de texto en tt-metal: `models/demos/qwen38_27b_qb2/README.md` dentro del checkout de tt-metal v0.81.1

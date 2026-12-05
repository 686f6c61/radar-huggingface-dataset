# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP es una cuantización del modelo Qwen2.5-7B de Alibaba Qwen, adaptada por Xylolabs para ejecutarse sobre las NPU Tensix de Tenstorrent mediante el stack tt-metal/ttnn. No es un modelo nuevo: es una conversión de los pesos originales a los formatos de bloque en coma flotante (block floating point) bfloat4_b y bfloat8_b que entienden los aceleradores Tensix, con el objetivo de reducir huella de memoria y aprovechar el hardware de inferencia de Tenstorrent.

El modelo base Qwen2.5-7B es un transformer denso de 7.615.616.512 parámetros con 28 capas, atención de tipo GQA y un contexto nativo de 32.768 tokens (extensible a 131.072 en la familia Qwen2.5). Esta variante concreta, la etiquetada como BFP4-MLP, cuantiza a bfloat4_b las matrices del bloque MLP y a bfloat8_b las de atención, dejando el resto de pesos en bf16. El resultado empaquetado ocupa 6,262 GB frente a los 15,23 GB del BF16 original.

La relevancia es específica: permite desplegar un modelo de 7B con pérdida de calidad moderada (KL medio de 0,05152 frente a BF16 sobre 8.184 posiciones) en hardware Tensix, y también sirve como referencia de cuantización BFP para quien investigue despliegue en NPU. Es importante señalar que se trata del modelo preentrenado, no del Instruct: continúa texto y no está ajustado para seguir instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2), GQA, RoPE |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens en el modelo base Qwen2.5-7B (no verificado en esta cuantizacion) |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atencion), bf16 (resto); carpeta bfp8 opcional con atencion y MLP en bfloat8_b |
| Idiomas soportados | en (segun model card); el modelo base Qwen2.5 es multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para tt-metal/ttnn) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B: un transformer decoder-only denso con atención de consultas agrupadas (GQA), normalización RMSNorm, activación SwiGLU en el MLP y embeddings rotatorios (RoPE). Xylolabs no reentrena el modelo; aplica GPTQ para cuantizar a los formatos de bloque BFP de tt-metal (bfloat4_b y bfloat8_b), que representan los pesos como bloques con un exponente compartido y mantisa de 4 u 8 bits. La conversión se realiza con la herramienta tensix-bfp-gptq del propio autor, y el repositorio incluye scripts `pack_tensix.py` y `verify_grid.py` para empaquetar y verificar la ida y vuelta de los valores en dispositivo.

El repositorio unifica dos variantes antes separadas: la carpeta `bfp4/` (MLP en bfloat4_b, atención en bfloat8_b, resto en bf16) con 6,262 GB empaquetados y KL medio de 0,05152; y la carpeta `bfp8/` (atención y MLP en bfloat8_b) con 9,114 GB y KL de 0,00133. La evaluación de divergencia cubre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). Para ejecutar en Tensix se requiere tt-metal v0.81.1 y la opción `--use_hf_rope` en tt-transformers.

## Capacidades

- Generación de texto autoregresiva y continuación de texto; es el modelo preentrenado, no el Instruct.
- Razonamiento y conocimiento general heredados del modelo base Qwen2.5-7B.
- Generación de código y matemáticas a nivel del modelo base (sin ajuste de instrucciones).
- Capacidades multilingües del modelo base (la model card solo declara inglés).
- No incluye tool calling ni function calling de forma nativa en esta variante preentrenada.
- No está ajustado para agentes ni razonamiento multi-paso guiado; el tokenizador conserva la plantilla de chat del base, pero el modelo no sigue instrucciones.
- Ejecución en NPU Tensix mediante tt-metal/ttnn; también puede cargarse en transformers con `dtype="bfloat16"`.

## Casos de uso

- Inferencia de continuación de texto en hardware Tenstorrent: cargar la carpeta `bfp4/` en una NPU Tensix (por ejemplo N300) para servir generación de texto con 6,3 GB de pesos empaquetados, aprovechando la reducción de memoria frente al BF16.
- Benchmarking de cuantización BFP: usar las carpetas `bfp4/` y `bfp8/` junto con los valores KL publicados para comparar la pérdida de calidad de bfloat4_b frente a bfloat8_b y Q4_K_M en tareas de modelado de lenguaje.
- Investigación en despliegue sobre NPU: servir como referencia reproducible para validar el pipeline GPTQ → tt-metal, con los scripts de empaquetado y verificación incluidos en el repo.
- Generación de texto en pipelines de transformers: cargar los pesos con `AutoModelForCausalLM` en bf16 y `device_map="auto"` para tareas de continuación o scoring de texto en GPU convencional.
- Prototipado de aplicaciones de lenguaje que no requieran seguir instrucciones, como autocompletado, generación de resúmenes por continuación o experimentos de perplexidad.
- Evaluación comparativa de hardware: medir throughput y latencia de un 7B denso en Tensix frente a GPU, usando la variante BFP4 como configuración de menor huella.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo aporta métricas de divergencia de cuantización:

| Formato | Tamano empaquetado (GB) | KL medio a BF16 |
|---|---|---|
| bfp4 (MLP bfloat4_b, atencion bfloat8_b) | 6,262 | 0,05152 |
| bfp8 (atencion y MLP bfloat8_b) | 9,114 | 0,00133 |
| BF16 (Qwen2.5-7B original) | 15,23 | 0 |
| Q4_K_M (llama.cpp) | 4,683 | 0,03655 |

La KL se calcula sobre 8.184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano).

## Requisitos de hardware

- VRAM para inferencia en GPU: aproximadamente 13-15 GB en bf16 (pesos de 7,6B más overhead); la carpeta `bfp4/` empaquetada ocupa 6,262 GB, pero la carga en transformers se hace en bfloat16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para la carga en bf16; una RTX 3090/4090 de 24 GB es suficiente para el modelo completo sin cuantizar en GPU.
- Hardware objetivo: NPU Tensix de Tenstorrent; la model card menciona N300 y configuraciones de 2 o 4 chips para el modelo Instruct, y requiere tt-metal v0.81.1 y `--use_hf_rope`.
- Despliegue: tt-metal/ttnn y tt-transformers para Tensix; transformers con `device_map="auto"` para GPU; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en esta variante (el formato BFP es específico de tt-metal).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP (este) | 7,6B | 32.768 (base) | bfloat4_b / bfloat8_b para Tensix | Apache 2.0 | Hugging Face, 188 descargas |
| Qwen/Qwen2.5-7B (base) | 7,6B | 32.768 | bf16 | Apache 2.0 | Hugging Face |
| Qwen2.5-7B-Instruct-Tenstorrent-Tensix | 7,6B | 32.768 (base) | bfloat4_b / bfloat8_b para Tensix | Apache 2.0 | Hugging Face (variante Instruct de Xylolabs) |
| Qwen2.5-7B en Q4_K_M (llama.cpp) | 7,6B | 32.768 | Q4_K_M (GGUF) | Apache 2.0 | Formato GGUF, ecosistema llama.cpp |

No se dispone de datos de benchmarks comparativos de tareas para establecer diferencias de rendimiento entre estas variantes.

## Limitaciones y advertencias

- Es el modelo preentrenado: no sigue instrucciones, no responde a prompts conversacionales de forma fiable y no debe usarse como asistente sin ajuste adicional.
- La cuantización bfloat4_b introduce una divergencia medible (KL 0,05152); para tareas sensibles a la precisión conviene usar la carpeta `bfp8/` (KL 0,00133).
- La evaluación de divergencia se limita a inglés y coreano sobre 8.184 posiciones; no hay evaluación en otras lenguas ni en tareas downstream.
- La model card declara solo inglés como idioma, aunque el base es multilingüe; el comportamiento multilingüe tras la cuantización no está verificado.
- Riesgo de alucinación y sesgos heredados del modelo base Qwen2.5-7B; no se documentan mitigaciones específicas.
- El formato BFP es específico de tt-metal/ttnn; fuera de Tensix hay que cargar en bf16 vía transformers, perdiendo la ventaja de tamaño.
- Requiere tt-metal v0.81.1 y `--use_hf_rope`; versiones distintas pueden no ser compatibles.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso y las modificaciones listadas en `NOTICE`.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP
- Repositorio unificado BFP4/BFP8: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix
- Variante Instruct: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Codigo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Configuracion de cuantizacion Qwen2.5-7B: https://github.com/XylolabsInc/tensix-bfp-gptq/blob/main/configs/qwen25-7b.toml
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- Paper Qwen2 (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Ficha en friendli.ai: https://friendli.ai/models/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP

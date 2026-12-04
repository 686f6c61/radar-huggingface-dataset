# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4

## Resumen

Este repositorio contiene una cuantización BFP4 (block floating point de 4 bits) del modelo Qwen3.6-35B-A3B Uncensored (HauhauCS Aggressive), un fine-tune sin censura del Qwen3.6-35B-A3B de Alibaba Qwen. La conversión la publica Xylolabs, que la ha adaptado específicamente para su ejecución sobre aceleradores Tenstorrent Tensix mediante su stack propio (tt-metal, ttNN y el pipeline de cuantización tensix-bfp-gptq). No se trata de un modelo nuevo, sino de un artefacto de despliegue orientado a hardware NPU alternativo a las GPU convencionales.

El modelo subyacente es un transformer de tipo MoE con 34.660.610.688 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B). La arquitectura combina atención clásica en 10 capas con capas Gated DeltaNet (atención lineal) en 30 capas, y una capa de expertos enrutados más un experto compartido en 40 capas. El checkpoint original de Qwen soporta entrada de imagen y texto, pero esta versión es solo texto: el GGUF de origen no incluye la torre de visión y se carga con `AutoModelForCausalLM`.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de cuantización de 4 bits con precisión medida (KL media de 0,0497 frente al checkpoint de referencia en BF16, top-1 del 89,90 % sobre 8.188 posiciones de inglés y coreano). Por otro, es un ejemplo de portabilidad de un modelo de 35B a un NPU de Tenstorrent con un formato de bloque (bfloat4_b) que no es el estándar GGUF ni el de vLLM. La licencia declarada es Apache-2.0, aunque conviene revisar las condiciones del fine-tune original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 10 capas con atención clásica (q, k, v, o) y 30 capas con Gated DeltaNet (atención lineal); 40 capas de MoE con expertos enrutados y experto compartido |
| Parámetros totales | 34.660.610.688 |
| Parámetros activos | Aproximadamente 3.000 millones (sufijo A3B del nombre) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | BFP4 (bfloat4_b) en atención, Gated DeltaNet y expertos; bf16 en gate del experto compartido, LM head, embeddings y normas. El repo ocupa 20,991 GB; también empaqueta exactamente en ttnn.bfloat8_b |
| Idiomas soportados | No disponible en la información proporcionada (la evaluación cubre inglés y coreano) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con tensores en bfloat4_b y bf16, más `quant4.json` y `model.safetensors.index.json`; pensado para ttNN (TILE_LAYOUT, DRAM_MEMORY_CONFIG) |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y unos 3B activos. La innovación estructural más destacable es la hibridación de capas: 10 capas usan atención multi-cabeza convencional y 30 capas usan Gated DeltaNet, un mecanismo de atención lineal con estado recurrente que reduce el coste cuadrático en contextos largos. Sobre esa columna vertebral se añaden 40 capas de MoE con expertos enrutados (gate, up, down) y un experto compartido siempre activo. El checkpoint de este repo no incluye la capa MTP (multi-token prediction) porque el GGUF de origen tampoco la tiene.

El proceso de entrenamiento del modelo original (número de tokens, composición del dataset, etapas de RLHF o DPO) no está documentado en la información disponible. Lo que sí está documentado es la cadena de transformación: HauhauCS publicó un fine-tune sin censura en formato GGUF (archivo `Q8_K_P`, revisión `f12a584f`, sha256 `d5efc2a1…`); Xylolabs lo dequantizó a BF16, lo remapeó a los nombres y layouts de tensores del modelo base y aplicó GPTQ con búsqueda de exponente por bloque para producir los tensores bfloat4_b. La evaluación de fidelidad se hizo contra ese BF16 de referencia, no contra el Qwen original.

## Capacidades

- Generación de texto conversacional y multi-turno, con plantilla de chat (`apply_chat_template`) compatible con transformers.
- Razonamiento y matemáticas: heredadas del modelo base Qwen3.6, aunque sin datos de benchmark específicos en esta versión.
- Generación de código: capacidad esperable del modelo base, no verificada en esta cuantización.
- Sin capacidades de visión: la torre de imagen no está incluida en estos pesos; el pipeline `image-text-to-text` del tag no aplica a este checkpoint.
- Sin modo thinking explícito documentado ni capa MTP.
- Sin censura: el fine-tune de HauhauCS elimina los rechazos del modelo base y no tiene ajuste de refusal; el autor indica que no rechaza prompts.
- Tool calling y function calling: no documentado en esta versión.
- Capacidades de agente y razonamiento multi-paso: no documentadas.
- Multilingüe: la evaluación cubre inglés y coreano; el resto de idiomas no está verificado.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso de uso principal del artefacto es ejecutar un MoE de 35B en NPUs Tensix con el runner `tensix-runner v0.1.0`, usando BFP4 para caber en DRAM del dispositivo. Es la vía prevista por el autor.
- Investigación en cuantización de 4 bits: el repo publica métricas de KL y top-1 frente a Q4_K_M de llama.cpp, lo que lo convierte en un punto de comparación útil para estudiar el impacto de BFP4 con exponente por bloque en modelos MoE híbridos.
- Generación de texto sin restricciones en entornos controlados: para investigación sobre alineación, red teaming o generación creativa sin filtros, con la advertencia de que hay que añadir salvaguardas propias.
- Prototipado de pipelines de inferencia alternativos: sirve para validar toolchains que no sean CUDA (tt-metal, ttNN) antes de comprometerse con un modelo mayor o con licencia más restrictiva.
- Evaluación comparativa de formatos: al empaquetar exactamente también en `ttnn.bfloat8_b`, permite medir el compromiso precisión/memoria entre BFP4 y BFP8 sobre el mismo grafo.
- Fine-tuning o destilación posterior: al estar en safetensors y con licencia Apache-2.0, se puede recargar en transformers con `dtype="bfloat16"` y `device_map="auto"` para experimentos que no requieran el NPU.
- Docencia y reproducción: el script `pack_tensix.py` y `verify_grid.py` permiten verificar matriz a matriz la fidelidad de la cuantización, útil como material didáctico sobre formatos de bloque.

## Benchmarks y rendimiento

Los únicos datos publicados son métricas de fidelidad de la cuantización, no benchmarks de tarea (MMLU, HumanEval, GSM8K no aparecen en la información disponible).

| Modelo | Tamaño (GB) | KL media vs. referencia | Top-1 (%) |
|---|---:|---:|---:|
| Referencia: Q8_K_P de HauhauCS dequantizado a BF16 | 69,32 | 0 | 100 |
| Este modelo (BFP4) | 20,991 | 0,04970 | 89,90 |
| Q4_K_M de llama.cpp (sin importance matrix) | 21,167 | 0,04213 | 90,69 |
| Q4_K_M propio de HauhauCS (con importance matrix) | 21,167 | 0,02706 | 92,48 |

Las métricas de KL y top-1 se calculan sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), como texto plano. El Q4_K_M de comparación se generó con llama.cpp v0.9.0 (`cd959bae`) sin importance matrix. El autor indica que la comprobación de respuestas ("answer check") está pendiente sobre estos pesos.

## Requisitos de hardware

- VRAM estimada: el repo pesa 20,991 GB en BFP4; en BF16 serían unos 69,32 GB. Para inferencia en GPU hace falta al menos ~24 GB en BFP4 con overhead, y ~80 GB en BF16.
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) o L40S para BFP4 con `device_map="auto"`.
- Cabe en consumer GPU: sí, en RTX 4090/3090 con la versión BFP4, siempre que el runtime soporte bfloat4_b; en GPUs sin soporte nativo habrá que dequantizar a bf16 y entonces no cabe en 24 GB.
- Despliegue: transformers (`AutoModelForCausalLM`, `dtype="bfloat16"`, `device_map="auto"`), ttNN/tt-metal para Tenstorrent Tensix con `tensix-runner v0.1.0`, y `pack_tensix.py`/`verify_grid.py` para empaquetado y verificación. vLLM, llama.cpp, Ollama y TGI no están documentados para este formato BFP4; llama.cpp solo aplica al GGUF de origen.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (BFP4 para Tensix) | 34,66B totales / ~3B activos | No disponible | safetensors BFP4 + bf16 | Apache-2.0 | Hugging Face, 395 descargas |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 34,66B totales / ~3B activos | No disponible | GGUF (Q8_K_P, Q4_K_M) | Apache-2.0 (según repo) | Hugging Face |
| Qwen/Qwen3.6-35B-A3B | 34,66B totales / ~3B activos | No disponible | safetensors BF16 | Apache-2.0 | Hugging Face |
| Q4_K_M de llama.cpp del mismo modelo | 34,66B totales / ~3B activos | No disponible | GGUF | Apache-2.0 | Generado localmente |

La comparación relevante es de formato y fidelidad: BFP4 ocupa 20,991 GB con KL 0,04970 y top-1 89,90 %, mientras que Q4_K_M ocupa 21,167 GB con KL 0,04213 y top-1 90,69 %. El Q4_K_M con importance matrix de HauhauCS baja a KL 0,02706 y top-1 92,48 % con el mismo tamaño. No hay datos de benchmarks de tarea para comparar con otros modelos de la misma categoría.

## Limitaciones y advertencias

- Modelo sin censura: el fine-tune elimina los rechazos y no tiene ajuste de refusal; es responsabilidad del desplegador añadir salvaguardas.
- Solo texto: no incluye torre de visión pese al tag `image-text-to-text`; cargarlo como modelo multimodal fallará.
- Sin capa MTP: no se puede usar decodificación multi-token especulativa con este checkpoint.
- Formato no estándar: bfloat4_b requiere ttNN o un runtime que lo soporte; en transformers se carga como bf16, lo que triplica el uso de memoria.
- Riesgo de alucinación: no evaluado en esta versión; el autor indica que la comprobación de respuestas está pendiente.
- Idiomas: solo inglés y coreano están cubiertos en la evaluación de fidelidad; el resto no está verificado.
- Sesgos: no documentados para el fine-tune ni para el modelo base en la información disponible.
- Licencia: Apache-2.0 declarada, pero conviene verificar las condiciones del fine-tune de HauhauCS y del Qwen original antes de uso comercial.
- Procedencia: los pesos provienen de un GGUF Q8_K_P dequantizado, no de un BF16 oficial; no existe release BF16 de este fine-tune.
- Contexto: la longitud de contexto no está documentada en esta ficha; no asumir la del Qwen3.6 original sin verificarla.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tensix-BFP4
- Modelo base del fine-tune: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Código de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Release de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/releases/tag/v0.1.0
- Kernels para Tensix: https://github.com/XylolabsInc/tensix-kernels/releases/tag/v0.1.0
- Runner para Tensix: https://github.com/XylolabsInc/tensix-runner/releases/tag/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/hletrd/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4/blob/main/LICENSE

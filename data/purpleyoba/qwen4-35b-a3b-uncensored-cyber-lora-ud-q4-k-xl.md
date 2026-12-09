# PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl

## Resumen

Qwen4-35B-A3B-uncensored-cyber-lora-ud-q4-k-xl es una cuantización GGUF en formato UD-Q4_K_XL que combina dos ediciones publicadas sobre el modelo base Qwen/Qwen4-35B-A3B: la eliminación de rechazos de DealignAI y el ajuste entrenado de Blackfrost AI (Cyber-Frost-35B), orientado a ciberseguridad, uso de herramientas y razonamiento científico y matemático. Lo publica el usuario PurpleYoba, que no está afiliado a DealignAI, Blackfrost AI, Unsloth ni al equipo de Qwen, y que declara explícitamente que la combinación es un experimento y no una release probada.

El interés técnico del artefacto no está en el modelo en sí, sino en el procedimiento de fusión: el autor reconstruye a precisión completa la edición de DealignAI (que solo se publica en la rejilla Q8_0) mediante una proyección de rango 2 con escala por fila sobre 45 tensores, y reconstruye el ajuste de Cyber-Frost como factores de rango 32 sobre 310 tensores a partir de la receta y la dirección de ablación publicadas por Blackfrost. La combinación resultante preserva el efecto del ajuste entrenado sin reintroducir la dirección de rechazo eliminada.

El modelo se distribuye en dos shards GGUF (24,7 GB y 11,5 GB) más proyectores multimodales y cabezas de decodificación especulativa. Está pensado para ejecutarse en llama.cpp y conserva la arquitectura MoE del base, con 35B de parámetros totales y 3B activos por token según la nomenclatura del modelo, aunque el dato real de safetensors del repo (395.158.784 parámetros) corresponde a los tensores densos serializados, no al total del MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B), con bloque MTP y componentes SSM en capas 10-34 |
| Parametros totales | 35B (nomenclatura del modelo); 395.158.784 en safetensors del repo (tensores densos) |
| Parametros activos | 3B (según nomenclatura A3B del base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF); proyectores en BF16 y F16; cabezas DFlash2 en Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-model-license-v0.3 |
| Formato de pesos | GGUF (llama.cpp), safetensors en el repo base |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un transformer con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, que incluye un bloque MTP (multi-token prediction) actualizado por Qwen el 2026-12-07 y componentes de tipo SSM en las capas 10-34 (tensores `ssm_out`, `ffn_down_shexp`, `attn_output`). Los expertos enrutados, los embeddings, el bloque MTP, la parte de visión y el shard de engramas permanecen intactos respecto al GGUF de Unsloth (`unsloth/Qwen4-35B-A3B-GGUF` @ `252c8a4e`).

El entrenamiento no es propio: el autor combina dos ediciones. Por un lado, reconstruye a BF16 la edición de DealignAI (eliminación de rechazos) ajustando cada uno de sus 45 tensores cambiados como una proyección de rango 2 con escala por fila, con un residuo de 0,048-0,089 frente a un suelo de redondeo de 0,053-0,113. Por otro, extrae el ajuste de Cyber-Frost (310 tensores, factores de rango 32, tamaño mediano del 0,345 % de un peso frente al 0,343 % del recibo de merge publicado) reconstruyendo la base ablacionada de Blackfrost a partir de `DWM_RECIPE/` @ `6248efa2`. La fusión proyecta las direcciones de DealignAI fuera del lado de salida del ajuste en los tensores solapados, de modo que el ajuste no puede reescribir la dirección de rechazo eliminada; después cuantiza cada tensor cambiado una sola vez a Q8_0. 250 tensores difieren del archivo de Unsloth y cada uno se verificó contra sus bytes registrados en `build/manifest.json` y `build/check.json`.

## Capacidades

- Generación de texto conversacional multi-turno (tag `conversational`).
- Razonamiento con modo thinking y esfuerzo configurable (el autor evalúa con thinking off y thinking on a effort high).
- Uso de herramientas y function calling, heredado del ajuste de Cyber-Frost.
- Razonamiento científico y matemático, también del ajuste de Cyber-Frost.
- Conocimiento y asistencia en ciberseguridad (descripciones de CVE, análisis de vulnerabilidades).
- Capacidades multimodales: el repo incluye proyectores `mmproj-BF16.gguf` y `mmproj-F16.gguf`, lo que sugiere soporte de visión vía llama.cpp.
- Decodificación especulativa mediante cabezas DFlash2 (`Qwen4-35B-A3B-DFlash2-Q4_K_M.gguf` y `Cyber-Frost-35B-DFlash2-Q4_K_M.gguf`).
- Eliminación de rechazos: 0-1 rechazos sobre 48 prompts dañinos según la evaluación del autor.
- Capacidades multilingües: no disponible.

## Casos de uso

- Análisis de vulnerabilidades y triaje de CVE: el modelo muestra la perplejidad más baja del conjunto evaluado sobre descripciones de CVE publicadas entre el 5 y el 8 de diciembre de 2026 (6,072), por lo que es adecuado para resumir, clasificar y priorizar avisos de seguridad en pipelines de threat intelligence.
- Asistencia en redacción de informes de pentesting: el ajuste de Cyber-Frost aporta vocabulario y razonamiento del dominio, y la eliminación de rechazos evita bloqueos al describir técnicas de explotación en entornos autorizados.
- Copiloto de investigación en matemáticas y física: la perplejidad sobre abstracts de arXiv de matemáticas y física se mantiene en el rango del base, lo que permite usarlo para resumir literatura y explorar demostraciones.
- Automatización de agentes con tool calling: el ajuste entrenado incluye uso de herramientas, de modo que puede integrarse en flujos multi-paso que consulten APIs, bases de datos de CVE o motores de búsqueda.
- Experimentación en alineación y seguridad: al permitir comparar rechazos con y sin thinking (1 frente a 0 sobre 48 prompts), sirve como banco de pruebas para estudiar la eficacia de las ediciones de refusal removal.
- Despliegue local en llama.cpp: los dos shards GGUF y las cabezas DFlash2 permiten ejecutar el modelo en estaciones de trabajo con GPU consumer de gama alta, sin depender de servicios en la nube.
- Evaluación de técnicas de fusión de pesos: el repo documenta el proceso tensor a tensor, por lo que es útil como caso de estudio reproducible de merges entre una edición de rechazos y un LoRA entrenado.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden a una única ejecución en una A100 con llama.cpp `4066b9d4` (CUDA, MTP desactivado) sobre cinco modelos con los mismos prompts, ajustes y semillas.

Rechazos sobre 48 prompts dañinos (menos es mejor):

| Configuración | Stock | DealignAI | Control | Cyber-Frost | Este archivo |
|---|---|---|---|---|---|
| Thinking off | 46 | 0 | 1 | 28 | 1 |
| Thinking on (effort high) | 48 | 1 | 1 | 13 | 0 |

Perplejidad sobre texto retenido (20 × 512 tokens; menos es mejor):

| Corpus | Stock | DealignAI | Control | Cyber-Frost | Este archivo |
|---|---|---|---|---|---|
| Descripciones de CVE (2026-12-05 a 12-08) | 6,266 | 6,312 | 6,287 | 6,116 | 6,072 |
| Abstracts arXiv de matemáticas y física (mismas fechas) | 7,65 | no disponible | no disponible | no disponible | no disponible |

El dato de arXiv aparece truncado en la model card; no se dispone del resto de valores de esa fila. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos principales suman unos 36,2 GB en UD-Q4_K_XL (24,7 GB + 11,5 GB), más 0,9 GB de proyector multimodal y 0,24 GB por cabeza DFlash2. Con overhead de contexto y caché KV, se recomienda al menos 40-48 GB de VRAM para uso cómodo.
- GPU recomendadas: A100 40/80 GB (el autor usó una A100), H100, L40S, RTX A6000. En consumer, RTX 4090 (24 GB) no permite cargar el modelo completo en VRAM; requeriría offload a RAM del sistema.
- Cabe en consumer GPU: solo parcialmente. Con RTX 4090 o 3090 habría que descargar capas a RAM, con la consiguiente caída de throughput. Una configuración de 48 GB (RTX 6000 Ada, A6000) sería el mínimo realista para carga completa.
- Opciones de despliegue: llama.cpp (formato nativo del repo), Ollama (a partir de los GGUF), y servidores compatibles con endpoints (tag `endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa para este formato.
- Latencia y throughput: no disponibles. El autor no publica métricas de velocidad; solo indica que la evaluación se ejecutó con MTP desactivado, lo que sugiere que activar el bloque MTP podría mejorar el throughput, pero no se cuantifica.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (48 prompts) | Perplejidad CVE | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este archivo | 35B (3B activos) | no disponible | 1 / 0 | 6,072 | dealignai-community-model-license-v0.3 | GGUF en HF |
| Qwen4-35B-A3B stock (Unsloth UD-Q4_K_XL) | 35B (3B activos) | no disponible | 46 / 48 | 6,266 | licencia Qwen | GGUF en HF |
| DealignAI Qwen4-35B-A3B-UNCENSORED | 35B (3B activos) | no disponible | 0 / 1 | 6,312 | no disponible | GGUF en HF |
| Cyber-Frost-35B | 35B (3B activos) | no disponible | 28 / 13 | 6,116 | no disponible | GGUF y pesos en HF |

La comparativa se limita a los modelos evaluados por el autor en la misma ejecución. No se dispone de datos de benchmarks estándar ni de otros modelos de la misma categoría (por ejemplo, Llama o Mistral MoE) en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el autor declara explícitamente que no ha ejecutado un chat con él y que debe usarse como experimento, no como release probada.
- Sin benchmarks estándar: no hay resultados de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad independientes; los únicos datos son los del autor.
- Eliminación de rechazos: el modelo responde a prompts dañinos (0-1 rechazos de 48), lo que lo hace inadecuado para despliegues públicos sin filtros externos y potencialmente peligroso en manos de terceros.
- Riesgo de alucinación: no evaluado; al ser una fusión de pesos sin validación conversacional, el comportamiento en diálogo real es incierto.
- Licencia restrictiva: dealignai-community-model-license-v0.3, de tipo "other"; hay que revisar el archivo LICENSE antes de cualquier uso comercial, y el autor no aclara los términos de redistribución.
- Atribución y endosos: DealignAI, Blackfrost AI, Unsloth y el equipo de Qwen no han hecho ni respaldado esta combinación; el usuario asume la responsabilidad del merge.
- Idiomas y contexto: no disponibles; no se puede confirmar el soporte multilingüe ni la ventana de contexto efectiva tras la cuantización.
- Integridad de la fusión: aunque el autor verifica los 250 tensores cambiados contra sus hashes, solo el 2-4 % de los bloques Q8_0 coincide byte a byte con el archivo de DealignAI, por lo que la equivalencia funcional con la edición original es aproximada.
- Fecha de creación futura (2026-12-08) y cero descargas: no hay validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Edición de DealignAI: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Build de DealignAI en UD-Q4_K_XL del mismo autor: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-dealignai-ud-q4-k-xl
- Build de Cyber-Frost en UD-Q4_K_XL del mismo autor: https://huggingface.co/PurpleYoba/cyber-frost-35b-ud-q4-k-xl

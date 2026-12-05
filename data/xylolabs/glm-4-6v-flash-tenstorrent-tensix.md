# Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix

## Resumen

GLM-4.6V-Flash-Tenstorrent-Tensix es una versión cuantizada del modelo multimodal GLM-4.6V-Flash de zai-org, adaptada por Xylolabs para su ejecución en aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo original es un transformer multimodal de tipo image-text-to-text que procesa conjuntamente imágenes y texto, y esta variante redistribuye sus pesos en formatos de bloque de coma flotante (bfloat4_b y bfloat8_b) compatibles con el stack tt-metal/ttnn de Tenstorrent.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de razonamiento en hardware alternativo a las GPU convencionales, reduciendo el espacio de almacenamiento de 18,80 GB en BF16 a 9,317 GB empaquetados, con una divergencia media de KL de 0,023789 frente al modelo original. Esto lo sitúa en un régimen de degradación comparable a una cuantización Q4_K_M de llama.cpp (KL 0,024092), pero orientado específicamente al ecosistema Tensix.

El repositorio tiene 20,6 GB e incluye los scripts de empaquetado (`pack_tensix.py`) y verificación (`verify_grid.py`) necesarios para convertir los pesos al formato nativo de TT-NN. La licencia es MIT, heredada del modelo base, y los idiomas declarados son chino e inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base GLM-4.6V-Flash |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat4_b (atención y MLP down), bfloat8_b (MLP gate y up), bf16 (resto); empaquetado block-floating-point para Tensix |
| Idiomas soportados | chino (zh), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors con empaquetado TT-NN (ttnn.bfloat4_b / ttnn.bfloat8_b); carpeta `bfp4/` |
| Tamaño empaquetado | 9,317 GB (frente a 18,80 GB en BF16) |
| Divergencia KL media vs BF16 | 0,023789 (16.248 posiciones, inglés y coreano) |
| Hardware objetivo | Tenstorrent Tensix NPU (tt-metal, ttnn, tt-forge) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base GLM-4.6V-Flash pertenece a la familia GLM-4.5V/GLM-4.1V-Thinking descrita en el paper arXiv:2507.01006, que aborda el razonamiento multimodal versátil mediante aprendizaje por refuerzo escalable. La arquitectura es un transformer multimodal que combina un codificador visual con un decodificador de lenguaje, capaz de procesar entradas de imagen y texto de forma conjunta. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) específicas de esta variante.

La innovación técnica de esta ficha no reside en el entrenamiento, sino en la cuantización post-entrenamiento para Tensix. Xylolabs aplica un esquema de block-floating-point que asigna bfloat4_b a las matrices de atención y a la proyección down del MLP, bfloat8_b a las proyecciones gate y up del MLP, y mantiene el resto en bf16. Los pesos se empaquetan mediante `ttnn.as_tensor` con layout TILE y memoria DRAM, y se incluye una permutación específica de las 80 matrices `self_attn.q_proj` y `self_attn.k_proj` para alinear los pares rotatorios con el layout de TT-NN (slots 0-31 desde filas pares 0-62, slots 32-63 desde filas 64-95, slots 64-95 desde filas impares 1-63, slots 96-127 desde filas 96-127).

## Capacidades

- Generación de texto e inferencia multimodal image-text-to-text: acepta imágenes y texto combinados y produce respuestas en lenguaje natural.
- Razonamiento multimodal: el modelo base GLM-4.6V-Flash está orientado a tareas de razonamiento que combinan percepción visual y deducción textual.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template`).
- Soporte bilingüe chino-inglés declarado en la model card.
- Capacidad de ejecución en NPU Tenstorrent mediante el stack ttnn, con empaquetado de pesos verificado por round-trip.
- No se documenta en la información disponible soporte explícito de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras modalidades adicionales.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: despliegue de un modelo image-text-to-text en NPUs Tensix donde no hay GPU disponible, aprovechando el empaquetado bfloat4_b/bfloat8_b para reducir la huella de memoria a 9,317 GB.
- Descripción y análisis de imágenes en entornos de borde: el modelo procesa pares imagen-texto y puede integrarse en pipelines de inspección visual o accesibilidad que requieran respuestas en chino o inglés.
- Asistentes conversacionales bilingües: uso de la plantilla de chat para gestionar diálogos multi-turno en inglés y chino sobre contenido visual.
- Investigación en cuantización para aceleradores: el repositorio sirve como referencia reproducible para estudiar el impacto de bfloat4_b/bfloat8_b en la calidad del modelo, con métricas KL publicadas frente a BF16 y Q4_K_M.
- Prototipado de pipelines tt-forge/ttnn: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar el empaquetado y la consistencia numérica antes de desplegar en producción.
- Evaluación comparativa de hardware alternativo: medición de latencia y throughput de un modelo multimodal en Tensix frente a implementaciones en GPU, usando la divergencia KL como control de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card solo proporciona métricas de fidelidad de cuantización:

| Formato | Tamaño empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| bfp4 (esta ficha) | 9,317 | 0,023789 |
| BF16 (base) | 18,80 | 0 |
| Q4_K_M (llama.cpp) | 6,157 | 0,024092 |

La KL se calcula sobre 16.248 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con plantilla de chat.

## Requisitos de hardware

- VRAM/NPU: el modelo empaquetado ocupa 9,317 GB, por lo que requiere al menos esa capacidad en memoria DRAM del dispositivo Tensix; el modelo base en BF16 requiere 18,80 GB.
- GPU recomendadas: no aplica directamente; el formato está orientado a NPU Tenstorrent Tensix (tt-metal, ttnn, tt-forge). Para ejecutar la versión BF16 original se necesitaría hardware con al menos 18,80 GB de memoria.
- GPU de consumo: no disponible para este formato; la variante BF16 del modelo base podría caber en GPUs con 24 GB o más, pero no se documenta en la información proporcionada.
- Opciones de despliegue: tt-metal/ttnn con `ttnn.open_device`, empaquetado mediante `pack_tensix.py` y verificación con `verify_grid.py`; descarga con `hf download --include "bfp4/*"`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato | Tamaño (GB) | KL vs BF16 | Licencia | Hardware |
|---|---|---|---|---|---|
| GLM-4.6V-Flash-Tenstorrent-Tensix (esta ficha) | bfp4/bfloat8_b | 9,317 | 0,023789 | MIT | Tenstorrent Tensix |
| GLM-4.6V-Flash BF16 (base) | BF16 | 18,80 | 0 | MIT | GPU/NPU genérica |
| GLM-4.6V-Flash Q4_K_M | Q4_K_M (llama.cpp) | 6,157 | 0,024092 | MIT | CPU/GPU con llama.cpp |

No se dispone en la información proporcionada de comparativas con otros modelos multimodales de tamaño similar (parámetros, contexto, benchmarks de tareas).

## Limitaciones y advertencias

- La cuantización introduce una divergencia de KL de 0,023789 frente a BF16, lo que puede degradar la calidad en tareas sensibles a la precisión numérica.
- El modelo solo declara soporte para chino e inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea limitado.
- No se proporcionan datos sobre sesgos, riesgo de alucinación ni evaluaciones de seguridad del modelo base en la información disponible.
- La licencia MIT permite uso comercial, pero el `NOTICE` identifica la revisión fuente y los cambios; es necesario conservar ambas referencias.
- Los scripts `pack_tensix.py` y `verify_grid.py` tienen licencia Apache-2.0 (LICENSE-CODE), distinta de la del modelo.
- El despliegue está restringido al ecosistema Tenstorrent Tensix; no es directamente ejecutable en GPU convencional sin reconvertir los pesos.
- La permutación específica de las matrices q_proj y k_proj debe implementarse de forma consistente con el layout de pares rotatorios; un error en este paso invalida la inferencia.
- No se documentan la longitud de contexto ni los parámetros totales, lo que dificulta planificar el dimensionamiento de memoria y la ventana de conversación.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/GLM-4.6V-Flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/zai-org/GLM-4.6V-Flash
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Paper: https://arxiv.org/abs/2507.01006
- Revisión del modelo base referenciada: https://huggingface.co/zai-org/GLM-4.6V-Flash/tree/411bb4d77144a3f03accbf4b780f5acb8b7cde4e

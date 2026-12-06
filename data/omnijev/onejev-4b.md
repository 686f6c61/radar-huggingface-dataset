# OmniJev/OneJev-4B

## Resumen

OneJev-4B es un modelo de decisión multimodal de tipo "System One" desarrollado por el equipo OmniJev. No es un modelo generativo al uso: recibe una captura de pantalla, una foto, un vídeo o texto plano junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. Está pensado para evaluar estados de agentes (¿la tarea ha terminado?, ¿qué acción toca?, ¿cuánto progreso llevamos?) sin generar texto libre.

Técnicamente es un fine-tune completo de Qwen/Qwen3.5-4B con 5.174.964.736 parámetros almacenados en safetensors (10,4 GB de repositorio). Se entrenó sobre 99.193 preguntas extraídas de ejecuciones reales de agentes, vídeos e imágenes, según la model card. La propuesta es relevante porque sustituye la generación autoregresiva de razonamiento por una cabecera de decisión calibrada y de baja latencia, lo que encaja con bucles de agentes y automatización de GUI donde el coste por paso importa.

Su ecosistema gira en torno a la librería Flide (paper arXiv:2610.42148), que expone la API System One con campo `media` para imágenes y vídeo, y cuenta con conversión GGUF de terceros (mradermacher) para llama.cpp. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Qwen3.5-4B (image-text-to-text) con cabecera de decisión calibrada |
| Parámetros totales | 5.174.964.736 (5,17 B, dato real de safetensors) |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF Q8_0 disponible (build de mradermacher); FP8 solo en la variante OneJev-27B-FP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 10,4 GB); GGUF vía mradermacher/OneJev-4B-GGUF |

## Arquitectura y entrenamiento

OneJev-4B parte de Qwen3.5-4B y se somete a un fine-tune completo (no LoRA ni adaptadores) sobre 99.193 preguntas generadas a partir de ejecuciones reales de agentes, vídeos e imágenes. La innovación central es la sustitución de la decodificación autoregresiva de texto por un esquema de preguntas tipadas: `noul` (probabilidad de sí), `choice` (distribución de probabilidad sobre opciones con criterios) y `score` (nivel esperado sobre una escala ordinal). Cada pregunta devuelve una salida calibrada en un solo forward pass, lo que elimina la varianza de muestreo y el coste de generar cadenas de razonamiento.

El modelo se sirve mediante la librería Flide, que implementa la API System One de TypeSafe ampliada con un campo `media` para imágenes y vídeo. La arquitectura interna concreta (número de capas, atención, tratamiento del vídeo) no se detalla en la información disponible; solo se indica la base Qwen3.5-4B y que la modalidad de entrada es imagen-texto y texto-vídeo. No se documentan en la información proporcionada detalles sobre RLHF, DPO ni composición exacta del dataset más allá del recuento de preguntas.

## Capacidades

- Decisión multimodal calibrada: devuelve probabilidades por opción a partir de capturas de pantalla, fotos, vídeo o texto.
- Preguntas tipadas: `noul` (sí/no), `choice` (multiclase con criterios) y `score` (escala ordinal con nivel esperado).
- Comprensión de estado de GUI: evalúa si una tarea está completada, qué acción procede (click, type, scroll, stop) y el grado de progreso.
- Entrada de vídeo: soportada en el servidor PyTorch de Flide; en llama.cpp solo imágenes.
- Procesamiento por lotes de preguntas: varias preguntas en una sola petición (10 preguntas en 104 ms en H200).
- Integración vía API HTTP (`/v1/systemone`) y CLI (`flide serve`, `qev serve`).
- Ejecución sin PyTorch mediante GGUF Q8_0 en llama.cpp.
- No se documenta soporte de tool calling, agentes multi-paso generativos ni capacidades de audio en la información disponible.

## Casos de uso

- Verificación de finalización de tareas en agentes GUI: el modelo responde a la pregunta `noul` "¿la factura está pagada?" sobre una captura, permitiendo al orquestador decidir si detiene el bucle sin parsear texto libre.
- Selección de siguiente acción en automatización de escritorio: con la pregunta `choice` sobre criterios click/type/scroll/stop, el agente obtiene una distribución de probabilidad que puede usarse para política con umbral o muestreo controlado.
- Monitorización de progreso en pipelines de agentes: la pregunta `score` sobre una escala ordinal ("no iniciado", "a medias", "casi", "hecho") permite telemetría cuantitativa del avance sin coste de generación.
- Control de calidad de vídeo en tareas de robótica o demostraciones: al aceptar vídeo en el servidor PyTorch, puede evaluar estados a lo largo de una secuencia grabada.
- Enrutado y triaje de soporte con capturas: clasificar el estado de una incidencia a partir de una imagen de pantalla del usuario y decidir la cola o la respuesta adecuada.
- Evaluación de políticas de agentes en investigación: al devolver probabilidades calibradas en lugar de texto, facilita métricas de calibración (ECE, Brier) y comparación entre políticas sin sesgo de decodificación.
- Despliegue en entornos sin GPU dedicada: la build GGUF Q8_0 permite servir el modelo en llama.cpp para casos de solo imagen y texto con requisitos de memoria moderados.

## Benchmarks y rendimiento

La model card incluye una tabla de resultados (imagen `assets/results.svg`) que compara OneJev-4B con Jev 1.13, Jev-Omni 12B y Qwen3.8-27B thinking sobre el test set de OneJev (preguntas de los mismos tipos que el entrenamiento pero no vistas). Los valores numéricos no están disponibles en el texto extraído; solo se indica que Jev 1.13 es solo texto y que sus puntuaciones son las publicadas por sus autores.

| Modelo | Precisión (%) | Notas |
|---|---|---|
| OneJev-4B | no disponible en texto | Test set propio, multimodal |
| Jev 1.13 | no disponible en texto | Solo texto, puntuaciones publicadas |
| Jev-Omni 12B | no disponible en texto | Multimodal |
| Qwen3.8-27B thinking | no disponible en texto | Modo thinking, multimodal |

Datos de latencia publicados: en una H200 con captura de 1280x720, 64 ms para una pregunta y 104 ms para 10 preguntas en una sola petición (10,4 ms por pregunta).

## Requisitos de hardware

- VRAM estimada: ~10,4 GB en pesos completos (safetensors bf16/fp16 según repo); ~5-6 GB en GGUF Q8_0; menos en cuantizaciones GGUF inferiores no listadas en la información disponible.
- GPU recomendadas: H200 (latencia medida en la model card); A100 80 GB y H100 sobradas para pesos completos; RTX 4090 (24 GB) suficiente para pesos completos y para Q8_0.
- Cabe en GPU de consumo: sí, en RTX 4090 y RTX 3090 (24 GB) con pesos completos; en GPUs de 12-16 GB probablemente solo con cuantizaciones GGUF menores, no confirmadas.
- Despliegue: `flide serve --model OmniJev/OneJev-4B` (servidor PyTorch, soporta vídeo); `qev serve --gguf mradermacher/OneJev-4B-GGUF:Q8_0` (llama.cpp, solo imagen y texto); instalación vía `uv pip install flide torchvision`.
- Latencia y throughput: 64 ms por pregunta y 10,4 ms por pregunta con lote de 10 en H200 a 1280x720. No se publican cifras para otras GPUs.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OneJev-4B | 5,17 B | no disponible | Imagen, vídeo, texto | Decisión calibrada (System One) | Apache 2.0 | HF, GGUF, Flide |
| Jev 1.13 | no disponible | no disponible | Solo texto | Decisión calibrada | no disponible | Publicado por sus autores |
| Jev-Omni 12B | 12 B (aprox.) | no disponible | Multimodal | Decisión calibrada | no disponible | no disponible |
| Qwen3.8-27B thinking | 27 B (aprox.) | no disponible | Multimodal | Generación con thinking | no disponible | no disponible |

La comparativa es limitada: los tres alternativos aparecen solo como referencias en la tabla de resultados de la model card y no se dispone de sus especificaciones completas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni cadenas de razonamiento; solo probabilidades sobre preguntas predefinidas.
- Especialización estrecha: entrenado sobre 99.193 preguntas de tipos concretos (`noul`, `choice`, `score`); el rendimiento fuera de esos formatos no está documentado.
- Calibración dependiente del dominio: las probabilidades pueden degradarse en tareas o interfaces muy distintas de las del dataset de entrenamiento (OmniJev/OneJev-Data).
- Idiomas: no se especifican los idiomas soportados; se desconoce si funciona correctamente en castellano.
- Vídeo solo en el servidor PyTorch de Flide; en llama.cpp/GGUF solo imagen y texto, lo que limita el despliegue ligero.
- Contexto máximo no documentado: no se puede garantizar el manejo de capturas de alta resolución o secuencias largas de vídeo.
- Riesgo de alucinación estructural: al ser un clasificador calibrado, una confianza alta no implica corrección; en producción conviene aplicar umbrales y validación externa.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B puede tener condiciones propias que conviene revisar.
- Sin datos publicados sobre sesgos demográficos, geográficos o de idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OmniJev/OneJev-4B
- Colección OneJev: https://huggingface.co/collections/OmniJev/onejev
- Dataset de entrenamiento: https://huggingface.co/datasets/OmniJev/OneJev-Data
- Demo (Gradio): https://huggingface.co/spaces/BradNLP/OneJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Librería Flide: https://github.com/OmniJev/Flide
- Paper Flide: https://arxiv.org/abs/2610.42148
- Web oficial: https://omnijev.github.io/OneJev/
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- GGUF (mradermacher): https://huggingface.co/mradermacher/OneJev-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variantes: https://huggingface.co/OmniJev/OneJev-0.8B · https://huggingface.co/OmniJev/OneJev-9B · https://huggingface.co/OmniJev/OneJev-27B · https://huggingface.co/OmniJev/OneJev-27B-FP8

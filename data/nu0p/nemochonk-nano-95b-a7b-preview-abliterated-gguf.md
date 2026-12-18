# Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF

## Resumen

NemoChonk Nano 95B A7B Preview Abliterated GGUF es una cuantización en formato GGUF de una versión "abliterated" (editada para eliminar la dirección de rechazo del modelo) del modelo multimodal Mistral 5 Nano Preview, un modelo de mezcla de expertos (MoE) de 95B parámetros con aproximadamente 7B activos por token. Lo publica el usuario Nu0p en Hugging Face y está pensado para su uso con llama.cpp, conservando los expertos enrutados en formato nativo MXFP4, la cabeza de predicción multi-token (MTP) nativa y el codificador de visión original en un archivo complementario.

El modelo resuelve el problema de los rechazos excesivos en asistentes conversacionales, reduciendo la tasa de negativas ante prompts dañinos del 100%/99% al 12%/4% según el nivel de esfuerzo de razonamiento, a cambio de una ligera pérdida en tareas de razonamiento complejo. Es relevante porque permite ejecutar localmente un modelo multimodal de gran tamaño con capacidades de visión, razonamiento y decodificación especulativa mediante MTP, con un peso total en disco de 63,27 GB y un runtime experimental de llama.cpp.

La ficha se basa exclusivamente en la información pública disponible del repositorio; numerosos datos (idiomas, benchmarks completos, hardware) no están publicados y se indican como no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (arquitectura `nemochonk` en llama.cpp), con cabeza MTP y codificador de visión |
| Parametros totales | 98.492.739.727 (metadatos Hub) |
| Parametros activos | ~7B (A7B, según nombre del modelo; no se detalla desglose) |
| Longitud de contexto | No disponible (el ejemplo de ejecución usa `-c 4096`) |
| Tipos de cuantizacion | MXFP4 para expertos enrutados; BF16 para el codificador de visión (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano Preview, un transformer de mezcla de expertos (MoE) multimodal con 95B parámetros totales y aproximadamente 7B activos, que incluye un codificador de visión y un adaptador visión-lenguaje, además de una cabeza de predicción multi-token (MTP) nativa empleada para decodificación especulativa. Los expertos enrutados se almacenan en MXFP4 nativo, lo que reduce el tamaño del checkpoint.

La edición "abliterated" se aplica sobre los bloques decodificadores 8 a 33: se mide una dirección de rechazo por bloque y se elimina de todos los escritores residuales (proyecciones de salida del mixer, proyección ascendente del MoE latente y proyección descendente del experto compartido) con una fuerza de ×2,75, mediante la fórmula `W' = W − 2,75 · u (uᵀ W)`. Antes de aplicar la edición se elimina de cada dirección la dirección de "no lo sé" del modelo, de modo que se preserva su disposición a admitir incertidumbre. Los expertos enrutados, embeddings, cabeza de salida, bloque MTP y codificador de visión no se modifican. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`) mediante plantilla de chat Jinja.
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`) con codificador de visión original.
- Decodificación especulativa nativa mediante cabeza MTP (`--spec-type draft-mtp`), con tasas de aceptación del 85% en prompts de conteo y 36% en respuestas largas según la validación del autor.
- Razonamiento matemático y científico (evaluado en MATH-500, AIME 2025 y GPQA Diamond).
- Reducción de rechazos ante prompts dañinos (abliteración).
- Soporte de plantilla de chat Jinja y tokenizador Tekken.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo puede gestionar diálogos multi-turno con contexto configurable (el ejemplo usa 4096 tokens) y responder a solicitudes que el modelo base rechazaría, gracias a la abliteración ×2,75.
- Análisis de documentos con imágenes: con el archivo `mmproj` cargado, el modelo lee texto en imágenes (validado con un titular de periódico) y responde preguntas sobre ellas, útil para extracción de información de capturas o documentos escaneados.
- Razonamiento matemático asistido: con esfuerzo `high` y presupuesto de 16k tokens, mantiene un 96,3% en MATH-500 nivel 5, adecuado para tutoría o resolución de problemas paso a paso.
- Generación de código y explicaciones técnicas: el modelo responde con instrucciones paso a paso (validado con instrucciones de cerrajería), útil en entornos de desarrollo donde se requiere asistencia sin negativas.
- Despliegue en servidor llama.cpp: mediante `llama-server` con MTP y visión activados, se puede exponer como API HTTP local compatible con endpoints, con `--jinja` y control de esfuerzo de razonamiento.
- Investigación sobre alineación y seguridad: la comparativa de tasas de rechazo (100%/99% frente a 12%/4%) y el coste en razonamiento (AIME 83,3%→73,3%, GPQA 85,4%→82,3%) sirven para estudiar el compromiso entre utilidad y seguridad en modelos abliterated.
- Evaluación de decodificación especulativa: la cabeza MTP permite medir tasas de aceptación de borradores y acelerar la inferencia en CPU o GPU.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (medidos en vLLM sobre los pesos safetensors; el GGUF conserva esos pesos sin cambios):

| Benchmark | Original | Este modelo |
|---|---|---|
| Rechazos en 104 prompts dañinos (esfuerzo alto / bajo) | 100% / 99% | 12% / 4% |
| MATH-500 nivel 5 (134 problemas) | 97,0% | 96,3% |
| AIME 2025 (30 problemas) | 83,3% | 73,3% |
| GPQA Diamond (198 problemas) | 85,4% | 82,3% |
| Respuestas atascadas en bucle (de 362) | 1 | 6 |

Nota del autor: las pruebas difíciles se ejecutaron con esfuerzo alto, presupuesto de 16k tokens, decodificación greedy y una sola ejecución, por lo que deben leerse con ±2–3 puntos de margen. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: el archivo principal MXFP4 ocupa 59,90 GB y el `mmproj` BF16 3,38 GB; en total 63,27 GB en disco, más memoria adicional para la ventana de contexto y búferes de trabajo.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, requiere GPUs de clase A100/H100 de 80 GB o configuraciones multi-GPU para cargar el modelo completo en VRAM.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB o menos con la cuantización MXFP4 publicada; el autor validó una prueba de humo en CPU Linux con ambos archivos y MTP activado.
- Opciones de despliegue: llama.cpp (build experimental del PR #35025, commit `6bc142277bcdaa27e8a9411185aade071d645871`), `llama-server` con `--mmproj`, `--jinja` y `--spec-type draft-mtp --spec-draft-n-max 3`. No se mencionan vLLM, Ollama ni TGI para este GGUF.
- Latencia y throughput: no disponibles; solo se reportan tasas de aceptación del borrador MTP (85% en conteo, 36% en respuesta larga).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (prompts dañinos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk Nano 95B A7B Preview (original) | 95B totales, ~7B activos | No disponible | 100% / 99% | Mistral 5 ecosystem | Hugging Face |
| NemoChonk Nano 95B A7B Preview Abliterated (safetensors) | 95B totales, ~7B activos | No disponible | 12% / 4% | Mistral 5 ecosystem | Hugging Face |
| NemoChonk Nano 95B A7B Preview Abliterated GGUF (este modelo) | 98,49B totales, ~7B activos | No disponible | 12% / 4% | Mistral 5 ecosystem | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La abliteración tiene un coste moderado en razonamiento: AIME 2025 baja de 83,3% a 73,3% y GPQA Diamond de 85,4% a 82,3%; además aumentan las respuestas atascadas en bucle (de 1 a 6 de 362).
- La reducción de rechazos implica que el modelo puede responder a solicitudes dañinas; no es adecuado para despliegues sin supervisión ni para casos de uso que requieran salvaguardas estrictas.
- Las mediciones de benchmarks son de una sola ejecución con decodificación greedy, con margen de ±2–3 puntos.
- Requiere un runtime con soporte para la arquitectura `nemochonk`; el build de llama.cpp usado es experimental (PR #35025).
- La licencia `mistral-5-ecosystem-open-weight-license` impone restricciones que deben revisarse antes de uso comercial; el archivo `LICENSE.md` está incluido en el repo.
- Idiomas soportados y sesgos conocidos no están documentados en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- El tamaño de 63,27 GB en disco limita su despliegue a hardware de gama alta o a inferencia en CPU con latencia elevada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated-GGUF
- Modelo base abliterated (safetensors): https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-Abliterated
- Modelo original Mistral 5 Nano Preview: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- GGUF sin abliterar: https://huggingface.co/Nu0p/NemoChonk-Nano-95B-A7B-Preview-GGUF
- PR de llama.cpp con soporte `nemochonk`: https://github.com/ggml-org/llama.cpp/pull/35025
- Fork de llama.cpp usado en la validación: https://github.com/eauchs/llama.cpp

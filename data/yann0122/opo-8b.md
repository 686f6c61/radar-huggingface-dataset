# Yann0122/OPO-8B

## Resumen

OPO-8B es un modelo de visión-lenguaje de 8.767 millones de parámetros desarrollado por Yann0122, presentado como el artefacto principal del artículo "Learning Where to Look: Observation Policy Optimization for Thinking with Images" (NeurIPS 2026). Se construye mediante ajuste fino sobre Qwen3-VL-8B-Instruct y su objetivo es mejorar la percepción visual de alta resolución aprendiendo a decidir dónde mirar: el modelo emplea herramientas de zoom sobre la imagen para adquirir evidencia visual fina antes de responder.

La innovación central es la optimización de política de observación (OPO), que combina ramificación de observaciones guiada por incertidumbre y atribución de ventaja localizada en la evidencia. En lugar de procesar la imagen completa a una resolución fija, el modelo aprende una política de recortes y ampliaciones que maximiza la información útil para la tarea. Esto lo hace relevante para tareas de percepción en imágenes de alta resolución (4K y 8K), donde los modelos base suelen degradarse al reescalar.

El modelo se distribuye en formato safetensors para transformers, con un repositorio de 35,1 GB, y está etiquetado como compatible con endpoints. La información pública es escasa: no se declaran idiomas, licencia ni detalles completos de entrenamiento más allá de lo indicado en la model card y el artículo asociado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer visión-lenguaje (base Qwen3-VL-8B-Instruct) con política de observación aprendida |
| Parámetros totales | 8.767.123.696 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

OPO-8B parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagen y texto para generar respuestas. Sobre esa base, el ajuste introduce una política de observación entrenada con aprendizaje por refuerzo: el modelo aprende a emitir llamadas a una herramienta de zoom-in sobre regiones de la imagen, de modo que la respuesta final se apoya en evidencia visual localizada en lugar de una única pasada global.

El método descrito en la model card combina dos componentes: ramificación de observaciones guiada por incertidumbre, que explora recortes candidatos cuando la predicción es ambigua, y atribución de ventaja localizada en la evidencia, que asigna la recompensa de RL a las observaciones concretas que contribuyeron al acierto. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO adicionales más allá del esquema de RL descrito.

## Capacidades

- Generación de texto e image-text-to-text: responde preguntas sobre imágenes combinando entrada visual y textual.
- Razonamiento visual de alta resolución: emplea zoom-in iterativo para leer detalles finos en imágenes 4K y 8K.
- Uso de herramientas (tool use): integra una herramienta de observación/zoom como parte del bucle de razonamiento.
- Razonamiento multi-paso: encadena observaciones antes de emitir la respuesta final.
- Percepción espacial y de atributos: evaluado en las subtareas Attr. y Spatial del benchmark V*.
- Capacidades conversacionales heredadas de Qwen3-VL-8B-Instruct.
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Capacidades multilingües: no disponible.

## Casos de uso

- Inspección de documentación técnica en alta resolución: el modelo amplía regiones de planos, esquemas o diagramas para leer cotas y etiquetas pequeñas antes de responder, aprovechando su política de zoom.
- Análisis de imágenes satelitales o aéreas: permite localizar objetos pequeños mediante recortes sucesivos, útil en tareas de teledetección donde la resolución completa excede la ventana del modelo.
- Verificación de interfaces y capturas de pantalla: puede ampliar elementos de UI para leer texto diminuto y comprobar estados, integrándose en pipelines de QA visual.
- Revisión de imágenes médicas de alta resolución: el zoom guiado por incertidumbre ayuda a inspeccionar regiones de interés, siempre como apoyo y no como sustituto del criterio clínico.
- Extracción de datos de tablas e infografías densas: el modelo localiza celdas y cifras mediante observaciones dirigidas, reduciendo errores de lectura en documentos escaneados a gran resolución.
- Control de calidad industrial: inspección de defectos en imágenes de alta resolución de líneas de producción, ampliando zonas sospechosas antes de clasificar.
- Asistencia en investigación con figuras científicas: interpretación de gráficos y figuras complejas ampliando ejes, leyendas y anotaciones.

## Benchmarks y rendimiento

Resultados de precisión (%) en benchmarks de percepción de alta resolución, según la model card. Los valores no disponibles se indican con "–".

| Modelo | Herramienta | Parám. | V* Attr. | V* Spatial | V* Overall | HR-Bench 4K FSP | HR-Bench 4K FCP | HR-Bench 4K Overall | HR-Bench 8K FSP | HR-Bench 8K FCP | HR-Bench 8K Overall |
|---|---|---|---|---|---|---|---|---|---|---|---|
| GPT-5 mini | – | – | – | – | 78,6 | – | – | 78,6 | – | – | 74,4 |
| GPT-5.2 | – | – | – | – | 75,9 | – | – | – | – | – | – |
| Claude Opus 4.6 | – | – | – | – | 66,5 | – | – | – | – | – | – |

No se han publicado en la información disponible los resultados del propio OPO-8B ni del resto de comparativas de la tabla original; solo se dispone de las filas de modelos cerrados mostradas arriba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo denso de ~8,8B parámetros en bf16, se requieren del orden de 17-18 GB solo para pesos, más memoria para activaciones y caché KV de visión.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en bf16 con margen. En consumer, una RTX 4090 (24 GB) puede alojar los pesos en bf16, aunque el procesamiento de imágenes de alta resolución añade presión de memoria.
- Consumer GPU: viable en GPUs de 24 GB en bf16; en 16 GB requeriría cuantización, cuyos formatos no están documentados en la información disponible.
- Opciones de despliegue: transformers (librería declarada) y endpoints compatibles; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPO-8B | 8,77B | no disponible | VLM con política de observación y zoom | no disponible | Hugging Face (Yann0122/OPO-8B) |
| Qwen3-VL-8B-Instruct | ~8B | no disponible | VLM base instruct | no disponible | Hugging Face (Qwen) |
| GPT-5 mini | no disponible | no disponible | VLM propietario | propietaria | API |
| Claude Opus 4.6 | no disponible | no disponible | VLM propietario | propietaria | API |

La comparación directa con el modelo base Qwen3-VL-8B-Instruct es la más relevante, ya que OPO-8B es un ajuste fino del mismo; sin embargo, la información disponible no incluye los resultados de ese modelo base en los benchmarks mostrados.

## Limitaciones y advertencias

- La licencia no está declarada en la información disponible; no se puede asumir uso comercial sin verificar los términos del autor y del modelo base Qwen3-VL-8B-Instruct.
- No se declaran idiomas soportados; el comportamiento multilingüe es incierto.
- No se especifica la longitud de contexto, lo que dificulta planificar despliegues con entradas largas.
- El modelo depende de una herramienta de zoom; sin ese componente en el entorno de despliegue, su ventaja en alta resolución puede no materializarse.
- Riesgo de alucinación inherente a los VLM, especialmente en imágenes de baja calidad o regiones ambiguas.
- Sesgos no documentados: no se detallan evaluaciones de sesgo ni de robustez.
- El número de descargas (105) y likes (1) es bajo, lo que sugiere poca validación comunitaria.
- No hay datos publicados de latencia, throughput ni consumo de memoria para producción.
- Al ser un ajuste fino con RL sobre percepción, puede degradar capacidades generales del modelo base no relacionadas con la tarea visual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yann0122/OPO-8B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Artículo referenciado (arXiv:2611.04943): https://arxiv.org/abs/2611.04943

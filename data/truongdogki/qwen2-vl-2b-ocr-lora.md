# truongdogki/qwen2-vl-2b-ocr-lora

## Resumen

`truongdogki/qwen2-vl-2b-ocr-lora` es un ajuste fino (fine-tuning) del modelo multimodal Qwen2-VL-2B-Instruct, publicado por el usuario truongdogki en Hugging Face. El nombre del repositorio sugiere una especialización en tareas de reconocimiento óptico de caracteres (OCR), aunque la model card no documenta explícitamente el conjunto de datos ni los objetivos de entrenamiento. El modelo base es la versión de 2 mil millones de parámetros de Qwen2-VL en formato cuantizado de 4 bits, distribuida por Unsloth para facilitar el entrenamiento con recursos limitados.

Qwen2-VL es la familia de modelos visión-lenguaje de Alibaba Cloud (equipo Qwen), diseñada para procesar imágenes y texto de forma conjunta con soporte de contexto largo y comprensión de documentos. Este ajuste concreto se ha realizado con la librería Unsloth, que acelera el entrenamiento de modelos grandes mediante kernels optimizados y cuantización, y emplea TRL para el bucle de entrenamiento.

La relevancia de esta ficha radica en que ejemplifica el flujo típico de especialización de un VLM pequeño (2B) para una tarea concreta como el OCR, con licencia Apache 2.0 y un tamaño de repositorio de 0,1 GB, lo que lo hace desplegable en hardware modesto. No obstante, la documentación publicada es mínima y no incluye métricas, composición del dataset ni detalles de hiperparámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), basada en Qwen2-VL |
| Parámetros totales | 2 mil millones (modelo base Qwen2-VL-2B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2-VL-2B soporta contexto largo, pero no se confirma en esta ficha) |
| Tipos de cuantización | el modelo base está en bnb-4bit; el ajuste se distribuye en safetensors (precisión no especificada) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2-VL, un transformer multimodal que combina un codificador visual con un modelo de lenguaje para procesar imágenes y texto de forma conjunta. La versión base de 2B parámetros emplea atención estándar y está diseñada para tareas de comprensión de documentos, gráficos e imágenes. El ajuste se ha realizado sobre la variante cuantizada a 4 bits de Unsloth (`unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit`), lo que permite entrenar con menor huella de memoria.

Según la model card, el entrenamiento se llevó a cabo con Unsloth, que afirma un entrenamiento "2x más rápido", y con la librería TRL. No se especifican el número de tokens de entrenamiento, la composición del dataset, si se aplicaron técnicas de RLHF o DPO, ni los hiperparámetros empleados. Tampoco se documenta si se congelaron capas del codificador visual o del modelo de lenguaje durante el ajuste. La información disponible es insuficiente para evaluar la calidad o el alcance del fine-tuning.

## Capacidades

- Generación de texto y razonamiento multimodal: al derivar de Qwen2-VL-2B-Instruct, conserva la capacidad de responder preguntas sobre imágenes.
- Procesamiento de imágenes y documentos: el nombre del repositorio indica especialización en OCR, aunque no se detalla el alcance exacto.
- Comprensión de texto en imágenes: potencial extracción de texto de capturas, escaneos o fotografías.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada (el modelo base Qwen2-VL lo soporta, pero no se verifica en este ajuste).
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: la model card declara únicamente inglés (`en`); no se confirma soporte de otros idiomas.
- Capacidades especiales (thinking mode, visión, audio): visión confirmada por el modelo base; audio no disponible; thinking mode no disponible.

## Casos de uso

- Digitalización de documentos escaneados: el modelo puede recibir una imagen de un documento y devolver el texto extraído, aprovechando su especialización declarada en OCR. Adecuado para facturas, formularios o tickets en inglés.
- Extracción de texto de capturas de pantalla: útil en herramientas de accesibilidad o automatización que necesiten convertir imágenes de interfaz en texto editable.
- Procesamiento de imágenes en pipelines de datos: integrable en flujos que requieran transcribir texto de imágenes antes de un análisis posterior (por ejemplo, indexación de archivos PDF escaneados).
- Asistencia en la revisión de documentos: el modelo puede leer una imagen y responder preguntas sobre su contenido textual, lo que sirve para tareas de verificación o resumen.
- Prototipado rápido en investigación: su tamaño de 2B y licencia Apache 2.0 permiten experimentar con OCR multimodal en entornos con GPU de consumo.
- Automatización de tareas de oficina: conversión de imágenes de notas, pizarras o etiquetas a texto para su inclusión en bases de datos o sistemas de gestión.
- Educación y accesibilidad: transcripción de material visual a texto para lectores de pantalla o sistemas de apoyo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 2B parámetros, en precisión de 16 bits requiere aproximadamente 4-5 GB de VRAM; en cuantización de 4 bits, alrededor de 2-3 GB (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: NVIDIA RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100 o H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 6-8 GB de VRAM para cuantizaciones bajas.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag presente), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no confirmado). Unsloth sugiere compatibilidad con su propio ecosistema.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| truongdogki/qwen2-vl-2b-ocr-lora | 2B | no disponible | Apache 2.0 | Hugging Face |
| Qwen2-VL-2B-Instruct (base) | 2B | contexto largo (según documentación de Qwen) | Apache 2.0 | Hugging Face |
| Qwen2-VL-7B-Instruct | 7B | contexto largo | Apache 2.0 | Hugging Face |
| Otros VLM pequeños (p. ej., Florence-2, PaliGemma) | 0,2-3B | variable | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo para este ajuste concreto.

## Limitaciones y advertencias

- Documentación mínima: la model card no describe el dataset, los hiperparámetros ni las métricas, lo que impide evaluar la calidad real del ajuste.
- Riesgo de alucinación: como todo modelo generativo, puede inventar texto que no aparece en la imagen, especialmente en documentos con baja calidad o tipografías complejas.
- Sesgos conocidos: no documentados por el autor; hereda los sesgos del modelo base Qwen2-VL.
- Limitaciones de idioma: la model card declara solo inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de los datos de entrenamiento (no especificados).
- Caveat para producción: al ser un ajuste con 0 descargas y 0 likes, no hay evidencia de validación por la comunidad; se recomienda evaluar exhaustivamente antes de desplegarlo.
- El nombre del repositorio incluye "lora", pero no se confirma si los pesos distribuidos son un adaptador LoRA o el modelo fusionado; el tamaño de 0,1 GB sugiere que podría tratarse de un adaptador, lo que requeriría cargar el modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/truongdogki/qwen2-vl-2b-ocr-lora
- Modelo base: https://huggingface.co/unsloth/Qwen2-VL-2B-Instruct-unsloth-bnb-4bit
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- Qwen2-VL (familia de modelos): no disponible en la información proporcionada.

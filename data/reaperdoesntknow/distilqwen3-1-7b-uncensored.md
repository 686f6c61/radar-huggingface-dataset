# reaperdoesntknow/DistilQwen3-1.7B-uncensored

## Resumen

DistilQwen3-1.7B-uncensored es un ajuste fino de tipo SFT del modelo destilado reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B, publicado por el usuario reaperdoesntknow dentro de la serie DistilQwen3 de Convergent Intelligence LLC (Research Division). Se distribuye en formato safetensors para la librería transformers, con 2.031.739.904 parámetros totales (unos 2,03 mil millones) y un repositorio de 4,1 GB. Su propósito declarado, según el nombre y las etiquetas, es ofrecer una variante de 1,7B con menor filtrado de contenido (uncensored) orientada a entornos edge.

El modelo encadena dos etapas de entrenamiento: una destilación por conocimiento desde un modelo mayor denominado 30B-A3B (etiquetas knowledge-distillation, distillation y convergentintel) y un ajuste supervisado posterior (SFT, con la librería TRL) que da lugar a esta variante. La model card no documenta quién lo desarrolló, los idiomas soportados, la licencia ni los datos de entrenamiento, por lo que la mayor parte de la ficha debe marcarse como no disponible.

Su relevancia práctica es limitada: con 2,03B parámetros y un peso de 4,1 GB, es apto para inferencia en GPU de consumo, pero la ausencia de licencia explícita, la falta total de evaluación publicada y el carácter uncensored lo convierten en un candidato solo para experimentación y evaluación interna, no para producción sin revisión legal y de seguridad previa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles no disponibles) |
| Parámetros totales | 2.031.739.904 (aproximadamente 2,03B) |
| Parámetros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información; los pesos safetensors admiten cuantización posterior a 4 y 8 bits con herramientas estándar |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Librería | transformers |
| Pipeline | text-generation |
| Modelo base | reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B |
| Tamaño del repositorio | 4,1 GB |
| Descargas acumuladas | 2.025 |
| Likes | 0 |
| Fecha de creación | 2026-03-25 |
| Última actualización | 2026-12-28 |

## Arquitectura y entrenamiento

No se ha publicado detalle de arquitectura en la model card, que es la plantilla automática de Hugging Face sin cumplimentar. Las etiquetas indican que el modelo pertenece a la familia Qwen3 (transformer decoder-only) y que se ha entrenado con TRL en modalidad SFT. El modelo base es reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B, lo que implica una cadena previa de destilación de conocimiento desde un modelo denominado 30B-A3B; las etiquetas incluyen distillation, knowledge-distillation, convergentintel y edge.

La model card incluye una sección titulada Discrepancy Calculus (DISC) que describe un marco de medida y teoría de la medida para descomponer la distribución de salida del profesor en componentes suaves (AC), de salto y de Cantor, con un operador de discrepancia definido como el límite del promedio ponderado de la diferencia absoluta entre valores de la función. El texto de la tarjeta está truncado, por lo que no se conoce la definición completa ni su aplicación concreta al entrenamiento. No constan datos de entrenamiento (número de tokens, composición del dataset), ni uso de RLHF, DPO o decodificación especulativa.

## Capacidades

- Generación de texto en modo conversacional (la model card no detalla ninguna otra capacidad).
- Ajuste SFT sobre un modelo destilado de la familia Qwen3, lo que sugiere herencia de las capacidades base de Qwen3, aunque no están documentadas en la información proporcionada.
- Variante uncensored: el nombre indica menor aplicación de filtros de contenido, sin especificar el mecanismo.
- Soporte de tool calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Evaluación de técnicas de destilación: el modelo sirve como artefacto para reproducir y comparar la cadena de destilación desde un 30B-A3B a un 1,7B y medir la degradación de capacidades por etapa, dado que existe un modelo base identificado y trazable.
- Prototipado en local en GPU de consumo: con 2,03B parámetros y 4,1 GB en safetensors, se puede cargar en una RTX 4090 o incluso en GPU de 8-12 GB tras cuantización a 4 bits, para pruebas de generación de texto en escritorio.
- Investigación sobre comportamiento uncensored: permite estudiar la diferencia entre un modelo SFT convencional y su variante uncensored en cuanto a rechazos, sesgo y seguridad, siempre que se haga en un entorno controlado y con revisión ética.
- Experimentos de despliegue edge: las etiquetas edge y distillation indican orientación a dispositivos con recursos limitados; el modelo puede servir para medir latencia y memoria en plataformas de borde.
- Base para fine-tuning adicional: al ser un checkpoint SFT completo en safetensors, se puede partir de él para ajustes posteriores en dominios concretos con TRL.
- Docencia y formación técnica: puede utilizarse en ejercicios sobre pipelines de SFT, cuantización y evaluación de modelos pequeños, siempre advirtiendo al alumnado de la ausencia de licencia y de evaluación publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye la sección de evaluación cumplimentada ni comparativas con modelos similares; tampoco constan métricas de latencia, throughput o consumo de memoria reportadas por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: del orden de 4-5 GB solo para pesos, más memoria para caché KV y activaciones; con 4,1 GB de repositorio la estimación es aproximada y no está confirmada por el autor.
- VRAM en cuantización a 4 bits: aproximadamente 1,5-2 GB para pesos, aunque no se distribuyen pesos cuantizados en el repositorio.
- GPU recomendadas: para bf16, tarjetas con al menos 8 GB (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4090); para cuantización 4 bits, GPUs de 6-8 GB como RTX 2070 o RTX 3060.
- Cabe en GPU de consumo: sí, con cuantización a 4 u 8 bits en tarjetas desde 6-8 GB de VRAM; en fp16 requiere 8 GB o más.
- Opciones de despliegue: transformers (nativo), text-generation-inference (la etiqueta text-generation-inference está presente), endpoints compatibles (tag endpoints_compatible); llama.cpp y Ollama requerirían conversión previa a GGUF, no disponible en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored (este) | 2,03B | no disponible | no disponible | Hub HF, 2.025 descargas | SFT de un Qwen3-1.7B destilado desde un 30B-A3B; sin benchmarks |
| Qwen3-1.7B (base oficial de la familia) | 1,7B | no disponible en esta ficha | no disponible en esta ficha | Hub HF | Modelo de referencia de la familia; no se dispone de datos concretos en la información proporcionada |
| reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B (modelo base) | no disponible | no disponible | no disponible | Hub HF | Etapa previa de destilación de la que deriva este modelo |
| Qwen3-30B-A3B (profesor referido en el nombre) | no disponible | no disponible | no disponible | Hub HF | Modelo mayor citado en el nombre del checkpoint destilado; no confirmado como enlace |

La comparativa con estas alternativas no puede completarse con datos verificados: la información disponible no incluye contexto, licencia ni resultados de benchmarks para ninguno de los modelos citados.

## Limitaciones y advertencias

- Licencia no disponible: sin licencia explícita no se puede asumir uso comercial permitido; cualquier despliegue en producción requiere aclaración legal previa.
- Model card sin cumplimentar: quién lo desarrolló, dados de entrenamiento, idiomas, hiperparámetros y evaluación figuran como "More Information Needed". La información técnica fiable se limita a los metadatos del Hub.
- Riesgo de alucinación: no evaluado por el autor. En un modelo de 2,03B destilado y después ajustado con SFT, el riesgo de alucinación es relevante y debe medirse antes de cualquier uso.
- Etiqueta uncensored: implica menor filtrado de contenido, con riesgo elevado de generar respuestas inapropiadas o inseguras; requiere moderación externa y revisión ética antes de exponerlo a usuarios.
- Sesgos conocidos: no disponibles; no hay análisis publicados ni evaluación demográfica.
- Contexto e idiomas: no disponibles; no se debe asumir la ventana de contexto ni el soporte multilingüe de la familia Qwen3 sin verificación empírica.
- Origen del entrenamiento: el modelo destilado del que deriva cita un marco matemático (Discrepancy Calculus) cuya descripción en la tarjeta está truncada y no permite verificar su idoneidad ni reproducibilidad.
- Dataset y procedimiento de entrenamiento no documentados: imposibilita auditar la procedencia de los datos ni reproducir el ajuste.
- Uso en producción: desaconsejado sin benchmarking propio, revisión de licencia y evaluación de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B
- Perfil del autor (serie DistilQwen3): https://huggingface.co/reaperdoesntknow
- Paper citado en los metadatos (Lacoste et al., 2019, cálculo de impacto ambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML mencionada en la model card: https://mlco2.github.io/impact
- No se han encontrado en la información proporcionada otros enlaces a papers, blogs, repositorios o demos del modelo.

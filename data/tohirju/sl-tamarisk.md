# Tohirju/sl-tamarisk

## Resumen

`Tohirju/sl-tamarisk` es un modelo de texto publicado en Hugging Face por el usuario Tohirju, con arquitectura declarada `qwen3_5_text` y un total de 8.953.803.264 parámetros según los metadatos del Hub (aproximadamente 8,95 mil millones). El repositorio ocupa 17,9 GB y los pesos se distribuyen en formato safetensors, lo que es coherente con un modelo de ese tamaño almacenado en precisión de 16 bits.

El modelo está sujeto a una licencia de tipo `other` y su acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de poder descargarlo. No se han publicado en la información disponible datos sobre pipeline, idiomas soportados, longitud de contexto ni proceso de entrenamiento, y el repositorio no registra descargas ni likes en el momento de la consulta.

Su relevancia es limitada por ahora: se trata de un checkpoint derivado o ajustado sobre la familia Qwen 3.5 en su variante de texto, pero sin documentación técnica pública que permita evaluar su calidad, su licencia efectiva para uso comercial ni sus capacidades reales. Cualquier evaluación seria requiere solicitar acceso al repositorio y revisar la model card completa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer de texto de la familia Qwen 3.5) |
| Parametros totales | 8.953.803.264 (~8,95 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible |
| Licencia | other (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 17,9 GB |
| Pipeline declarado | no disponible |
| Acceso | gated (restringido) |

## Arquitectura y entrenamiento

La única referencia arquitectónica disponible es la etiqueta `qwen3_5_text`, que apunta a la variante de solo texto de la familia Qwen 3.5. Con 8,95 mil millones de parámetros, el modelo se sitúa en la categoría de modelos densos de tamaño medio, comparable en escala a la clase 7B-9B. No se dispone de información sobre el número de capas, dimensiones de atención, mecanismo de atención (estándar o lineal), ni sobre si emplea alguna técnica de decodificación especulativa o atención híbrida.

Tampoco hay datos públicos sobre el entrenamiento: no se indica el volumen de tokens, la composición del dataset, ni si hubo fases de ajuste supervisado, RLHF o DPO. Al ser un repositorio de autor individual sin documentación asociada, no es posible determinar si se trata de un fine-tuning, un merge de pesos o una conversión de un modelo base de Qwen 3.5.

## Capacidades

- Generación de texto en el marco de la familia Qwen 3.5, aunque no hay confirmación explícita en la documentación disponible.
- Razonamiento y matemáticas: capacidades esperables por herencia de la familia base, sin verificación publicada.
- Generación de código: no confirmada en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Modo de razonamiento con etiquetas think: no disponible.
- Visión y audio: no disponibles; la etiqueta `qwen3_5_text` indica que es un modelo exclusivamente de texto.

## Casos de uso

- Evaluación interna de checkpoints de la familia Qwen 3.5: el modelo puede servir para comparar el efecto de un ajuste o merge frente al modelo base, siempre que se solicite acceso y se documente el origen de los pesos.
- Generación de texto en entornos de investigación con acceso controlado: al ser un repositorio gated, encaja en flujos donde se requiere trazabilidad de quién descarga los pesos.
- Prototipado de asistentes conversacionales de texto: con ~8,95B parámetros es viable en una GPU de 24 GB en cuantización de 8 bits, aunque la ausencia de datos de contexto impide planificar ventanas largas.
- Experimentos de ajuste fino (fine-tuning) sobre un modelo de tamaño medio: el formato safetensors facilita cargarlo con bibliotecas estándar como Transformers o PEFT para LoRA.
- Sustitución de modelos de la misma escala en pipelines existentes: si el checkpoint resulta ser compatible con la arquitectura Qwen 3.5 text, puede integrarse en servidores de inferencia que ya soporten esa familia.
- Análisis de licencias y cumplimiento: como caso de uso de auditoría, el modelo ilustra la necesidad de revisar licencias `other` y accesos gated antes de incorporar pesos a un producto.
- Benchmarking reproducido: útil como sujeto de pruebas para medir degradación o mejora respecto al modelo base en tareas de texto, una vez obtenido el acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~18 GB en FP16/BF16 para los 8,95B parámetros; ~9-10 GB en cuantización de 8 bits; ~5-6 GB en cuantización de 4 bits (estimaciones teóricas, no verificadas con el modelo).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4080 o GPUs de 12-16 GB para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 en FP16 y en GPUs de 12 GB o más con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama si se generan conversiones a GGUF; Transformers para carga directa de safetensors. No hay confirmación de soporte oficial en ninguna de estas herramientas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tohirju/sl-tamarisk | ~8,95B | no disponible | other (gated) | Restringida, requiere aceptación |
| Qwen 3.5 text (familia base) | variable según variante | no disponible en esta ficha | según variante de Qwen | Pública en Hugging Face |
| Llama 3.1 8B | 8,03B | 128K | Llama Community License | Pública |
| Mistral 7B v0.3 | 7,24B | 32K | Apache 2.0 | Pública |

La comparación es aproximada: no hay datos de rendimiento del checkpoint `sl-tamarisk` que permitan contrastarlo con estas alternativas. La principal diferencia práctica es el acceso restringido y la licencia `other`, frente a licencias públicas y documentadas de los modelos de referencia.

## Limitaciones y advertencias

- Ausencia total de model card técnica: no hay información sobre datos de entrenamiento, contexto, idiomas ni evaluación, lo que impide valorar su calidad.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que puede bloquear descargas automatizadas en pipelines de CI/CD.
- Licencia `other`: las condiciones concretas no están detalladas en la información disponible; es imprescindible revisar el texto completo antes de cualquier uso comercial.
- Riesgo de alucinación: desconocido, al no existir benchmarks ni evaluación publicada.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible; no se listan idiomas soportados.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- Procedencia incierta: al ser un autor individual sin documentación, no se puede verificar si los pesos son un fine-tuning legítimo del modelo base o una conversión no autorizada.
- No se recomienda su uso en producción sin una evaluación propia y una revisión legal de la licencia.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tohirju/sl-tamarisk
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.

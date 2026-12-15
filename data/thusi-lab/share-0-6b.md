# THUSI-Lab/SHARE-0-6B

## Resumen

SHARE-0-6B es un modelo publicado por THUSI-Lab en Hugging Face bajo licencia Apache 2.0 y con acceso restringido (gated), lo que obliga a aceptar las condiciones del repositorio antes de descargar los pesos. El identificador sugiere un modelo de aproximadamente 6.000 millones de parámetros, aunque la ficha del repositorio no detalla la arquitectura ni el número exacto de parámetros totales o activos.

El repositorio ocupa 71,2 GB, un tamaño desproporcionado para un modelo de 6B en precisión estándar (un 6B en BF16 ronda los 12 GB), lo que apunta a la presencia de múltiples checkpoints, pesos en precisión alta, ficheros de entrenamiento o artefactos adicionales. No hay información pública sobre datos de entrenamiento, longitud de contexto, idiomas soportados ni resultados de benchmarks.

Su relevancia actual es limitada por la ausencia de documentación técnica: se trata de un lanzamiento reciente (diciembre de 2026 según los metadatos) con cero descargas y cero likes, sin model card sustantiva ni pipeline declarado. Cualquier evaluación rigurosa requiere acceder al repositorio tras aceptar las condiciones y revisar los ficheros de configuración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre sugiere ~6B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repo de 71,2 GB; probablemente safetensors) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en los metadatos disponibles. El identificador "SHARE-0-6B" sugiere un transformer de aproximadamente 6.000 millones de parámetros, pero no hay confirmación de si se trata de un modelo denso o de mezcla de expertos (MoE), ni de detalles sobre atención, normalización o tokenizador.

Tampoco hay datos sobre el corpus de entrenamiento (número de tokens, composición, filtrado), sobre si se aplicaron técnicas de alineación como RLHF, DPO o RLVR, ni sobre innovaciones técnicas como decodificación especulativa o atención lineal. El tamaño del repositorio (71,2 GB) es la única señal cuantitativa disponible y sugiere la inclusión de artefactos adicionales más allá de un único checkpoint en BF16.

## Capacidades

- No hay información publicada sobre las capacidades del modelo.
- No se confirma soporte de generación de texto, razonamiento, código, matemáticas o visión.
- No se confirma soporte de tool calling ni function calling.
- No se confirma soporte para agentes o razonamiento multi-paso.
- No se confirma capacidad multilingüe ni lista de idiomas.
- No se confirma la existencia de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Evaluación exploratoria de modelos de ~6B: el modelo puede descargarse tras aceptar las condiciones del repositorio y compararse con otros modelos del mismo rango de parámetros en tareas de generación de texto, siempre que se validen primero sus capacidades reales mediante pruebas propias.
- Fine-tuning experimental: con licencia Apache 2.0 y un tamaño manejable en GPUs de gama alta, podría servir como base para ajuste supervisado en dominios específicos, una vez verificada la arquitectura y el formato de los pesos.
- Investigación sobre metodologías de entrenamiento de THUSI-Lab: el repositorio puede interesar a quienes sigan las publicaciones del laboratorio, aunque la falta de model card dificulta reproducir resultados.
- Integración en pipelines de inferencia locales: si los pesos están en safetensors, podría cargarse con vLLM o llama.cpp tras convertirlos a GGUF, pero el despliegue en producción no es recomendable sin benchmarks publicados.
- Benchmarking comparativo interno: útil como punto de comparación frente a modelos de 6-8B consolidados (Qwen, Llama, Mistral) en evaluaciones propias de la organización.
- Docencia y formación: como ejemplo de repositorio gated con licencia permisiva para explicar flujos de acceso y gobernanza de modelos en Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia orientativa para un modelo denso de ~6B, serían necesarios aproximadamente 12-13 GB en BF16, 6-7 GB en cuantización de 8 bits y 4-5 GB en 4 bits; estos cálculos son estimaciones basadas en el nombre y no en datos confirmados del repositorio.
- GPU recomendadas: no disponible. Para un 6B denso en BF16 bastaría una RTX 4090 (24 GB) o una A100/H100 para servir en producción con mayor concurrencia.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 8 GB o más si se cuantiza a 4 bits, pero no confirmado.
- Opciones de despliegue: no disponible. Dependerá del formato de pesos; si son safetensors, vLLM, TGI o llama.cpp (previa conversión a GGUF) serían candidatos habituales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SHARE-0-6B | no disponible (~6B por el nombre) | no disponible | Apache 2.0 | Gated en Hugging Face |
| Qwen2.5-7B | 7,6B | 128K | Apache 2.0 | Abierto |
| Llama-3.1-8B | 8B | 128K | Llama 3.1 Community | Gated en Hugging Face |
| Mistral-7B-v0.3 | 7,2B | 32K | Apache 2.0 | Abierto |

La comparación con modelos consolidados de 7-8B es meramente orientativa: SHARE-0-6B no publica contexto, benchmarks ni arquitectura, por lo que no es posible establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre arquitectura, datos de entrenamiento, contexto ni idiomas, lo que impide evaluar su idoneidad para producción.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; conviene revisar dichas condiciones por si imponen restricciones adicionales más allá de la licencia Apache 2.0.
- Riesgo de alucinación: desconocido, al no existir evaluaciones publicadas.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles.
- Licencia Apache 2.0: permisiva para uso comercial, pero sujeta a las condiciones del acceso gated del repositorio.
- Tamaño del repositorio (71,2 GB): requiere espacio en disco considerable y puede incluir checkpoints redundantes o artefactos de entrenamiento no documentados.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/THUSI-Lab/SHARE-0-6B

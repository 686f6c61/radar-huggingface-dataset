# Pan-Wang-123456/gemma-4-31B-it-ARA-heretic-GGUF

## Resumen

Este repositorio aloja una cuantización GGUF del modelo `gemma-4-31B-it-ARA-heretic`, un derivado de la familia Gemma 4 de Google en su variante instruct de 31B de parámetros, ajustado posteriormente mediante técnicas de "abliteración" o "heretización" (eliminación o reducción de los mecanismos de rechazo del modelo alineado original). El autor del repositorio, Pan-Wang-123456, no es el creador del modelo: se trata de un espejo de servicio del repositorio de mradermacher, publicado como copia de seguridad por si el original se retira o cambia de licencia.

El modelo base cuenta con 30.697.345.596 parámetros según los datos de safetensors, lo que lo sitúa en la franja de 31B. El repositorio incluye únicamente dos archivos: una cuantización Q4_K_M del modelo principal (18,69 GB) y un proyector multimodal en f16 (`mmproj-f16.gguf`, 1,20 GB), lo que indica que el modelo conserva capacidad de visión. La licencia declarada es Apache 2.0.

La relevancia de esta ficha es doble: por un lado, documenta un caso de espejo no oficial de un modelo de terceros, con implicaciones de trazabilidad y licencia; por otro, describe un modelo con capacidades multimodales cuantizado para inferencia local en formato GGUF. No obstante, la información disponible es muy limitada: no hay model card técnica del autor original, no se publican idiomas soportados ni resultados de benchmarks.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (familia Gemma 4, transformer decoder-only, según nomenclatura del modelo base; no confirmado en la información) |
| Parámetros totales | 30.697.345.596 (30,7B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (modelo principal); mmproj en f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de información técnica sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF, DPO u otros) del modelo base. La nomenclatura "it" sugiere una variante instruct, y el sufijo "heretic" indica un proceso de modificación posterior orientado a reducir los rechazos del modelo alineado, pero no se documenta el método concreto empleado.

El único dato estructural verificable es el recuento de parámetros (30,7B) y la presencia de un proyector multimodal separado en formato f16, lo que confirma que el modelo conserva la torre de visión del modelo base. Cualquier afirmación sobre atención lineal, decodificación especulativa u otras innovaciones sería especulativa y no se incluye.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` en el repositorio).
- Capacidad multimodal de visión, inferida de la presencia del archivo `mmproj-f16.gguf`; el alcance exacto no está documentado.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`), lo que sugiere uso mediante APIs de inferencia.
- Comportamiento "heretic": reducción de rechazos respecto al modelo alineado original, según la nomenclatura; sin documentación del método ni de su alcance.
- Soporte de tool calling, agentes, razonamiento multi-paso o modo thinking: no disponible en la información.
- Capacidades multilingües: no disponible.

## Casos de uso

- Inferencia local en estaciones de trabajo: la cuantización Q4_K_M (18,69 GB) permite ejecutar el modelo en GPUs de consumo con 24 GB de VRAM, útil para prototipado sin depender de APIs.
- Procesamiento de documentos con imágenes: el proyector multimodal permite tareas de descripción o extracción de información de capturas y documentos escaneados, aunque el rendimiento real no está documentado.
- Experimentación con modelos desalineados: investigadores interesados en estudiar el efecto de la "abliteración" sobre el comportamiento de rechazo pueden usar este modelo como objeto de análisis comparativo.
- Despliegue en pipelines con llama.cpp: al ser GGUF, se integra en servidores de inferencia basados en llama.cpp u Ollama para servicios conversacionales.
- Evaluación de espejos y procedencia: caso de estudio sobre cómo verificar la trazabilidad de pesos redistribuidos por terceros antes de usarlos en producción.
- Generación de texto conversacional en entornos con requisitos de licencia permisiva: la licencia Apache 2.0 facilita su uso comercial, siempre que se confirme la procedencia y los términos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 19-21 GB para la cuantización Q4_K_M con contexto moderado; el proyector multimodal añade alrededor de 1,2 GB.
- GPU recomendadas: A100 40 GB, H100, L40S o RTX 4090 (24 GB) para la variante Q4_K_M.
- GPU de consumo: cabe en RTX 4090 (24 GB) y RTX 3090 (24 GB); en GPUs de 16 GB requeriría descarga parcial a CPU o cuantizaciones menores no incluidas en este repositorio.
- Opciones de despliegue: llama.cpp, Ollama, servidores compatibles con GGUF; no se incluyen pesos en safetensors ni formatos para vLLM o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-4-31B-it-ARA-heretic (este repo) | 30,7B | no disponible | Apache 2.0 | GGUF Q4_K_M | Espejo no oficial; variante heretic |
| mradermacher/gemma-4-31B-it-ARA-heretic-GGUF | 30,7B | no disponible | Apache 2.0 | GGUF (múltiples cuantizaciones) | Repositorio de origen |
| Modelo Gemma 4 31B it original | 30,7B (presumible) | no disponible | no disponible | no disponible | Base alineada sin modificación heretic |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Repositorio espejo no oficial: el autor no es el creador del modelo; la trazabilidad de los pesos depende del repositorio de origen y del commit referenciado.
- La licencia Apache 2.0 se declara en el espejo, pero debe verificarse contra los términos del modelo base Gemma 4 de Google, que pueden imponer condiciones adicionales de uso.
- La modificación "heretic" implica reducir los rechazos del modelo; esto puede aumentar el riesgo de contenido inapropiado, dañino o no filtrado en producción.
- Riesgo de alucinación no evaluado: no hay benchmarks ni evaluaciones de fiabilidad publicadas.
- Idiomas y longitud de contexto no documentados: no es posible garantizar comportamiento multilingüe ni planificar cargas con contexto largo.
- Solo se incluye una cuantización Q4_K_M: la pérdida de precisión respecto al modelo original no está medida.
- Fecha de creación futura (2026-12-10) y cero descargas: metadatos anómalos que conviene considerar antes de confiar en el repositorio.
- Ausencia de model card técnica, pipeline declarado y datos de entrenamiento: dificulta cualquier auditoría.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Pan-Wang-123456/gemma-4-31B-it-ARA-heretic-GGUF
- Repositorio de origen: https://huggingface.co/mradermacher/gemma-4-31B-it-ARA-heretic-GGUF
- Commit de origen referenciado: `fc33534ae3f26650903a64105512b7bd42841328`

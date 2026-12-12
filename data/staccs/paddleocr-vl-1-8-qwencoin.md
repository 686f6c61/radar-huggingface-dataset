# staccs/PaddleOCR-VL-1.8-Qwencoin

## Resumen
PaddleOCR-VL-1.8-Qwencoin es un repositorio derivado del modelo PaddleOCR-VL-1.8 de PaddlePaddle, publicado por el usuario staccs. Se trata de un modelo de visión-lenguaje especializado en OCR y análisis de documentos (layout, tablas, fórmulas, gráficos, sellos y spotting) construido sobre la familia `PaddleOCRVLForConditionalGeneration` y con arquitectura asociada a ERNIE 4.5 según las etiquetas del autor. Cuenta con 958.588.736 parámetros en formato safetensors bfloat16.

El repositorio se presenta explícitamente como un "open bake" experimental: el autor declara que no es una versión cuantizada ni un modelo "Qwencoin" propiamente dicho, y que el circuito que pretende incorporar no está probado en los pesos de este commit. La model card documenta un proceso de verificación (gate) con filas en estado pendiente o fallido, lo que indica que el artefacto no debe considerarse un modelo validado para producción.

Su relevancia es principalmente documental y de investigación: sirve como base de trabajo para quien quiera experimentar con la familia PaddleOCR-VL y con el pipeline de verificación propuesto, pero no aporta mejoras demostradas sobre el modelo base. La licencia es Apache 2.0 y el modelo base es PaddlePaddle/PaddleOCR-VL-1.8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PaddleOCRVLForConditionalGeneration (model_type: paddleocr_vl), familia asociada a ERNIE 4.5 |
| Parametros totales | 958.588.736 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio (solo bfloat16 full precision) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), 1.79 GiB en un archivo; repo total 5.0 GB |

## Arquitectura y entrenamiento
El modelo se basa en la familia `PaddleOCRVLForConditionalGeneration`, con `model_type: paddleocr_vl`, y las etiquetas del autor lo vinculan a ERNIE 4.5. Es un modelo de imagen-a-texto orientado a tareas de OCR y parseo de documentos. El repositorio no documenta detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO; esa información no está disponible.

La model card indica que este commit es una revisión de tarjeta sin cambios en los pesos ("card revision (no weights changed)") y que no se ha ejecutado una carga completa con `from_pretrained` ni se ha generado ningún token a partir de los checkpoints. El autor describe un "circuito" (sha256, QWork/1, Leanify/1) que pretende incorporar, pero la fila `forward-reads-circuit` del gate figura como fallida y el resto de comprobaciones están pendientes. No hay evidencia de innovaciones técnicas verificadas en este repositorio.

## Capacidades
- OCR y extracción de texto de imágenes y documentos.
- Parseo de documentos con detección de layout.
- Reconocimiento y extracción de tablas.
- Reconocimiento de fórmulas matemáticas.
- Interpretación de gráficos.
- Detección de sellos.
- Spotting (localización de texto en la imagen).
- Conversación multimodal imagen-texto (pipeline image-text-to-text).
- Soporte multilingüe limitado a inglés, chino y otros idiomas según la etiqueta "multilingual".
- Tool calling: la model card menciona un "tool slot" nativo con sintaxis `openai_tools_jinja`, pero el estado del gate indica que no está implementado ni verificado.
- Modo thinking, visión adicional o audio: no disponible.

## Casos de uso
- Digitalización de archivos administrativos: el modelo puede extraer texto y estructura de documentos escaneados, incluyendo tablas y sellos, lo que lo hace adecuado para pipelines de gestión documental.
- Procesamiento de facturas y albaranes: la detección de layout y tablas permite extraer campos estructurados de documentos comerciales.
- Conversión de artículos científicos a Markdown: el reconocimiento de fórmulas y gráficos facilita la transcripción de publicaciones técnicas.
- Extracción de datos de informes financieros: las tablas y gráficos pueden convertirse en datos estructurados para análisis posterior.
- Indexación de documentación escaneada para búsqueda: el texto extraído puede alimentar motores de búsqueda o sistemas RAG.
- Verificación de documentos oficiales: la detección de sellos y la localización de texto (spotting) ayudan a validar autenticidad y presencia de elementos formales.
- Prototipado en investigación sobre OCR multimodal: sirve como base para experimentar con la familia PaddleOCR-VL y el pipeline de verificación del autor, siempre con la cautela de que el gate no está superado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bfloat16: aproximadamente 1.93 GiB totales según la tabla del autor (1.79 GiB de pesos).
- Cabe en GPU de consumo con 24 GB (por ejemplo, RTX 3090 o RTX 4090), en GPU de 36 GB y en 128 GB Strix Halo, según la model card.
- GPU recomendadas: no se especifican modelos concretos más allá de los umbrales de memoria indicados.
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF cuantizado en este repositorio, por lo que llama.cpp u Ollama no están soportados de forma nativa con estos pesos.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming", con PR abiertos y sin tokens generados todavía.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/PaddleOCR-VL-1.8-Qwencoin | 958.588.736 | no disponible | apache-2.0 | Open bake, gate no superado |
| PaddlePaddle/PaddleOCR-VL-1.8 (base) | no disponible en la informacion | no disponible | no disponible en la informacion | Modelo upstream de referencia |
| Otros modelos OCR-VL de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre este repositorio y el modelo base ni con alternativas de la misma categoría.

## Limitaciones y advertencias
- El repositorio es un "open bake" experimental: el autor declara que el circuito no está probado en los pesos y que la comprobación `forward-reads-circuit` falla.
- No se ha ejecutado una carga completa con `from_pretrained` ni se ha generado ningún token a partir de estos checkpoints, según la propia model card.
- No hay GGUF ni cuantizaciones disponibles en el repositorio; solo bfloat16.
- El soporte para ROCm, MLX y MPS está en PR abiertos y no verificado.
- Idiomas limitados a inglés, chino y multilingüe sin detalle; puede haber degradación en otros idiomas.
- Riesgo de alucinación inherente a los modelos de visión-lenguaje, no cuantificado en la información disponible.
- Sesgos conocidos: no disponibles.
- La licencia Apache 2.0 permite uso comercial, pero el estado no validado del artefacto desaconseja su uso en producción.
- No debe confundirse con una versión "Qwencoin" o "Leanify" funcional: el autor retira explícitamente esas afirmaciones para este commit.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/staccs/PaddleOCR-VL-1.8-Qwencoin
- Modelo base: https://huggingface.co/PaddlePaddle/PaddleOCR-VL-1.8
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6

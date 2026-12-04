# thefynnbe/cochlea-ihc-unet2d

## Resumen

Cochlea-ihc-unet2d es un modelo de segmentación de instancias diseñado para identificar células ciliadas internas (inner hair cells, IHC) en imágenes de microscopía de dos fotones de la cóclea de ratón neonatal. Lo desarrolla Federico Ceriani a partir de datos del estudio de De Faveri, Ceriani y Marcotti publicado en Nature Communications en 2025, y lo empaqueta Fynn Beuttenmueller para su distribución en bioimage.io. El modelo parte de un U-Net 2D implementado con MONAI y añade un paso de watershed para separar instancias celulares a partir de la máscara binaria generada por la red.

Se trata de un modelo pequeño y especializado, no de un modelo de lenguaje: su entrada es una imagen 2D monocanal de fluorescencia (por ejemplo, una grabación promediada temporalmente de células marcadas con GCaMP6) y su salida es un mapa de etiquetas de instancias en uint32. Con un tamaño de pesos de 6,55 MB, está pensado para integrarse en flujos de análisis de bioimagen mediante la librería `bioimageio.core` o la CLI de bioimage.io.

Su relevancia radica en que automatiza una tarea de cuantificación celular que de otro modo requeriría segmentación manual, y en que se distribuye con exportaciones a TorchScript y ONNX junto al post-procesado original, lo que facilita su uso en pipelines de análisis reproducibles. No obstante, es un paquete generado por un asistente de IA y no revisado por los autores originales, lo que conviene tener en cuenta antes de usarlo en producción científica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | U-Net 2D (MONAI) con post-procesado watershed |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | en (metadatos del paquete) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch state dict, TorchScript y ONNX |
| Tamaño del modelo | 6,55 MB |
| Entrada | imagen 2D monocanal float32, ejes batch × channel × y × x, mínimo 256×256 con paso 16 |
| Salida | etiquetas de instancia uint32, ejes batch × channel × y × x |
| Framework de empaquetado | bioimageio.spec >= 0.5.12.0, bioimageio.core >= 0.11.0 |

## Arquitectura y entrenamiento

La arquitectura es un U-Net 2D construido con MONAI, orientado a segmentación binaria de células ciliadas internas en imágenes de dos fotones. Sobre la máscara binaria que produce la red se aplica un paso de watershed, tomado del script de inferencia original, que separa las células individuales y genera el mapa de instancias final. El modelo se distribuye con exportaciones a TorchScript y ONNX además del checkpoint original en PyTorch.

Los datos de entrenamiento no están detallados en la información disponible: la model card indica explícitamente "missing" en el apartado de training data y no se especifican número de imágenes, composición del dataset ni si hubo aumentación de datos. El trabajo de referencia es De Faveri, Ceriani y Marcotti (Nature Communications, 2025), sobre actividad espontánea de calcio en la cóclea mamífera pre-auditiva, y el modelo original se publicó en el repositorio `fedeceri/cochlea-hair-cell-binary-segmentation-unet2d`. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, por tratarse de una CNN de segmentación convencional.

## Capacidades

- Segmentación de instancias de células ciliadas internas en imágenes 2D de microscopía de dos fotones.
- Segmentación binaria de células mediante U-Net y separación de instancias mediante watershed.
- Procesamiento de imágenes de fluorescencia de calcio (GCaMP6) en cóclea de ratón neonatal.
- Inferencia en Python mediante `bioimageio.core` (`predict`) o mediante la CLI de bioimage.io.
- Exportación a TorchScript y ONNX para despliegue en distintos entornos de ejecución.
- Entrada flexible en tamaño: dimensiones mínimas de 256×256 con paso de 16 píxeles.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente de visión.

## Casos de uso

- Cuantificación automatizada de células ciliadas internas: el modelo genera etiquetas de instancia que permiten contar y medir células en grabaciones de dos fotones sin segmentación manual, sustituyendo el conteo visual en estudios de desarrollo coclear.
- Análisis de actividad de calcio en estudios de audición: al procesar imágenes promediadas temporalmente de células marcadas con GCaMP6, facilita el seguimiento de la actividad espontánea en la cóclea pre-auditiva descrita en el artículo de referencia.
- Pipelines de bioimagen reproducibles: al integrarse con `bioimageio.core` y la CLI, puede encadenarse en flujos automatizados de procesamiento por lotes de imágenes de microscopía.
- Validación cruzada en laboratorio: sirve como segmentador de referencia para comparar con anotaciones manuales o con otros métodos de segmentación celular en experimentos con ratón neonatal.
- Despliegue en entornos con recursos limitados: con 6,55 MB de pesos y exportación ONNX, puede ejecutarse en estaciones de trabajo convencionales o en servidores de análisis de imágenes sin GPU de gama alta.
- Prototipado de análisis morfológico: las etiquetas de instancia permiten calcular áreas, formas y distribución espacial de las células ciliadas internas para estudios de morfometría coclear.
- Integración en herramientas de bioimage.io: al estar empaquetado según la especificación, puede cargarse directamente desde el Hub en herramientas compatibles y en informes de compatibilidad de la colección bioimage.io.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; con 6,55 MB de pesos y un U-Net 2D, la huella de memoria es muy reducida y probablemente inferior a 1 GB, aunque no se documenta una cifra oficial.
- GPU recomendadas: no se especifican; cualquier GPU con soporte para PyTorch u ONNX Runtime debería ser suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna, dado el tamaño del modelo; no hay requisitos oficiales publicados.
- Opciones de despliegue: `bioimageio.core` (Python), CLI de bioimage.io, TorchScript y ONNX Runtime.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Entrada/salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thefynnbe/cochlea-ihc-unet2d | U-Net 2D + watershed | 6,55 MB | imagen 2D → instancias | Apache 2.0 | Hugging Face Hub / bioimage.io |
| fedeceri/cochlea-hair-cell-binary-segmentation-unet2d | U-Net 2D (original) | no disponible | imagen 2D → máscara binaria | no disponible en la información | Hugging Face Hub |
| Otros segmentadores celulares 2D (p. ej. Cellpose) | no disponible | no disponible | imagen → instancias | no disponible | no disponible |

La comparación se limita al modelo original del mismo autor, que comparte pesos pero no incluye el post-procesado watershed ni las exportaciones a TorchScript y ONNX. No se dispone de datos de rendimiento comparativo con otros segmentadores celulares en la información proporcionada.

## Limitaciones y advertencias

- El paquete fue generado por un asistente de IA (Claude, Anthropic) por encargo de Fynn Beuttenmueller y no ha sido revisado por los autores originales del modelo.
- No está validado para uso diagnóstico ni para fines clínicos.
- Probablemente no generaliza a modalidades de imagen distintas de las presentes en los datos de entrenamiento (microscopía de dos fotones in vivo).
- Entrenado con un tipo celular específico (células ciliadas internas) y una especie concreta (ratón neonatal), lo que limita su aplicabilidad a otras células o especies.
- Dependencia del protocolo de imagen: cambios en la preparación, el marcaje o la adquisición pueden degradar la segmentación.
- Riesgo de sobreconfianza en las salidas: se recomienda validar los resultados en el dataset propio antes de usarlos en producción.
- Los datos de entrenamiento no están documentados ("missing"), lo que dificulta evaluar sesgos y cobertura.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume la responsabilidad de la validación y del cumplimiento de las condiciones de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thefynnbe/cochlea-ihc-unet2d
- Modelo original: https://huggingface.co/fedeceri/cochlea-hair-cell-binary-segmentation-unet2d
- Repositorio GitHub: https://github.com/fedeceri85/cochlea-hair-cell-binary-segmentation-unet2d
- Paper de referencia: https://www.doi.org/10.1038/s41467-024-55519-w
- MONAI: https://www.doi.org/10.5281/zenodo.4323058
- Documentación de bioimageio.core: https://bioimage-io.github.io/core-bioimage-io-python/latest/get-started
- Informes de compatibilidad de bioimage.io: https://bioimage-io.github.io/collection/latest/compatibility/#compatibility-by-resource

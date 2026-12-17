# W751747834/z2probe-mic3-tilebac-weights

## Resumen

Z² Probe — Challenge 1.19 (TileBac) v1.1.0 es un conjunto de pesos de segmentación de imágenes de microscopía electrónica criogénica (cryo-EM) para cuantificar la integridad de la envoltura celular bacteriana. Lo desarrolla el equipo Z² Probe (Kun Zhao y Ziyi Wang, Universidad de Okayama, Japón) como solución al reto TileBac del hackathon Machine Learning for Microscopy Hackathon 3 (MLM3), Challenge 1.19.

El modelo toma montajes de tiles de baja dosis y segmenta las membranas externa e interna (OM/IM) de la envoltura bacteriana, preservando la topología de orden entre ambas. Los pesos se publican como cinco checkpoints `float32` de PyTorch (uno por pliegue de validación cruzada), de aproximadamente 13,2 MB cada uno (63,17 MiB en total), pensados para inferencia con test-time augmentation (TTA) e inversión de la probabilidad media.

Es relevante porque demuestra un enfoque de segmentación robusto con aislamiento estricto de datos: el entrenamiento solo usó los 10 SearchMaps de `tune` del dataset ORNL TileBac y ningún mapa bloqueado o sellado, lo que permite evaluar de forma limpia la generalización en un problema real de microscopía de bajo presupuesto de señal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación en PyTorch (detalles de arquitectura no disponibles) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en `float32` |
| Idiomas soportados | No aplica (modelo de imagen) |
| Licencia | MIT (Copyright (c) 2026 Okayama University) |
| Formato de pesos | PyTorch checkpoints `.pt` (`float32`, 5 ficheros, 66.237.432 bytes en total) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna de la red en la información disponible; el repositorio describe únicamente el esquema de pesos y el procedimiento de inferencia. El modelo se entrenó en PyTorch sobre los 10 SearchMaps de partición `tune` del dataset ORNL TileBac (DOI `10.13139/ORNLNCCS/3025229`), con validación cruzada de 5 pliegues agrupada por mapa. No se usaron mapas de revisión bloqueados ni mapas de test sellados en entrenamiento, parada temprana ni calibración de umbrales.

La innovación principal está en el procedimiento de inferencia: se promedian las probabilidades de los cinco pliegues con probabilidad inversa y TTA ×4, y después se aplica un ajuste (snapping) que preserva la topología de orden entre membrana externa e interna (OM/IM) con umbrales `t_int = 0.50` y `t_bnd = 0.35`, sin prior de anotación. El brazo principal de despliegue se denomina `B1.1-C`.

## Capacidades

- Segmentación semántica de membranas externa e interna (OM/IM) en montajes de tiles cryo-EM de baja dosis.
- Preservación explícita de la topología de orden entre membranas (0,0 % de error de orden OM/IM en el conjunto de revisión bloqueado).
- Inferencia por ensamblado de cinco pliegues con TTA ×4 e inversión de probabilidad.
- Calibración de umbrales y snapping de fronteras para evitar cierres de borde (0 cierres de borde reportados).
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un modelo puramente de visión.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Cuantificación automatizada de integridad de envoltura bacteriana en cribados de cryo-EM: el ensamblado de cinco pliegues con TTA reduce la varianza y permite medir la continuidad de OM/IM en cientos de tiles sin anotación manual.
- Análisis de montajes de baja dosis en estudios de estrés bacteriano: el modelo está entrenado específicamente sobre tiles ultralow-dose, por lo que es adecuado cuando la relación señal-ruido impide usar métodos clásicos de umbralización.
- Priorización de regiones en pipelines de microscopía: como produce mapas de probabilidad por píxel, puede usarse para seleccionar tiles candidatos a revisión humana antes del análisis detallado.
- Control de calidad en adquisición de datos: la métrica de desplazamiento mediano (1,632 px, 3,47 nm) permite detectar derivas o desalineaciones en montajes antes de reconstrucciones posteriores.
- Reproducibilidad de experimentos: los pesos con SHA-256 verificable y descarga fail-closed permiten reproducir exactamente los resultados del reto en entornos de laboratorio.
- Benchmarking de métodos de segmentación: el conjunto de revisión bloqueado (6 mapas, 90 tiles, 235.558 filas elegibles) sirve como referencia para comparar nuevos segmentadores de envoltura bacteriana.

## Benchmarks y rendimiento

Resultados reportados en el conjunto de revisión bloqueado (`prior_exposed_reread`, 6 mapas, 90 tiles, 235.558 filas elegibles):

| Metrica | Valor |
|---|---|
| BF1@5px oficial | 0,7623 (+0,0757 sobre v0.1.0 con prior, 0,6867) |
| Mapas ganados frente a v0.1.0 | 6/6 |
| BF1@5px estricto punto a punto | 0,6287 |
| Cobertura | 80,6 % (frente a 53,9 % de v0.1.0) |
| Desplazamiento mediano | 1,632 px (3,47 nm) |
| Error de orden OM/IM | 0,0 % |
| Cierres de borde | 0 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de segmentación de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; cada checkpoint ocupa 13,2 MB en `float32` y el ensamblado completo 63,17 MiB, por lo que la huella de pesos es mínima y el consumo dominante será el de las activaciones de los tiles de entrada.
- GPU recomendadas: no disponibles; por el tamaño de los pesos, cualquier GPU consumer con suficiente memoria para los tiles de entrada debería ser viable.
- Cabe en GPU consumer: sí, presumiblemente en cualquier GPU con varios GB de VRAM; no se especifican modelos concretos.
- Opciones de despliegue: PyTorch nativo; el repositorio proporciona `scripts/fetch_v11_weights.py` para descarga verificada por SHA-256. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Z² Probe TileBac v1.1.0 | Segmentación cryo-EM | No disponible | No aplica | BF1@5px 0,7623 en revisión bloqueada | MIT | Pesos en Hugging Face, código en GitHub |
| Z² Probe TileBac v0.1.0 | Segmentación cryo-EM | No disponible | No aplica | BF1@5px 0,6867 | MIT (según repositorio del autor) | Referenciado en la model card |
| Otros segmentadores de envoltura bacteriana | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables de terceros en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el entrenamiento se restringió a 10 SearchMaps de `tune` del dataset ORNL TileBac, por lo que la generalización a otros microscopios, cepas o condiciones de preparación no está validada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos o negativos en la segmentación de membranas en tiles con señal muy baja; la cobertura reportada es del 80,6 %, lo que implica un 19,4 % de píxeles no cubiertos.
- Limitaciones de contexto o idioma: el modelo no procesa texto ni tiene ventana de contexto; su dominio es exclusivamente imagen de microscopía.
- Restricciones de licencia: MIT permite uso comercial con atribución (Copyright (c) 2026 Okayama University); no se identifican restricciones adicionales en la información disponible.
- Caveats para producción: el procedimiento de inferencia requiere aplicar el ensamblado de cinco pliegues con TTA ×4 y el snapping de topología OM/IM con los umbrales indicados; usar un solo checkpoint o cambiar los umbrales altera los resultados reportados. La descarga debe verificarse por SHA-256 con el script proporcionado (fallo cerrado si hay discrepancia).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 17 de diciembre de 2026; se trata de una publicación reciente sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/W751747834/z2probe-mic3-tilebac-weights
- Repositorio de código (MIT): https://github.com/wong-ziyi/z2probe-mic3-tilebac
- Explorador interactivo de revisión: https://www.wong-ziyi.com/z2probe-mic3-tilebac/
- Dataset ORNL TileBac (DOI): https://doi.org/10.13139/ORNLNCCS/3025229
- Espejo de tiles en Hugging Face: https://huggingface.co/Lynnicia/TileBac-ultralow-dose-montage-tiles

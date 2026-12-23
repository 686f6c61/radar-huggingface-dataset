# soumickmj/MIRTO-StRegA

## Resumen

MIRTO-StRegA es el conjunto de pesos del método StRegA (context-encoding variational autoencoder) entrenado por soumickmj para integrarse en el framework MIRTO de análisis de resonancias magnéticas cerebrales. El modelo implementa detección no supervisada de anomalías en imágenes de RM cerebral: un autoencoder reconstruye el mapa de tejidos (generado con FSL FAST) de cada corte como si el cerebro fuese sano, y la diferencia entre la reconstrucción y el mapa real revela regiones anómalas.

La entrada es una imagen de RM cerebral ponderada en T2, sin cráneo (*skull-stripped*) y en el espacio SRI24; MIRTO se encarga de preparar las exploraciones en bruto. El modelo se entrenó con mapas de tejidos de MOOD T1 e IXI T1/T2, procedentes de equipos de 1,5 T (Guys) y 3 T (Hammersmith), y procesa todos los cortes de la imagen.

Es relevante porque ofrece una alternativa no supervisada a la segmentación de anomalías supervisada, sin necesidad de anotaciones de lesiones, y porque su integración en MIRTO simplifica el despliegue mediante un contenedor con todas las dependencias. El uso está restringido a investigación: no es un dispositivo médico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder variacional con codificación de contexto (context-encoding VAE) |
| Parametros totales | 812.295.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | No disponible; pesos en precisión completa (safetensors, 3249 MB) |
| Idiomas soportados | No disponible (modelo de imagen médica) |
| Licencia | Otra (see-page); pesos solo para uso en investigación; el código requiere FSL (no comercial) |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `a37c89cbd8944e496fb3ee196b84af365923b412a61d00660fcc7ce7d7f6f888`) |

## Arquitectura y entrenamiento

StRegA es un autoencoder variacional con codificación de contexto. Durante la inferencia, el modelo recibe el mapa de tejidos de un corte y lo reconstruye asumiendo un cerebro sano; las regiones donde la reconstrucción difiere del mapa original indican anomalías. El ruido del autoencoder está sembrado (*seeded*), de modo que la misma exploración produce el mismo mapa en el mismo tipo de dispositivo, aunque los resultados en CPU y GPU pueden diferir.

El entrenamiento se realizó con mapas de tejidos derivados con FSL FAST de los conjuntos MOOD T1 e IXI T1 y T2, que incluyen datos de 1,5 T (Guys) y 3 T (Hammersmith). El modelo procesa todos los cortes de la imagen. Los pesos publicados corresponden al método StRegA entrenado por soumickmj, no por los autores originales del método; la referencia metodológica es el artículo de Chatterjee et al. (2022) y el artículo de MIRTO.

## Capacidades

- Detección no supervisada de anomalías en RM cerebral ponderada en T2.
- Segmentación de anomalías por corte, basada en la diferencia entre la reconstrucción del mapa de tejidos y el mapa real.
- Procesamiento de todos los cortes de una exploración completa.
- Inferencia reproducible: el ruido está sembrado y la misma entrada produce la misma salida en el mismo tipo de dispositivo.
- Integración con MIRTO para la preparación de exploraciones en bruto (espacio SRI24, skull-stripping).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de imagen, no de texto).

## Casos de uso

- Investigación en neuroimagen: detectar anomalías en exploraciones T2 sin disponer de anotaciones de lesiones, usando la reconstrucción del mapa de tejidos como referencia.
- Análisis retrospectivo de cohortes: procesar conjuntos de RM de estudios previos con el contenedor de MIRTO para generar mapas de anomalías de forma reproducible.
- Validación de pipelines de preprocesado: comprobar que el skull-stripping y la normalización al espacio SRI24 de MIRTO producen entradas coherentes para el autoencoder.
- Reproducibilidad de experimentos: al estar sembrado el ruido, el mismo escáner y la misma exploración generan la misma salida, lo que facilita comparar resultados entre ejecuciones.
- Docencia y formación: ilustrar cómo funciona la detección de anomalías mediante autoencoders variacionales con codificación de contexto sobre datos reales de RM.
- Desarrollo de herramientas de investigación: integrar el modelo en scripts propios mediante las órdenes `mirto weights fetch`, `mirto upstream fetch` y `mirto infer` para construir flujos de análisis personalizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los pesos ocupan 3249 MB, por lo que la inferencia en precisión completa requiere al menos ~4 GB de memoria más el espacio de activaciones (no cuantificado en la información disponible).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible; la model card advierte de que los resultados en CPU y GPU pueden diferir.
- Opciones de despliegue: `mirto` (comandos `mirto weights fetch --method strega`, `mirto upstream fetch --method strega`, `mirto infer --method strega --input t2.nii.gz --output results`) y el contenedor `soumickmj/MIRTO-containers`. Requiere FSL (no comercial).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIRTO-StRegA | 812.295.576 | No aplica (imagen) | No disponible | Solo investigación; requiere FSL | Hugging Face (soumickmj/MIRTO-StRegA) |
| StRegA original (Chatterjee et al., 2022) | No disponible | No aplica (imagen) | No disponible | No disponible | Código en github.com/soumickmj/StRegA |
| Alternativas de detección de anomalías en RM | No disponible | No aplica (imagen) | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivo en investigación: no es un dispositivo médico y no debe emplearse para diagnóstico ni para decisiones de tratamiento.
- Un mapa limpio no implica un cerebro sano: la ausencia de anomalías detectadas no descarta patología.
- Restricción de licencia: los pesos se entrenaron con MOOD e IXI y son solo para investigación; el código requiere FSL, cuya licencia es no comercial.
- Reproducibilidad condicionada al dispositivo: los resultados en CPU y GPU pueden diferir, aunque el ruido esté sembrado.
- Entrada restringida: solo RM ponderada en T2, skull-stripped y en espacio SRI24; las imágenes en bruto deben prepararse con MIRTO.
- Entrenamiento limitado a los conjuntos MOOD T1 e IXI T1/T2 y a equipos de 1,5 T y 3 T; el comportamiento en otras secuencias, intensidades de campo o poblaciones no está documentado.
- Riesgo de sesgo por la composición de los datos de entrenamiento: no disponible en la información proporcionada.
- Riesgo de alucinación en el sentido de falsos positivos o negativos en la segmentación: no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/soumickmj/MIRTO-StRegA
- Contenedor MIRTO: https://huggingface.co/soumickmj/MIRTO-containers
- Repositorio MIRTO: https://github.com/soumickmj/MIRTO
- Código de StRegA (autores originales): https://github.com/soumickmj/StRegA
- Artículo MIRTO: https://arxiv.org/abs/2610.02136
- Artículo StRegA: https://arxiv.org/abs/2201.13271

# ToiTenBao/dhcp-ours-coco-llava15-13b

## Resumen

DHCP es una sonda de detección de alucinaciones de objetos (object-hallucination probe) entrenada sobre un corpus de imágenes COCO procesado con el modelo base LLaVA-1.5-13B. Lo desarrolla el usuario ToiTenBao y se publica en Hugging Face como un repositorio de artefactos de investigación (checkpoints, cachés de características y metadatos), no como un modelo generativo listo para inferencia. Su propósito es señalar, a nivel de mención de objeto, si el modelo de visión-lenguaje está alucinando una entidad que no aparece en la imagen.

El repositorio contiene tres semillas de entrenamiento independientes (0, 42 y 1337) sobre un corpus de 10.000 imágenes de COCO train2014 divididas 80/20 por imagen, con 54.253 spans de objeto en entrenamiento y 13.789 en holdout. La sonda opera sobre capas concretas del decodificador de LLaVA-1.5-13B (capas 10, 15, 20, 25 y 30) y usa la capa 20 como referencia de TruthPrInt. Es relevante ahora porque la detección de alucinaciones en modelos multimodales es un problema abierto y estos artefactos permiten reproducir y comparar umbrales con metodología explícita.

El tamaño del repositorio es de 146,7 GB, lo que refleja que incluye tanto los checkpoints como las cachés de características sobre COCO, AMBER y POPE-Adversarial. No es intercambiable con la versión de 7B: las características, la geometría y los umbrales son específicos de este modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda de detección sobre LLaVA-1.5-13B (decodificador transformer de 40 capas, hidden 5120, 40 cabezas; rejilla de parches de visión 24 x 24) |
| Parametros totales | No disponible (el modelo base LLaVA-1.5-13B tiene 13B; la sonda en sí no declara su recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene checkpoints, cachés de características y metadatos JSON) |

## Arquitectura y entrenamiento

DHCP no es un modelo generativo sino una sonda de detección entrenada sobre las representaciones internas de LLaVA-1.5-13B. El modelo base es `llava-hf/llava-1.5-13b-hf`, con un decodificador de 40 capas, dimensión oculta de 5120 y 40 cabezas de atención, y una rejilla de parches de visión de 24 x 24. La sonda extrae características de las capas 10, 15, 20, 25 y 30 del decodificador; la capa 20 se usa como capa de referencia de TruthPrInt.

El entrenamiento se realizó sobre un corpus de 10.000 imágenes de COCO train2014 divididas 80/20 por imagen: 8.000 imágenes de entrenamiento con 54.253 spans de objeto y 2.000 de holdout con 13.789 spans. Las leyendas del corpus fueron generadas por el propio modelo de 13B, por lo que este corpus no es el mismo que el de la versión de 7B. Se entrenaron tres semillas independientes (0, 42 y 1337) que no deben combinarse en ensamblado. Los umbrales se seleccionan por mejor F1 en el split de validación de COCO y se congelan antes de evaluar en holdout, AMBER y POPE.

## Capacidades

- Detección de alucinaciones de objetos a nivel de mención en salidas de LLaVA-1.5-13B.
- Puntuación de pares (imagen, sustantivo) mediante características internas de capas seleccionadas del decodificador.
- Evaluación zero-shot sobre AMBER y POPE-Adversarial con umbrales congelados desde COCO.
- Reproducibilidad con tres semillas independientes y umbrales por semilla almacenados en `metadata/thresholds.json`.
- Verificación de compatibilidad de perfil mediante `metadata/model_profile.json` frente a `model_workflow.sh show-profile`.
- No incluye decodificador en tiempo de inferencia: solo aparece en tablas de detección y no tiene umbral de mitigación.

## Casos de uso

- Auditoría de alucinaciones en pipelines de VLM: usar las características de las capas 10-30 para puntuar cada mención de objeto generada por LLaVA-1.5-13B y marcar las que superen el umbral F1 validado, antes de publicar descripciones automáticas de imágenes.
- Investigación reproducible en detección de alucinaciones: comparar los resultados de las tres semillas (0, 42, 1337) sobre COCO holdout para medir la varianza del método (AUROC 0,7037 ± 0,0011) sin reentrenar.
- Evaluación zero-shot en dominios externos: aplicar los umbrales congelados de COCO sobre AMBER (n=2.367 filas, 977 imágenes) para medir la transferencia del detector sin ajuste adicional.
- Análisis de robustez frente a negativos adversariales: usar las características de POPE-Adversarial para estudiar por qué el AUROC cae a 0,5282 ± 0,0072 en esa condición.
- Control de calidad en anotación asistida por VLM: integrar la sonda como filtro previo a la revisión humana de etiquetas de objetos en datasets de imágenes.
- Línea base para nuevos métodos de detección: emplear los checkpoints y cachés como referencia numérica (AUPRC, ACC, F1) al desarrollar sondas alternativas sobre el mismo modelo base.
- Estudio de geometría de características por capa: explotar las cachés de COCO, AMBER y POPE para analizar qué capas (10, 15, 20, 25, 30) separan mejor menciones verdaderas y falsas.

## Benchmarks y rendimiento

Resultados con media ± desviación estándar sobre las tres semillas. Umbrales seleccionados por mejor F1 en validación de COCO y congelados; nada se ajusta en holdout, AMBER ni POPE.

**COCO test holdout** (vista de mención, n=13.787, 16,19 % positivos)

| AUROC | AUPRC | ACC | F1 |
|---|---|---|---|
| 0,7037 ± 0,0011 | 0,2879 ± 0,0019 | 0,6583 ± 0,0352 | 0,3734 ± 0,0010 |

**AMBER, zero-shot estricto** (n=2.367 filas / 977 imágenes, 5,37 % positivos, umbrales de COCO congelados)

| AUROC | AUPRC | ACC | F1 |
|---|---|---|---|
| 0,7356 ± 0,0066 | 0,1599 ± 0,0168 | 0,8778 ± 0,0140 | 0,2464 ± 0,0230 |

En AMBER solo se puntúan los pares (imagen, sustantivo) con etiqueta humana: 2.367 de 3.350 pares candidatos coinciden; los sustantivos mencionados por el modelo de 13B sin etiqueta AMBER no se evalúan.

**POPE-Adversarial, zero-shot** (n=3.000, 18,9 % positivos)

| AUROC | AUPRC |
|---|---|
| 0,5282 ± 0,0072 | 0,2070 ± 0,0060 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para la sonda en sí; el modelo base LLaVA-1.5-13B requiere aproximadamente 26-28 GB en FP16 y alrededor de 8-10 GB en cuantización de 4 bits, aunque el repositorio no publica requisitos.
- GPU recomendadas: no disponible en la documentación; por el tamaño del modelo base serían necesarias A100 40 GB, H100 o GPUs consumer de 24 GB (RTX 3090/4090) con cuantización.
- Cabe en GPU consumer: no confirmado; el modelo base de 13B en FP16 no cabe en 24 GB, pero sí con cuantización de 4 u 8 bits.
- Opciones de despliegue: no disponible; el repositorio no incluye decodificador de inferencia y solo contiene checkpoints, cachés y metadatos.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: el repositorio ocupa 146,7 GB, por lo que se necesita espacio en disco considerable para descargar checkpoints y cachés.

## Comparativa con modelos similares

No se han publicado comparativas con otros métodos de detección de alucinaciones en la información disponible. Como referencia del modelo base, LLaVA-1.5-13B (13B parámetros, licencia LLaMA 2) es el sustrato sobre el que opera esta sonda; la versión DHCP para 7B existe pero no es intercambiable con esta. No hay datos de otros detectores (por ejemplo, métodos basados en TruthPrInt o sondas de capa equivalente) en la información proporcionada.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DHCP LLaVA-1.5-13B (este) | No disponible (base 13B) | No disponible | Detección de alucinaciones de objetos | No disponible | Hugging Face, repo de 146,7 GB |
| DHCP LLaVA-1.5-7B | No disponible (base 7B) | No disponible | Detección de alucinaciones de objetos | No disponible | No intercambiable con la versión 13B |
| LLaVA-1.5-13B (base) | 13B | No disponible | VLM generativo | LLaMA 2 | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo: el repositorio no incluye decodificador en tiempo de inferencia, por lo que no puede usarse para mitigar alucinaciones en producción, solo para detectarlas en tablas de evaluación.
- No es intercambiable con la versión de 7B: características, geometría y umbrales son específicos del modelo base de 13B.
- Las tres semillas son independientes y no deben combinarse en ensamblado.
- El rendimiento en POPE-Adversarial es cercano al azar (AUROC 0,5282 ± 0,0072), lo que indica poca capacidad de discriminar negativos adversariales.
- El AUPRC es bajo en todos los conjuntos (0,2879 en COCO holdout, 0,1599 en AMBER, 0,2070 en POPE), coherente con clases muy desbalanceadas.
- En AMBER solo se puntúan 2.367 de 3.350 pares candidatos; las menciones sin etiqueta humana quedan fuera de la evaluación.
- Los umbrales se seleccionan en validación de COCO y se congelan; no hay ajuste por dominio, lo que puede degradar el rendimiento fuera de COCO.
- Antes de usar los artefactos hay que comparar `metadata/model_profile.json` con `model_workflow.sh show-profile`; una discrepancia implica reconstruir la caché.
- Licencia no declarada: no se puede confirmar el uso comercial.
- Idiomas soportados no declarados.
- Riesgo de sesgo heredado del corpus COCO y de las leyendas generadas por el propio modelo de 13B.

## Enlaces

- Hugging Face: https://huggingface.co/ToiTenBao/dhcp-ours-coco-llava15-13b
- Modelo base: https://huggingface.co/llava-hf/llava-1.5-13b-hf

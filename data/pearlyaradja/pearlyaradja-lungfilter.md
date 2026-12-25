# Pearlyaradja/Pearlyaradja-LungFilter

## Resumen

Pearlyaradja-LungFilter es un conjunto de filtros de calidad para imágenes sintéticas de histopatología pulmonar generadas con Stable Diffusion ajustado mediante LoRA. Lo desarrolla Muhammad Hanif Pearlyaradja y se publica en Hugging Face bajo el identificador `Pearlyaradja/Pearlyaradja-LungFilter`. No es un modelo generativo, sino un sistema de clasificación y verificación que determina si un parche sintético es coherente con la clase solicitada, si resulta realista frente a tejido real y si supone una copia cercana de una imagen de entrenamiento.

Técnicamente se apoya en EfficientNet-B0 de la librería `timm`, inicializado con pesos de ImageNet y ajustado de forma completa para distinguir adenocarcinoma (ADC) de carcinoma escamoso (SCC) sobre parches reales del conjunto LungHist700. El repositorio contiene cinco particiones (fold 0 a 4) y, en cada una, tres modelos entrenados con semillas distintas, un banco de características de los parches reales de entrenamiento y umbrales calibrados en validación.

Su relevancia reside en el problema que aborda: filtrar datos sintéticos en un dominio médico sensible, donde la memorización o la falta de realismo pueden degradar los modelos posteriores. El trabajo asociado obtuvo el Best Paper Award en ICICyTA 2026, aunque los propios autores advierten de que la cohorte es pequeña (45 pacientes) y de que los resultados deben considerarse preliminares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN, vía `timm`) |
| Parametros totales | Aproximadamente 5,3 millones por modelo (EfficientNet-B0 estándar); no se indica explícitamente en la ficha del repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 512x512 RGB) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen, sin capacidades lingüísticas) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`classifier_v3.safetensors`, `classifier_v3s1.safetensors`, `classifier_v3s2.safetensors` por fold) |

## Arquitectura y entrenamiento

Cada fold contiene una pequeña ensemble de EfficientNet-B0 entrenada desde pesos de ImageNet y ajustada por completo para una clasificación binaria (ADC vs SCC) sobre parches reales de LungHist700 pertenecientes a los pacientes de entrenamiento de ese fold. Se aplica una aumentación fuerte, incluida variación de tinción H&E, para que el modelo aprenda estructura tisular en lugar de color. Por cada fold se entrenan tres semillas, que se promedian en inferencia junto con test-time augmentation de 8 vías (volteos y rotaciones).

Junto a los clasificadores, el repositorio incluye un banco de referencias (`reference_bank.safetensors`) con las características de los parches reales de entrenamiento y un fichero `thresholds.json` con los umbrales de las tres comprobaciones, calibrados exclusivamente sobre parches reales de validación de cada fold. Los umbrales son: percentil 10 de probabilidad de la clase solicitada (consistencia), percentil 95 de distancia coseno media a los 5 vecinos reales más cercanos de la misma clase (realismo) y un corte de similitud coseno máxima frente a cualquier parche real de entrenamiento (memorización). Los splits son a nivel de paciente, sin solapamiento entre entrenamiento, validación y test dentro de un fold. La media sobre los cinco folds en validación real es de Macro-F1 0,834 y AUC 0,930.

## Capacidades

- Clasificación de imágenes de histopatología pulmonar en dos clases: adenocarcinoma (ADC, clase 0) y carcinoma escamoso (SCC, clase 1).
- Comprobación de consistencia de clase en parches sintéticos mediante probabilidad media de la ensemble.
- Comprobación de realismo mediante distancia coseno a los vecinos reales más cercanos del banco de referencias.
- Comprobación de memorización mediante similitud coseno máxima frente a parches reales de entrenamiento.
- Inferencia con test-time augmentation de 8 vías (volteos y rotaciones).
- Entrada de imagen de 512x512 píxeles en RGB con normalización ImageNet.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni de capacidades de visión general fuera del dominio histopatológico.

## Casos de uso

- Filtrado previo de pipelines de aumento de datos sintéticos: antes de incorporar parches generados por Stable Diffusion+LoRA a un conjunto de entrenamiento, el sistema evalúa consistencia, realismo y memorización y descarta los que no superan los umbrales calibrados.
- Control de memorización en modelos generativos médicos: la comprobación (c) detecta si una imagen sintética es una copia cercana de un parche real de entrenamiento, útil para auditar riesgos de fuga de datos del paciente.
- Selección de subconjuntos para experimentos comparativos: los tres filtros permiten construir cohortes sintéticas filtradas por criterios distintos y medir su efecto en el clasificador final, tal como se hace en el estudio asociado.
- Investigación en calidad de datos sintéticos: el modelo sirve como referencia reproducible para comparar estrategias de filtrado (por realismo, por consistencia o combinadas) frente a selección aleatoria.
- Docencia en patología computacional: el Space público permite probar las comprobaciones sobre imágenes nuevas y mostrar cómo se calibran umbrales sobre validación real.
- Evaluación de modelos de clasificación binaria ADC/SCC en histopatología pulmonar: la ensemble por fold ofrece una línea base con Macro-F1 0,834 y AUC 0,930 en validación real.
- Validación de robustez frente a variaciones de tinción: el entrenamiento con jitter de H&E permite usar el modelo como detector de imágenes sintéticas con coloraciones anómalas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son agregados sobre los cinco folds en validación real:

| Metrica | Valor |
|---|---|
| Macro-F1 (media en 5 folds, validación real) | 0,834 |
| AUC (media en 5 folds, validación real) | 0,930 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) ni comparativas numéricas con otros filtros.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB por modelo EfficientNet-B0 en precisión FP32 con entrada 512x512; el banco de referencias añade memoria adicional proporcional al número de parches reales del fold.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente, como GTX 1650, RTX 3050 o superiores; para ejecutar las tres semillas en paralelo con test-time augmentation se recomienda RTX 3060 o superior.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también es viable en CPU para inferencia puntual.
- Opciones de despliegue: inferencia directa con `timm` y `safetensors` (código de ejemplo publicado), exportación a TorchScript u ONNX no documentada en la información disponible, y el Space público de Hugging Face.
- Latencia y throughput estimados: no disponibles; al ser EfficientNet-B0 y entrada 512x512, la inferencia por imagen es del orden de decenas de milisegundos en GPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Pearlyaradja-LungFilter | EfficientNet-B0 (ensemble de 3 semillas por fold) | ~5,3 M por modelo | No aplica (imagen 512x512) | Macro-F1 0,834, AUC 0,930 | CC BY 4.0 | Hugging Face |
| EfficientNet-B0 ImageNet | EfficientNet-B0 | ~5,3 M | No aplica | No comparable en ADC/SCC | Licencia original de timm | `timm` |
| Otros clasificadores de LungHist700 | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

En la información disponible no se identifican alternativas específicas de filtrado de imágenes sintéticas en histopatología pulmonar con las que comparar cifras.

## Limitaciones y advertencias

- Uso restringido a investigación y docencia: el propio autor indica explícitamente que no es una herramienta diagnóstica y que no debe usarse con pacientes.
- Cohorte pequeña: 45 pacientes en total; los resultados deben tratarse como preliminares.
- El filtro de realismo parece capturar en parte el color de las imágenes sintéticas: su ventaja desapareció tras normalizar los colores sintéticos.
- La combinación de las tres comprobaciones no superó a la selección aleatoria en el estudio, por lo que el filtrado integral no está respaldado empíricamente como superior.
- Los umbrales son específicos de cada fold y están calibrados en validación real; reutilizarlos fuera de su fold o con otra distribución de datos invalida su interpretación.
- Solo cubre dos clases (ADC y SCC) y un dominio muy concreto de histopatología pulmonar; no generaliza a otras patologías ni a imagen médica general.
- Sesgos conocidos: no disponibles explícitamente en la información proporcionada; al entrenarse con un conjunto pequeño y con jitter de tinción, puede verse afectado por variaciones de escáner, laboratorio o protocolo de tinción.
- No dispone de datos sobre cuantización ni despliegue en entornos de baja precisión; las precisiones reducidas no han sido evaluadas.
- Riesgo de alucinación no aplica como tal al ser un clasificador, pero sí existe riesgo de falsos positivos y falsos negativos en las comprobaciones de calidad; no se publican matrices de confusión por clase.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero la restricción clínica del autor prevalece como advertencia de uso responsable.

## Enlaces

- Hugging Face: https://huggingface.co/Pearlyaradja/Pearlyaradja-LungFilter
- Space de demostración: https://huggingface.co/spaces/Pearlyaradja/Pearlyaradja-Lung-Lab
- Modelo relacionado (LoRA): https://huggingface.co/Pearlyaradja/Pearlyaradja-LungLoRA
- Conjunto de datos LungHist700: https://huggingface.co/datasets/LungHist700 (no se proporciona URL completa en la información disponible)
- Paper asociado (referencia BibTeX en la model card): *Comparing Filters for Synthetic Images from LoRA-Tuned Stable Diffusion in Lung Cancer Histopathology Classification*, Muhammad Hanif Pearlyaradja, ICICyTA 2026 (Best Paper Award); URL no disponible
- Repositorio de `timm`: https://github.com/huggingface/pytorch-image-models (no incluido en la model card, referencia de la librería)

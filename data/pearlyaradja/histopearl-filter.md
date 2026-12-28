# Pearlyaradja/HistoPearl-Filter

## Resumen

HistoPearl-Filter es un conjunto de clasificadores EfficientNet-B0 y utilidades de referencia publicados por Muhammad Hanif Pearlyaradja (usuario Pearlyaradja en Hugging Face) como parte del estudio "Comparing Filters for Synthetic Images from LoRA-Tuned Stable Diffusion in Lung Cancer Histopathology Classification", premiado como Best Paper en ICICyTA 2026. El paquete implementa tres comprobaciones automáticas de calidad sobre parches sintéticos de histopatología pulmonar generados por el modelo complementario HistoPearl-Diffusion: consistencia de clase (ADC frente a SCC), realismo respecto a tejido real y detección de memorización de parches de entrenamiento.

Se distribuye en cinco particiones (fold0 a fold4) con validación cruzada a nivel de paciente. Cada fold contiene tres semillas de EfficientNet-B0 afinadas por completo desde pesos de ImageNet sobre parches reales de LungHist700, junto con un banco de características de los parches reales de entrenamiento y los umbrales calibrados para cada comprobación. El tamaño total del repositorio es de 0,3 GB y la licencia es CC BY 4.0.

Su relevancia radica en que aborda un problema práctico de los pipelines de datos sintéticos en imagen médica: filtrar imágenes generadas antes de usarlas para entrenar clasificadores. No obstante, los propios autores advierten de que se trata de resultados piloto sobre una cohorte de 45 pacientes y de que el filtrado combinado no superó a una selección aleatoria de igual tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (CNN) vía `timm`, inicialización ImageNet |
| Parametros totales | No disponible en la model card (EfficientNet-B0 estándar: ~5,3 M por clasificador; el repositorio contiene 15 clasificadores, 3 semillas x 5 folds, más bancos de características) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen 512x512 RGB) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento, presumiblemente fp32/fp16) |
| Idiomas soportados | No aplica / no disponible (clasificación de imagen) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`classifier_v3.safetensors`, `classifier_v3s1.safetensors`, `classifier_v3s2.safetensors`, `reference_bank.safetensors` por fold) más `thresholds.json` y `reference_patches.txt` |

## Arquitectura y entrenamiento

Cada fold contiene un ensamblado de tres EfficientNet-B0 (semillas 0, 1 y 2) cargados con pesos de ImageNet y afinados por completo para clasificación binaria ADC frente a SCC sobre parches reales de LungHist700 pertenecientes a los pacientes de entrenamiento del fold. El entrenamiento emplea aumentación fuerte, incluida variación de tinción H&E (stain jitter), con el objetivo de que el clasificador aprenda estructura tisular y no color. En inferencia se aplica test-time augmentation con 8 transformaciones (volteos y rotaciones) y se promedian las tres semillas.

Las particiones son a nivel de paciente: ningún paciente aparece simultáneamente en entrenamiento y validación o test dentro de un mismo fold. Los umbrales de las tres comprobaciones se calibraron exclusivamente sobre parches reales de validación de cada fold, nunca sobre test. El repositorio incluye además el banco de características de los parches reales de entrenamiento (`reference_bank.safetensors` y `reference_patches.txt`), que alimenta las comprobaciones de realismo (distancia coseno media a los 5 vecinos reales más cercanos de la misma clase) y de memorización (similitud coseno máxima frente a cualquier parche real de entrenamiento). El código completo de puntuación, incluyendo ensamblado, TTA y kNN, está en `core.py` del repositorio.

## Capacidades

- Clasificación binaria de parches de histopatología pulmonar en ADC (clase 0) y SCC (clase 1).
- Comprobación de consistencia de clase: probabilidad del ensamblado para la clase solicitada, comparada con el percentil 10 de los parches reales de validación de esa clase.
- Comprobación de realismo: distancia coseno media a los 5 vecinos reales más cercanos de la misma clase, con umbral en el percentil 95 de validación.
- Comprobación de memorización: similitud coseno máxima frente a cualquier parche real de entrenamiento, con corte calibrado en validación.
- Puntuación por ensamblado de tres semillas con test-time augmentation de 8 transformaciones.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es un pipeline de filtrado de imágenes.

## Casos de uso

- Filtrado previo al entrenamiento de clasificadores: antes de incorporar parches de HistoPearl-Diffusion a un dataset de entrenamiento, se aplican las tres comprobaciones para descartar imágenes cuya clase no coincide con la solicitada, que se alejan de la distribución de tejido real o que copian parches de entrenamiento.
- Auditoría de datasets sintéticos en investigación: el repositorio permite reproducir el protocolo del estudio y comparar estrategias de filtrado (realismo solo, combinación de las tres comprobaciones, selección aleatoria) sobre nuevos lotes de imágenes generadas.
- Detección de fuga de datos y memorización: la comprobación de similitud coseno máxima frente al banco real sirve para identificar imágenes generadas que reproducen casi literalmente parches de entrenamiento, un riesgo conocido en modelos de difusión ajustados con LoRA sobre datasets pequeños.
- Evaluación de la variabilidad por paciente: al disponer de cinco folds con particiones a nivel de paciente, se puede medir la estabilidad de las puntuaciones cuando cambia el conjunto de referencia.
- Docencia y formación en imagen médica computacional: el paquete incluye código de puntuación, umbrales calibrados y bancos de características, lo que lo hace utilizable como material práctico para enseñar validación cruzada, calibración de umbrales y evaluación de datos sintéticos.
- Control de calidad en un pipeline de generación aumentada: integrado como paso posterior a la generación, permite marcar automáticamente candidatos a descarte antes de la revisión manual por un patólogo, reduciendo el volumen de imágenes que requieren inspección humana.
- Estudio de sesgos por color: el hallazgo de que la comprobación de realismo pierde ventaja tras normalizar el color de las imágenes sintéticas convierte a este conjunto en una herramienta para investigar cómo los filtros pueden seleccionar por tinción en lugar de por estructura.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son métricas sobre parches reales de validación (media de los cinco folds):

| Metrica | Valor |
|---|---|
| Macro-F1 (validación real, media de 5 folds) | 0,834 |
| AUC (validación real, media de 5 folds) | 0,930 |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible. El estudio sí reporta resultados comparativos del filtrado (realismo solo, tres comprobaciones combinadas y 10 sorteos aleatorios del mismo tamaño), con la conclusión de que la comprobación de realismo dio inicialmente el mejor clasificador pero su ventaja desapareció tras normalizar los colores sintéticos, y que apilar las tres comprobaciones no superó a la selección aleatoria.

## Requisitos de hardware

- VRAM estimada para inferencia: cada clasificador EfficientNet-B0 a 512x512 con lotes pequeños requiere del orden de 1-2 GB de VRAM; el ensamblado de tres semillas con TTA de 8 transformaciones multiplica el coste de cómputo, aunque puede procesarse secuencialmente. El banco de características de referencia añade el tamaño de `reference_bank.safetensors` (el repositorio completo ocupa 0,3 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, pero el modelo es lo bastante pequeño para ejecutarse en CPU con latencias aceptables en procesamiento por lotes.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna.
- Opciones de despliegue: inferencia directa con `timm` y `safetensors` en PyTorch, tal como muestra el ejemplo de la model card; exportación a ONNX o TorchScript es viable al ser una CNN estándar, aunque no está documentada en el repositorio. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros filtros de imágenes sintéticas en la información disponible. Como referencia, el propio estudio compara tres estrategias de filtrado (realismo solo, combinación de las tres comprobaciones y selección aleatoria) sobre el mismo pipeline de generación con HistoPearl-Diffusion.

| Modelo / estrategia | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HistoPearl-Filter (3 comprobaciones) | EfficientNet-B0 x3 semillas por fold | Imagen 512x512 RGB | No superó a selección aleatoria en el estudio | CC BY 4.0 | Hugging Face |
| Filtro solo de realismo | EfficientNet-B0 + banco kNN | Imagen 512x512 RGB | Mejor al inicio; ventaja desaparecida tras normalizar color | CC BY 4.0 (mismo repo) | Hugging Face |
| Selección aleatoria (línea base) | No aplica | No aplica | Superó o igualó al filtrado combinado | No aplica | No aplica |
| HistoPearl-Diffusion (generador complementario) | No disponible | No disponible | No disponible | No disponible | Hugging Face (Pearlyaradja/HistoPearl-Diffusion) |

## Limitaciones y advertencias

- Uso exclusivamente investigador y docente: el propio autor indica que el clasificador ordena imágenes sintéticas y no es una herramienta diagnóstica; no debe usarse con pacientes.
- Cohorte pequeña: 45 pacientes en total, por lo que los resultados del estudio deben tratarse como piloto.
- El filtrado combinado de las tres comprobaciones no superó a la selección aleatoria en el experimento publicado.
- La comprobación de realismo parece parcialmente sesgada por color: su ventaja desapareció al normalizar los colores sintéticos.
- Clasificación binaria limitada a ADC y SCC; no cubre otros subtipos histológicos ni otras localizaciones.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de falsos positivos y negativos en las comprobaciones, con umbrales calibrados sobre conjuntos de validación pequeños.
- Los umbrales son específicos de cada fold y del banco de referencia correspondiente; reutilizarlos con otros datos o con imágenes de otro generador invalida su calibración.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero la restricción de uso no diagnóstico es una advertencia explícita del autor que conviene respetar en producción.
- El repositorio no documenta cuantizaciones ni formatos alternativos a safetensors, nilatencia o throughput.

## Enlaces

- Hugging Face: https://huggingface.co/Pearlyaradja/HistoPearl-Filter
- Generador complementario HistoPearl-Diffusion: https://huggingface.co/Pearlyaradja/HistoPearl-Diffusion
- Demostración en Pearlyaradja Lung Lab: https://pearlyaradja-lung-lab.pages.dev
- LinkedIn del autor: https://www.linkedin.com/in/hanif-pearlyaradja/
- Dataset LungHist700 (referenciado en la model card): no se proporciona URL directa en la información disponible
- Paper: Pearlyaradja, M. H. y Wijaya, R., "Comparing Filters for Synthetic Images from LoRA-Tuned Stable Diffusion in Lung Cancer Histopathology Classification", ICICyTA 2026 (Best Paper Award); sin URL directa en la información disponible

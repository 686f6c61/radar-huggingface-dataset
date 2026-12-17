# PJlabs/hautcheck-smartphone-pad-v1

## Resumen

HautCheck Smartphone PAD v1 es un clasificador de imágenes dermatológicas desarrollado por PJlabs dentro del proyecto HautCheck. Se trata de un modelo de visión por computador basado en un backbone EfficientNet-B0 (inicializado desde `timm/efficientnet_b0.ra_in1k`) que incorpora una cabeza de clasificación de seis clases diagnósticas (ACK, BCC, MEL, NEV, SCC y SEK) y una cabeza binaria auxiliar de malignidad (BCC/MEL/SCC). El modelo está pensado para clasificar lesiones cutáneas a partir de fotografías tomadas con teléfono móvil, no de dermatoscopia.

El modelo se ha ajustado exclusivamente con imágenes verificadas de teléfono móvil del dataset PAD-UFES-20 (Pacheco et al., 2020), una cohorte brasileña de acceso público bajo licencia CC BY 4.0. Con 4.058.531 parámetros, es un modelo compacto orientado a investigación, no a uso clínico. Su relevancia radica en que explora la viabilidad de clasificación dermatológica con hardware de consumo, pero el propio autor advierte explícitamente de que no ha superado todos los umbrales numéricos declarados y de que no constituye una herramienta de diagnóstico ni de cribado autónomo.

La ficha se publica bajo licencia CC BY 4.0 con la etiqueta `not-for-clinical-use`, y el autor recalca que el modelo no es un detector de presencia de lesión ni un modelo de rechazo de entradas fuera de distribución: la imagen de entrada debe contener ya una lesión cutánea seleccionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientNet-B0 (backbone CNN de la librería timm) con cabeza de clasificación de 6 clases y cabeza binaria auxiliar de malignidad |
| Parametros totales | 4.058.531 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de clasificación de imágenes; entrada de 224x224 píxeles) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos en safetensors y TorchScript; Core ML condicional a validación de paridad en CPU) |
| Idiomas soportados | No aplica (modelo de imagen); la model card declara `en` y `de` como idiomas de documentación |
| Licencia | CC BY 4.0 (atribución a PJlabs / HautCheck; el backbone upstream `timm/efficientnet_b0.ra_in1k` es Apache-2.0 y requiere mantener esa atribución) |
| Formato de pesos | safetensors (PyTorch), TorchScript (`model-rgb-calibrated.torchscript.pt`), Core ML condicional |

## Arquitectura y entrenamiento

El modelo emplea un backbone EfficientNet-B0 inicializado desde el checkpoint general de ImageNet-1k `timm/efficientnet_b0.ra_in1k`, no entrenado desde cero y sin heredar el checkpoint médico anterior del proyecto. Sobre el backbone se añaden dos cabezas: una de clasificación de seis clases diagnósticas (ACK, BCC, MEL, NEV, SCC, SEK) y otra binaria de malignidad que agrupa BCC, MEL y SCC. ACK se trata como clase diagnóstica propia y queda excluida de la etiqueta binaria de cáncer.

El ajuste fino médico utiliza únicamente imágenes verificadas de teléfono móvil del dataset PAD-UFES-20. No se incluyen dermatoscopia, MILK10k, recortes de TBP ni imágenes privadas de usuarios. El preprocesamiento compartido normaliza la orientación, convierte a RGB, reduce el lado largo a 768 píxeles o menos, aplica letterbox de la imagen completa a 224x224 y normaliza con estadísticas de ImageNet. La partición de datos es agrupada por paciente y por identificador compuesto de lesión, sin cruce de duplicados exactos entre particiones; los recuentos y checksums están en `data_audit.json` y los identificadores públicos de partición en `split_ids.json`. La selección de modelo, calibración y umbrales se realizó solo con validación, y el conjunto de test se abrió una única vez sobre el checkpoint congelado.

## Capacidades

- Clasificación de imágenes de lesiones cutáneas en seis clases diagnósticas: ACK, BCC, MEL, NEV, SCC y SEK.
- Salida binaria auxiliar de malignidad (BCC/MEL/SCC) mediante logits de malignidad.
- Salida calibrada de probabilidades de seis clases más probabilidad de malignidad en el artefacto TorchScript (`model-rgb-calibrated.torchscript.pt`), que acepta tensores NCHW RGB en [0,1] ya con letterbox.
- Inferencia sobre fotografías de teléfono móvil de una lesión ya seleccionada; no es un detector de presencia de lesión ni un modelo de rechazo fuera de distribución.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües ni de generación de texto: es exclusivamente un modelo de clasificación de imagen.

## Casos de uso

- Investigación en clasificación dermatológica con imágenes de teléfono móvil: el modelo sirve como línea base reproducible para estudiar el rendimiento de CNNs compactas sobre PAD-UFES-20, con particiones y checksums publicados que permiten replicar la evaluación.
- Prototipado de aplicaciones de apoyo a la decisión en atención primaria: puede integrarse en un pipeline de investigación que reciba una foto de lesión ya seleccionada y devuelva una señal de malignidad y una distribución de seis clases, siempre con validación de entrada separada y sin valor clínico.
- Estudio de calibración y umbrales en modelos médicos: el repositorio incluye `test_metrics.json`, historial de entrenamiento y configuración de calibración, lo que permite analizar el compromiso entre sensibilidad y especificidad en un punto de operación seleccionado en validación.
- Evaluación de sesgos y desequilibrio de clases: al estar entrenado sobre una cohorte brasileña con solo 52 imágenes de melanoma y escasos ejemplos de piel oscura, es útil como caso de estudio de generalización y de brechas de rendimiento entre subgrupos.
- Comparación de arquitecturas compactas para despliegue en móvil: con 4,06 millones de parámetros y artefactos TorchScript y Core ML condicional, permite medir latencia y paridad numérica en dispositivos de consumo frente a backbones mayores.
- Auditoría de reproducibilidad en IA médica: los ficheros `data_audit.json`, `split_ids.json`, `inference_validation.json` y el código de preprocesamiento y entrenamiento permiten revisar la trazabilidad completa de la partición y de la inferencia.
- Docencia y formación en validación clínica de modelos: el modelo ilustra de forma explícita la diferencia entre recall de señal de cáncer y acierto diagnóstico de subtipos como SCC o MEL, con métricas por clase publicadas.

## Benchmarks y rendimiento

Evaluación held-out sobre 460 imágenes y 275 pacientes de una única cohorte brasileña (PAD-UFES-20), con umbrales calibrados en validación:

| Metrica | Valor |
|---|---|
| ROC AUC macro de diagnóstico (6 clases) | 0,8955 |
| ROC AUC de cáncer (binario) | 0,9243 |
| Exactitud balanceada de diagnóstico | 0,6245 |
| Señal de cáncer en test (TP / FN / TN / FP) | 213 / 5 / 127 / 115 |
| Recall de cáncer | 0,9771 (IC 95 %: 0,9474-0,9902) |
| Especificidad benigna | 0,5248 (IC 95 %: 0,4620-0,5868) |
| Recall de melanoma (señal) | 10/11 (IC 95 %: 0,6226-0,9838) |

Rendimiento por clase diagnóstica (top-1 correcto / referencia y recall):

| Clase | Correcto top-1 / referencia | Recall |
|---|---:|---:|
| ACK | 112 / 146 | 0,7671 |
| BCC | 142 / 169 | 0,8402 |
| MEL | 6 / 11 | 0,5455 |
| NEV | 44 / 49 | 0,8980 |
| SCC | 3 / 38 | 0,0789 |
| SEK | 29 / 47 | 0,6170 |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la información disponible. El autor advierte que la clasificación de subtipo SCC es muy débil (recall 0,0789) incluso cuando la señal binaria de cáncer es positiva, y que no debe equipararse el recall de la señal de cáncer con un diagnóstico correcto de melanoma o SCC. Los intervalos de confianza son de nivel imagen (Wilson) y no tienen en cuenta la correlación intra-paciente.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de megabytes, dado que el modelo tiene 4,06 millones de parámetros y opera sobre entradas de 224x224 píxeles.
- GPU recomendadas: cualquier GPU moderna es sobrada; el modelo está diseñado para ejecutarse en CPU y en dispositivos móviles. No se especifican GPU concretas en la documentación.
- Cabe en cualquier GPU de consumo (por ejemplo, RTX 3060, RTX 4090) y también en CPU convencional; el repositorio incluye una comprobación de paridad en CPU para el artefacto Core ML.
- Opciones de despliegue: inferencia en Python 3.11 con `requirements-lock.txt` mediante `PhoneClassifier` en `inference.py`, o el artefacto TorchScript `model-rgb-calibrated.torchscript.pt`; Core ML solo si pasa la comprobación de paridad en CPU recogida en `inference_validation.json`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imagen.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas frente a modelos alternativos en la información disponible. Como referencia interna del propio proyecto, el autor indica que este modelo no es un reemplazo directo del artefacto existente de la aplicación HautCheck (HautCheckNet): difieren el significado y el orden de las seis clases, el preprocesamiento con letterbox de imagen completa y la estructura de doble salida, por lo que la integración requiere mapeo explícito y comprobaciones de paridad. No se dispone de datos de parámetros, contexto, rendimiento ni licencia de HautCheckNet para construir una tabla comparativa.

## Limitaciones y advertencias

- Modelo candidato de investigación: no está validado clínicamente y no constituye una herramienta de diagnóstico ni de cribado autónomo. El autor declara que no superó todos los umbrales numéricos de investigación declarados y que no reclama precisión del 100 %.
- No es un detector de presencia de lesión ni un modelo de rechazo fuera de distribución: no ha aprendido una clase de rechazo fiable para caras, ojos, pelo, piel sana u objetos. Se requiere validación de entrada separada en la aplicación.
- Una puntuación baja de malignidad no equivale a un alta médica; ACK es clase diagnóstica propia y no está incluida en la etiqueta binaria de cáncer.
- Rendimiento débil en subtipo SCC (recall 0,0789) y limitado en MEL (recall 0,5455); la especificidad benigna es baja (0,5248), con 115 falsos positivos sobre 460 imágenes.
- Datos limitados: solo 52 imágenes de melanoma en origen, escasos ejemplos de piel oscura y desequilibrio sustancial de clases y de fuente. La generalización a cámaras de consumo, otros países, otros dispositivos, no lesiones y clases fuera de las seis es no establecida.
- Evaluación sobre una única partición held-out de una única cohorte brasileña, no un ensayo independiente ni prospectivo; los intervalos de confianza son de nivel imagen y no modelan la correlación intra-paciente.
- La restricción de sensibilidad en validación es una regla de calibración, no evidencia de sensibilidad en pacientes nuevos; el umbral publicado es un punto de operación de investigación, no consejo clínico.
- Licencia CC BY 4.0 con atribución obligatoria a PJlabs / HautCheck; debe conservarse además la atribución upstream Apache-2.0 del backbone `timm/efficientnet_b0.ra_in1k`. La etiqueta `not-for-clinical-use` debe respetarse.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí el riesgo de clasificaciones erróneas con apariencia de confianza calibrada; el modelo no debe usarse para decisiones clínicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PJlabs/hautcheck-smartphone-pad-v1
- Backbone upstream: https://huggingface.co/timm/efficientnet_b0.ra_in1k
- Dataset PAD-UFES-20 (Pacheco et al., 2020), Mendeley Data: https://doi.org/10.17632/zr7vgbcyr2.1
- Artículo asociado al dataset: https://pmc.ncbi.nlm.nih.gov/articles/PMC7479321/
- Repositorio de datos en Hugging Face: https://huggingface.co/datasets/Layered-Labs/PAD-UFES-20
- Ficheros de auditoría y validación mencionados en la model card (en el propio repositorio del modelo): `test_metrics.json`, `data_audit.json`, `split_ids.json`, `inference_validation.json`, `requirements-lock.txt`, `modeling.py`, `preprocessing.py`, `inference.py`, `model-rgb-calibrated.torchscript.pt`

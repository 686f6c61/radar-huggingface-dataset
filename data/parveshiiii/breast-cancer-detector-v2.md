# Parveshiiii/Breast-Cancer-Detector-v2

## Resumen

Breast Cancer Detector v2 es un clasificador de imágenes médicas desarrollado por el usuario independiente Parveshiiii, diseñado para distinguir lesiones mamarias benignas de malignas en ecografías de mama. Se construye sobre el backbone DINOv2 con register tokens (variante giant de Facebook), fine-tuneado mediante un cabezal de clasificación deliberadamente compacto. El modelo aborda un problema concreto detectado en su versión anterior: la falta de calibración y la degradación del rendimiento al salir del dominio de entrenamiento, un fenómeno habitual en imagen médica por diferencias de escáner, operador y población.

La propuesta no es solo maximizar la accuracy en un único conjunto, sino lograr una clasificación benigno/maligno transferible entre hospitales, con probabilidades calibradas y mapas de atención orientados a la región de la lesión. El modelo se publica como investigación, no como dispositivo diagnóstico, y su relevancia actual radica en la validación externa multi-centro sobre cohortes de España y China, un escenario poco frecuente en modelos de este tipo publicados de forma abierta.

Con 86,6 millones de parámetros totales y un repositorio de 0,3 GB, es un modelo ligero en comparación con los grandes modelos multimodales, lo que facilita su despliegue en infraestructura modesta. La licencia no está especificada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 con register tokens (Vision Transformer) + cabezal lineal |
| Parametros totales | 86.586.626 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (clasificación de imágenes) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea como backbone `facebook/dinov2-with-registers-giant`, un Vision Transformer con tokens de registro que mitigan artefactos de atención en parches de bajo contenido informativo. Sobre el token de clase se aplica la secuencia `LayerNorm -> Dropout -> Linear(768, 2)`, un cabezal mínimo que reduce el riesgo de sobreajuste y mantiene la mayor parte de la capacidad en el extractor de características preentrenado.

El preprocesamiento respeta la relación de aspecto original de la ecografía: limita imágenes apaisadas a 720x480 y verticales a 480x720, redimensiona solo cuando es necesario y aplica padding centrado hasta múltiplos del tamaño de parche, con normalización ImageNet. La función de pérdida combina entropía cruzada ponderada (peso de clase maligna 1,35, label smoothing 0,10), pérdida de Brier (coeficiente 0,50) para calibrar probabilidades, una penalización sobre la magnitud de los logits (0,005) y dos términos de atención: uno que exige al menos un 25% de atención del token de clase sobre la región de interés (coeficiente 0,02) y otro que penaliza la atención sobre el padding artificial (0,05). No se detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá del identificador `Parveshiiii/Breast-Cancer-Detection`.

## Capacidades

- Clasificación binaria benigno/maligno de lesiones en ecografía mamaria.
- Producción de probabilidades calibradas mediante pérdida de Brier y penalización de logits.
- Generación de mapas de atención orientados a la región de la lesión, con supresión de atención sobre padding.
- Transferencia entre dominios: evaluación sobre cohortes de España (BUS-UCLM, UDIAT) y China (GDPH, SYSUCC).
- Procesamiento de imágenes con relación de aspecto variable (apaisadas y verticales) sin recorte cuadrado forzado.
- Integración con la librería transformers mediante `custom_code`.
- No soporta tool calling, agentes, texto, audio ni otras modalidades.

## Casos de uso

- Triaje asistido en programas de cribado: el modelo puede preclasificar ecografías mamarias y priorizar los casos con mayor probabilidad de malignidad para revisión radiológica, apoyándose en su sensibilidad ajustable mediante umbral (0,25 en las evaluaciones publicadas).
- Segunda lectura en entornos con escasez de radiólogos: como herramienta de apoyo que señala regiones sospechosas mediante mapas de atención, útil en centros con recursos limitados.
- Investigación en transferencia de dominio médico: sirve como referencia para estudiar cómo un modelo entrenado en un conjunto se comporta en cohortes de otros hospitales y países.
- Auditoría de calibración: sus probabilidades calibradas permiten análisis de riesgo clínico y estudios de curvas de decisión, comparando con la versión v1 que presentaba un ECE de 0,3386.
- Docencia y formación: los mapas de atención sobre la lesión pueden emplearse para ilustrar qué regiones activan la predicción en sesiones formativas.
- Validación externa y benchmarking: útil como baseline reproducible en estudios que comparen clasificadores de ecografía mamaria entre centros.
- Preprocesado de pipelines de imagen médica: su lógica de preservación de aspecto y padding puede reutilizarse en otros clasificadores de ecografía.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), umbral de decisión 0,25:

| Dataset | Cohorte | n | Accuracy | Sensibilidad | Especificidad | ROC-AUC |
|---|---|---|---|---|---|---|
| BUS-UCLM | España | 264 | 0,7992 | 0,8000 | 0,7989 | 0,8688 |
| GDPH | China | 846 | 0,8144 | 0,7469 | 0,8758 | 0,8901 |
| UDIAT | España | 163 | 0,8344 | 0,6481 | 0,9266 | 0,8559 |
| SYSUCC | China | 1559 | 0,7479 | 0,7814 | 0,6637 | 0,7999 |

Como referencia, la model card cita que la versión v1 obtuvo un ROC-AUC de 0,7855 y una sensibilidad maligna del 43,3% con ECE de 0,3386 en validación externa sobre BUS-UCLM (estudio de Badamosi et al., 2026). No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0,5-1 GB en fp32 para los 86,6 M de parámetros, más memoria para activaciones según resolución de entrada (hasta 720x480).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060 o superior es suficiente. Para lotes grandes, A100 o H100 aportan margen pero no son necesarias.
- Cabe holgadamente en GPU de consumo: RTX 4090, RTX 3080, RTX 3060, e incluso GPUs de portátil con 6 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requiere `custom_code`), exportación a ONNX o TorchScript para servir con FastAPI o Triton; llama.cpp y Ollama no aplican por ser un modelo de visión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera inferencia en decenas de milisegundos por imagen en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Tarea | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Breast Cancer Detector v2 | 86,6 M | Clasificación benigno/maligno en ecografía | Imágenes hasta 720x480 | no disponible | Hugging Face |
| Breast Cancer Detector v1 | no disponible | Clasificación benigno/maligno en ecografía | no disponible | no disponible | Hugging Face |
| DINOv2 with registers (giant) | ~1,1 B (backbone) | Representación visual general | Imágenes 518x518 típicas | Apache 2.0 (según modelo base) | Hugging Face / Meta |

No se dispone de datos de benchmarks comparativos directos con otros clasificadores de ecografía mamaria en la información proporcionada. La comparación con v1 se limita al ROC-AUC y sensibilidad citados en la model card.

## Limitaciones y advertencias

- Modelo de investigación, no dispositivo diagnóstico: sus predicciones y mapas de atención no sustituyen la revisión de un profesional médico cualificado.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Riesgo de sesgo por dominio: aunque se evalúa en cohortes de España y China, el rendimiento cae en SYSUCC (accuracy 0,7479, especificidad 0,6637), lo que indica sensibilidad a diferencias de escáner, operador y población.
- Umbral fijado en 0,25: los resultados dependen de este umbral; en uso clínico habría que recalibrar según el coste relativo de falsos positivos y negativos.
- Sin verificación independiente: todos los resultados del model-index están marcados como `verified: false`.
- Solo ecografía mamaria: no aplica a mamografía, resonancia, tomografía ni otras modalidades.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de sobreconfianza residual pese a la calibración introducida.
- Requiere `trust_remote_code=True` por el uso de `custom_code`, lo que implica ejecutar código del autor.
- Idiomas no aplicables; no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Parveshiiii/Breast-Cancer-Detector-v2
- Versión anterior: https://huggingface.co/Parveshiiii/breast-cancer-detector
- Blog de lanzamiento: https://parveshiiii.github.io/blogs/breast-cancer-detector-v2/
- Estudio de validación externa citado (Badamosi et al., 2026): https://doi.org/10.30574/gjeta.2026.28.3.0265
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-giant
- Dataset de entrenamiento: https://huggingface.co/datasets/Parveshiiii/Breast-Cancer-Detection

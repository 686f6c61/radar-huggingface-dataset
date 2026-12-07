# pavan25417/fetal-brain-age

## Resumen

Fetal Brain Age es un modelo de regresión por deep learning desarrollado por el usuario pavan25417 que estima la edad gestacional de un feto (entre 19 y 42 semanas) a partir de tres cortes de resonancia magnética cerebral fetal: axial, coronal y sagital. El modelo resuelve un problema concreto de imagen médica: la estimación automática de la edad gestacional a partir de estudios de RM fetal, una tarea relevante cuando la datación por ecografía temprana no está disponible o es imprecisa.

La arquitectura combina un codificador compartido ConvNeXt V2 Tiny con entrada de dos canales (la imagen MRI más un mapa de bordes de Sobel), una fusión por atención sobre los tres planos anatómicos y un regresor MLP que produce la edad en semanas. El modelo se distribuye tanto en formato PyTorch (`state_dict`) como en ONNX, y la inferencia ONNX consume aproximadamente 270 MB de RAM.

Es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, orientado a investigación y demostración. El propio autor lo etiqueta explícitamente como "research demo only, not for clinical use", por lo que su relevancia es académica y experimental, no de producción clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 Tiny (codificador compartido) + fusión por atención sobre 3 planos + MLP regresor |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en float32 para ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `state_dict` (`best_fetal_model.pth`) y ONNX (`fetal_age.onnx`) |

## Arquitectura y entrenamiento

El modelo emplea un codificador ConvNeXt V2 Tiny compartido entre los tres planos anatómicos. Cada entrada es una imagen MRI de un solo canal concatenada con un mapa de bordes de Sobel, dando una entrada de dos canales de 224×224 píxeles en float32. Las representaciones de los tres planos se combinan mediante un mecanismo de fusión por atención, que produce además pesos de atención por plano (`plane_weights`, salida de dimensión 3) que indican la contribución relativa de cada corte. La cabeza final es un MLP regresor cuya salida se escala al rango de 19 a 42 semanas.

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, el tamaño de la cohorte de entrenamiento ni sobre el uso de técnicas de ajuste fino como RLHF o DPO (no aplicables a un modelo de regresión de imagen). El único dato de evaluación publicado es el conjunto de test de 112 pacientes, con MAE de 1,02 semanas y R² de 0,93. La conversión a ONNX reproduce las salidas de PyTorch con una diferencia inferior a 0,00001 semanas, según el autor.

## Capacidades

- Regresión de edad gestacional fetal en el rango de 19 a 42 semanas a partir de tres cortes de RM cerebral (axial, coronal, sagital).
- Procesamiento multimodal de planos: fusión por atención que pondera la aportación de cada corte anatómico.
- Extracción de características de borde mediante filtro de Sobel integrado en la entrada.
- Salida interpretable de pesos por plano (`plane_weights`) que permite inspeccionar qué corte domina la predicción.
- Exportación a ONNX con inferencia ligera (unos 270 MB de RAM) apta para despliegue en entornos con recursos limitados.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un modelo puramente visual y de regresión.

## Casos de uso

- Investigación en datación gestacional por RM fetal: el modelo permite estimar la edad gestacional en cohortes retrospectivas donde solo se dispone de imágenes de RM, sirviendo como referencia cuantitativa en estudios académicos.
- Validación cruzada de métodos de datación: comparar la predicción del modelo con la edad gestacional registrada clínicamente para detectar anomalías de crecimiento o errores de datación en series de investigación.
- Preprocesado en pipelines de neuroimagen fetal: integrar la estimación de edad como metadato en flujos de análisis que requieren normalizar por edad gestacional (por ejemplo, segmentación o volumetría cerebral).
- Demostración educativa de fusión multi-plano: el modelo sirve como ejemplo didáctico de arquitectura con atención sobre vistas anatómicas y de exportación a ONNX para docencia en visión médica.
- Prototipado de herramientas de apoyo a la lectura radiológica: desplegar el ONNX en una aplicación web ligera (270 MB de RAM) para experimentar con estimaciones automáticas en entornos de investigación.
- Análisis de sesgo por plano anatómico: los pesos de atención permiten estudiar qué cortes aportan más información en distintas franjas de edad gestacional, útil en estudios metodológicos.
- Evaluación comparativa de codificadores: usar el modelo como baseline ConvNeXt V2 en tareas de regresión sobre imagen médica frente a otras arquitecturas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| MAE | 1,02 semanas | Test de 112 pacientes |
| R² | 0,93 | Test de 112 pacientes |
| Diferencia ONNX vs PyTorch | < 0,00001 semanas | Conversión de formato |

No se han publicado resultados comparativos con otros modelos en la información disponible. Los datos anteriores son los únicos reportados por el autor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el autor indica que la versión ONNX consume aproximadamente 270 MB de RAM, lo que sugiere un requisito de memoria muy bajo para un modelo ConvNeXt V2 Tiny.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria; el tamaño del modelo permite ejecución en GPU de gama baja e incluso en CPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (RTX 3060, RTX 4060, etc.) e incluso en CPU, dado el reducido consumo de memoria reportado.
- Opciones de despliegue: ONNX Runtime (formato principal para el demo web), PyTorch para cargar el `state_dict`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se trata de un modelo de nicho (regresión de edad gestacional fetal por RM) sin alternativas identificadas en la información disponible. Por tanto, la comparativa se declara como no disponible.

## Limitaciones y advertencias

- El autor declara explícitamente que es una demo de investigación y no debe usarse en contexto clínico ("not for clinical use").
- El conjunto de test es reducido (112 pacientes), lo que limita la generalización de las métricas reportadas.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni diversidad de la cohorte, por lo que no es posible evaluar sesgos demográficos o de adquisición.
- Riesgo de alucinación no aplica en sentido estricto (es un modelo de regresión), pero sí existe riesgo de predicciones erróneas fuera del rango de 19 a 42 semanas o ante imágenes con artefactos o protocolos distintos a los del entrenamiento.
- No se especifican limitaciones de idioma (no procesa texto) ni de contexto.
- Licencia MIT: permite uso comercial y modificación, pero la advertencia del autor sobre uso no clínico debe respetarse por responsabilidad profesional.
- Ausencia de validación externa multicéntrica documentada; cualquier uso en producción requeriría validación adicional.
- El repositorio no tiene descargas ni likes, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pavan25417/fetal-brain-age

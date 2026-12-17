# novetic/form-s1

## Resumen

Novetic Form S1 es un modelo experimental de etiquetado de spans (span labeling) para campos de facturas, desarrollado por Novetic y publicado en diciembre de 2026 como snapshot de investigación. No es un modelo generativo de propósito general: se trata de un clasificador lineal con hashing de características (hashed linear model) diseñado para estimar los límites (spans) de campos individuales a partir de texto corto de facturas sintéticas.

El modelo se distribuye en formato SafeTensors e incluye parámetros de inferencia y un fichero SHA256SUMS para verificación de integridad, sin estado de optimizador. La model card lo describe explícitamente como un "failure-analysis checkpoint": los resultados medidos son limitados y el propio autor advierte de que cada campo requiere revisión humana y de que nunca deben automatizarse pagos a partir de sus predicciones.

Su relevancia es acotada y de carácter metodológico: sirve como referencia reproducible de un pipeline de extracción de campos con métricas publicadas, más que como componente listo para producción. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo lineal con hashing de características (hashed linear model) para clasificación de spans |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SafeTensors |

## Arquitectura y entrenamiento

La model card describe un modelo lineal con hashing de características que estima spans de campos individuales sobre texto corto de facturas. No se especifica el número de parámetros, la dimensión del espacio de hashing, la función de pérdida ni el esquema de entrenamiento. El paquete distribuido contiene únicamente los parámetros de inferencia en SafeTensors, sin estado de optimizador, lo que confirma que se publica como artefacto de inferencia y no como checkpoint reanudable.

Los datos de entrenamiento son sintéticos y generados por Novetic ("Novetic synthetic training data"); no se detalla el número de tokens, la composición del dataset ni si hubo fases de ajuste adicionales como RLHF o DPO. La evaluación se realizó sobre 150 registros sintéticos de test, y el mismo conjunto se reutilizó para pruebas de regresión, lo que introduce riesgo de sobreajuste en las métricas reportadas. El autor indica además que las puntuaciones de `metrics.json` corresponden al clasificador original, antes de la fase de completado de spans.

## Capacidades

- Etiquetado de spans de campos sobre texto corto de facturas sintéticas.
- Completado de spans numéricos truncados correspondientes a fechas y precios.
- Inferencia local en CPU mediante el script de ejemplo incluido.
- Verificación de integridad de los artefactos mediante SHA256SUMS.
- No se documenta soporte de generación de texto libre, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Prototipado de extracción de campos en facturas sintéticas: el modelo permite montar un pipeline mínimo de etiquetado de spans sobre texto corto y comparar resultados frente a un baseline, ejecutando el ejemplo incluido en CPU sin infraestructura GPU.
- Análisis de fallos en sistemas de extracción documental: al publicarse como checkpoint de análisis de fallos con recuentos explícitos de campos faltantes, extra y erróneos, resulta útil para estudiar patrones de error antes de diseñar un extractor en producción.
- Generación de conjuntos de regresión: el mismo conjunto de 150 registros sintéticos puede reutilizarse como suite de regresión para detectar degradaciones al modificar el pipeline de preprocesado o el completado de spans.
- Validación de integridad de artefactos en cadena de suministro de modelos: el paquete incluye SHA256SUMS, por lo que sirve para probar flujos de verificación de pesos antes de cargar un modelo en un entorno controlado.
- Docencia y experimentación sobre etiquetado de secuencias: un clasificador lineal con hashing es un caso base interpretable y de bajo coste para ilustrar métricas de coincidencia exacta de campos y errores de frontera de span.
- Evaluación comparativa de técnicas de completado de spans: los datos reportados (de 330 a 372 campos coincidentes, con 354 faltantes, 59 extra y 101 erróneos) permiten medir el efecto de añadir una etapa de completado sobre un clasificador ya entrenado.

## Benchmarks y rendimiento

Los únicos resultados publicados en la información disponible son los de la evaluación propia sobre 150 registros sintéticos de test:

| Metrica | Valor |
|---|---|
| Registros de test | 150 |
| Campos coincidentes antes del completado de spans | 330 |
| Campos coincidentes tras el completado de spans | 372 |
| Campos faltantes | 354 |
| Campos extra | 59 |
| Campos erroneos | 101 |
| Registros con coincidencia completa | 11 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las puntuaciones de `metrics.json` corresponden al clasificador original, previo al completado de spans, y el conjunto de test se reutilizó para regresión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el ejemplo se ejecuta en CPU según la model card.
- GPU recomendadas: no disponible; no se requiere GPU para el ejemplo incluido.
- Cabe en GPU de consumo: sí, el ejemplo está pensado para ejecutarse localmente en CPU, por lo que cualquier GPU de consumo es suficiente o innecesaria.
- Opciones de despliegue: ejecución local con Python 3.12 en un entorno virtual limpio, instalando `requirements.txt` y lanzando `example.py`; descarga mediante `hf download novetic/form-s1 --local-dir form-s1`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (clasificadores lineales con hashing para etiquetado de spans en facturas) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El autor califica el modelo como checkpoint de análisis de fallos y exige revisión humana de cada campo.
- Advertencia explícita: nunca automatizar pagos a partir de sus predicciones.
- Calidad medida baja: solo 11 de 150 registros de test coinciden en todos los campos, con 354 campos faltantes y 101 erróneos.
- Las métricas de `metrics.json` provienen del clasificador original antes del completado de spans, por lo que no reflejan el comportamiento final del pipeline.
- El conjunto de test se reutilizó para pruebas de regresión, lo que puede inflar la apariencia de mejora.
- Entrenamiento y evaluación exclusivamente sobre datos sintéticos; no hay evidencia de generalización a facturas reales.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de spans espurios (59 campos extra reportados).
- Limitaciones de contexto e idioma: no disponibles.
- Licencia Apache 2.0 para código y parámetros, con obligación de conservar los avisos upstream; no se indican restricciones adicionales para uso comercial.
- Requiere pruebas independientes antes de cualquier despliegue según las notas de la versión.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/form-s1

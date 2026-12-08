# phasicapp/biot-chbmit

## Resumen

BIOT-chbmit es un modelo de clasificación binaria de senales EEG para detección de crisis epilépticas, empaquetado como bundle ONNX para su uso dentro de la aplicación Phasic. El modelo subyacente es BIOT (Biosignal Transformer), presentado por Yang et al. en NeurIPS 2023, que aquí aparece afinado sobre el conjunto de datos CHB-MIT de PhysioNet. La tarea concreta es distinguir entre dos clases: `non_seizure` y `seizure`.

El repositorio, publicado por el usuario `phasicapp`, no incluye pesos visibles en el momento de la consulta (tamano del repo de 0.0 GB) ni una model card con detalles de entrenamiento, hiperparámetros o métricas. La información disponible se limita a la licencia MIT, los tags (`onnx`, `phasic`, `biosignal`, `eeg`) y la atribución a BIOT y CHB-MIT.

Su relevancia es acotada pero específica: ofrece un pipeline listo para desplegar detección de crisis epiléptica sobre senales EEG dentro de una aplicación de escritorio open source, con licencia permisiva y formato ONNX, lo que facilita la inferencia en entornos sin GPU dedicada. No obstante, la ausencia de datos de rendimiento publicados obliga a validar el modelo antes de cualquier uso clínico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BIOT (Biosignal Transformer), según atribución de la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de senal EEG, no definida en la información) |
| Tipos de cuantizacion | no disponible; el artefacto distribuido es ONNX |
| Idiomas soportados | no aplica (modelo sobre senales, no texto) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card atribuye el modelo base a BIOT (Yang et al., NeurIPS 2023), un transformer disenado para senales biosanitarias que tokeniza series temporales multicanal y las procesa con atención. El modelo aquí publicado es un ajuste fino de BIOT sobre CHB-MIT (PhysioNet, licencia ODC-By 1.0), un corpus de registros EEG de pacientes pediátricos con crisis epilépticas.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, el esquema de ajuste fino (congelación de capas, learning rate, épocas) ni si se aplicaron técnicas de regularización o aumento de datos. Tampoco se documenta la innovación técnica concreta del ajuste respecto al BIOT original.

## Capacidades

- Clasificación binaria de segmentos de senal EEG en `non_seizure` o `seizure`.
- Inferencia en formato ONNX, apta para ejecución en CPU y en runtime ONNX.
- Integración directa en la aplicación Phasic mediante el catálogo de modelos.
- Procesamiento de senales biosanitarias multicanal (propio de la arquitectura BIOT).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No dispone de modo de razonamiento extendido ni de salidas explicativas.

## Casos de uso

- Detección offline de crisis en registros EEG históricos: el modelo puede procesar segmentos de un registro CHB-MIT y marcar los tramos sospechosos para revisión posterior por un especialista.
- Prototipado de sistemas de alerta en investigación: al ser ONNX y MIT, se puede integrar en un pipeline de adquisición EEG para generar alertas en tiempo casi real durante experimentos.
- Docencia y demostraciones de procesamiento de senales biosanitarias: sirve para ilustrar un flujo completo desde la senal cruda hasta la clasificación con un transformer.
- Benchmarking de modelos de detección de crisis: útil como línea base reproducible para comparar con otros clasificadores sobre CHB-MIT.
- Integración en aplicaciones de escritorio: el bundle está pensado para instalarse desde el catálogo de Phasic, lo que simplifica el despliegue en entornos de usuario final.
- Validación cruzada de anotaciones: puede emplearse como segunda opinión automática para señalar discrepancias en etiquetados manuales de EEG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; al ser un modelo ONNX de clasificación sobre ventanas EEG, es probable que quepa en memoria de CPU, pero no se confirma en la información.
- GPU recomendadas: no disponible; no se documenta ningún requisito de aceleración.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX permite ejecución en CPU y en GPU mediante ONNX Runtime.
- Opciones de despliegue: ONNX Runtime, aplicación Phasic (integración nativa vía catálogo de modelos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| BIOT-chbmit (este) | Detección de crisis EEG | no disponible | no disponible | MIT | ONNX |
| BIOT original (Yang et al.) | Representación de senales biosanitarias | no disponible en la información | no disponible | MIT | no disponible |
| Alternativas específicas para CHB-MIT | Detección de crisis EEG | no disponible | no disponible | variable | variable |

No se dispone de datos de rendimiento comparables en la información proporcionada para establecer una comparación cuantitativa con otras alternativas.

## Limitaciones y advertencias

- No se han publicado métricas de sensibilidad, especificidad ni AUC; el rendimiento real es desconocido.
- El repositorio no contiene pesos visibles (tamano 0.0 GB), por lo que la disponibilidad efectiva del artefacto debe verificarse.
- Modelo entrenado sobre CHB-MIT, un corpus pediátrico concreto; la generalización a otras poblaciones, montajes de electrodos o tasas de muestreo no está documentada.
- No apto para uso clínico sin validación externa y sin supervisión de un profesional sanitario.
- La licencia MIT permite uso comercial, pero la atribución a BIOT y CHB-MIT (ODC-By 1.0) debe mantenerse según lo indicado en la model card.
- No procesa texto ni otros tipos de entrada; cualquier caso de uso fuera de la clasificación de senales EEG queda fuera de su alcance.
- Riesgo de falsos negativos y positivos inherente a cualquier clasificador binario de senales biomédicas, agravado por la falta de métricas publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/phasicapp/biot-chbmit
- Aplicación Phasic: https://github.com/syien/Phasic
- Licencia MIT: https://opensource.org/license/mit
- BIOT (Yang et al., NeurIPS 2023): no disponible en la información proporcionada
- CHB-MIT en PhysioNet: no disponible en la información proporcionada

# pradyumna123456/svenskgrade-electra-small

## Resumen

SvenskGrade-electra-small es un modelo de clasificación de texto en sueco especializado en puntuar la aceptabilidad gramatical de una frase. Lo desarrolla el usuario de Hugging Face pradyumna123456 como adaptación downstream original del discriminador público `KBLab/electra-small-swedish-cased-discriminator`, desarrollado por KBLab (Biblioteca Nacional de Suecia). El modelo devuelve un único logit que, tras aplicar sigmoid, se interpreta como una puntuación de gramaticalidad en el intervalo [0,1].

Se trata de un ELECTRA pequeño con 16.083.841 parámetros totales (unos 16 millones), entrenado sobre el dataset DaLAJ-GED-SuperLim 2.0 de la Universidad de Gotemburgo, con anotaciones binarias de corrección gramatical transformadas en objetivos continuos (0,95/0,35). El modelo congela los seis bloques inferiores y los embeddings, y entrena los bloques superiores y una nueva cabeza de clasificación, lo que reduce el coste de ajuste fino.

Su relevancia radica en que ofrece una alternativa muy ligera (repo de 0,1 GB) para tareas de evaluación gramatical automática en sueco, con métricas de validación publicadas (ROC-AUC de 0,881 en validación DaLAJ) y un rendimiento de 555 muestras por minuto en CPU FP32 con cuatro hilos de PyTorch. Está pensado para investigación y no para evaluación consecuente de estudiantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (transformer encoder, discriminador) |
| Parametros totales | 16.083.841 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (soporta ventanas solapadas mediante `predict.py`) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en FP32) |
| Idiomas soportados | sueco (sv) |
| Licencia | MIT (modelo y código); datos derivados CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ELECTRA small de tipo discriminador, con seis bloques inferiores y la capa de embeddings congelados durante el ajuste fino. Sobre la representación del token de clasificación se añade una nueva cabeza que emite un único logit de regresión. La salida se transforma con sigmoid para obtener una puntuación en [0,1]. Para pasajes largos, el repositorio incluye un `predict.py` que aplica ventanas solapadas y agregación fija (media y mínimo); el texto vacío se puntúa explícitamente con cero.

El entrenamiento usa 16.000 ejemplos deterministas seleccionados por grupo completo de un pool de 38.278 filas del dataset `pradyumna123456/svenskgrade-dalaj`, derivado de DaLAJ-GED-SuperLim 2.0. Los objetivos originales binarios se mapean a 0,95 y 0,35. Se eliminan etiquetas normalizadas contradictorias y se aíslan variantes de un mismo grupo entre splits. La configuración es: semilla 2026, AdamW con tasa 3e-5, tres épocas, lotes de 24 ejemplos, recorte de gradiente 1,0, calentamiento del 10% con decaimiento coseno, y función de pérdida BCE con una pérdida de ranking de peso 0,1. La selección de checkpoint se hizo por ROC-AUC de validación (época 3). Los datos de test del organizador no se usaron ni para entrenamiento ni para selección.

## Capacidades

- Puntuación de aceptabilidad gramatical en sueco: devuelve un valor continuo en [0,1] que aproxima la gramaticalidad de una frase.
- Clasificación de texto de una sola etiqueta (regresión sobre un logit).
- Manejo de pasajes largos mediante ventanas solapadas con agregación media/mínimo a través de `predict.py`.
- Detección de errores gramaticales sintéticos y de construcciones agramaticales en textos de aprendices.
- Inferencia en CPU: el harness del organizador reportó 13,0 segundos y 555 muestras por minuto en el test público de 120 ejemplos, incluyendo carga del modelo.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al sueco; no se documenta soporte para otros idiomas.

## Casos de uso

- Corrección gramatical automática en sueco: el modelo puntúa frases de aprendices y permite priorizar las que requieren revisión humana, gracias a su ROC-AUC de 0,881 en validación DaLAJ.
- Filtrado de corpus: se puede usar para descartar oraciones con baja puntuación de gramaticalidad en pipelines de limpieza de datos suecos, con un coste computacional mínimo (16 M de parámetros, 0,1 GB).
- Evaluación de sistemas de generación de texto en sueco: sirve como métrica auxiliar para medir la fluidez gramatical de salidas de modelos generativos, aplicando ventanas solapadas a pasajes largos.
- Herramientas de escritura asistida: integrado en un editor, puntúa cada frase y resalta las de baja aceptabilidad para revisión, con inferencia en CPU a 555 muestras/minuto.
- Investigación en adquisición de segundas lenguas: permite analizar patrones de error gramatical en textos de aprendices, aunque el autor advierte que no es apto para evaluación consecuente.
- Detección de errores sintéticos en datos de entrenamiento: el modelo se entrenó con ediciones sintéticas identificadas, por lo que puede emplearse para marcar ediciones sospechosas en corpus aumentados.
- Clasificación por lotes en entornos sin GPU: al caber en CPU con cuatro hilos de PyTorch, es viable para procesar grandes volúmenes de texto sueco en servidores sin acelerador.

## Benchmarks y rendimiento

| Evaluacion | Muestras | Spearman | ROC-AUC |
|---|---:|---:|---:|
| Léxico / validación DaLAJ | 4.536 | 0,550 | 0,818 |
| ELECTRA / validación DaLAJ | 4.536 | 0,660 | 0,881 |
| ELECTRA / test DaLAJ limpio | 4.228 | 0,649 | 0,875 |
| ELECTRA / test público del organizador | 120 | 0,741 | 0,905 |

El harness sin cambios del organizador reportó 13,0 segundos y 555 muestras/minuto en el test público de 120 ejemplos, incluyendo la carga del modelo, sobre CPU FP32 con cuatro hilos de PyTorch (Intel64 Family 6 Model 186 Stepping 3, Windows 10). El autor advierte que el rendimiento en el test público no garantiza el rendimiento en el test privado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es de 16 M de parámetros y el repo pesa 0,1 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con al menos unos pocos cientos de MB de memoria es suficiente. El autor midió rendimiento en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: transformers (PyTorch) con `AutoModelForSequenceClassification`; el repositorio incluye `predict.py` para ventanas solapadas. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 13,0 segundos y 555 muestras/minuto en CPU FP32 con cuatro hilos de PyTorch, incluyendo carga del modelo (test público de 120 ejemplos). No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SvenskGrade-electra-small | 16,1 M | no disponible | Puntuación de gramaticalidad en sueco | MIT | Hugging Face |
| KBLab/electra-small-swedish-cased-discriminator | no disponible | no disponible | Modelo base ELECTRA sueco (discriminador) | no disponible | Hugging Face |
| Modelos de la familia DaLAJ-GED-SuperLim | no disponible | no disponible | Corrección gramatical en sueco | CC BY 4.0 (datos) | Språkbanken Text |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los objetivos son heurísticas derivadas de juicios binarios, no valoraciones humanas calibradas; las puntuaciones no deben interpretarse como calificaciones calibradas.
- Vocabulario inusual, dominio o registro, errores de ortografía y puntuación, y construcciones válidas poco frecuentes pueden confundirse con errores gramaticales.
- Los errores sintéticos del entrenamiento pueden ser ruidosos.
- El aislamiento por grupos no garantiza la ausencia de solapamiento semántico entre splits.
- Solo se evaluó una semilla de entrenamiento.
- Los pasajes largos pueden presentar errores entre ventanas que la agregación fija media/mínimo no captura.
- El modelo está destinado a investigación, no a evaluación consecuente de estudiantes.
- El rendimiento en el test público no establece el rendimiento en el test privado.
- La licencia MIT cubre el artefacto ajustado y el código del proyecto, sin eliminar las atribuciones upstream; los datos derivados son CC BY 4.0. Los autores originales no respaldan el modelo.
- No se documentan sesgos específicos más allá de los derivados de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pradyumna123456/svenskgrade-electra-small
- Dataset de entrenamiento: https://huggingface.co/datasets/pradyumna123456/svenskgrade-dalaj
- Modelo base: https://huggingface.co/KBLab/electra-small-swedish-cased-discriminator
- Repositorio de código, reproducción e instrucciones: https://github.com/TNSPRADYUMNA/svenskgrade
- DOI del dataset original DaLAJ-GED-SuperLim 2.0: https://doi.org/10.23695/kxvz-tx42

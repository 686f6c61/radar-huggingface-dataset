# pradyumna123456/svenskgrade-electra-small

## Resumen

SvenskGrade-electra-small es un clasificador de regresión de una sola logit destinado a puntuar la gramaticalidad de texto en sueco. Lo publica el usuario pradyumna123456 y se construye mediante ajuste fino del discriminador KBLab/electra-small-swedish-cased-discriminator, un modelo ELECTRA pequeño preentrenado en sueco por KBLab. El modelo resuelve un problema concreto: asignar una puntuación continua de corrección gramatical a oraciones o fragmentos, útil para filtrar corpus, priorizar revisiones o alimentar herramientas de corrección gramatical (GEC).

Arquitectura ELECTRA (encoder transformer con objetivo de detección de tokens reemplazados) con 16.083.841 parámetros totales, cabecera de clasificación de una sola unidad y salida transformada mediante sigmoide. El contexto efectivo no está documentado como longitud máxima explícita; la model card advierte de que el pipeline genérico de Hugging Face trunca el texto y que la política completa de ventanas para textos largos solo está implementada en el predictor del repositorio del autor.

Es relevante por su tamaño reducido (0,2 GB de repositorio), su licencia MIT sobre el artefacto y su rendimiento medido en DaLAJ: Spearman 0,716 y ROC-AUC 0,914 en el test de DaLAJ (N=4228), con pesos ONNX FP32 con paridad verificada frente al checkpoint de Hugging Face y un throughput de 8336 frases por minuto en CPU según la organización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA (encoder transformer, objetivo de token replacement detection) con cabecera de clasificación de una logit |
| Parametros totales | 16.083.841 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card no declara longitud máxima; el predictor del repositorio implementa ventanas para texto largo) |
| Tipos de cuantizacion | FP32 (ONNX con paridad verificada); no se documentan otras cuantizaciones |
| Idiomas soportados | sueco (sv) |
| Licencia | MIT (artefacto y código propio; datos derivados CC BY 4.0; se mantiene atribución a KBLab en NOTICE.md) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte del discriminador ELECTRA small en sueco de KBLab y se ajusta como clasificador de regresión con una única logit, a la que se aplica sigmoide. La selección del checkpoint se hizo sobre la validación de DaLAJ: candidato `full-unfrozen` (0 capas congeladas), época 3, con peso de ranking 0,1 y semilla 2026. El conjunto de entrenamiento consta de 38.301 filas, de las cuales 4.222 son sintéticas; las ediciones sintéticas etiquetadas se usan solo en entrenamiento y los grupos relacionados se aíslan en los splits. Las etiquetas binarias se mapean a objetivos heurísticos de 0,95 y 0,35.

Los datos proceden de DaLAJ-GED-SuperLim 2.0 (Elena Volodina y Yousuf Ali Mohammed, Språkbanken Text, Universidad de Gotemburgo, CC BY 4.0). La model card indica que se corrigió la regla de corrupción modal y se reentrenó el modelo. No se documenta uso de RLHF ni DPO. Se incluyen pesos ONNX FP32 con paridad verificada frente al checkpoint de PyTorch; el predictor usa ONNX en CPU y PyTorch en hardware CUDA soportado.

## Capacidades

- Puntuación de gramaticalidad en sueco: devuelve una logit continua (sigmoide aplicable) por entrada.
- Clasificación de texto con pipeline `text-classification`.
- Procesamiento de texto largo mediante ventanas en el predictor del repositorio (no en el pipeline truncado genérico).
- Inferencia en CPU con ONNX (8336 frases/minuto según la organización, incluyendo carga).
- Inferencia en GPU CUDA mediante PyTorch (sin cifra de velocidad declarada).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe: limitada al sueco.

## Casos de uso

- Filtrado de corpus suecos: puntuar oraciones de un corpus web o de subtítulos para descartar fragmentos con baja gramaticalidad antes de usarlos en entrenamiento o análisis, aprovechando el throughput en CPU.
- Priorización en revisión humana de textos de estudiantes: ordenar oraciones por puntuación para que los revisores atiendan primero las de menor valor, con la advertencia de que no sirve para evaluación con consecuencias.
- Preprocesado para sistemas de corrección gramatical (GEC): usar la puntuación como señal auxiliar para decidir qué segmentos requieren corrección o reranking de candidatos.
- Control de calidad en pipelines de traducción o generación en sueco: detectar salidas degradadas comparando la puntuación de la hipótesis frente a la referencia.
- Investigación en lingüística de corpus: medir la distribución de gramaticalidad en distintos registros o dominios suecos con un modelo pequeño y desplegable en CPU.
- Evaluación de la calidad de datos sintéticos: puntuar texto generado en sueco para filtrar muestras antes de incorporarlas a un dataset.
- Despliegue ligero en entornos sin GPU: servir el modelo con ONNX Runtime en CPU para tareas de clasificación por lotes.

## Benchmarks y rendimiento

| Evaluacion | N | Spearman | ROC-AUC |
|---|---|---|---|
| Lexico / validacion | 4536 | 0,547 | 0,816 |
| Seleccionado / validacion | 4536 | 0,724 | 0,918 |
| Seleccionado / test DaLAJ | 4228 | 0,716 | 0,914 |
| Seleccionado / test publico de la tarea | 120 | 0,751 | 0,924 |

La model card advierte de que los resultados del test público ya se conocían de la v1 y que esta revisión es un diagnóstico posterior a la selección, no un test ciego nuevo. Solo la validación de DaLAJ seleccionó el checkpoint; el rendimiento en test privado es desconocido. No se publican comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 para inferencia (16 millones de parámetros); no se documenta cifra oficial.
- GPU recomendadas: cualquier GPU CUDA soportada por PyTorch; el modelo es lo bastante pequeño para ejecutarse en GPU de gama baja.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con soporte CUDA; también funciona en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, recomendado por el autor), PyTorch con Transformers, y el predictor del repositorio para ventanas de texto largo.
- Latencia y throughput: 8336 frases/minuto en CPU según la organización, incluyendo carga, en el hardware del artículo. No se declara cifra de velocidad en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SvenskGrade-electra-small | 16,1 M | no disponible | Spearman 0,716 / ROC-AUC 0,914 en DaLAJ test | MIT (artefacto), CC BY 4.0 (datos) | Hugging Face, ONNX incluido |
| KBLab/electra-small-swedish-cased-discriminator | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Otros correctores GEC en sueco | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Algunas oraciones deficientes reciben puntuaciones altas; la model card atribuye el problema a ruido de anotación, señales de dominio o registro, frases válidas poco frecuentes, ruido en etiquetas sintéticas, una única semilla de entrenamiento y errores entre ventanas.
- La puntuación no es un porcentaje calibrado de corrección gramatical.
- El pipeline genérico de Hugging Face trunca el texto; la política de ventanas solo está en el predictor del repositorio.
- El rendimiento en test privado es desconocido y los resultados del test público son un diagnóstico posterior a la selección.
- No debe usarse para evaluación de estudiantes con consecuencias.
- Solo cubre sueco; no hay soporte multilingüe.
- Licencia MIT sobre el artefacto y el código propio, con obligación de mantener la atribución a KBLab y la procedencia en NOTICE.md; los datos derivados quedan bajo CC BY 4.0.
- Los autores originales de los datos no respaldan este trabajo.
- No se documentan sesgos específicos más allá de las señales de dominio y registro mencionadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pradyumna123456/svenskgrade-electra-small
- Modelo base: https://huggingface.co/KBLab/electra-small-swedish-cased-discriminator
- Código, reproducción y artículo: https://github.com/TNSPRADYUMNA/svenskgrade
- Ablaciones y experimentos: https://github.com/TNSPRADYUMNA/svenskgrade/blob/main/EXPERIMENTS.md
- Dataset DaLAJ-GED-SuperLim 2.0: https://doi.org/10.23695/kxvz-tx42
- Dataset de entrenamiento: https://huggingface.co/datasets/pradyumna123456/svenskgrade-dalaj

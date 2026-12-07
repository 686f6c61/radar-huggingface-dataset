# pavan0202/swedish-grammaticality

## Resumen

Swedish-grammaticality es un modelo de clasificación de texto ajustado para estimar la probabilidad de que una frase en sueco sea gramaticalmente correcta. Lo desarrolla Pavan Kumar Goud Amikula, estudiante de máster en el Blekinge Institute of Technology, y parte de ModernBERT-base de AI Sweden como modelo base. La salida es una puntuación en el intervalo [0,1] obtenida mediante `softmax(logits)[correct]`, donde la clase `correct=1` representa corrección gramatical y `incorrect=0` representa incorrección.

El modelo resuelve un problema acotado: dar una señal automática de corrección gramatical sobre frases de aprendices de sueco, útil para evaluación formativa, corrección asistida o filtrado de datos. Con 149.606.402 parámetros, es un clasificador compacto que se ejecuta en CPU en tiempos razonables (el evaluador oficial midió 21,1 segundos para 341 muestras en un Intel i7-1165G7, es decir, unas 341 muestras por minuto incluyendo carga del modelo).

Es relevante ahora porque aplica la arquitectura ModernBERT (transformer encoder con atención eficiente y contexto extendido en su versión base) a una tarea lingüística de bajo recursos como la gramaticalidad del sueco, con un protocolo de entrenamiento y evaluación documentado de forma inusualmente detallada para un proyecto académico. No obstante, sus métricas son modestas y el propio autor advierte que no debe compararse con resultados del benchmark completo DaLAJ.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), `ModernBertForSequenceClassification` |
| Parametros totales | 149.606.402 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (truncado en entrada) |
| Tipos de cuantizacion | no disponible (pesos safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un `ModernBertForSequenceClassification` nativo construido sobre AI Sweden ModernBERT-base, con revisión fija `0bf738233da3c1bd32bc88cdbeb2c2c01dbac0eb`. La cabeza de clasificación se ajustó primero sobre características congeladas y después se adaptaron los últimos seis bloques contextuales durante dos épocas, manteniendo fijos los bloques anteriores y los embeddings. La función de pérdida combina clasificación y ranking por pares con pesos iguales. Se usó semilla 42, AdamW con LR 3e-5 para el encoder y 3e-4 para la cabeza, batch 16, weight decay 0,01 y entrenamiento en CPU con cuatro hilos. La etapa seleccionada fue `fine_tune_last_6`, época 2.

Los datos provienen de pares confirmados por fuente de DaLAJ (8.000 filas de entrenamiento, 1.000 de calibración, 1.258 de validación y 1.180 de test) más un conjunto puente sintético (800 de entrenamiento, 400 de validación y 400 de test). Las frases correctas y sus variantes con error se agrupan entre particiones para evitar fuga. La selección del modelo usa 0,75 del AUC de validación de aprendices más 0,25 del AUC del puente sintético; la calibración emplea un conjunto separado de 500 familias. La temperatura 3.0 ya está incorporada en los pesos de la cabeza, por lo que no debe aplicarse de nuevo. DaLAJ es CC BY 4.0 y los datos puente CC BY-SA 4.0.

## Capacidades

- Clasificación binaria de gramaticalidad en sueco: devuelve una puntuación de confianza de corrección en [0,1].
- Puntuación de frases individuales con truncado a 128 tokens.
- Detección de errores en frases de aprendices parcialmente normalizadas con un único error.
- Uso como señal de ranking para comparar variantes de una misma frase (el entrenamiento incluye pérdida de ranking por pares).
- Inferencia en CPU sin GPU, apta para entornos con recursos limitados.
- Integración con la librería transformers y con text-embeddings-inference (endpoints compatibles).
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento; es un clasificador puro.

## Casos de uso

- Corrección asistida en plataformas de aprendizaje de sueco: el modelo puntúa la frase del estudiante y permite priorizar las que requieren revisión humana, con la ventaja de ejecutarse en CPU y sin dependencias de GPU.
- Evaluación formativa automática: generar una señal de corrección inmediata en ejercicios de escritura de una sola frase, usando la puntuación como indicador de confianza y no como nota final.
- Filtrado de corpus para entrenamiento: descartar o marcar frases sospechosas de incorrección gramatical en conjuntos de datos en sueco antes de usarlos en el preentrenamiento de otros modelos.
- Ranking de candidatos en generación de texto: comparar varias hipótesis generadas para una misma frase y seleccionar la de mayor puntuación de gramaticalidad como criterio auxiliar de reranking.
- Investigación en gramaticalidad de L2: servir como línea base reproducible para experimentos sobre errores de aprendices de sueco, dado el protocolo detallado de particiones y calibración.
- Control de calidad en pipelines de traducción o parafraseo: detectar salidas degradadas gramaticalmente antes de publicarlas, con un umbral ajustable sobre la puntuación.
- Componente en herramientas de escritura: resaltar frases dudosas en editores de texto para hablantes no nativos, siempre con revisión humana dado el carácter no validado de la severidad.

## Benchmarks y rendimiento

| Test | n | ROC AUC | Spearman |
|---|---:|---:|---:|
| Pares de aprendices confirmados por fuente | 1180 | 0.730689 | 0.399566 |
| Starter oficial | 120 | 0.830278 | 0.634890 |

En el mismo test de aprendices, el modelo previo del proyecto obtuvo AUC 0.605629. El autor advierte que el subconjunto de pares de aprendices no es el benchmark DaLAJ completo y que estas cifras no deben compararse directamente con resultados publicados de DaLAJ completo. El rendimiento y la velocidad en otro hardware y en el conjunto oculto del organizador son desconocidos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en fp32 (149,6 M de parámetros) y en torno a 0,3 GB en fp16; el repo ocupa 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona igualmente en CPU.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (con `attn_implementation='eager'`), text-embeddings-inference; no se documentan pesos GGUF ni soporte explícito de llama.cpp u Ollama.
- Latencia y throughput: el evaluador oficial midió 21,1 segundos para 341 muestras en un Intel i7-1165G7 con 16 GB de RAM en Windows solo CPU, incluyendo importaciones y carga del modelo (unas 341 muestras por minuto).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pavan0202/swedish-grammaticality | 149,6 M | 128 tokens | Clasificación de gramaticalidad en sueco | Apache 2.0 | Hugging Face |
| AI-Sweden-Models/ModernBERT-base | no disponible en la informacion | no disponible en la informacion | Modelo base de encoder para sueco/inglés | no disponible en la informacion | Hugging Face |
| Modelo previo del mismo proyecto | no disponible en la informacion | no disponible en la informacion | Clasificación de gramaticalidad en sueco | no disponible en la informacion | no disponible |

No se dispone de datos de benchmarks de alternativas comparables en la información proporcionada, por lo que no es posible una comparación de rendimiento fiable.

## Limitaciones y advertencias

- Las frases de aprendices con un único error parcialmente normalizadas difieren de ensayos completos; el modelo puede degradarse fuera de ese dominio.
- El filtrado a correcciones confirmadas por fuente excluye casos complejos, lo que sesga la distribución de errores cubiertos.
- Las puntuaciones pueden reflejar vocabulario, puntuación y dominio además de gramática.
- Las etiquetas binarias no establecen una calibración de severidad; la puntuación estima confianza de corrección, no gravedad validada por hablantes nativos.
- Los tokens posteriores al 128 se truncan, lo que puede perder información relevante en frases largas.
- No se realizó revisión independiente por hablantes nativos en el proyecto.
- Los identificadores de escritor y el solapamiento con el preentrenamiento del modelo base no pueden auditarse; el agrupamiento solo cubre familias observables de frase y corrección.
- No es adecuado para calificación de alto impacto.
- Uso comercial permitido por la licencia Apache 2.0, pero deben conservarse las atribuciones de modelo y datos indicadas en NOTICE y BASE_MODEL_CARD.md, incluidas las licencias CC BY 4.0 de DaLAJ y CC BY-SA 4.0 de los datos puente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pavan0202/swedish-grammaticality
- Repositorio de código e interfaz: https://github.com/Pavan-amikula/swedish-grammaticality
- Dataset de entrenamiento: https://huggingface.co/datasets/pavan0202/swedish-grammaticality-training
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base

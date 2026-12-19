# nicomanet/fda-recall-sorter-ettin-150m

## Resumen

`fda-recall-sorter-ettin-150m` es un clasificador de texto multi-etiqueta desarrollado por el usuario nicomanet, entrenado sobre el encoder `jhu-clsp/ettin-encoder-150m` del Johns Hopkins University Center for Language and Speech Processing. Su tarea es clasificar el campo `Reason for Recall` de los eventos de retirada de alimentos de la FDA en siete etiquetas de peligro o causa: `allergen`, `pathogen`, `contamination`, `mislabeling`, `processing_failure`, `regulatory_violation` y `other`.

Se publica como modelo de comparación frente a EmbeddingGemma 2 (271M) dentro de un estudio de clasificación de retiradas alimentarias, y se distribuye como research preview. Con 149 millones de parámetros en el backbone y un contexto máximo de 256 tokens, es un modelo pequeno y rapido de ejecutar, pensado para servir de linea base ligera frente a modelos generativos de mayor tamano.

Su relevancia actual radica en que demuestra que un encoder de 150M puede alcanzar un Micro F1 de 0,9452 en la tarea con umbral plano de 0,5, a una fraccion del coste computacional de un modelo generativo, lo que lo hace interesante como componente de triaje en pipelines de analisis de datos regulatorios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBertModel (encoder transformer) con pooling medio consciente de mascara, Dropout(0.1) y cabeza lineal 768 -> 7 |
| Parametros totales | 149.019.655 (149.014.272 en el backbone + cabeza de 7 clases) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`max_length=256`) |
| Tipos de cuantizacion | no disponible (entrenado con autocast bf16 y pesos maestros FP32) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT (conserva copyright 2025 Johns Hopkins University Center for Language and Speech Processing) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte del encoder `jhu-clsp/ettin-encoder-150m`, una variante de ModernBERT con dimension oculta de 768. Sobre la salida del encoder se aplica un pooling medio consciente de la mascara de atencion, seguido de Dropout(0.1) y una capa lineal de 768 a 7 logits. El entrenamiento usa `BCEWithLogitsLoss`, lo que permite clasificacion multi-etiqueta independiente por clase.

Los datos de entrenamiento proceden de `FDARecall_train_v2.csv`, con 7.582 eventos tras eliminar 73 eventos casi duplicados (211 filas) que coincidian con las razones del conjunto de test. El split es 90/10 estratificado por etiquetas raras: 6.824 eventos de entrenamiento y 758 de validacion. Se uso AdamW con `lr=5e-5` y `weight_decay=0.01`, schedule coseno con 10% de warmup lineal, 6 epocas, batch size 32, `max_length=256` y autocast bf16 con pesos maestros en FP32. La semilla fue `20261203`. El entrenamiento se ejecuto en una NVIDIA L4 en Modal durante 209,19 segundos de GPU (3,49 minutos), 3,2 veces mas rapido que EmbeddingGemma 2.

Las etiquetas de entrenamiento fueron generadas por el modelo Kimi K3.1 Pro, no por anotadores humanos, lo que constituye una limitacion importante del dataset.

## Capacidades

- Clasificacion multi-etiqueta de texto en siete categorias de peligro alimentario.
- Asignacion de etiquetas mediante umbral plano de 0,5 por clase, con supresion de `other` cuando se activa cualquier etiqueta de peligro y fallback a la etiqueta de mayor probabilidad si ninguna supera 0,5.
- Procesamiento de texto en ingles con longitud maxima de 256 tokens.
- Salida de probabilidades por clase, util para inspeccion y ajuste de umbrales.
- No soporta generacion de texto, tool calling, agentes, vision ni audio.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Triaje automatizado de retiradas de alimentos: el modelo clasifica el texto de `Reason for Recall` en segundos y permite enrutar cada evento al equipo responsable (alergenos, patogenos, etiquetado) sin revision manual previa.
- Analisis exploratorio de bases de datos regulatorias: procesar lotes de eventos historicos de la FDA para construir series temporales por tipo de peligro y detectar tendencias.
- Linea base en investigacion: servir como referencia cuantitativa (Micro F1 0,9452) frente a modelos generativos como Kimi K3.1 Pro o EmbeddingGemma 2 en estudios de clasificacion regulatoria.
- Pre-filtrado en pipelines de monitorizacion: marcar eventos con probabilidad alta de `allergen` o `pathogen` para priorizar alertas internas antes de la revision humana.
- Etiquetado asistido para anotacion: generar etiquetas candidatas con probabilidades para acelerar la revision manual de nuevos eventos.
- Clasificacion en entornos con recursos limitados: al ser un encoder de 150M con contexto de 256 tokens, puede ejecutarse en CPU o en GPU consumer para procesar volumenes moderados de texto sin infraestructura dedicada.
- Comparacion de estrategias de umbral: las probabilidades por clase permiten estudiar el compromiso precision-recall en etiquetas raras como `processing_failure` o `regulatory_violation`.

## Benchmarks y rendimiento

Evaluacion final sobre `FDARecall_test_labeled_v6.csv` (500 eventos, umbral plano 0,5, nunca usados en entrenamiento ni en seleccion de umbral):

| Etiqueta | Soporte test | Precision | Recall | F1 (Ettin 150M) | F1 teacher `kimi-k3.1-pro` |
|---|---:|---:|---:|---:|---:|
| `allergen` | 196 | 0,9608 | 1,0000 | 0,9800 | 0,9949 |
| `pathogen` | 160 | 0,9688 | 0,9688 | 0,9688 | 0,9907 |
| `contamination` | 84 | 0,9310 | 0,9643 | 0,9474 | 0,9882 |
| `mislabeling` | 48 | 0,9000 | 0,7500 | 0,8182 | 0,8989 |
| `processing_failure` | 12 | 0,8000 | 0,6667 | 0,7273 | 0,9565 |
| `regulatory_violation` | 11 | 1,0000 | 0,7273 | 0,8421 | 1,0000 |
| `other` | 10 | 0,7273 | 0,8000 | 0,7619 | 0,8889 |
| Micro F1 | 521 | 0,9462 | 0,9443 | 0,9452 | 0,9817 |
| Macro F1 | - | - | - | 0,8637 | 0,9597 |
| Exact Match | 500 | - | - | 465/500 (93,0%) | 486/500 (97,2%) |

No se han publicado resultados de benchmarks en la informacion disponible fuera de esta evaluacion especifica de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en bf16/fp16 para los pesos (149M parametros) mas el overhead de activaciones y contexto, lo que situa el consumo total en torno a 1-2 GB en GPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el propio entrenamiento se ejecuto en una NVIDIA L4. Funciona en RTX 4090, RTX 3090, T4, A100, H100 y GPUs de gama media.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna (RTX 3060 en adelante) e incluso en CPU para volumenes moderados.
- Opciones de despliegue: transformers (libreria nativa), con exportacion a ONNX posible; no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI, aunque al ser un encoder de clasificacion no son las herramientas habituales para este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el entrenamiento completo requirio 209,19 segundos de GPU en una L4 para 6 epocas sobre 6.824 eventos, lo que da una idea del coste por evento, pero no se publican mediciones de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | F1 relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `fda-recall-sorter-ettin-150m` | 149M | 256 tokens | Clasificacion multi-etiqueta de retiradas FDA | Micro F1 0,9452; Macro F1 0,8637 | MIT | Hugging Face y Kaggle |
| EmbeddingGemma 2 | 271M | no disponible | Modelo de comparacion en el mismo estudio | no disponible en la informacion | no disponible | no disponible |
| `kimi-k3.1-pro` (teacher) | no disponible | no disponible | Modelo generativo que etiqueto el dataset y sirve de referencia | Micro F1 0,9817; Macro F1 0,9597 | no disponible | no disponible |

No se dispone de datos de otros clasificadores comparables de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Las etiquetas de entrenamiento de 7.582 eventos fueron escritas por Kimi K3.1 Pro, un modelo, no por personas.
- La clave de test de 500 eventos fue etiquetada por un modelo (GPT Astra), revisada por Claude y con los casos dificiles resueltos por Marcus; 37 de los 500 eventos siguen marcados como `unsure=true`.
- Varias reglas de etiquetado se escribieron despues de revisar errores del test (`TAG_RULES.md`); las etiquetas de entrenamiento se generaron antes de las resoluciones 8 a 16, por lo que los clasificadores aprendieron las reglas anteriores y no se reentreno.
- Las etiquetas raras tienen muy pocos ejemplos en test (`processing_failure`: 12, `regulatory_violation`: 11, `other`: 10), por lo que su F1 por etiqueta puede variar notablemente con pocos eventos.
- Es un research preview: no debe usarse para decisiones de seguridad alimentaria, determinaciones de cumplimiento normativo ni alertas publicas de retirada.
- El modelo solo procesa ingles y textos de hasta 256 tokens; textos mas largos se truncan.
- Riesgo de alucinacion bajo en sentido generativo (no genera texto), pero riesgo de clasificacion erronea en etiquetas raras y en casos ambiguos.
- La licencia MIT permite uso comercial, pero las limitaciones anteriores desaconsejan su uso en produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/nicomanet/fda-recall-sorter-ettin-150m
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m
- Kaggle: `mwashington4/fda-recall-sorter-ettin-150m` (no se proporciona URL directa en la informacion disponible)

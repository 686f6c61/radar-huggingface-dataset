# saphyTheGoat/swedish-grammar-scorer

## Resumen

El modelo `saphyTheGoat/swedish-grammar-scorer` es un clasificador de texto basado en ModernBERT afinado para puntuar la correccion gramatical de texto en sueco con un valor continuo entre 0 y 1. Lo desarrolla Sophie Cook (usuario `saphyTheGoat`) en el contexto de un proceso de seleccion de tesis de master de AI Sweden, y deriva del checkpoint base `AI-Sweden-Models/ModernBERT-base`, un encoder transformer de aproximadamente 149,6 millones de parametros.

El problema que aborda es la evaluacion automatica de gramaticalidad en sueco: dada una frase, el modelo devuelve una puntuacion de regresion entrenada con error cuadratico medio (MSE), pensada para ordenar oraciones por su correccion. Es relevante ahora porque ModernBERT representa una generacion reciente de encoders con contexto extendido y eficiencia mejorada frente a BERT clasico, y porque el sueco dispone de pocos recursos abiertos especificos para tareas de evaluacion gramatical automatica.

No obstante, conviene ser transparente desde el inicio: los resultados publicados por el propio autor son muy debiles (correlacion de Spearman de 0,064 y ROC-AUC de 0,548 sobre 120 ejemplos de test), y la model card lo describe explicitamente como un prototipo experimental que no debe usarse como herramienta fiable de evaluacion gramatical. Esta ficha lo trata, por tanto, como una pieza de investigacion y no como un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), cabeza de clasificacion para regresion |
| Parametros totales | 149.605.633 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; el autor no documenta cuantizaciones) |
| Idiomas soportados | sueco (sv) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `AI-Sweden-Models/ModernBERT-base`, un encoder transformer de la familia ModernBERT adaptado al sueco, y le anade una cabeza de clasificacion configurada para regresion de una unica salida (puntuacion de gramaticalidad). La longitud maxima de secuencia durante el entrenamiento fue de 256 tokens, lo que limita la evaluacion a fragmentos cortos de texto.

El ajuste fino se realizo sobre un dataset de 2.068 ejemplos que combina los datos originales proporcionados por AI Sweden con oraciones suecas sinteticas que contienen distintos tipos de errores gramaticales. La funcion de perdida fue MSE, con 2 epocas, batch size de 16, learning rate de 2e-5, weight decay de 0,01, optimizador AdamW y semilla 42, en un entorno de Google Colab. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni innovaciones como decodificacion especulativa o atencion lineal; se trata de un ajuste fino supervisado convencional sobre un dataset pequeno y en gran parte sintetico.

## Capacidades

- Puntuacion de gramaticalidad en sueco: devuelve un valor continuo (clampado entre 0 y 1) que pretende reflejar la correccion gramatical de una frase.
- Clasificacion de texto corto: procesa entradas de hasta 256 tokens, adecuado para oraciones o parrafos breves.
- Regresion supervisada: entrenado con MSE para producir una puntuacion ordinal, no etiquetas discretas.
- Integracion con el ecosistema transformers: compatible con `AutoModelForSequenceClassification` y con text-embeddings-inference segun los tags del repo.
- Sin soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento.
- Capacidad multilingue: no disponible; el modelo esta orientado exclusivamente al sueco.

## Casos de uso

- Investigacion sobre evaluacion gramatical automatica: el modelo sirve como punto de partida o linea base en experimentos academicos sobre scoring de gramaticalidad en sueco, dado que su codigo de uso y su dataset estan publicados.
- Filtrado exploratorio de corpus sinteticos: puede usarse para ordenar grandes lotes de oraciones generadas y priorizar las que el modelo puntua alto, siempre con revision humana posterior dada su baja correlacion.
- Generacion de datos de entrenamiento: las puntuaciones pueden emplearse como senal debil para etiquetar pares de oraciones correctas e incorrectas en pipelines de aumento de datos.
- Reproduccion de experimentos docentes: por su tamano (149,6 M de parametros) y su entrenamiento en Colab, es adecuado como ejemplo didactico de ajuste fino de ModernBERT para tareas de regresion.
- Analisis de errores gramaticales en textos cortos: en combinacion con heuristicas y revision humana, puede ayudar a detectar oraciones sospechosas en herramientas internas de correccion de sueco.
- Benchmark de encoders suecos: sirve para comparar el rendimiento de variantes de ModernBERT en una tarea concreta de clasificacion gramatical, aunque sus metricas actuales son muy bajas.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con el script oficial de AI Sweden sobre 120 ejemplos de test:

| Metrica | Resultado |
|---|---:|
| Correlacion de Spearman | 0,064 |
| ROC-AUC | 0,548 |
| Tiempo de ejecucion | 11,2 s (incluye carga del modelo) |
| Muestras por minuto | 644 |

No se han publicado resultados comparativos con otros modelos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,6 GB de pesos mas overhead de activaciones y tokenizador; en fp16, alrededor de 0,3 GB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso CPU son suficientes para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, sin restricciones practicas por tamano.
- Opciones de despliegue: transformers (uso documentado), text-embeddings-inference (segun tags del repo), y potencialmente ONNX u otras runtimes de encoder, aunque no estan documentadas por el autor.
- Latencia y throughput estimados: el autor reporta 644 muestras por minuto en Google Colab incluyendo carga del modelo; en hardware dedicado el throughput seria considerablemente mayor, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| saphyTheGoat/swedish-grammar-scorer | 149,6 M | 256 tokens | Scoring de gramaticalidad en sueco | no disponible | Hugging Face |
| AI-Sweden-Models/ModernBERT-base | ~149 M | contexto extendido de ModernBERT (no disponible en detalle) | Encoder base para sueco | no disponible en esta ficha | Hugging Face |
| Modelos de correccion gramatical multilingues (p. ej. variantes de GECToR o T5 para GEC) | variable | variable | Correccion gramatical | variable | variable |

No se dispone de datos de benchmarks comparativos con alternativas en la informacion proporcionada; la comparativa se limita a tamano, contexto y disponibilidad.

## Limitaciones y advertencias

- Rendimiento muy bajo: correlacion de Spearman de 0,064 y ROC-AUC de 0,548 indican una capacidad de discriminacion practicamente nula sobre el conjunto de test oficial.
- El autor lo describe como prototipo experimental y advierte explicitamente de que no debe usarse como herramienta fiable de evaluacion gramatical.
- Los datos de entrenamiento son en gran parte sinteticos, con estructuras de frase repetitivas y puntuaciones asignadas manualmente, lo que limita la generalizacion a sueco diverso.
- Dataset de entrenamiento muy pequeno (2.068 ejemplos) y solo 2 epocas, insuficiente para una tarea de regresion robusta.
- Ventana de contexto limitada a 256 tokens: no evalua documentos largos.
- Solo sueco; no hay soporte multilingue documentado.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de cualquier uso en produccion.
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si de puntuaciones sin significado fiable (falsos positivos y negativos).
- Sesgos conocidos: no documentados, pero probables dado el origen sintetico y limitado del dataset.
- No apto para produccion sin un reentrenamiento sustancial y una evaluacion con datos reales y diversos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saphyTheGoat/swedish-grammar-scorer
- Dataset de entrenamiento: https://huggingface.co/datasets/saphyTheGoat/swedish-grammar-dataset
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-base

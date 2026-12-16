# Rbooii/CyberBully-Detection-indoBERT

## Resumen

CyberBully-Detection-indoBERT es un conjunto de dos checkpoints de clasificacion binaria de texto en indonesio, desarrollado por el usuario Rbooii, que detecta contenido potencialmente abusivo o de bullying en publicaciones de redes sociales. Ambos checkpoints parten del modelo base `indobenchmark/indobert-base-p1` (IndoBERT base, arquitectura BERT de 12 capas) y se publican bajo licencia CC BY-NC-SA 4.0, lo que restringe su uso a fines no comerciales.

El repositorio ofrece dos variantes: `a/`, entrenada exclusivamente con 10.397 filas reales, y `b2/`, entrenada con 30.397 filas (10.397 reales mas 20.000 ejemplos sinteticos generados por plantillas). La diferencia clave es el compromiso entre precision y recall: el modelo `a/` es conservador (alta precision, bajo recall en bullying indirecto), mientras que `b2/` mejora la deteccion de sarcasmo, subtweets e indirectas a costa de mas falsos positivos.

Es relevante como referencia metodologica para investigacion en moderacion de contenido en indonesio, especialmente por documentar explicitamente el efecto del aumento de datos sinteticos y por publicar umbrales de decision calibrados por checkpoint. El modelo no es un sistema de moderacion automatica listo para produccion y requiere revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base, 12 capas, IndoBERT) |
| Parametros totales | No disponible en la informacion proporcionada (modelo base IndoBERT base-p1) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (id) |
| Licencia | CC BY-NC-SA 4.0 (pesos ajustados); modelo base MIT |
| Formato de pesos | safetensors (via transformers) |

## Arquitectura y entrenamiento

Ambos checkpoints son fine-tunings de `indobenchmark/indobert-base-p1`, un encoder BERT preentrenado en indonesio. La cabeza de clasificacion es de dos clases (`0` = non-bully, `1` = bully) y se entrena con pesos de clase para compensar el desbalance. El entrenamiento usa 3 epocas, batch size 16, longitud maxima de 128 tokens, learning rate 2e-5 y semilla 42.

El checkpoint `a/` se entrena solo con 10.397 filas reales. El checkpoint `b2/` anade 20.000 ejemplos sinteticos (14.000 positivos y 6.000 negativos dificiles) generados a partir de plantillas y filtrados para eliminar duplicados, PII, URLs y solapamiento con los splits de evaluacion. Los datos sinteticos solo se usan en entrenamiento; validacion, test y evaluacion manual contienen exclusivamente datos reales. El conjunto de datos original es *Indonesian Abusive and Hate Speech Twitter Text* (Ibrohim y Budi, 2019), etiquetado para hate speech y lenguaje abusivo, no especificamente para cyberbullying.

Cada checkpoint incluye un archivo `threshold.json` con el umbral de decision seleccionado (0,42 para `a/` y 0,50 para `b2/`), que no se carga automaticamente con `from_pretrained` y debe leerse por separado.

## Capacidades

- Clasificacion binaria de texto en indonesio: devuelve probabilidad de bullying y etiqueta segun umbral configurable.
- Deteccion de lenguaje abusivo, hate speech y bullying explicito en publicaciones de Twitter.
- Deteccion de bullying indirecto: sarcasmo, subtweets, indirectas, body shaming y elogios falsos (especialmente en el checkpoint `b2/`).
- Soporte de umbral de decision ajustable por checkpoint para calibrar precision frente a recall.
- No soporta generacion de texto, tool calling, agentes, vision, audio ni modo de razonamiento.
- Capacidad multilingue limitada al indonesio; no se documenta soporte de otros idiomas.

## Casos de uso

- Investigacion academica en deteccion de bullying en indonesio: comparar el efecto de datos sinteticos frente a datos reales usando los checkpoints `a/` y `b2/` con el mismo pipeline.
- Filtrado previo en pipelines de moderacion: usar el modelo como primera capa que marca candidatos para revision humana, aprovechando el umbral ajustable para controlar la tasa de falsos positivos.
- Etiquetado asistido de corpus: preanotar tweets en indonesio con la probabilidad de bullying y priorizar manualmente los casos cercanos al umbral.
- Docencia y demos de NLP: ilustrar fine-tuning de IndoBERT, calibracion de umbrales y evaluacion con conjuntos manuales pequenos.
- Analisis de discurso en redes sociales: medir prevalencia de lenguaje abusivo en muestras de Twitter en indonesio, siempre con supervision humana de los resultados.
- Deteccion de sarcasmo e indirectas en campanas de monitoreo: usar `b2/` cuando el objetivo sea maximizar recall sobre bullying no explicito, aceptando mas falsos positivos en critica o texto neutro.
- Evaluacion de sesgo y robustez: emplear el conjunto manual de 40 filas revisadas para analizar categorias como body shaming, sarcasmo laboral e insinuaciones.

## Benchmarks y rendimiento

| Checkpoint | Split | Umbral | Accuracy | Precision (bully) | Recall (bully) | F1 (bully) |
|---|---|---:|---:|---:|---:|---:|
| A | validation | 0,42 | 0,922 | 0,933 | 0,925 | 0,929 |
| B2 | validation | 0,50 | 0,908 | 0,922 | 0,913 | 0,917 |
| A | test | 0,42 | 0,917 | 0,923 | 0,928 | 0,925 |
| B2 | test | 0,05 | 0,908 | 0,896 | 0,943 | 0,919 |
| A | manual eval (40) | 0,42 | 0,500 | 1,000 | 0,259 | 0,412 |
| B2 | manual eval (40) | 0,50 | 0,850 | 0,839 | 0,963 | 0,897 |

Advertencia: la fila de test de B2 se midio con umbral 0,05 antes de fijar la politica de umbrales; el umbral de despliegue es 0,50 pero B2 no se ha reevaluado en test con ese umbral, por lo que no debe compararse directamente con la fila de A. Los splits de validacion y test tienen 1.300 filas cada uno; el conjunto manual tiene 40 filas revisadas (10 propuestas adicionales excluidas). No se reportan intervalos de confianza ni tests estadisticos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; al tratarse de un BERT base (repo de 1,0 GB con dos checkpoints safetensors), la inferencia en fp32 cabe en GPUs consumer de gama media, pero no se documentan cifras exactas.
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA suficiente para un encoder BERT base es adecuada.
- Cabe en GPU consumer: previsiblemente si (modelo tipo BERT base), aunque no se especifica.
- Opciones de despliegue: transformers (unica libreria documentada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CyberBully-Detection-indoBERT (A / B2) | No disponible (base IndoBERT base-p1) | 128 tokens | Clasificacion binaria bullying (indonesio) | CC BY-NC-SA 4.0 | Hugging Face |
| indobenchmark/indobert-base-p1 | No disponible en la informacion | No disponible | Modelo base encoder (indonesio) | MIT | Hugging Face |
| Otros clasificadores de hate speech en indonesio | No disponible | No disponible | Clasificacion | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un sistema de moderacion ni de sancion automatica: requiere revision humana obligatoria.
- El modelo no lee contexto conversacional, relaciones entre usuarios ni tono; analiza cada texto de forma aislada.
- Falsos positivos posibles en critica, conversacion neutra y bromas entre amigos.
- Los datos sinteticos de B2 son basados en plantillas; el modelo puede aprender patrones del generador.
- El conjunto de evaluacion manual es pequeno (40 filas revisadas) y varias categorias tienen una sola fila, por lo que su accuracy es inestable.
- Gaslighting no se mide: las cinco filas de esa categoria siguen como propuestas.
- El dataset original es de Twitter en indonesio etiquetado para hate speech y lenguaje abusivo, no un dataset dedicado de cyberbullying.
- B2 no se ha reevaluado en test con el umbral de despliegue 0,50.
- Los resultados provienen de un unico split y semilla; no hay intervalos de confianza ni tests estadisticos.
- Licencia CC BY-NC-SA 4.0: no permite uso comercial, exige atribucion y obliga a que las obras derivadas usen la misma licencia.
- El modelo base IndoBERT base-p1 tiene licencia MIT, pero los pesos ajustados de este repositorio quedan bajo CC BY-NC-SA 4.0.

## Enlaces

- Hugging Face: https://huggingface.co/Rbooii/CyberBully-Detection-indoBERT
- Modelo base: https://huggingface.co/indobenchmark/indobert-base-p1
- Dataset original: *Indonesian Abusive and Hate Speech Twitter Text* de Ibrohim y Budi (2019), CC BY-NC-SA 4.0 (no se proporciona URL en la informacion disponible)

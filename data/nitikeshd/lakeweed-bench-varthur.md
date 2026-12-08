# nitikeshd/lakeweed-bench-varthur

## Resumen

LakeWeedBench · Varthur no es un modelo de lenguaje, sino un clasificador geoespacial de tipo regresión logística entrenado para detectar cobertura de vegetación acuática (macrófitos) en imágenes Sentinel-2 del lago Varthur (Bangalore, India). Lo desarrolla el usuario de Hugging Face nitikeshd como parte del proyecto LakeWeedBench, un banco de pruebas reproducible para el seguimiento de vegetación flotante mediante teledetección. El modelo consume reflectancias de superficie en las bandas azul, verde, rojo e infrarrojo cercano, junto con NDVI y green NDVI, y devuelve una máscara booleana de vegetación sobre la rejilla de la escena.

Su relevancia es acotada pero concreta: demuestra que un clasificador lineal de apenas unos pocos coeficientes, ejecutable en CPU, puede igualar o superar ligeramente una heurística clásica de umbral NDVI en esta tarea. Con 13.108 píxeles etiquetados de Varthur (20 de marzo de 2019) como conjunto de entrenamiento y 30.387 píxeles de Bellandur del mismo pase como conjunto retenido, el modelo alcanza un F1 de 98,82 % frente al 98,62 % del umbral fijo NDVI ≥ 0,30.

No hay arquitectura neuronal, ni parámetros en el sentido habitual, ni ventana de contexto, ni soporte multilingüe. Los pesos se distribuyen como un JSON con la normalización de características, los coeficientes ajustados y el umbral de probabilidad de 0,5, acompañados de un script Python (`lakeweed_model.py`) y un fichero de requisitos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Regresión logística (clasificador lineal sobre características espectrales) |
| Parámetros totales | no disponible (coeficientes escasos en JSON; no se publica el recuento) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica |
| Tipos de cuantización | no disponible (pesos en JSON de texto; ejecución en CPU con numpy) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | JSON (`model-varthur.json`) con normalización, coeficientes y umbral |

## Arquitectura y entrenamiento

El modelo es una regresión logística binaria. Las características de entrada son las reflectancias de superficie Sentinel-2 en azul, verde, rojo e infrarrojo cercano, más dos índices derivados: NDVI y green NDVI. El fichero JSON almacena los parámetros de normalización de cada característica, los coeficientes ajustados y el umbral de decisión fijado en 0,5. La inferencia se realiza con numpy sobre la rejilla de la escena, produciendo una máscara booleana de vegetación limitada a los píxeles válidos.

El entrenamiento emplea 13.108 píxeles utilizables etiquetados del footprint de Varthur correspondientes al 20 de marzo de 2019. Como conjunto retenido se usan 30.387 píxeles utilizables de Bellandur del mismo pase. No se documenta el esquema de partición interno, la estrategia de validación ni si hubo ajuste de hiperparámetros más allá de la selección del umbral. No se menciona entrenamiento con RLHF, DPO ni ninguna innovación de decodificación; el modelo no genera texto ni secuencias.

## Capacidades

- Clasificación binaria de cobertura de vegetación acuática (macrófitos) a partir de reflectancias Sentinel-2.
- Cálculo de NDVI y green NDVI como características derivadas dentro del pipeline (`scene_features`).
- Inferencia en CPU con numpy, sin GPU ni framework de deep learning.
- Producción de una máscara booleana alineada con la rejilla de la escena de entrada.
- Gestión de píxeles no válidos mediante la máscara `valid` devuelta por `scene_features`.
- No soporta tool calling, agentes, razonamiento multi-paso, visión general ni capacidades multilingües.

## Casos de uso

- Seguimiento de vegetación flotante en lagos urbanos: dado un pase Sentinel-2, el modelo genera una máscara de cobertura que permite estimar la extensión de macrófitos en Varthur y compararla entre fechas.
- Reproducción de limpiezas históricas: la model card menciona un "replay" de limpieza histórica para ilustrar la posible reaparición de la vegetación; el modelo sirve para generar las máscaras de partida de ese análisis.
- Validación de heurísticas espectrales: al compararse directamente con el umbral NDVI ≥ 0,30, sirve como referencia para decidir si merece la pena sustituir una regla fija por un clasificador ajustado.
- Prototipado rápido en entornos sin GPU: al ejecutarse en CPU con numpy, permite montar un pipeline de teledetección en portátiles o contenedores ligeros.
- Docencia y experimentación en teledetección: el par modelo + dataset + benchmark reproducible en GitHub facilita reproducir el experimento completo desde cero.
- Evaluación de transferibilidad entre masas de agua: el uso de Bellandur como conjunto retenido permite estudiar hasta qué punto un modelo ajustado en Varthur generaliza a otro lago del mismo pase.
- Integración en scripts de monitorización periódica: el bajo coste computacional permite ejecutarlo sobre cada nueva escena descargada sin infraestructura dedicada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de evaluación (acuerdo de cobertura con un mapa de referencia de 2019):

| Método | Precisión | Recall | F1 |
|---|---:|---:|---:|
| Umbral fijo NDVI ≥ 0,30 | 98,53 % | 98,70 % | 98,62 % |
| Modelo Varthur | 99,22 % | 98,42 % | 98,82 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, sobre el conjunto retenido de Bellandur) en la información disponible.

## Requisitos de hardware

- Inferencia en CPU; no requiere GPU ni VRAM dedicada.
- Dependencias mínimas: Python con numpy (véase `requirements.txt` del repositorio del modelo).
- Cabe en cualquier equipo capaz de cargar en memoria la escena Sentinel-2 en formato `.npz`.
- Despliegue mediante script Python (`lakeweed_model.py`) o integración directa en pipelines numpy; no aplican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput no disponibles; al ser una regresión logística sobre píxeles, el coste dominante será la carga y el preprocesado de la escena, no el modelo.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | F1 reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LakeWeedBench · Varthur | Regresión logística | Bandas S2 + NDVI + green NDVI | 98,82 % | no disponible | Hugging Face |
| Umbral fijo NDVI ≥ 0,30 | Regla heurística | NDVI | 98,62 % | no aplica | Referencia interna del benchmark |
| Otros modelos de segmentación de vegetación acuática | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Las métricas miden únicamente el acuerdo de cobertura con un mapa de referencia de 2019; no validan la identificación de especies ni la precisión de la reaparición histórica, que según la model card requieren observaciones espaciales independientes y fechadas.
- El modelo se entrena con datos de un único pase (20 de marzo de 2019) y un único lago (Varthur); su comportamiento en otras fechas, estaciones o masas de agua no está documentado.
- No se especifica la licencia, por lo que el uso comercial queda sin garantías legales hasta que el autor la declare.
- No hay información sobre sesgos, calibración de probabilidades ni robustez frente a nubes, sombras o aerosoles.
- El umbral de 0,5 está fijado en los pesos y no se documenta su sensibilidad; cambios en la distribución espectral pueden degradar la precisión.
- No es un modelo de lenguaje: no admite prompts, contexto, tool calling ni generación de texto; cualquier uso en esos términos es un error de categoría.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí de falsos positivos/negativos en la máscara, especialmente en píxeles de agua turbia o mezclas espectrales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitikeshd/lakeweed-bench-varthur
- Dataset y atribución: https://huggingface.co/datasets/nitikeshd/lakeweed-bench
- Benchmark reproducible en GitHub: https://github.com/nitikeshq/lakeweed-bench

# Scicom-intl/Melati-Emotion-Whisper-Large-V3

## Resumen

Melati-Emotion-Whisper-Large-V3 es un clasificador de emociones en habla desarrollado por Scicom-intl (Husein Zolkepli) como parte del proyecto Melati, un pipeline de etiquetado de podcasts multilingues. El modelo identifica cual de siete emociones (neutral, alegria, tristeza, enfado, sorpresa, miedo, asco) transmite un fragmento de audio, y se utiliza para insertar marcas de emocion en transcripciones de podcast. Esta version publica se ha entrenado exclusivamente con corpus cuya licencia permite explicitamente obras derivadas, a diferencia de las cinco cabezas que el pipeline ejecuta en produccion.

Tecnicamente, el modelo reutiliza el encoder de openai/whisper-large-v3 congelado en float16 y anade una cabeza ligera en float32 entrenada sobre sus caracteristicas. La cabeza aplica mean-pooling sobre las capas del encoder, una mezcla softmax aprendida de las capas, LayerNorm, una capa oculta de 256 unidades y siete salidas. El checkpoint pesa unos 637 millones de parametros y ocupa 1,3 GB en el repositorio.

Su relevancia actual radica en la escasez de clasificadores de emocion con evaluacion honesta fuera de dominio: el autor publica resultados en clips retenidos de nEMO y NonverbalTTS, ademas de umbrales calibrados a tasas de emocion realistas en podcast. La licencia es estrictamente de investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder Whisper-large-v3 congelado (float16) mas cabeza de clasificacion propia (float32): pooling de capas, mezcla softmax aprendida, LayerNorm, capa oculta de 256 unidades, 7 salidas |
| Parametros totales | 637.301.288 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s de Whisper; pooling restringido a los frames del clip real) |
| Tipos de cuantizacion | no disponible (pesos en float16 para el encoder y float32 para la cabeza) |
| Idiomas soportados | no declarados oficialmente; los datos de entrenamiento cubren bangla, ingles, frances, italiano, ruso y espanol |
| Licencia | melati-emotion-research (solo investigacion no comercial) |
| Formato de pesos | safetensors |
| Entrada | audio a 16 kHz, feature extractor de Whisper |
| Etiquetas de salida | neutral, happy, sad, angry, surprised, fearful, disgusted |
| Libreria | transformers (requiere trust_remote_code) |

## Arquitectura y entrenamiento

El modelo no reentrena el encoder de Whisper: lo congela en float16 y extrae caracteristicas sobre las que entrena una cabeza pequena en float32. La cabeza calcula el mean-pooling de cada capa del encoder sobre los frames del propio clip (no sobre el relleno de 30 s de Whisper), combina las capas mediante una mezcla softmax aprendida, aplica LayerNorm y pasa por una capa oculta de 256 unidades hasta siete logits. El codigo de entrenamiento y evaluacion esta disponible en el repositorio de GitHub del proyecto.

Los datos de entrenamiento son nueve corpus con licencia permisiva, ponderados por igual en la perdida y con clases equilibradas dentro de cada corpus: EMNS (1063 clips, Apache-2.0), Emozionalmente (6902, CC BY 4.0), JL-Corpus (1440, CC0), MESD (862, CC BY 4.0), Oreau (502, CC BY 4.0), RESD (1396, MIT), SUBESCO (7000, CC BY 4.0), EmoV-DB (5172, licencia no comercial) y Expresso (4558, CC BY-NC 4.0). La mayoria son corpus actuados; Expresso incluye lectura e improvisacion. No se documenta el uso de RLHF ni DPO, al tratarse de una tarea de clasificacion supervisada.

## Capacidades

- Clasificacion de emociones en audio de habla con siete etiquetas: neutral, happy, sad, angry, surprised, fearful y disgusted.
- Etiquetado por clip con pooling restringido a los frames reales del audio, evitando que el relleno de 30 s de Whisper contamine la prediccion.
- Umbrales calibrados por emocion para decidir cuando se asigna una etiqueta no neutral, con el objetivo de mantener un 75 % de precision a tasas de emocion tipicas de podcast.
- Funcion auxiliar `Emotion.classify` y `Emotion.label` en `melati_emotion.py` que reproduce el comportamiento del pipeline de produccion.
- Integracion con el ecosistema transformers mediante `AutoModel` y `AutoFeatureExtractor` con `trust_remote_code=True`.
- Soporte multilingue de facto limitado a los seis idiomas presentes en el entrenamiento (bangla, ingles, frances, italiano, ruso y espanol).
- No soporta tool calling, agentes, vision, audio generativo ni razonamiento multi-paso: es un clasificador discriminativo.

## Casos de uso

- Etiquetado de transcripciones de podcast: el modelo inserta marcas como `<happy>...</happy>` en los transcripts del pipeline Melati, permitiendo busqueda y analisis por tono emocional en archivos largos divididos en clips.
- Analisis de sentimiento en atencion al cliente: procesar grabaciones de llamadas para detectar enfado o frustracion y priorizar casos con riesgo de escalado, usando los umbrales calibrados para no generar falsos positivos excesivos.
- Investigacion en linguistica afectiva: comparar la expresividad emocional entre corpus actuados y espontaneos, aprovechando que el modelo se entrena con nueve corpus heterogeneos y publica evaluacion leave-one-corpus-out.
- Moderacion de contenido en plataformas de audio: detectar clips con tono agresivo o gritos como senal preliminar para revision humana, dado que la emocion "angry" tiene umbral 0,64 y recall del 35 % a 75 % de precision.
- Monitorizacion de bienestar en entornos sanitarios o de teleasistencia: identificar tristeza o miedo en conversaciones con pacientes, siempre como herramienta de triaje y nunca como diagnostico, con la advertencia de que tristeza y miedo tienen recall bajo.
- Enriquecimiento de datasets de habla: generar etiquetas emocionales debiles sobre corpus no anotados para preentrenar o filtrar datos antes de una anotacion humana, usando la salida softmax como puntuacion continua.
- Analisis de contenido audiovisual para medios: segmentar entrevistas o programas por carga emocional y construir indices de intensidad afectiva a lo largo del tiempo.

## Benchmarks y rendimiento

Evaluacion sobre 7.791 clips retenidos en los que ninguno de los modelos comparados entreno (nEMO, polaco actuado, y la mitad VoxCeleb de NonverbalTTS, entrevistas en ingles):

| Conjunto retenido | UAR (este modelo) | Precision (este modelo) |
|---|---|---|
| nEMO | 0,559 | 57 % |
| NonverbalTTS, mitad VoxCeleb | 0,520 | 66 % |
| Ambos | 0,538 | 61 % |

Rendimiento de los umbrales por emocion, con precision reponderada a tasas asumidas de podcast:

| Emocion | Umbral | Tasa asumida en podcast | Recall | Precision a esa tasa |
|---|---|---|---|---|
| happy | 0,83 | 15 % | 32 % | 75 % |
| sad | 0,93 | 5 % | 20 % | 76 % |
| angry | 0,64 | 5 % | 35 % | 77 % |
| surprised | 0,30 | 5 % | 11 % | 81 % |
| fearful | 0,84 | 2 % | 3 % | 70 % |
| disgusted | sin umbral | 2 % | no aplica | no aplica |

En validacion cruzada dejando un corpus fuera, la UAR media es de 0,517. La version con cinco cabezas del pipeline (Melati-Emotion-Heads), entrenada con 21 corpus incluidos algunos con licencias restrictivas, alcanza 0,550 en los mismos clips retenidos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,3 GB para los pesos en float16 mas el overhead de activaciones del encoder de Whisper-large-v3; en la practica cabe en cualquier GPU con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060, RTX 4060, RTX 4090 o superiores. Para lotes grandes, A100 o H100 reducen el tiempo por clip.
- Cabe en GPU consumer: si, incluidas GTX 1660, RTX 3050 y similares con al menos 4 GB de VRAM.
- Despliegue: transformers con `trust_remote_code=True` es la via documentada; tambien es posible exportar el encoder a ONNX u otros runtimes, aunque no se documenta oficialmente. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al procesar ventanas de 30 s de audio por clip, el coste dominante es el paso del encoder de Whisper-large-v3.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | UAR en clips retenidos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Melati-Emotion-Whisper-Large-V3 | 637 M | audio 30 s | 0,538 (ambos conjuntos) | solo investigacion no comercial | Hugging Face |
| Melati-Emotion-Heads | no disponible | audio 30 s | 0,550 (mismos clips) | no disponible en la informacion | Hugging Face |
| emotion2vec+ | no disponible | audio variable | fine-tuned en EmoBox, no evaluado en los mismos clips | no disponible | no disponible |

No se dispone de datos de otros clasificadores de emocion (por ejemplo, wav2vec2 fine-tuned en IEMOCAP o RAVDESS) evaluados sobre los mismos clips retenidos, por lo que la comparacion numerica directa no es posible con la informacion proporcionada.

## Limitaciones y advertencias

- El entrenamiento es mayoritariamente con habla actuada en seis idiomas y ningun corpus en malayo; en los podcasts malayos donde opera el pipeline, las etiquetas no se han medido contra juicios humanos.
- Las tasas de emocion asumidas para calibrar los umbrales (15 % alegria, 5 % tristeza, enfado y sorpresa, 2 % miedo y asco) son suposiciones, no mediciones.
- Sorpresa y miedo se detectan muy raramente a la precision objetivo: recall del 11 % y 3 % respectivamente.
- El asco no tiene ejemplos retenidos, carece de umbral y nunca se devuelve como etiqueta.
- Una sola etiqueta por clip: si la emocion cambia dentro del fragmento, se promedia y se pierde la informacion temporal.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de falsos positivos en la asignacion de etiquetas no neutrales, especialmente en dominios alejados del entrenamiento.
- Sesgos esperables por la composicion del corpus: predominio de habla actuada, seis idiomas concretos y desequilibrio entre culturas y generos no documentado.
- Licencia estrictamente de investigacion no comercial; el uso en produccion comercial requiere contacto con el autor.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar `melati_emotion.py` antes de desplegar.
- La version publica no es la que corre en produccion: las cinco cabezas del pipeline se entrenaron con corpus de licencia restrictiva y no se distribuyen con esta licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Scicom-intl/Melati-Emotion-Whisper-Large-V3
- Cabezas de produccion: https://huggingface.co/Scicom-intl/Melati-Emotion-Heads
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Codigo, entrenamiento y evaluacion: https://github.com/Scicom-AI-Enterprise-Organization/Melati
- Figura de evaluacion retenida: https://huggingface.co/Scicom-intl/Melati-Emotion-Whisper-Large-V3/resolve/main/figures/held_out.png
- Figura de recall a 75 % de precision: https://huggingface.co/Scicom-intl/Melati-Emotion-Whisper-Large-V3/resolve/main/figures/recall.png
- Figura leave-one-corpus-out: https://huggingface.co/Scicom-intl/Melati-Emotion-Whisper-Large-V3/resolve/main/figures/leave_one_out.png
- Licencia: https://huggingface.co/Scicom-intl/Melati-Emotion-Whisper-Large-V3/blob/main/LICENSE

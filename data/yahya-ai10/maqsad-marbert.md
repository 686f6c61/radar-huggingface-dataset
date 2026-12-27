# yahya-ai10/maqsad-marbert

## Resumen

maqsad-marbert es un modelo BERT en arabe que predice de forma conjunta el sentimiento (negativo, neutro, positivo) y el sarcasmo (si o no) sobre un mismo texto. Lo desarrolla el autor individual yahya-ai10 (Yahya Majrashi) como proyecto de estudiante del Diploma de Data Science e IA de Tuwaiq Academy, partiendo de MARBERT de UBC-NLP y afinandolo sobre el corpus ArSarcasm-v2 con un encoder compartido y dos cabezas de clasificacion.

El modelo no esta pensado como un producto de produccion, sino como un experimento reproducible para responder a una pregunta concreta: si aprender sarcasmo y sentimiento de forma conjunta mejora el analisis de sentimiento en arabe. El resultado publicado en la model card es negativo: el modelo conjunto obtiene un macro-F1 de sentimiento de 65,57 % frente al 65,71 % del modelo entrenado solo con sentimiento, aunque si entrega una F1 de sarcasmo de 58,56 %.

Es relevante para desarrolladores e investigadores que trabajen en PLN arabe, dialectos arabigos y deteccion de sarcasmo, y sobre todo como referencia metodologica y como punto de partida para modelos multi-tarea. La arquitectura es BERT/MARBERT base, entrenada con secuencias de hasta 128 tokens, y los pesos se distribuyen en un formato propio de dos cabezas (`weights.pt`) que no se carga con las clases estandar de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MARBERT base) con encoder compartido y dos cabezas de clasificacion |
| Parametros totales | no disponible (tamano del repo: 0,7 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | no disponible |
| Formato de pesos | `weights.pt` (formato personalizado de dos cabezas); no compatible con `AutoModelForSequenceClassification` ni con `pipeline()` |

## Arquitectura y entrenamiento

El modelo parte de UBC-NLP/MARBERT, un transformer tipo BERT preentrenado para arabe dialectal y moderno, y le anade dos cabezas de clasificacion sobre el mismo encoder: una de sentimiento con tres clases (negativo, neutro, positivo) y otra de sarcasmo binaria (si/no). La perdida de entrenamiento es la suma de las dos entropias cruzadas. Se entrenan 3 epocas con lote de 8, tasa de aprendizaje 2e-5, semilla 42 y longitud maxima de 128 tokens; la mejor epoca se selecciona por macro-F1 de sentimiento en validacion.

Los datos provienen de ArSarcasm-v2, con 10.605 tweets de entrenamiento, 1.872 de validacion y 3.000 de test. Antes del particionado se eliminaron 67 tweets duplicados del conjunto de entrenamiento y 4 solapados con el test. El autor no reporta uso de RLHF ni de DPO, ni innovaciones tecnicas como decodificacion especulativa o atencion lineal: el trabajo es un ajuste fino supervisado clasico y su interes esta en la comparacion controlada entre entrenamiento conjunto y entrenamiento de una sola tarea.

## Capacidades

- Clasificacion de sentimiento en arabe en tres clases: negativo, neutro y positivo.
- Deteccion de sarcasmo binaria (si/no) sobre el mismo texto en una unica pasada.
- Clasificacion multi-tarea con encoder compartido, lo que reduce el coste frente a desplegar dos modelos separados.
- Procesamiento de texto arabe dialectal y arabe estandar moderno, con cobertura desigual segun dialecto.
- Entrada de texto corto, orientada a publicaciones de redes sociales (tweets), con hasta 128 tokens por ejemplo.
- No dispone de soporte de tool calling ni function calling.
- No dispone de modo agente ni razonamiento multi-paso.
- No dispone de capacidades de vision, audio ni generacion de texto libre: es un modelo discriminativo de clasificacion.

## Casos de uso

- Monitorizacion de marca en redes sociales arabes: el modelo clasifica en una sola inferencia la polaridad y el sarcasmo de cada publicacion, lo que evita tratar como queja literal un mensaje ironico; su ventana de 128 tokens encaja con la longitud tipica de un tweet.
- Moderacion de comunidades arabes: permite priorizar mensajes con sentimiento negativo alto y marcar ironia, reduciendo falsos positivos en sistemas de escalado a revision humana.
- Analisis de satisfaccion de clientes en encuestas y resenas cortas: la doble salida aporta una senal de sarcasmo que ayuda a reinterpretar valoraciones aparentemente positivas.
- Investigacion academica en PLN arabe: sirve como linea base reproducible (codigo, semilla y particiones documentadas) para comparar estrategias de aprendizaje multi-tarea frente a entrenamiento de una sola tarea.
- Sistemas de alerta temprana de crisis o quejas virales: detectar sarcasmo y negatividad conjuntamente mejora la senal en publicaciones donde la ironia enmascara el descontento.
- Filtrado previo en pipelines de analitica de opinion: usar el modelo como primera etapa para descartar o etiquetar ironia antes de pasar a modelos mas costosos de analisis de aspecto o de generacion.
- Demo interactiva y material docente: el autor publica una demo en Streamlit y el codigo del proyecto, util para explicar en formacion el flujo completo de un ajuste fino BERT con cabezas multiples.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test oficial de ArSarcasm-v2 (3.000 tweets), publicados en la model card:

| Modelo | Macro-F1 sentimiento | F1 sarcasmo |
|---|---:|---:|
| Linea base TF-IDF | 56,75 % | 54,04 % |
| MARBERT, solo sentimiento | 65,71 % | no entrenado en sarcasmo |
| MARBERT conjunto (este modelo) | 65,57 % | 58,56 % |

Desglose por dialecto del modelo conjunto:

| Dialecto | Tweets | Macro-F1 sentimiento | F1 sarcasmo |
|---|---:|---:|---:|
| Arabe estandar moderno | 2.323 | 68,19 % | 54,56 % |
| Golfo | 322 | 60,04 % | 49,60 % |
| Egipcio | 306 | 47,72 % | 75,99 % |
| Levantino | 47 | 56,41 % | 57,14 % |

El grupo magrebi tiene solo 2 tweets y queda excluido. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, dado que el modelo no aborda esas tareas.

## Requisitos de hardware

- Inferencia en CPU: viable para lotes pequenos de clasificacion de texto corto, al ser un BERT base con secuencias de 128 tokens; el repo ocupa 0,7 GB, lo que sugiere un checkpoint en precision estandar de 32 bits o cercana.
- VRAM estimada en GPU: no disponible en la documentacion; como referencia de categoria para un BERT base, caben con holgura en tarjetas consumer de 8 GB o menos en FP16.
- GPU recomendadas: no disponibles para este modelo concreto; para un BERT base de este tamano bastan tarjetas consumer (RTX 3060/4060/4090) y, a escala, A10G, L4, A100 o H100 en despliegue por lotes.
- ¿Cabe en GPU consumer? Si, por tamano de arquitectura (MARBERT base), aunque el autor no publica mediciones especificas.
- Opciones de despliegue: las herramientas estandar (vLLM, llama.cpp, Ollama, TGI) no cargaran el checkpoint de forma directa porque los pesos estan en `weights.pt` con dos cabezas; el unico camino documentado es el codigo del proyecto Maqsad (`resolve_checkpoint` y `predict_transformer`) con Python 3.12 recomendado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ArSarcasm-v2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maqsad-marbert (este modelo) | no disponible (base MARBERT) | 128 tokens | macro-F1 sentimiento 65,57 %; F1 sarcasmo 58,56 % | no disponible | Hugging Face, codigo en GitHub |
| MARBERT solo sentimiento (referencia del autor) | no disponible (base MARBERT) | 128 tokens | macro-F1 sentimiento 65,71 % | no disponible | reportado en la model card del proyecto |
| Linea base TF-IDF | no aplica | no aplica | macro-F1 sentimiento 56,75 %; F1 sarcasmo 54,04 % | no disponible | reportado en la model card del proyecto |
| UBC-NLP/MARBERT (base) | no disponible | 128 tokens (BERT base) | modelo base preentrenado, sin cabezas de tarea | no disponible en esta informacion | Hugging Face |

No hay datos publicados en la informacion disponible para comparar con otros modelos arabe de clasificacion de sentimiento o sarcasmo de terceros.

## Limitaciones y advertencias

- Los resultados provienen de una unica semilla de entrenamiento (42); no se reporta media ni varianza.
- El conjunto de datos son tweets antiguos, por lo que el rendimiento puede degradarse en resenas, noticias o argot reciente.
- El sarcasmo a menudo depende de contexto que un texto aislado no contiene; el propio autor muestra un ejemplo donde acierta el sentimiento (negativo, 0,47) pero falla el sarcasmo (0,006).
- Fuerte variabilidad por dialecto: en egipcio el macro-F1 de sentimiento baja a 47,72 %, y el grupo magrebi apenas cuenta con 2 tweets en el test.
- Las puntuaciones no estan calibradas y no deben interpretarse como probabilidades de certeza.
- La licencia no esta declarada en la informacion disponible, por lo que no puede asumirse permiso para uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Los pesos en `weights.pt` con dos cabezas rompen la integracion estandar con `pipeline()` y `AutoModelForSequenceClassification`, lo que exige mantener el codigo del proyecto.
- Proyecto de estudiante con 6 descargas y 0 likes: no hay evidencia de mantenimiento, pruebas de seguridad ni soporte a largo plazo.
- No es un modelo generativo: no produce texto, no admite instrucciones en lenguaje natural y no soporta herramientas ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yahya-ai10/maqsad-marbert
- Repositorio de codigo (Maqsad): https://github.com/iYm10/Maqsad
- Informe de experimento: https://github.com/iYm10/Maqsad/blob/main/reports/EXPERIMENT_REPORT.md
- Demo en Streamlit: https://nlpcapstone-ya.streamlit.app/
- Modelo base MARBERT: https://huggingface.co/UBC-NLP/MARBERT
- Dataset ArSarcasm-v2: https://github.com/iabufarha/ArSarcasm-v2
- Paper ARBERT & MARBERT (ACL 2021): https://aclanthology.org/2021.acl-long.551/
- Paper de la tarea compartida WANLP 2021 sobre sarcasmo y sentimiento en arabe: https://aclanthology.org/2021.wanlp-1.36/

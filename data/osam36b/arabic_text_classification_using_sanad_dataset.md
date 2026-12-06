# osam36b/Arabic_Text_Classification_Using_SANAD_Dataset

## Resumen

El modelo `Arabic_Text_Classification_Using_SANAD_Dataset`, publicado por el usuario osam36b en Hugging Face, es un clasificador de texto en arabe construido sobre una red neuronal recurrente (RNN) implementada con Keras y TensorFlow. Su proposito es asignar textos y quejas en arabe a una de siete categorias tematicas: cultura, economia, medicina, politica, religion, deportes y tecnologia. Se entrena sobre el conjunto de datos SANAD, un corpus publico de noticias arabes ampliamente utilizado en tareas de clasificacion.

A diferencia de los grandes modelos de lenguaje generativos, este es un modelo discriminativo de tamano reducido (el repositorio ocupa 0,2 GB, incluyendo tokenizer y artefactos de la aplicacion Gradio), disenado especificamente para la tarea de clasificacion multiclase. No es un modelo conversacional ni soporta generacion de texto, tool calling ni razonamiento multi-paso.

Su relevancia es practica para desarrolladores que necesiten un componente ligero de enrutamiento o etiquetado de contenido en arabe, con licencia MIT y despliegue sencillo mediante Keras o una interfaz Gradio. La informacion publica disponible es escasa: no se detallan la arquitectura exacta de la RNN, el numero de parametros ni los resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN (red neuronal recurrente) sobre Keras/TensorFlow; variante concreta (LSTM, GRU, SimpleRNN) no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato `.keras`) |
| Idiomas soportados | arabe (ar) |
| Licencia | MIT |
| Formato de pesos | `.keras` (Keras v3), con tokenizer y codificacion de clases incluidas en `exported_model/` |

## Arquitectura y entrenamiento

El modelo es una red neuronal recurrente implementada con la API de Keras sobre TensorFlow. La model card no especifica si se trata de una LSTM, una GRU o una RNN simple, ni detalla el numero de capas, unidades ocultas o dimension del embedding. El pipeline incluye un tokenizer propio y una codificacion de etiquetas para las siete clases, empaquetados junto al modelo en el directorio `exported_model/`.

El entrenamiento se realiza sobre el dataset SANAD (`haithemhermessi/sanad-dataset` en Hugging Face), un corpus de noticias arabes etiquetadas por tematica. No se documentan el numero de tokens de entrenamiento, la composicion exacta del dataset, la estrategia de preprocesado del texto arabe (normalizacion, eliminacion de diacriticos, etc.) ni si se aplicaron tecnicas de regularizacion como dropout. Tampoco se indica si hubo ajuste fino posterior ni evaluacion con metricas como F1 o exactitud.

## Capacidades

- Clasificacion de texto arabe en siete categorias fijas: cultura, economia, medicina, politica, religion, deportes y tecnologia.
- Etiquetado de quejas y textos breves en arabe segun tematica.
- Inferencia ligera en CPU o GPU de gama baja, adecuada para entornos con recursos limitados.
- Interfaz Gradio incluida (`app.py`) para prueba interactiva local.
- No soporta generacion de texto, tool calling, function calling ni razonamiento multi-paso.
- No soporta vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada al arabe; no se documenta soporte para otros idiomas.

## Casos de uso

- Enrutamiento de quejas en centros de atencion al cliente: el modelo clasifica un mensaje entrante en arabe en una de las siete categorias y lo deriva al equipo correspondiente (por ejemplo, medicina o economia), reduciendo el triaje manual.
- Moderacion y organizacion de contenido en foros arabes: etiquetado automatico de publicaciones por tematica para facilitar la indexacion y el filtrado.
- Clasificacion de noticias para agregadores: asignacion de categoria a titulares o parrafos de medios arabes antes de su publicacion en un portal.
- Analisis de encuestas abiertas: procesamiento por lotes de respuestas textuales en arabe para agruparlas por area tematica y generar estadisticas.
- Prototipado rapido con Gradio: uso de la interfaz incluida para validar la calidad de clasificacion sobre muestras propias antes de integrar el modelo en un pipeline mayor.
- Filtrado previo en pipelines de NLP: como primera etapa de clasificacion tematica que alimente modelos mas grandes o bases de datos documentales.
- Investigacion academica sobre NLP arabe: linea base reproducible con licencia MIT para comparar con clasificadores basados en transformers.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exactitud, F1, precision ni recall sobre el conjunto de test de SANAD, ni comparaciones con otros clasificadores.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,2 GB) se espera que quepa holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: no se especifican; cualquier GPU con soporte TensorFlow (GTX 1060 o superior, RTX 3060, RTX 4090, A100, H100) es suficiente, aunque el modelo probablemente no aproveche aceleradores de gama alta.
- Cabe en GPU consumer: si, previsiblemente en todas las GPU con al menos 1-2 GB de memoria libre, dado el tamano reducido del artefacto.
- Opciones de despliegue: Keras/TensorFlow nativo, aplicacion Gradio incluida (`app.py`), contenedor Docker con `requirements.txt`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| osam36b/Arabic_Text_Classification_Using_SANAD_Dataset | RNN (Keras) | no disponible | no disponible | arabe | MIT | Hugging Face |
| CAMeL-Lab/bert-base-arabic-camelbert-mix | Transformer (BERT) | ~110 M | 512 tokens | arabe | no disponible en la informacion | Hugging Face |
| aubmindlab/bert-base-arabertv02 | Transformer (BERT) | ~136 M | 512 tokens | arabe | no disponible en la informacion | Hugging Face |
| UBC-NLP/MARBERT | Transformer (BERT) | ~163 M | 512 tokens | arabe | no disponible en la informacion | Hugging Face |

Los modelos basados en BERT para arabe (CAMeL-BERT, AraBERT, MARBERT) son alternativas mas pesadas pero con arquitectura transformer y mayor contexto documentado; no se dispone de datos de rendimiento comparativo con este clasificador RNN en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al entrenarse sobre noticias de SANAD, puede heredar sesgos editoriales del corpus en la definicion de categorias.
- Riesgo de alucinacion: no aplica en sentido generativo, pero el modelo puede asignar categorias incorrectas con alta confianza en textos ambiguos o fuera de dominio.
- Limitaciones de contexto o idioma: solo arabe; no se documenta la longitud maxima de entrada ni el comportamiento con textos muy largos o con mezcla de dialectos.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificacion con atribucion; conviene conservar el aviso de copyright original.
- Caveats para produccion: no hay metricas de evaluacion publicadas, lo que impide estimar su calidad real; la variante exacta de RNN y el preprocesado no estan documentados, dificultando la reproducibilidad; el modelo tiene 0 descargas y 1 like, por lo que no cuenta con validacion de la comunidad.
- El repositorio incluye la aplicacion Gradio y el tokenizer, pero no se detalla la version de TensorFlow/Keras necesaria mas alla de `requirements.txt`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/osam36b/Arabic_Text_Classification_Using_SANAD_Dataset
- Dataset SANAD en Hugging Face: https://huggingface.co/datasets/haithemhermessi/sanad-dataset
- Repositorio del proyecto (clonable desde el modelo): https://huggingface.co/osam36b/Arabic_Text_Classification_Using_SANAD_Dataset/tree/main
- Documentacion de Keras: https://keras.io
- Documentacion de Gradio: https://www.gradio.app

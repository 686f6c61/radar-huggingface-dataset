# onder3535/kullanici-mutluluk-analizi

## Resumen

`onder3535/kullanici-mutluluk-analizi` es un proyecto de aplicacion, no un modelo entrenado desde cero: combina dos modelos preentrenados de Hugging Face dentro de una aplicacion Gradio que estima el estado de animo de un usuario a partir de una fotografia y de las respuestas a cinco preguntas en turco. El autor lo presenta como proyecto de la asignatura de programacion orientada a objetos, desarrollado en Google Colab.

La parte de vision usa `trpakov/vit-face-expression`, un Vision Transformer para reconocimiento de expresiones faciales, con deteccion previa del rostro mediante OpenCV. La parte de texto usa `savasy/bert-base-turkish-sentiment-cased`, un BERT en turco ajustado para analisis de sentimiento, que clasifica cada respuesta como positiva o negativa. Las dos senales se fusionan con una ponderacion fija del 40 % para la expresion facial y del 60 % para las respuestas, produciendo una puntuacion de 0 a 100 mapeada a cinco categorias de estado de animo.

Su relevancia es limitada: se trata de una demo educativa con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada y sin resultados de evaluacion. Resulta util como ejemplo de composicion de modelos y de diseno orientado a objetos con interfaz Gradio, no como componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema compuesto: BERT en turco (analisis de sentimiento) + ViT (reconocimiento de expresiones faciales) + OpenCV (deteccion de rostro) + logica de fusion ponderada |
| Parametros totales | No disponible (depende de los dos modelos base; no se declara el recuento) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | No disponible |
| Formato de pesos | No disponible (los pesos residen en los repositorios de los modelos base) |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado propio. Se trata de un pipeline de inferencia que orquesta dos modelos de terceros. Para la rama visual, OpenCV localiza el rostro en la imagen capturada por la camara y recorta la region facial, que se pasa a `trpakov/vit-face-expression`, un Vision Transformer que devuelve una etiqueta de expresion (feliz, triste, enfadado, sorprendido, neutro, entre otras). Para la rama textual, cada una de las cinco respuestas del usuario se evalua con `savasy/bert-base-turkish-sentiment-cased`, que produce una polaridad positiva o negativa.

La fusion se realiza con pesos fijos: 40 % de la puntuacion derivada de la expresion facial y 60 % de la derivada de las respuestas. El resultado se normaliza a una escala de 0 a 100 y se discretiza en cinco tramos: 75-100 (muy feliz), 60-75 (feliz), 40-60 (neutro), 25-40 (triste) y 0-25 (muy triste). No se documenta ningun entrenamiento, ajuste fino ni proceso de calibracion de estos pesos; son constantes definidas en el codigo.

La capa de aplicacion implementa conceptos de programacion orientada a objetos: una clase abstracta `DuyguAnalizci` con el metodo `analiz_et`, de la que heredan `MetinDuyguAnalizci` y `YuzIfadesiAnalizci`; una clase `DuyguDurumuSistemi` que compone ambos analizadores, una lista de preguntas, un evaluador de estado y los usuarios; y clases de datos (`AnalizSonucu`, `Soru`, `DuyguDurumu`) declaradas con `@dataclass`. La interfaz se construye con Gradio y la captura de imagen con la camara del navegador.

## Capacidades

- Clasificacion de sentimiento en turco sobre respuestas cortas de texto, con polaridad positiva o negativa.
- Reconocimiento de expresiones faciales a partir de una fotografia, con deteccion previa del rostro mediante OpenCV.
- Fusion de ambas senales en una puntuacion numerica de 0 a 100 y en una de cinco categorias de estado de animo.
- Cuestionario fijo de cinco preguntas en turco sobre estado emocional, sueno, eventos del dia, trabajo o estudios y relaciones sociales.
- Interfaz web Gradio con captura de camara y ejecucion en Google Colab mediante enlace publico `gradio.live`.
- Historial de analisis por usuario dentro de la sesion (campo privado `__gecmis`).
- No soporta tool calling, ni razonamiento multi-paso, ni modo de pensamiento, ni procesamiento de audio o video.

## Casos de uso

- Demostracion docente de programacion orientada a objetos: el proyecto ilustra abstraccion, herencia, polimorfismo, encapsulacion, composicion y clases de datos en un caso realista, con dos implementaciones intercambiables del mismo metodo `analiz_et`.
- Ejemplo de composicion de modelos multimodales en Hugging Face Spaces: sirve como plantilla para combinar un modelo de vision y un modelo de texto en una unica interfaz Gradio con captura de camara.
- Prototipo de cuestionario de bienestar en entornos educativos: el cuestionario de cinco preguntas y la puntuacion agregada permiten experimentar con formularios de autoevaluacion, siempre que se trate como ejercicio y no como instrumento psicologico.
- Banco de pruebas de integracion de OpenCV con Transformers: el flujo de deteccion de rostro, recorte y clasificacion con ViT es reutilizable para validar pipelines de vision en local o en Colab.
- Referencia para evaluacion de sentimiento en turco: la rama textual muestra como aplicar `savasy/bert-base-turkish-sentiment-cased` a respuestas breves de encuesta, un escenario habitual en analisis de comentarios y formularios.
- Material de formacion en despliegue ligero: el proyecto se ejecuta en Google Colab sin GPU dedicada, lo que lo hace util para ensenar el ciclo completo desde el codigo hasta una demo publica con `gradio.live`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye metricas de precision, exactitud ni evaluaciones del sistema de fusion, ni del modelo base de sentimiento ni del modelo de expresiones faciales en el contexto de esta aplicacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Al cargar simultaneamente un BERT base en turco (del orden de 110 millones de parametros) y un ViT de clasificacion de expresiones (del orden de 86 millones de parametros), la inferencia en precision completa ocupa aproximadamente 1-2 GB de VRAM; en CPU es viable con latencias de decenas a cientos de milisegundos por peticion.
- GPU recomendadas: no se especifican. Cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; el proyecto se desarrollo en Google Colab, por lo que funciona en la GPU gratuita T4.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: Gradio (integrado en `app.py`), ejecucion local con `python app.py` tras `pip install -r requirements.txt`, y Google Colab con enlace publico `gradio.live`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput estimados: no disponibles. No se publican mediciones.

## Comparativa con modelos similares

No disponible. El repositorio es una aplicacion compuesta sobre dos modelos base, no un modelo comparable en la misma categoria. Como referencia de los componentes que integra:

| Componente | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| onder3535/kullanici-mutluluk-analizi | Aplicacion Gradio compuesta | Turco | No disponible | Hugging Face, 0 descargas |
| savasy/bert-base-turkish-sentiment-cased | BERT ajustado para sentimiento | Turco | No disponible en esta ficha | Hugging Face |
| trpakov/vit-face-expression | ViT para expresiones faciales | No aplica (vision) | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- El propio autor advierte de que la prediccion de la expresion facial no siempre es correcta y que la iluminacion, el angulo y la calidad de la fotografia afectan al resultado.
- El proyecto se declara explicitamente como trabajo de asignatura y no como herramienta de evaluacion psicologica; no debe usarse para diagnostico ni para decisiones sobre personas.
- Los pesos de fusion (40 % vision, 60 % texto) son constantes arbitrarias sin calibracion documentada, por lo que la puntuacion de 0 a 100 no tiene validacion empirica.
- El analisis de sentimiento se reduce a polaridad positiva o negativa por respuesta; no modela intensidad, ironia ni contexto entre preguntas.
- El sistema solo funciona en turco: las preguntas, el modelo de sentimiento y la interfaz estan en ese idioma.
- No se declara licencia en el repositorio, lo que impide determinar si el uso comercial es admisible; ademas, las licencias de los modelos base deben verificarse por separado.
- No hay tests, ni evaluacion de sesgos, ni datos sobre el tratamiento de imagenes personales mas alla de la ejecucion local en Colab o en el equipo del usuario.
- El repositorio tiene 0 descargas y 0 likes, sin pipeline declarado, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onder3535/kullanici-mutluluk-analizi
- Modelo base de sentimiento en turco: https://huggingface.co/savasy/bert-base-turkish-sentiment-cased
- Modelo base de expresiones faciales: https://huggingface.co/trpakov/vit-face-expression
- Documentacion de Gradio: https://www.gradio.app/docs
- Documentacion de OpenCV: https://docs.opencv.org/

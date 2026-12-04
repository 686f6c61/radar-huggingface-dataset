# Zynths/caba-net

## Resumen

CABANet es un clasificador de audio ligero implementado en TensorFlow que identifica el material de envases de bebidas (vidrio, aluminio o plastico) a partir de una grabacion de impacto de 1 segundo. Lo desarrollaron Salvador Arana Mercado, Isaac Barajas Hernandez y Jonathan Rodrigo Sanchez Rangel en el CETI Plantel Colomos (Guadalajara, Jalisco, Mexico) en diciembre de 2022, en el marco del prototipo CABA (Clasificador Automatico de Botellas por Acustica) para separacion automatizada de residuos.

El modelo no es un LLM ni un transformer generativo: es un clasificador de audio construido mediante transfer learning sobre el backbone preentrenado YAMNet de Google, congelado, al que se anade una cabeza feedforward compacta de dos capas. La entrada es una onda mono de 16 kHz normalizada en [-1, 1] y la salida es un vector de 3 logits (Glass, Aluminium, Plastic) promediado sobre los frames que produce YAMNet.

Su relevancia es practica y de nicho: demuestra que un modelo muy pequeno puede ejecutarse en hardware de bajo coste (Raspberry Pi 4 + Arduino Mega) para tareas de reciclaje acustico, con un 96 % de accuracy en validacion sobre 112 clips de 6 clases de envase no vistas durante el entrenamiento. El repositorio de Hugging Face no contiene pesos descargables (tamano 0.0 GB), por lo que su disponibilidad efectiva esta limitada a la demo y al codigo del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YAMNet congelado (backbone) + cabeza feedforward Dense(512, ReLU) + Dense(3) + ReduceMean sobre frames |
| Parametros totales | no disponible (la cabeza es compacta; el backbone YAMNet es el componente mayoritario, sin cifra publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de audio de 1,0 s a 16 kHz (YAMNet segmenta en frames de 0,96 s con hop de 0,48 s, N = 2) |
| Tipos de cuantizacion | no disponible (exportado como SavedModel de TensorFlow; no se documentan variantes cuantizadas) |
| Idiomas soportados | en, es (etiquetas de metadatos; la tarea es de audio, no linguistica) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | TensorFlow SavedModel (firma `serving_default`, entradas `audio`, salidas `classifier`) |

## Arquitectura y entrenamiento

CABANet sigue un esquema de transfer learning en dos etapas. La primera es YAMNet, un extractor de caracteristicas de audio preentrenado por Google, que se mantiene congelado y transforma la onda de entrada en una matriz de embeddings de forma (N, 1024), donde N = 2 para un clip de 1,0 s. La segunda es una cabeza clasificadora minima: una capa Dense de 512 unidades con activacion ReLU, seguida de una capa Dense de 3 unidades que produce logits por frame, y una capa ReduceMean que promedia esos logits a lo largo del eje temporal para obtener un unico vector de 3 dimensiones por clip. El mapeo de indices es 0 = Glass, 1 = Aluminium y 2 = Plastic.

El entrenamiento se realizo sobre el dataset Zynths/impact-audio-material-classification, compuesto por 548 clips distribuidos en 29 clases de envase, con una particion agrupada por contenedor para evitar fuga de datos (un mismo envase no aparece simultaneamente en train y validacion). El conjunto de entrenamiento tiene 436 clips de 23 clases y el de validacion 112 clips de 6 clases (G_CokeRed, A_Tecate, A_Corona, P_Ciel, P_Cryspura y P_LimonadaYNada). No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset mas alla de los clips, ni el uso de RLHF o DPO (no aplicables a esta tarea). El modelo se exporto con TensorFlow 2.10 y se indica compatibilidad de carga mediante `tf.compat.v1.saved_model.loader` en versiones 2.10 a 2.22+.

## Capacidades

- Clasificacion de audio de impacto en tres clases de material: vidrio, aluminio y plastico.
- Procesamiento de ondas mono a 16 kHz normalizadas en [-1, 1] con una duracion de 1,0 s.
- Extraccion de caracteristicas acusticas mediante el backbone YAMNet preentrenado.
- Salida de logits por clip (3 dimensiones) tras promediar los frames.
- Ejecucion en hardware de bajo consumo (Raspberry Pi 4) para integracion en prototipos fisicos de separacion.
- Carga via `tf.compat.v1.saved_model.loader` con la firma `serving_default`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio generativo ni capacidades multilingues en el sentido linguistico.

## Casos de uso

- Separacion automatizada de residuos en plantas de reciclaje: el modelo clasifica el material de un envase a partir del sonido del impacto, lo que permite accionar un mecanismo de desvio en una cinta transportadora sin necesidad de sensores opticos.
- Prototipos de bajo coste con Raspberry Pi: al ser un SavedModel compacto y ejecutable en CPU, se integra en un Raspberry Pi 4 junto a un Arduino Mega para controlar actuadores, como se valido en el prototipo CABA (25/25 aciertos en pruebas fisicas).
- Clasificacion en el borde (edge computing): al no requerir GPU, puede desplegarse en dispositivos embebidos en puntos de recogida o contenedores inteligentes.
- Educacion e investigacion en acustica aplicada: sirve como ejemplo reproducible de transfer learning con YAMNet para tareas de clasificacion de materiales.
- Control de calidad en lineas de envasado: permite verificar el material de envases mediante una prueba acustica no destructiva en un entorno controlado.
- Demo interactiva y validacion de concepto: la Space Zynths/caba-demo permite probar el modelo en el navegador con clips de audio, util para evaluar su comportamiento antes de integrarlo.
- Investigacion sobre separacion por material en entornos controlados: la particion agrupada por contenedor del dataset facilita experimentos de generalizacion a envases no vistos.

## Benchmarks y rendimiento

| Evaluacion | Accuracy | Notas |
|---|---|---|
| Particion de validacion | 96 % | 112 clips de 6 clases de envase no vistas en entrenamiento |
| Pruebas en prototipo fisico | 100 % (25/25) | Separacion extremo a extremo en Raspberry Pi 4 + Arduino Mega |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que la tarea es de clasificacion de audio y no de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta en CPU en el prototipo documentado.
- GPU recomendadas: no se documentan; el caso de referencia es Raspberry Pi 4 (CPU) con Arduino Mega para actuacion.
- Cabe en GPU de consumo: si, aunque no es el escenario previsto; al ser un SavedModel pequeno puede ejecutarse en cualquier GPU moderna con TensorFlow.
- Opciones de despliegue: TensorFlow SavedModel con `tf.compat.v1.saved_model.loader` (firma `serving_default`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; las pruebas fisicas se realizaron en Raspberry Pi 4 sin cifras de latencia publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros clasificadores de audio de materiales ni con alternativas basadas en YAMNet, PANNs o AST.

## Limitaciones y advertencias

- Entrenado en un entorno controlado con golpes repetibles; las pulsaciones con microfono en una sala abierta incorporan reverberacion y dinamicas de impacto distintas, lo que puede reducir la precision.
- Solo cubre tres clases de material (vidrio, aluminio, plastico); no distingue subtipos ni materiales fuera de esas categorias.
- Requiere audio mono a 16 kHz normalizado en [-1, 1] y clips de aproximadamente 1,0 s; entradas con otra frecuencia de muestreo o duracion pueden degradar el resultado.
- El repositorio de Hugging Face tiene un tamano de 0.0 GB, por lo que los pesos pueden no estar disponibles para descarga directa; conviene verificar antes de integrarlo.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea fuera de distribucion (envases no representados, ruido de fondo, impactos atipicos).
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obliga a compartir las obras derivadas bajo la misma licencia; revisar implicaciones para productos propietarios.
- No se documentan sesgos demograficos ni linguisticos relevantes por la naturaleza de la tarea, pero el dataset esta limitado a 29 clases de envase recolectadas en un contexto concreto (Mexico, 2022).
- No hay informacion publicada sobre cuantizacion, latencia ni throughput, lo que dificulta estimar su comportamiento en produccion a mayor escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zynths/caba-net
- Demo interactiva (Space): https://huggingface.co/spaces/Zynths/caba-demo
- Dataset de entrenamiento: https://huggingface.co/datasets/Zynths/impact-audio-material-classification
- Codigo y hardware (GitHub): https://github.com/mZynths/caba-pi
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

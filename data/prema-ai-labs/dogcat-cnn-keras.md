# prema-ai-labs/dogcat-cnn-keras

## Resumen

`dogcat-cnn-keras` es una red neuronal convolucional (CNN) clásica de Keras/TensorFlow para clasificación binaria de imágenes, archivada por Prema AI Labs (Coimbatore, India) dentro de su colección abierta de aprendizaje y archivo. El repositorio contiene un único fichero de pesos HDF5, `dogcat.h5`, de 18,03 MB (18.901.272 bytes, SHA-256 `88f6602d81f793dd0a94bc68d88c1b2f1acb03e77b4c7f02426a15495859870f`), pensado para el caso clásico "Cats vs. Dogs".

Su relevancia es exclusivamente educativa: el propio autor lo describe como un CNN temprano de archivo, no como un modelo de referencia para producción. Sirve para demostrar el flujo completo de carga y ejecución de un `.h5` en Keras, inspeccionar la arquitectura con `model.summary()` y como base para tutoriales de visión por computador.

El modelo solo declara inglés en sus metadatos y se distribuye bajo licencia Apache 2.0. No hay información pública sobre precisión, datos de entrenamiento, arquitectura interna detallada ni benchmarks, por lo que cualquier uso serio requiere una evaluación propia sobre el conjunto de datos objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red neuronal convolucional) en Keras/TensorFlow; detalle de capas no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (solo pesos HDF5 `.h5` de 18,03 MB) |
| Idiomas soportados | en (segun metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Keras HDF5 (`.h5`, magic bytes `894844460d0a1a0a`) |
| Libreria | Keras / TensorFlow |
| Pipeline | image-classification (clasificacion binaria) |
| Tamano del repo | 0,0 GB (fichero `dogcat.h5`, 18,03 MB) |

## Arquitectura y entrenamiento

El modelo es una CNN de clasificacion binaria de imagenes implementada con Keras sobre TensorFlow y empaquetada en formato HDF5. Los metadatos confirman el uso de convoluciones y etiquetas `cnn`, `image-classification` y `binary-classification`, pero la model card no detalla el numero de capas, filtros, tamaño de entrada, funcion de activacion ni nombre exacto de las dos clases. El numero de parametros puede obtenerse en local ejecutando `model.summary()` tras `load_model`.

No se documentan datos de entrenamiento (numero de imagenes, origen, particiones), ni proceso de optimizacion, ni tecnicas de regularizacion como dropout o data augmentation. Tampoco se indica si el modelo recibio ajuste fino o calibracion posterior. El SHA-256 del fichero esta publicado, lo que permite verificar la integridad de la descarga.

## Capacidades

- Clasificacion binaria de imagenes (caso "Cats vs. Dogs"): salida de dos clases, perro o gato, segun el objetivo de archivo declarado.
- Carga directa en Keras/TensorFlow mediante `tf.keras.models.load_model` sobre el fichero `dogcat.h5`.
- Inspeccion de arquitectura con `model.summary()` y visualizacion de capas intermedias con la API de Keras.
- Uso como base didactica para transferencia de aprendizaje hacia otros problemas binarios de imagen.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni flujos de agentes.
- No tiene capacidades multilingues mas alla del etiquetado `en`; no se declara procesamiento de texto.
- No dispone de modo `think`, vision generativa, audio ni otras modalidades distintas a la clasificacion de imagen.

## Casos de uso

- Formacion practica en vision por computador: cargar `dogcat.h5` con `hf_hub_download` y `load_model`, ejecutar `model.summary()` para mostrar a estudiantes la estructura de una CNN y explicar el efecto de las convoluciones.
- Material de laboratorio para pipelines de datos: usar un modelo pequeno (18,03 MB) en ejercicios de descarga de imagenes, redimensionado, normalizacion y evaluacion con matrices de confusion.
- Prueba de integracion de Keras en entornos de desarrollo: validar instalaciones de TensorFlow, compatibilidad con la version de `h5py` y el formato HDF5 antes de abordar modelos mayores.
- Base de transferencia de aprendizaje en talleres: congelar las capas convolucionales y sustituir la cabeza clasificadora para adaptar el modelo a tareas binarias mas cercanas al dominio de interes.
- Verificacion de procedencia de artefactos: emplear el SHA-256 publicado para practicar controles de integridad en la descarga de pesos desde Hugging Face.
- Aprendizaje de los caveats de archivos educativos: comparar la model card de este repositorio con la de un modelo de referencia para entender por que un modelo no necesita (ni posee) metricas de referencia para ser usable en docencia.
- Como referencia minima en pruebas de humo de servidores de inferencia personalizados: al ser un HDF5 pequeno y de licencia permisiva, sirve para comprobar que un contenedor levanta Keras y ejecuta una inferencia end-to-end.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no publicada; el fichero de pesos ocupa 18,03 MB, por lo que el modelo cabe con holgura en cualquier GPU consumer actual y probablemente en CPU.
- GPU recomendadas: no disponibles en la documentacion; por tamano, cualquier GPU NVIDIA con soporte CUDA 11+ es suficiente para CPU o GPU indistintamente.
- Cabida en GPU de consumo: si, dado el tamano de 18,03 MB; no se especifica una tarjeta minima.
- Opciones de despliegue: carga nativa con `tensorflow.keras.models.load_model` y `huggingface_hub.hf_hub_download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| `prema-ai-labs/dogcat-cnn-keras` | CNN binaria (perro/gato) | no disponible | no aplica | Apache 2.0 | HDF5 | Hugging Face |
| `prema-ai-labs/kali-agent-7b-qlora` | LLM ajustado (Qwen2.5-Coder-7B QLoRA) | 7B base | no disponible | no disponible | no disponible | Hugging Face |
| `prema-ai-labs/ai-study-llm1-lora` | LLM (TinyLlama-1.1B LoRA v0.1) | 1,1B base | no disponible | no disponible | no disponible | Hugging Face |
| CNN clasica "Cats vs. Dogs" (referencia educativa) | CNN binaria | no disponible | no aplica | segun autoria | HDF5 / SavedModel | no disponible |

Las alternativas listadas pertenecen al mismo autor o a la misma categoria docente; no se dispone de datos de benchmarks ni de parametros exactos del CNN para comparar rendimiento de forma cuantitativa. No hay informacion sobre modelos de referencia comparables fuera del repositorio.

## Limitaciones y advertencias

- El propio autor advierte que es un CNN educativo temprano y no un modelo de referencia para produccion.
- No existen metricas publicadas (exactitud, perdida, AUC); no se puede evaluar el rendimiento real antes de probarlo en local.
- Datos de entrenamiento no disponibles, por lo que no se pueden analizar sesgos de composicion del dataset ni posibles fugas de datos.
- Riesgo de sobreajuste y de generalizacion desconocida a imagenes distintas a "Cats vs. Dogs" (razas, iluminacion, fondo, recortes).
- No hay informacion sobre el rango de entrada ni sobre el preprocesado esperado; habra que inferirlo de `model.summary()`.
- Licencia Apache 2.0 permite uso comercial con las condiciones de atribucion y aviso de licencia, pero solo se ofrece una garantia doctrinal de portabilidad; la documentacion no cubre el uso en produccion.
- No se publica el codigo de entrenamiento ni un `config.json` de arquitectura, lo que dificulta la reproducibilidad.
- Solo declara idioma ingles en metadatos; en un modelo de imagen esto no restringe la inferencia, pero limita su encaje en colecciones documentadas en otros idiomas.
- El repositorio no incluye demos, scripts de evaluacion ni ejemplos de inferencia; hay que escribir la inferencia desde cero.

## Enlaces

- Hugging Face: https://huggingface.co/prema-ai-labs/dogcat-cnn-keras
- Modelo principal del autor: https://huggingface.co/prema-ai-labs/kali-agent-7b-qlora
- Prototipo de estudio del autor: https://huggingface.co/prema-ai-labs/ai-study-llm1-lora
- Sitio web del autor: https://premaailabs.tech

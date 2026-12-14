# Niche-Squad/cattle-eructation-detector

## Resumen

El detector de eructos de ganado vacuno (Niche-Squad/cattle-eructation-detector) es un modelo de deteccion de eventos sonoros especializado en identificar eructaciones en grabaciones de audio capturadas por un microfono montado en el bozal de vacas en pastoreo. Lo desarrolla el equipo Niche-Squad y se distribuye con licencia MIT. El modelo resuelve un problema concreto de bioacustica y monitorizacion ganadera: cuantificar la frecuencia de eructos, un indicador directo de las emisiones de metano enterico del ganado, de forma automatica y no invasiva.

Tecnicamente se trata de un modelo de clasificacion de audio construido sobre el backbone SSLAM (ta012/SSLAM_pretrain), afinado para producir una salida por paso temporal. La entrada es audio mono remuestreado a 16 kHz procesado en fragmentos de 5,12 segundos, y la salida es una probabilidad de eructo cada 160 ms, que despues se convierte en detecciones con inicio y fin mediante umbrales de 0,50 y 0,40.

Es relevante porque ofrece una herramienta abierta y ligera (repo de 0,4 GB) para investigacion en emisiones de metano y comportamiento de rumiantes, un area donde los metodos manuales de anotacion son costosos y los modelos genericos de audio rinden peor en eventos bioacusticos especificos. El modelo se entrena sobre el dataset Niche-Squad/cattle-eructation-audio, con particion por animales para evitar fuga de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone SSLAM (ta012/SSLAM_pretrain) con cabeza de salida por paso temporal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | fragmentos de audio de 5,12 s (ventana de inferencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de audio, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pt, archivo model_SetAll_fold1.pt) |

## Arquitectura y entrenamiento

El modelo parte del backbone SSLAM preentrenado (ta012/SSLAM_pretrain, tambien MIT), un extractor de representaciones de audio auto-supervisado, y lo afina para una tarea de deteccion de eventos con una salida densa por paso temporal: una probabilidad cada 160 ms. La entrada se procesa en fragmentos de 5,12 s de audio mono a 16 kHz. La salida cruda de probabilidades se convierte en detecciones aplicando un umbral de inicio de 0,50, un umbral de fin de 0,40 (histéresis) y descartando detecciones de menos de 0,10 s.

El entrenamiento utiliza el dataset Niche-Squad/cattle-eructation-audio (DOI 10.57967/hf/12419), que combina tres conjuntos de etiquetas: SetRef, Set24 y Set26. El archivo publicado model_SetAll_fold1.pt se entreno con los tres conjuntos y con una particion por animales en seis folds; este archivo corresponde al fold 1 y no vio durante el entrenamiento a los siete animales reservados para test (c3204, c3227, c3228, c3243, c3277, 240N y 246N). No se detalla en la informacion disponible el numero de tokens o horas de audio, la composicion exacta del dataset ni si se aplico RLHF/DPO (no procede en esta tarea).

## Capacidades

- Deteccion de eventos sonoros: identifica eructos en audio de ganado vacuno con resolucion temporal de 160 ms.
- Segmentacion temporal: genera detecciones con onset y offset mediante umbrales con histeresis.
- Clasificacion de audio bioacustico en entornos de campo (grabaciones de bozal en pastoreo).
- Inferencia por fragmentos: procesa audio en ventanas de 5,12 s a 16 kHz mono.
- Integracion via API HTTP: el repositorio del proyecto expone endpoints info, train, eval y detect.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision ni audio generativo.

## Casos de uso

- Monitorizacion de emisiones de metano enterico: contar eructos por animal y periodo para estimar la produccion de metano, ya que cada eructo es un proxy directo de la fermentation ruminal; el modelo automatiza el conteo sobre horas de grabacion.
- Investigacion en nutricion animal: comparar dietas o suplementos midiendo cambios en la frecuencia de eructos antes y despues de una intervencion, con detecciones objetivas y reproducibles.
- Estudios de comportamiento de rumiantes: analizar patrones temporales de eructacion (diurnos, por actividad) a partir de grabaciones continuas de bozal.
- Validacion y anotacion asistida de datasets: usar las detecciones como preanotaciones para reducir el trabajo manual de etiquetado en nuevos conjuntos de audio.
- Despliegue en pipelines de investigacion: el endpoint detect de la API HTTP permite integrar el detector en flujos automatizados de procesamiento por lotes de grabaciones.
- Seleccion de animales y fenotipado: identificar individuos con menor tasa de eructacion como candidatos en programas de mejora genetica orientados a reducir emisiones.
- Docencia y prototipado en bioacustica: ejemplo abierto y ligero (0,4 GB, MIT) para construir sistemas de deteccion de eventos sonoros en audio animal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el tamano del repo es de 0,4 GB, por lo que la huella de pesos es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es suficiente para inferencia. Para entrenamiento o evaluacion por lotes se recomienda RTX 4090, A100 o H100.
- Cabe en GPU de consumo: si, previsiblemente en practicamente cualquier GPU consumer moderna dada la baja huella del modelo.
- Opciones de despliegue: PyTorch nativo (carga de model_SetAll_fold1.pt) y la API HTTP del repositorio github.com/Niche-Lab/cattle-eructation-audio. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de deteccion de eructos en ganado en la informacion proporcionada. Como referencia de categoria, el modelo se apoya en el backbone SSLAM preentrenado (ta012/SSLAM_pretrain, MIT) del que deriva, pero no se aportan datos de rendimiento comparativo.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| cattle-eructation-detector | no disponible | ventana de 5,12 s | MIT | Hugging Face |
| SSLAM pretrain (base) | no disponible | no disponible | MIT | Hugging Face |
| Alternativas de deteccion de eructos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Dominio muy restringido: el modelo solo detecta eructos en audio de ganado vacuno grabado con microfono de bozal; no es un clasificador de audio generico.
- Dependencia de las condiciones de grabacion: el rendimiento puede degradarse con ruido de campo, viento, otras vocalizaciones o microfonos distintos a los del dataset de entrenamiento.
- Particion por animales: el archivo publicado corresponde al fold 1 y no se evaluo sobre los animales de test de ese fold; conviene validar sobre animales nuevos antes de uso en produccion.
- Riesgo de falsos positivos y negativos: los umbrales (0,50/0,40) y el descarte de detecciones cortas son heuristicas fijas que pueden requerir ajuste segun el escenario.
- Sin datos de benchmarks publicados: no hay metricas oficiales de precision, recall o F1 en la informacion disponible, lo que limita la comparacion objetiva.
- Licencia MIT: permite uso comercial y modificacion, pero no se detallan garantias ni condiciones adicionales sobre los datos de entrenamiento.
- Idiomas: no aplica; el modelo no procesa texto.
- No es un modelo de lenguaje: no soporta generacion de texto, codigo, razonamiento ni agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Niche-Squad/cattle-eructation-detector
- Backbone base: https://huggingface.co/ta012/SSLAM_pretrain
- Dataset de entrenamiento: https://huggingface.co/datasets/Niche-Squad/cattle-eructation-audio
- DOI del dataset: https://doi.org/10.57967/hf/12419
- Repositorio de codigo y API: https://github.com/Niche-Lab/cattle-eructation-audio

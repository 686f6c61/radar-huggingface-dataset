# rangerrRed/mimii-fan-6db-svm

## Resumen

`rangerrRed/mimii-fan-6db-svm` es un clasificador binario de deteccion de anomalias en sonido de ventiladores industriales, desarrollado por el usuario de Hugging Face rangerrRed sobre el conjunto de datos MIMII (6 dB de relacion senal-ruido, ventiladores con IDs de maquina 00, 02, 04 y 06), publicado originalmente por Hitachi, Ltd. El modelo distingue grabaciones de audio de 10 segundos como normales o anormales mediante una maquina de vectores soporte (SVM) con nucleo RBF.

A diferencia de los modelos de lenguaje, se trata de un estimador clasico de `scikit-learn` serializado con `joblib` que opera sobre 175 caracteristicas acusticas extraidas de cada clip: coeficientes MFCC y caracteristicas estadisticas y de envolvente espectral. El umbral de decision se ajusta mediante validacion cruzada.

Su relevancia es fundamentalmente metodologica y docente: sirve como referencia reproducible de un pipeline completo de deteccion de anomalias industriales por audio, pero los propios resultados del autor muestran que el modelo no generaliza a maquinas no vistas (AUC de 0,339 en validacion con maquina reservada), por lo que no es apto para produccion. Tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SVM con nucleo RBF (pipeline scikit-learn con escalado previo) |
| Parametros totales | No aplica (modelo clasico basado en vectores soporte; numero no disponible) |
| Parametros activos | No es MoE |
| Longitud de contexto | No aplica (entrada: ventana fija de 10 s de audio, 175 caracteristicas) |
| Tipos de cuantizacion | No aplica (objeto `joblib` con enteros y flotantes de precision completa) |
| Idiomas soportados | No disponible (no es un modelo de texto) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `joblib` (`fan_svm.joblib`, claves `pipe` y `thr`) |

## Arquitectura y entrenamiento

El modelo es un gran clasificador SVM con nucleo RBF encapsulado en un `Pipeline` de `scikit-learn` que incluye un escalador (`StandardScaler`) previo al `SVC`. Cada grabacion se preprocesa convirtiendola a mono, fijandola a 10 segundos y normalizandola por pico; a continuacion se extraen 175 caracteristicas por clip (MFCC, estadisticos y envolvente espectral) mediante `audio_utils.py`.

El entrenamiento se realizo sobre el dataset MIMII en su subconjunto de ventiladores con SNR de 6 dB, usando los identificadores de maquina 00, 02, 04 y 06. El umbral de decision se tuneo con validacion cruzada. No se emplea aprendizaje profundo ni RLHF/DPO, y no hay innovaciones tecnicas de inferencia (decodificacion especulativa, atencion lineal, etc.); el interes tecnico reside en la reproducibilidad del pipeline de extraccion de caracteristicas y en la evaluacion honesta de la generalizacion.

## Capacidades

- Clasificacion binaria de audio de ventilador en dos clases: normal y anormal.
- Procesamiento de clips de audio en formato WAV multicanal de 8 canales propios del dataset MIMII (convertidos automaticamente a mono).
- Extraccion de 175 caracteristicas acusticas por ventana de 10 segundos.
- Salida de puntuacion discriminante (`decision_function`) y etiqueta final mediante umbral calibrado.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- No es multilingue ni tiene capacidades de audio generativo.
- Detecta anomalias solo dentro de la distribucion de entrenamiento (tipo de maquina y SNR especificos).

## Casos de uso

- Docencia y aprendizaje sobre pipelines de deteccion de anomalias por audio: el repositorio incluye `PIPELINE.md` y notebooks de entrenamiento y evaluacion que permiten reproducir paso a paso la conversion a mono, el recorte a 10 s, la normalizacion por pico y la extraccion de las 175 caracteristicas.
- Prototipado rapido de mantenimiento predictivo en entornos controlados: con un ventilador del mismo tipo y nivel de ruido (6 dB) que el de entrenamiento, el modelo puede etiquetar clips de 10 s como normales o anormales en milisegundos, sin necesidad de GPU.
- Comparativa de referencia frente a enfoques deep learning: su AUC de 0,99965 en particion aleatoria y de 0,339 en maquina reservada sirve como linea base para demostrar por que las particiones aleatorias sobrestiman el rendimiento en anomaly detection.
- Demo interactiva en navegador: el autor publica un Space (`mimii-fan-demo`) para probar clips desde el navegador, util para presentaciones y portafolio.
- Validacion de infraestructura de inferencia ligera: al ser un objeto `joblib` con dependencias fijadas en `requirements.txt`, permite verificar entornos reproducibles de scikit-learn en despliegues sin acelerador.
- Filtrado preliminar de audio en experimentos academicos: para conjuntos de ventiladores con las mismas condiciones de SNR y tipo de maquina, puede usarse como etiquetador automatico de bajo coste antes de una revision manual.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son los siguientes:

| Configuracion de evaluacion | AUC de test | Recall de anormal |
|---|---|---|
| Particion aleatoria a nivel de archivo (80/20) | 0,99965 | 96,95% |
| Maquina reservada (id_06 no vista) | 0,339 | No disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; la inferencia es sobre CPU y ocupa pocos MB de RAM (el tamano del repositorio se reporta como 0,0 GB).
- GPU recomendadas: ninguna; no requiere aceleracion por GPU.
- Cabe en cualquier maquina, incluidos portatiles y entornos sin GPU.
- Opciones de despliegue: ejecucion directa con Python y `joblib` cargando `fan_svm.joblib`; requiere instalar las versiones exactas de `requirements.txt` porque el objeto es un pickled de scikit-learn. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia conceptual, los enfoques habituales sobre MIMII incluyen autocodificadores y modelos basados en embeddings (por ejemplo, clasificadores con redes neuronales profundas), pero no se han aportado metricas de esos modelos en esta ficha.

| Modelo | Parametros | Contexto | AUC (split aleatorio) | AUC (maquina no vista) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| rangerrRed/mimii-fan-6db-svm | No aplica (SVM) | Ventana de 10 s | 0,99965 | 0,339 | CC BY-SA 4.0 | Hugging Face |
| Alternativas deep learning sobre MIMII | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No generaliza a identificadores de maquina no vistos: la AUC cae de 0,99965 a 0,339 al evaluar con la maquina id_06 reservada. El autor advierte explicitamente que la puntuacion alta en particion aleatoria refleja patrones especificos de maquina y no deteccion general de fallos.
- Entrenado con un unico nivel de SNR (6 dB) y un unico tipo de maquina (ventilador); no se ha validado en otras condiciones de ruido ni en otros equipos.
- El autor lo describe como investigacion y demo de portafolio, no para uso en produccion.
- Dependencia critica de versiones: al ser un objeto `joblib` serializado de scikit-learn, cargarlo con versiones distintas de las fijadas en `requirements.txt` puede provocar errores o resultados incorrectos.
- Riesgo de falsos negativos en produccion: un recall de anormal del 96,95% en particion aleatoria no se sostiene fuera de la distribucion de entrenamiento, por lo que no debe usarse como unico mecanismo de alarma.
- Restricciones de licencia: CC BY-SA 4.0 permite uso comercial con atribucion, pero obliga a compartir bajo la misma licencia las obras derivadas; el dataset MIMII de origen tambien es CC BY-SA 4.0, lo que puede afectar a productos propietarios.
- Sesgos conocidos: no disponibles; el modelo no ha sido auditado para sesgos de ningun tipo.
- Limitacion de formato: espera WAV de 8 canales propios de MIMII; otros formatos o duraciones requieren preprocesado adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rangerrRed/mimii-fan-6db-svm
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/rangerrRed/mimii-fan-demo
- Dataset MIMII (Zenodo): https://zenodo.org/records/3384388
- DOI del dataset: 10.5281/zenodo.3384388
- Paper MIMII (arXiv): https://arxiv.org/abs/1909.09347
- Archivos del repositorio: `fan_svm.joblib`, `audio_utils.py`, `requirements.txt`, `PIPELINE.md`, `notebooks/`

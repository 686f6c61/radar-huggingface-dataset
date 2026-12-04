# rsunkara/auricle-sv-calibration-cnn

## Resumen

Auricle SV Calibration CNN es un modelo de regresion multimodal desarrollado por el usuario rsunkara que estima el volumen sistolico (stroke volume, SV) a partir de ventanas de 10 segundos de senales de wearables. Combina tres ramas de entrada (audio intraauricular, fotopletismografia o PPG y seismocardiografia o SCG) mediante una arquitectura de convolucion 1D con fusion posterior y una cabeza de regresion. El modelo se entrena sobre el dataset publico Auricle (PhysioNet, Christofferson et al., 2026), que contiene registros de 42 participantes sanos.

El interes del modelo no radica en su rendimiento absoluto, sino en su planteamiento metodologico: evalua si la calibracion personal (un ajuste de sesgo por usuario) mejora de forma significativa la estimacion de SV respecto a un modelo general. El resultado publicado es que la mejora es pequena y no estadisticamente significativa (p = 0,35), lo que convierte al modelo en una referencia util para investigadores que trabajen en monitorizacion hemodinamica no invasiva con wearables.

Se distribuye como prototipo de investigacion, no como dispositivo medico. El repositorio tiene un tamano de 0,0 GB (pesos no publicados en el momento de la consulta), lo que limita su uso directo sin acceso al codigo del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D multimodal con tres ramas (audio intraauricular, PPG, SCG), fusion y regresion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventanas de entrada de 10 s de senales) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de senales, no de texto) |
| Licencia | ODC-By 1.0 |
| Formato de pesos | PyTorch (libreria pytorch); exportacion a ONNX mencionada en tags |

## Arquitectura y entrenamiento

El modelo es una red convolucional 1D que procesa tres modalidades de senal de forma paralela: audio intraauricular, PPG y SCG. Cada rama extrae caracteristicas temporales de ventanas de 10 segundos y las salidas se fusionan antes de una cabeza de regresion que predice el volumen sistolico en mililitros. La model card no detalla el numero de capas, canales ni la estrategia exacta de fusion.

El entrenamiento se realizo sobre el dataset Auricle, con 42 participantes sanos, y la evaluacion se hizo mediante validacion cruzada sobre 37 participantes retenidos en la Sesion 2. Se comparan cuatro variantes: modelo general, personalizado con sesgo completo, personalizado con sesgo reducido (shrinkage, lambda = 0,46) y una referencia de media poblacional constante. La referencia de SV es una estimacion por contorno de pulso con manguito digital CNAP, cuyo nivel varia entre dias, lo que introduce incertidumbre en la etiqueta. No se documenta el uso de RLHF ni de tecnicas de alineacion, algo esperable en un modelo de regresion.

## Capacidades

- Estimacion de volumen sistolico (SV) en mililitros a partir de ventanas de 10 s de senales de wearables.
- Fusion multimodal de audio intraauricular, PPG y SCG en una sola prediccion.
- Regresion continua (no clasificacion) con salida escalar de SV.
- Calibracion personal por usuario mediante ajuste de sesgo (completo o con shrinkage).
- Exportacion a ONNX para despliegue en entornos de inferencia ligeros.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision ni audio generativo; el audio se usa solo como senal de entrada.

## Casos de uso

- Investigacion en monitorizacion hemodinamica no invasiva: el modelo sirve como linea base reproducible para comparar tecnicas de estimacion de SV con wearables frente a referencias CNAP.
- Evaluacion de calibracion personal: permite estudiar si un ajuste de sesgo por usuario aporta mejoras significativas, con resultados publicados que indican que no (p = 0,35).
- Desarrollo de wearables auriculares con sensores PPG y SCG: el modelo demuestra la viabilidad de fusionar audio intraauricular con senales opticas y mecanicas en un unico pipeline.
- Reproduccion de experimentos: al estar basado en un dataset publico de PhysioNet, permite replicar el analisis y extenderlo a otras cohortes.
- Prototipado de inferencia en dispositivo: la exportacion a ONNX facilita desplegar la red en hardware embebido con recursos limitados.
- Docencia y formacion en biosensores: caso practico de regresion multimodal con validacion cruzada por sujeto y analisis de significancia estadistica.

## Benchmarks y rendimiento

Resultados publicados en la model card (37 participantes retenidos, Sesion 2):

| Variante | MAE (mL) | RMSE (mL) | Precision (100 - MAPE) |
|---|---|---|---|
| Modelo general (A) | 9,35 | 10,78 | 88,7 % |
| Personalizado, sesgo completo (B) | 10,84 | 12,16 | 87,1 % |
| Personalizado, sesgo con shrinkage (B*, lambda = 0,46) | 9,07 | 10,42 | 89,3 % |
| Media poblacional constante (referencia) | 10,03 | 11,37 | 87,4 % |

La mejora de la personalizacion con shrinkage frente al modelo general es de 0,28 mL de MAE y no es estadisticamente significativa (p = 0,35).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamano del modelo no se publica y el repo figura con 0,0 GB).
- GPU recomendadas: no disponible; por la naturaleza de una CNN 1D sobre ventanas de 10 s, es probable que quepa en GPU consumer, pero no hay datos confirmados.
- Compatibilidad con GPU consumer: no confirmada.
- Opciones de despliegue: PyTorch nativo y ONNX Runtime (segun tags); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables de estimacion de SV con wearables en la documentacion proporcionada. La unica referencia cuantitativa es la media poblacional constante incluida en la propia model card, que sirve como linea base interna mas que como modelo alternativo.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Auricle SV Calibration CNN | no disponible | ventanas de 10 s | MAE 9,07 mL (B*) | ODC-By 1.0 | Hugging Face (repo vacio) |
| Media poblacional constante | 0 | no aplica | MAE 10,03 mL | no aplica | referencia interna |
| Alternativas externas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Prototipo de investigacion: no es un dispositivo medico y no esta autorizado para uso clinico.
- Entrenado con solo 42 participantes sanos; la generalizacion a poblaciones con patologia o a otros grupos demograficos no esta validada.
- La mejora por personalizacion no es estadisticamente significativa (p = 0,35), por lo que el ajuste por usuario no esta justificado con los datos actuales.
- La etiqueta de referencia (CNAP) presenta deriva de nivel entre dias, lo que anade ruido al entrenamiento y a la evaluacion.
- El repositorio figura con 0,0 GB y no se confirma la publicacion de pesos; el uso practico requiere acceder al codigo del proyecto.
- No hay informacion sobre sesgos por sexo, edad, tono de piel u otras variables que afectan a la calidad de PPG y SCG.
- Licencia ODC-By 1.0: permite uso comercial con atribucion, pero al ser un prototipo no validado no debe emplearse en decisiones clinicas.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rsunkara/auricle-sv-calibration-cnn
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/rsunkara/wearable-sv-calibration
- Dataset Auricle en PhysioNet: https://physionet.org/content/auricle/1.0.0/
- DOI del dataset: doi:10.13026/swme-vp69

# WilliamQiu123/echo-view-routing

## Resumen

EchoRouter es un sistema de clasificacion y segmentacion temporal de vistas en ecocardiografia, desarrollado por WilliamQiu123 y publicado bajo la licencia academica de Cedars-Sinai. El modelo recibe una grabacion de ecocardiograma y la etiqueta con una de cinco vistas estandar (PLAX, PSAX, A4C, A5C o SC4C); para secuencias mas largas que concatenan varias grabaciones, ademas detecta los puntos de cambio entre vistas. Opcionalmente puede marcar como "uncertain" los tramos de baja confianza.

Tecnicamente es un ensemble de tres semillas de entrenamiento de una misma red MViTv2-S (34,6 millones de parametros) con una proyeccion de 512 dimensiones, un segundo stem de entrada que marca el frame solicitado y una cabeza lineal de cinco clases. Cada prediccion se emite cada 0,5 s y lee 16 frames consecutivos (1,6 s) a 10 fps, en escala de grises y recorte central de 224x224.

Su relevancia radica en que aborda una tarea clinica concreta (el enrutado automatico de vistas en ecocardiografia) sobre datos publicos (EV9V) y con una evaluacion de segmentacion reportada, sin entrenamiento con MIMIC. El repositorio ocupa 1,3 GB e incluye los pesos del ensemble y utilidades de verificacion por SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MViTv2-S (torchvision) con proyeccion 512-d, segundo stem de frame solicitado y cabeza lineal de 5 clases |
| Parametros totales | 34,6 millones (por red; el ensemble son tres semillas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana de 16 frames (1,6 s) a 10 fps por prediccion |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin salida de texto) |
| Licencia | cedars-sinai-academic-software-license (solo investigacion academica y sin animo de lucro) |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

La red es un encoder de video MViTv2-S de torchvision adaptado: se anade un segundo stem de entrada que codifica el frame solicitado, una proyeccion a 512 dimensiones y una cabeza lineal de cinco clases. El ensemble promedia las probabilidades de tres semillas. La vista de una grabacion completa se obtiene promediando las probabilidades de ventana y tomando la clase mayoritaria. La segmentacion de streams muestrea cada 0,1 s, asigna a cada muestra la probabilidad de la ventana mas cercana y aplica un decodificador de change-points basado en divergencia Jensen-Shannon sobre 0,7 s a cada lado, con umbral 0,1738 (configurado en `decoder.json`).

El entrenamiento uso exclusivamente el split de entrenamiento del dataset publico EV9V: 3.364 grabaciones de cinco vistas, de adultos de 20 a 68 anos en el First Affiliated Hospital of Chengdu Medical College, con equipos Philips CVX y EPIQ 7C. Se desarrollo en tres etapas: (1) entrenamiento del modelo de ventana con entropia cruzada; (2) continuacion con una penalizacion de suavizado entre ventanas vecinas (truncated log-probability smoothing de MS-TCN, peso 0,15); (3) 1.500 updates adicionales con aumento de datos agresivo (zoom, desplazamiento, rotacion, mapas de niveles de gris, ganancia, desenfoque, ruido y bordes). No se uso MIMIC-IV-Echo para entrenar; se emplearon 3.105 grabaciones de 369 pacientes con etiquetas de otro clasificador solo para decisiones de receta y seleccion del ensemble.

## Capacidades

- Clasificacion de vista de ecocardiograma en cinco clases: PLAX, PSAX, A4C, A5C y SC4C.
- Segmentacion temporal de streams que concatenan varias grabaciones, detectando puntos de cambio entre vistas.
- Modo de incertidumbre: los tramos de baja confianza se etiquetan como "uncertain" con `--uncertain`.
- Lectura densa opcional (`--read-every 0.1` o `0.2`) que aumenta la resolucion temporal a costa de mas computo.
- Entrada flexible: DICOM cine, archivo de video o carpeta de frames.
- Salida con probabilidad y acuerdo entre las tres semillas del ensemble.
- Verificacion de integridad de pesos por SHA-256 antes de considerarse sistema de referencia.
- Capacidades multilingues: no disponible (modelo de vision sin salida de texto).

## Casos de uso

- Enrutado automatico de estudios en un PACS o visor clinico: el modelo etiqueta cada grabacion con su vista (PLAX, PSAX, A4C, A5C, SC4C) para organizar y filtrar estudios antes de la lectura del cardiologo, aprovechando su clasificacion por grabacion completa.
- Segmentacion de examenes concatenados: cuando un estudio reune varias grabaciones en un unico stream, el decodificador de change-points identifica donde termina una vista y empieza la siguiente, lo que permite dividir automaticamente el flujo en clips etiquetados.
- Control de calidad de adquisiciones: las grabaciones o tramos marcados como "uncertain" con `--uncertain` pueden dirigirse a revision manual, ya que senalan partes debiles del stream.
- Preprocesado para pipelines de investigacion: la salida CSV de `classify` y `segment` sirve como etiquetado previo para estudios retrospectivos sobre cohorts de ecocardiografia.
- Analisis de cohorts con EV9V u otros datos academicos: al estar entrenado solo con EV9V y evaluado con segmentacion F1 reportada, es adecuado para experimentos reproducibles en entorno academico.
- Integracion en herramientas de anotacion: la API de Python (`echoview.load()`, `classify`, `segment`) permite incorporar la clasificacion y segmentacion en interfaces de revision o en scripts de curacion de datos.

## Benchmarks y rendimiento

| Datos | Metrica | Resultado |
|---|---|---|
| EV9V, mitades de desarrollo (selection half) | F1 de segmentacion al 50% de solapamiento | 0,959 |
| EV9V, mitades de desarrollo (calibration half) | F1 de segmentacion al 50% de solapamiento | 0,984 |
| EV9V, benchmark de test congelado, 120 streams de 4 a 8 fragmentos | F1 de segmentacion al 50% de solapamiento | 0,909 (intervalo de confianza del 95% truncado en la informacion disponible) |

En la lectura densa opcional (`--read-every 0.1`), los cortes quedan a 0,085 s del cambio de vista (frente a 0,153 s del sistema publicado) y 784 de 800 grabaciones individuales se leen correctamente (frente a 785), una diferencia que la propia model card califica como indistinguible de ninguna.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; con 34,6 millones de parametros por red y tres semillas en el ensemble, los requisitos son moderados, pero no se publican cifras.
- GPU recomendadas: no disponible; el modelo usa PyTorch y torchvision, por lo que cabria esperar ejecucion en GPU consumer, pero no se confirma.
- Cabe en GPU consumer: no confirmado en la informacion disponible.
- Opciones de despliegue: paquete Python `echoview` (instalacion via `pip install "git+https://github.com/WilliamQiuzy/echo-view-routing"`), con CLI (`echoview selfcheck`, `classify`, `segment`) y API de Python. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la lectura densa a 0,1 s se describe como "cinco veces el trabajo" de la lectura estandar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| EchoRouter | 34,6 M por red (ensemble de 3) | 16 frames (1,6 s) por prediccion | Cedars-Sinai Academic Software License | Pesos en Hugging Face, codigo en GitHub |
| EchoPrime (encoder base) | no disponible | no disponible | Academic Software License | Encoder publicado del que parte EchoRouter |
| Alternativas de clasificacion de vistas en eco | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible una comparacion cuantitativa.

## Limitaciones y advertencias

- Licencia restrictiva: solo investigacion academica y sin animo de lucro; el uso comercial no esta permitido.
- Entrenado exclusivamente con EV9V (3.364 grabaciones, Philips CVX y EPIQ 7C); el rendimiento en otros fabricantes o protocolos no esta cuantificado en la informacion disponible.
- El dataset de entrenamiento no aporta sexo, diagnostico ni medida de acuerdo entre lectores, lo que limita el analisis de sesgos.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de clasificacion erronea o de segmentacion incorrecta en grabaciones atipicas o de baja calidad.
- La lectura densa (`--read-every 0.1` o `0.2`) no es el sistema publicado y su mejora en precision de cortes no se distingue estadisticamente de ninguna en la exactitud por grabacion.
- El modo "uncertain" depende de umbrales fijados en desarrollo; su calibracion en datos externos no esta reportada.
- No hay soporte declarado de texto ni multilingue; es un modelo puramente de vision sobre video de ecocardiografia.
- Entrada limitada a escala de grises, 10 fps, recorte central 224x224; no hay enmascaramiento ni correccion de intensidad.

## Enlaces

- Hugging Face: https://huggingface.co/WilliamQiu123/echo-view-routing
- Codigo: https://github.com/WilliamQiuzy/echo-view-routing
- Licencia EchoPrime: https://github.com/echonet/EchoPrime/blob/main/LICENSE
- Dataset EV9V: https://huggingface.co/datasets/bgx666/EV9V

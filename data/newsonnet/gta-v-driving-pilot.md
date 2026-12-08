# NewSonnet/gta-v-driving-pilot

## Resumen

GTA V Driving Pilot es un clasificador de imagenes de muy pequeno tamano (290.897 parametros segun los pesos en safetensors) publicado por el usuario NewSonnet. Su unica funcion es predecir una de nueve clases de accion de conduccion a partir de un unico fotograma RGB de 160 x 96 pixeles capturado en Grand Theft Auto V. Se entreno mediante clonacion de comportamiento (behavior cloning) sobre 3.300 fotogramas etiquetados del dataset Iker/GTAV-Driving-Dataset durante ocho epocas en una GPU Colab T4.

El modelo es relevante no por su rendimiento, sino como ejemplo de referencia reproducible de un pipeline de clonacion de comportamiento a escala minima: incluye codigo de entrenamiento, notebook, metricas por clase y matrices de confusion. Los resultados son modestos: supera al baseline trivial (predecir siempre la accion mas frecuente) en exactitud en una de cuatro condiciones y en macro F1 en tres de cuatro.

Se trata de un checkpoint de investigacion para metraje de juego offline, no de un agente de juego completo. El autor advierte explicitamente que no esta pensado para GTA Online ni para control de vehiculos en el mundo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de imagenes; detalles de capas no publicados) |
| Parametros totales | 290.897 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de imagen fija de 160 x 96 RGB) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp32/fp16) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna mas alla de que se trata de un clasificador de imagenes que consume un fotograma RGB de 160 x 96 y produce una de nueve clases de accion. Con 290.897 parametros, el modelo es extremadamente compacto, compatible con una CNN ligera o una cabeza de clasificacion sobre un extractor minimo.

El entrenamiento consistio en clonacion de comportamiento supervisada sobre 3.300 fotogramas etiquetados, durante ocho epocas en una Colab T4. El checkpoint final se selecciono por macro F1 sobre 180 fotogramas de validacion independientes. No se menciona uso de RLHF, DPO ni tecnicas de refuerzo; el dataset de origen esta fijado a la revision cea850cc78bbd70590ff2c86df01ff89b0b1a668, anotada tanto en el notebook como en las metricas para garantizar reproducibilidad.

## Capacidades

- Clasificacion de un unico fotograma de conduccion en una de nueve clases de accion.
- Entrada de imagen RGB de 160 x 96 pixeles, en formato de captura en primera persona.
- Salida de la accion predicha junto con su probabilidad de modelo.
- Metricas detalladas por clase y matrices de confusion disponibles en `metrics.json`.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision avanzada, audio ni otras capacidades especiales.

## Casos de uso

- Prototipado de pipelines de clonacion de comportamiento: sirve como plantilla minima reproducible (codigo, notebook y metricas fijadas) para validar un flujo de captura, etiquetado y entrenamiento antes de escalar a modelos mayores.
- Analisis offline de metraje de GTA V: clasificar fotogramas grabados para estudiar la distribucion de acciones de conduccion en una sesion y comparar con la prediccion del modelo.
- Docencia y divulgacion: ejemplo didactico de clasificacion de imagenes con dataset pequeno, baseline trivial y evaluacion por macro F1 en condiciones separadas (ciudad, autopista, dia, noche, lluvia).
- Investigacion sobre robustez a condiciones visuales: las cuatro condiciones de evaluacion (ciudad clara, ciudad con lluvia, autopista de dia, autopista de noche) permiten estudiar la degradacion del rendimiento ante cambios de iluminacion y meteorologia.
- Generacion de datos sinteticos etiquetados: usar las predicciones como etiquetas debiles para preetiquetar fotogramas adicionales antes de revision humana.
- Benchmark de referencia para modelos mas grandes: dado su tamano minimo, sirve como suelo de comparacion en experimentos de conduccion autonoma en videojuegos.

## Benchmarks y rendimiento

Resultados publicados en la model card (exactitud y macro F1 frente al baseline de accion mas frecuente):

| Condicion | Fotogramas | Exactitud modelo | Exactitud baseline | Macro F1 modelo | Macro F1 baseline |
|---|---:|---:|---:|---:|---:|
| Ciudad, despejado | 180 | 28,9% | 32,2% | 0,083 | 0,054 |
| Ciudad, lluvia | 180 | 28,3% | 19,4% | 0,195 | 0,036 |
| Autopista, dia | 128 | 59,4% | 67,2% | 0,283 | 0,268 |
| Autopista, noche | 136 | 69,1% | 73,5% | 0,274 | 0,282 |

El modelo supero al baseline en exactitud en una de cuatro condiciones y en macro F1 en tres de cuatro. La evaluacion se realizo solo sobre fotogramas grabados; no se midio completacion de rutas ni juego en vivo. Las muestras son pequenas y los fotogramas consecutivos estan correlacionados.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; con 290.897 parametros los pesos ocupan del orden de 1,2 MB en fp32 y 0,6 MB en fp16, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1050, RTX 2060, RTX 3060, RTX 4090) es mas que suficiente; tambien funciona en CPU.
- Cabe en cualquier GPU consumer y en entornos sin GPU.
- Opciones de despliegue: el repositorio incluye un script `predict.py` que depende de `torch`, `safetensors`, `pillow` y `numpy`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagenes).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GTA V Driving Pilot (NewSonnet) | 290.897 | Imagen 160 x 96 RGB | Macro F1 0,083-0,283 segun condicion | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Rendimiento por debajo del baseline trivial en exactitud en tres de cuatro condiciones de evaluacion (ciudad despejado, autopista dia y autopista noche).
- Macro F1 bajo en todas las condiciones (maximo 0,283 en autopista de dia), lo que indica dificultad para discriminar clases poco frecuentes.
- Las muestras de evaluacion son pequenas (128-180 fotogramas por condicion) y los fotogramas consecutivos estan correlacionados, lo que infla la varianza de las metricas.
- Solo se evaluo sobre fotogramas grabados; no hay validacion de completacion de rutas ni de juego en vivo.
- El autor lo declara explicitamente no apto para GTA Online ni para control de vehiculos en el mundo real.
- Licencia no disponible: no se puede confirmar el uso comercial sin contactar con el autor.
- Sesgos conocidos: no documentados en la model card; el dataset de origen puede estar desbalanceado hacia ciertas acciones.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero el clasificador puede asignar alta probabilidad a acciones incorrectas en condiciones no vistas.
- No se incluyen fotogramas de juego en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NewSonnet/gta-v-driving-pilot
- Codigo de entrenamiento y notebook: https://github.com/EF-Code/gta-v-driving-pilot
- Dataset de origen: https://huggingface.co/datasets/Iker/GTAV-Driving-Dataset
- Metricas por clase y matrices de confusion: `metrics.json` dentro del repositorio del modelo

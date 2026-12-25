# seabbs/chronos-3-tiny-nowcast

## Resumen
`seabbs/chronos-3-tiny-nowcast` es un adaptador LoRA de PEFT sobre el modelo fundacional de series temporales `amazon/chronos-3-tiny`, desarrollado por seabbs (Charlotte Holt, Nina Schmid, Samuel P. C. Brand y Sam Abbott) en el marco del proyecto BDBV Modeling Hub. Resuelve un problema muy concreto de vigilancia epidemiologica: los recuentos mas recientes de un brote casi siempre estan incompletos porque los informes tardan en llegar, por lo que se necesita un "nowcast" (correccion de los datos del presenta) antes de poder pronosticar.

El adaptador se entrena exclusivamente con brotes simulados (miles de brotes generados con modelos epidemiologicos estandar) para que el modelo aprenda como se comportan los datos de vigilancia sujetos a retrasos de notificacion. Recibe un triangulo de notificacion (recuentos por fecha de evento y fecha de informe) y devuelve cuantiles del recuento final una vez estabilizada la notificacion, ademas de pronosticos a corto plazo, sin necesidad de configurar un modelo estadistico a medida.

Es relevante ahora porque demuestra que los modelos fundacionales de series temporales (Chronos) pueden adaptarse con LoRA a tareas de salud publica especificas con un coste de entrenamiento bajo, y porque su evaluacion inicial es honesta y matizada: mejora enormemente en datos simulados (puntuacion de perdida cuantil ponderada de 0,93 frente a 2,74 del base), pero rinde peor que una referencia ingenua en los dos conjuntos de datos reales probados, lo que lo convierte en un caso de estudio util sobre la brecha entre simulacion y realidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un modelo fundacional de series temporales (Chronos-3, arquitectura transformer con sesgo de atencion aprendido entre series relacionadas) |
| Parametros totales | No disponible (el adaptador es un LoRA sobre `amazon/chronos-3-tiny`; tamano del repo 0,0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrada: triangulo de notificacion; ejemplo de la model card con 12 semanas y retrasos de 0 a 3) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponible (modelo numerico de series temporales) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA, libreria PEFT; requiere el paquete `nowcastfoundation` para aplicar los sesgos de atencion aprendidos) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA sobre `amazon/chronos-3-tiny`, un modelo fundacional de pronostico de series temporales de Amazon. Ademas de los pesos LoRA convencionales, el adaptador almacena sesgos de atencion aprendidos entre series relacionadas; estos solo se aplican correctamente mediante el paquete `nowcastfoundation` del proyecto. Si se carga con PEFT directamente, el paquete emite un aviso y descarta esos sesgos, lo que invalida los pronosticos.

El entrenamiento se realizo sobre el conjunto de datos `seabbs/simulated-outbreak-reporting`, compuesto por brotes simulados con modelos epidemiologicos establecidos (miles de brotes según la model card). No se informa del numero exacto de tokens, de la composicion detallada del dataset ni de si se aplicaron tecnicas de RLHF o DPO; no aplica en un modelo de regresion/pronostico de series temporales numericas. La innovacion tecnica principal es precisamente el aprendizaje de sesgos de atencion entre series que representan la misma epidemia en distintos niveles de retraso de notificacion, lo que permite reconstruir el triangulo de notificacion de forma conjunta en lugar de tratar cada serie por separado.

Los datos de entrenamiento y evaluacion solicitados en la model card: el adaptador se carga como un checkpoint "tiny" verificado contra su SHA-256.

## Capacidades
- Nowcasting de recuentos de enfermedades infecciosas a partir de triangulos de notificacion (recuentos por fecha de referencia y fecha de informe).
- Pronostico a corto plazo a partir del mismo triangulo; el horizonte debe estar dentro del rango entrenado.
- Salida cuantilica (por ejemplo, cuantiles 0,1 / 0,5 / 0,9) del recuento final una vez estabilizada la notificacion (definido en la model card como el recuento notificado al 98% de retraso del brote).
- Manejo de valores faltantes en el triangulo (patron de notificacion incompleta codificado con NaN).
- Soporte de multiples lugares/series en paralelo (segun la model card, "uno o mas lugares", con emisiones diarias o semanales).
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni agentes; no disponibles.
- Capacidades multilingues: no aplica.

## Casos de uso
- Vigilancia de COVID-19 y otras enfermedades respiratorias: convertir el triangulo semanal de hospitalizaciones o casos notificados en una estimacion del recuento final y un pronostico de dos semanas, para alimentar los informes de situacion de los departamentos de salud publica.
- Brotes de fiebre viral en la RDC (contexto BDBV del proyecto): estimar las cifras reales corregidas por retraso en un brote en curso y generar pronosticos cuantilicos para la planificacion de recursos (dosis, camas, personal) con bandas de incertidumbre.
- Sistemas de alerta temprana: cuando los casos todavia se estan notificando, el nowcast evita clasificar como "descenso" lo que en realidad es un retraso de la notificacion, reduciendo falsas alarmas y falsas tranquilidades.
- Comparacion con modelos clasicos: servir como linea base neuronica frente a metodos de nowcast estadisticos (random walk, modelos jerarquicos bayesianos) en ejercicios de evaluacion del desempeno predictivo de los servicios de vigilancia.
- Investigacion y metodos: el adaptador y el codigo de entrenamiento (repositorio `bdbv-hub-modelling`, licencia MIT) permiten reproducir el ajuste de Chronos a datos sinteticos de vigilancia y estudiar la brecha entre datos simulados y reales.
- Integracion en endpoints de inferencia de Hugging Face: la model card incluye un `handler.py` que carga el modelo con `nowcastfoundation` y define el formato de entrada; el autor indica que no se ha probado todavia en un endpoint, por lo que es un caso de uso en fase de validacion.
- Docencia y comunicacion: la demo publica en Hugging Face Spaces y el video comparan el modelo ajustado con Chronos-3 dado datos completos y con retrasos de notificacion, lo que sirve para explicar el fenomeno del retraso de notificacion.

## Benchmarks y rendimiento
La model card advierte de que la evaluacion sigue en curso y que estos son controles preliminares; los resultados completos se publicaran en un articulo en preparacion. Los datos disponibles:

| Conjunto | Metrica | chronos-3-tiny-nowcast | Chronos-3 tiny (sin ajuste) | Random walk |
|---|---|---|---|---|
| Brotes simulados no usados en entrenamiento | Perdida cuantil ponderada (menor es mejor) | 0,93 | 2,74 | No disponible |
| Datos reales: hospitalizaciones COVID-19 en Alemania y Ebola en la RDC, nowcast | Comparaciones en las que es peor | Peor que random walk en 10 de 10; peor que Chronos-3 tiny en 2 de 10 | — | — |
| Datos reales: hospitalizaciones COVID-19 en Alemania y Ebola en la RDC, pronostico | Comparaciones en las que es peor | Peor que random walk en 10 de 10; peor que Chronos-3 tiny en 2 de 10 | — | — |

Nota: segun la model card, los datos reales se usaron durante el desarrollo, por lo que no constituyen un test retenido. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.); no aplican a este tipo de modelo.

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. Al tratarse de un adaptador LoRA sobre un modelo "tiny", la huella es muy reducida; la model card indica que se ejecuta en CPU salvo que se indique `device` o la variable de entorno `DEVICE` con `cuda` o `mps`.
- GPU recomendadas: no especificadas. Cualquier GPU consumer con soporte CUDA o MPS (por ejemplo, modelos de la familia RTX) deberia bastar por el tamano "tiny", pero no hay cifras publicadas.
- Cabe en GPU consumer: si, segun la arquitectura del modelo base, aunque no se detallan requisitos concretos.
- Opciones de despliegue: paquete `nowcastfoundation` instalado desde el repositorio `bdbv-hub-modelling` junto con `chronos-forecasting==3.0.0`, `peft>=0.17` y `torch>=2.7`. Tambien existe un `handler.py` para desplegar en Hugging Face Inference Endpoints (no probado en endpoint segun el autor). No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seabbs/chronos-3-tiny-nowcast | Adaptador LoRA sobre Chronos-3 tiny | Triangulo de notificacion (ejemplo de 12 semanas, retrasos 0-3) | Perdida cuantil ponderada 0,93 en brotes simulados; peor que random walk en 10/10 comparaciones con datos reales | Apache-2.0 (adaptador); codigo MIT | Hugging Face Hub (222 descargas); demo en Spaces |
| amazon/chronos-3-tiny (base) | No disponible en la informacion | No disponible | Perdida cuantil ponderada 2,74 en el mismo conjunto simulado | Apache-2.0 | Hugging Face Hub |
| Random walk (referencia ingenua) | No aplica | Serie temporal | Mejor que el adaptador en 10/10 comparaciones de nowcast y pronostico con datos reales | No aplica | Metodo estadistico estandar |
| Otros modelos de nowcast epidemiologico | No disponible | Triangulos de notificacion | No disponible en la informacion proporcionada | No disponible | No disponible |

## Limitaciones y advertencias
- Entrenado solo con brotes simulados: el comportamiento real puede alejarse de lo que produce el simulador; la propia evaluacion con datos reales muestra un rendimiento inferior a un random walk en todas las comparaciones realizadas.
- Uso obligatorio del paquete `nowcastfoundation`: cargar el adaptador con PEFT directamente descarta los sesgos de atencion aprendidos y produce pronosticos incorrectos (con aviso).
- Pronosticos fuera del horizonte entrenado y entradas con un diseno distinto del esperado quedan fuera de alcance.
- Evaluado en datos reales solo en hospitalizaciones COVID-19 de Alemania y Ebola en la RDC; otros entornos no han sido probados. Esos datos se usaron durante el desarrollo, por lo que no son un test retenido.
- No sustituye el juicio epidemiologico en decisiones de salud publica.
- Riesgo de alucinacion: no aplica en el sentido habitual de generacion de texto; el riesgo analogo es una calibracion deficiente de los cuantiles o una extrapolacion no valida cuando los retrasos de notificacion reales difieren de los simulados.
- Licencia: Apache-2.0 para el adaptador (igual que el modelo base), permisiva para uso comercial; el codigo de entrenamiento del repositorio `bdbv-hub-modelling` es MIT. Aun asi, es un modelo de investigacion y su despliegue en produccion sin validacion adicional no esta recomendado por el autor.
- El `handler.py` para Hugging Face Inference Endpoints no se ha probado en un endpoint real.
- Idiomas: no aplica; no hay datos linguisticos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/seabbs/chronos-3-tiny-nowcast
- Modelo base: https://huggingface.co/amazon/chronos-3-tiny
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/seabbs/chronos-3-nowcast
- Video de la demo: https://samabbott.co.uk/bdbv-hub-modelling/demo/
- Documentacion del metodo: https://samabbott.co.uk/bdbv-hub-modelling/methods/finetuned-chronos/
- Borrador del articulo: https://samabbott.co.uk/bdbv-hub-modelling/paper/
- Repositorio de codigo (MIT): https://github.com/seabbs/bdbv-hub-modelling
- Paquete `nowcastfoundation`: https://github.com/seabbs/bdbv-hub-modelling/tree/main/packages/nowcastfoundation
- Conjunto de datos: https://huggingface.co/datasets/seabbs/simulated-outbreak-reporting
- Publicacion de software (Zenodo): https://doi.org/10.5281/zenodo.23942616

# seabbs/chronos-3-mini-nowcast

## Resumen

`seabbs/chronos-3-mini-nowcast` es un adaptador LoRA sobre el modelo fundacional de series temporales `amazon/chronos-3-mini`, desarrollado por el equipo de Sam Abbott (Charlotte Holt, Nina Schmid, Samuel P. C. Brand y Sam Abbott) en el contexto del BDBV Modeling Hub. Su proposito es corregir el sesgo de notificacion tardia (reporting delays) en vigilancia de enfermedades infecciosas: los recuentos mas recientes de un brote casi siempre estan infraestimados porque los informes tardan en llegar. El adaptador convierte un triangulo de notificacion (recuentos por fecha de evento y fecha de notificacion) en un nowcast del valor final y en pronosticos a corto plazo con cuantiles.

El modelo se entrena exclusivamente con brotes simulados mediante modelos epidemiologicos establecidos (dataset `seabbs/simulated-outbreak-reporting`) y se distribuye como adaptador PEFT en safetensors bajo licencia Apache-2.0. No requiere configuracion de un modelo epidemiologico especifico por parte del usuario: dado un triangulo de notificacion en formato tabular, devuelve cuantiles del recuento una vez estabilizada la notificacion (definida como el 98 % del retardo de notificacion tras la fecha de referencia).

Es relevante ahora porque demuestra que un modelo fundacional de series temporales puede adquirir conocimiento especifico de dominio (mecanismos de retardo de notificacion) mediante ajuste fino con datos sinteticos, reduciendo la perdida cuantil ponderada de 2,72 a 0,90 en brotes simulados no vistos durante el entrenamiento. Es un modelo de investigacion, no un producto listo para produccion en salud publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre el modelo base `amazon/chronos-3-mini` (arquitectura del base: no disponible en la informacion) |
| Parametros totales | No disponible (solo se publica el adaptador; el tamano del repo es 0,0 GB) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles (modelo de series temporales, no de texto) |
| Licencia | Apache-2.0 (adaptador y modelo base); el codigo de entrenamiento es MIT |
| Formato de pesos | PEFT + safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA sobre `amazon/chronos-3-mini` (revision `5cb6b99d5bc3d8c2817dd54045e683835aba4746`) especializado en nowcasting y pronostico de enfermedades infecciosas. Un detalle tecnico critico es que el adaptador almacena sesgos de atencion aprendidos entre series relacionadas; estos sesgos solo los aplica el paquete `nowcastfoundation`, por lo que usar PEFT directamente los descarta con un aviso y produce pronosticos incorrectos. La entrada es un triangulo de notificacion: una matriz de recuentos indexados por fecha de referencia (evento) y retardo de notificacion, con valores NaN para las celdas aun no observadas en el ultimo corte.

El entrenamiento se realizo exclusivamente sobre brotes simulados (miles de brotes generados con modelos epidemiologicos establecidos, dataset `seabbs/simulated-outbreak-reporting`). No se documenta el numero de tokens, la composicion detallada del dataset ni el uso de RLHF o DPO. La salida del modelo son cuantiles del recuento tal como se reportaria una vez estabilizada la notificacion, es decir, el recuento reportado en el 98 % del retardo de notificacion tras la fecha de referencia, que es la definicion objetivo con la que se entreno.

## Capacidades

- Nowcasting de recuentos en datos aun en proceso de notificacion (correccion del sesgo por retardo de reporte).
- Pronostico probabilistico a corto plazo mediante cuantiles configurables (por ejemplo, 0,1 / 0,5 / 0,9).
- Manejo de triangulos de notificacion con multiples localizaciones y releases diarios o semanales, segun el uso previsto declarado.
- Soporte de sesgos de atencion entre series relacionadas (aplicados solo a traves de `nowcastfoundation`).
- Inferencia en CPU por defecto, con soporte opcional de CUDA o MPS mediante el parametro `device` o la variable de entorno `DEVICE`.
- Despliegue mediante Hugging Face Inference Endpoints (existe `handler.py`; el autor indica que no se ha probado aun en un endpoint).
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues en el sentido habitual. La fila de idiomas figura como no disponible.

## Casos de uso

- Vigilancia de brotes con datos incompletos: dado un triangulo de notificacion de las ultimas semanas, el modelo estima los recuentos actuales que aun no se han reportado completamente, permitiendo a los equipos de salud publica detectar tendencias reales antes de que los datos se estabilicen.
- Monitorizacion de COVID-19 u otras enfermedades respiratorias con notificacion semanal: el modelo recibe recuentos por fecha de evento y fecha de reporte para una o varias regiones y devuelve cuantiles del recuento final, un insumo directo para paneles de situacion.
- Evaluacion comparativa de tecnicas de nowcast en investigacion epidemiologica: el adaptador sirve como linea base de modelo fundacional frente a metodos clasicos como el random walk o modelos bayesianos de retardo.
- Generacion rapida de pronosticos para consorcios de modelado (como el BDBV Modeling Hub): evita configurar manualmente un modelo epidemiologico de retardo de notificacion y produce distribuciones cuantilicas directamente consumibles.
- Investigacion en ajuste fino de modelos fundacionales de series temporales: el par adaptador + paquete `nowcastfoundation` es un ejemplo reproducible de transferencia de dominio con datos sinteticos para quien estudie PEFT en series temporales.
- Prototipado de sistemas de alerta temprana: los cuantiles inferiores (por ejemplo, 0,1) y superiores indican la incertidumbre del recuento y pueden alimentar reglas de alerta cuando el limite superior cruza un umbral.
- Evaluacion de retardo de notificacion en nuevas autoridades sanitarias: al requerir solo un triangulo tabular (pandas DataFrame), se puede aplicar a conjuntos de datos historicos para inspeccionar la correccion estimada, siempre que el formato coincida con el esperado.

## Benchmarks y rendimiento

Los resultados publicados son comprobaciones tempranas; la evaluacion completa estara en un articulo en preparacion.

| Conjunto de evaluacion | Metrica | Este modelo (LoRA) | Chronos-3 mini sin ajuste |
|---|---|---|---|
| Brotes simulados no vistos en entrenamiento | Perdida cuantil ponderada (menor es mejor) | 0,90 | 2,72 |
| Datos reales (COVID-19 hospitalizaciones en Alemania y Ebola en RDC), 10 comparaciones de nowcast | Mejor que random walk simple | Peor en 9 de 10 | No disponible |
| Datos reales (mismos conjuntos), 10 comparaciones de pronostico | Mejor que random walk simple | Peor en 5 de 10 | No disponible |

Advertencia del autor: los datos reales se usaron durante el desarrollo, por lo que no constituyen un conjunto de prueba independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explicitamente; al ser un adaptador sobre un modelo "mini" orientado a series temporales, es significativamente menor que la de un LLM de miles de millones de parametros, pero no se publica una cifra de parametros del modelo base.
- GPU recomendadas: no disponible en la informacion. El flujo de uso previsto ejecuta en CPU por defecto; CUDA o MPS se habilitan sotto mediante `device` o `DEVICE`.
- Cabe en GPU de consumo: no disponible; el ejemplo de la model card se ejecuta en CPU sin GPU.
- Opciones de despliegue: paquete auxiliar `nowcastfoundation` (via `uv`, instalado desde GitHub) junto con `chronos-forecasting==3.0.0`, `peft>=0.17` y `torch>=2.7`; tambien Hugging Face Inference Endpoints mediante el `handler.py` incluido (no probado en endpoint segun el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `seabbs/chronos-3-mini-nowcast` | LoRA sobre Chronos-3 mini | No disponible | Perdida cuantil 0,90 en simulado no visto | Apache-2.0 (codigo MIT) | Hugging Face |
| `amazon/chronos-3-mini` (sin ajuste) | Modelo base de series temporales | No disponible | Perdida cuantil 2,72 en el mismo conjunto simulado | Apache-2.0 | Hugging Face |
| Random walk simple (nowcast) | Metodo estadistico naive | N/A | Mejor que este modelo en 9 de 10 comparaciones de nowcast con datos reales | N/A | Implementacion trivial |
| Otros modelos fundacionales de series temporales | No disponibles en la informacion | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con brotes simulados; los patrones de notificacion reales pueden diferir de cualquier cosa que genere el simulador.
- En datos reales (hospitalizaciones COVID-19 en Alemania y Ebola en RDC) rinde peor que un random walk simple en 9 de 10 comparaciones de nowcast y 5 de 10 de pronostico. Ademas, esos datos se usaron durante el desarrollo, por lo que no son un test independiente.
- Usar PEFT de forma aislada descarta los sesgos de atencion almacenados en el adaptador y produce pronosticos incorrectos con solo un aviso; es obligatorio usar el paquete `nowcastfoundation`.
- Los pronosticos mas alla del horizonte entrenado y las entradas fuera del formato esperado (triangulo de notificacion) quedan fuera del alcance.
- El objetivo de salida es el recuento reportado al 98 % del retardo de notificacion; interpretaciones distintas del recuento final (por ejemplo, estimaciones retrospectivas revisadas) pueden no corresponderse con las salidas.
- No es sustituto del juicio epidemiologico en decisiones de salud publica.
- Evaluacion completa aun no publicada; resultados preliminares.
- Licencia Apache-2.0 permisiva para uso comercial, pero la naturaleza de investigacion del modelo y su rendimiento en datos reales desaconsejan su uso en produccion sin validacion local.
- No se ha probado en un endpoint de Hugging Face segun el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seabbs/chronos-3-mini-nowcast
- Modelo base: https://huggingface.co/amazon/chronos-3-mini
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/seabbs/chronos-3-nowcast
- Video de demostracion: https://samabbott.co.uk/bdbv-hub-modelling/demo/
- Repositorio de codigo (MIT): https://github.com/seabbs/bdbv-hub-modelling
- Paquete `nowcastfoundation`: https://github.com/seabbs/bdbv-hub-modelling#subdirectory=packages/nowcastfoundation
- Metodologia: https://samabbott.co.uk/bdbv-hub-modelling/methods/finetuned-chronos/
- Borrador del articulo: https://samabbott.co.uk/bdbv-hub-modelling/paper/
- Dataset de entrenamiento: seabbs/simulated-outbreak-reporting (en Hugging Face)
- Software (Zenodo): https://doi.org/10.5281/zenodo.23942616

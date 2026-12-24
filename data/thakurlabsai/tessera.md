# ThakurLabsAI/TESSERA

## Resumen

TESSERA (Adaptive Non-Gradient Symbolic Event Models) es una familia experimental de modelos simbolicos adaptativos sin gradientes desarrollada por Usama Thakur en ThakurLabsAI. No es un transformer ni un modelo de lenguaje neural: su nucleo simbolico BioUM02 mantiene estructuras acotadas de atomos y contextos complejos, contadores, retroalimentacion y estado de ciclo de vida tipo energia, y aprende de forma online evento a evento sin optimizacion por descenso de gradiente. La familia se define para modelar flujos de eventos estructurados y se distribuye en tres componentes con vocabularios y estados separados: TESSERA-Log (logs de software: HDFS, BGL, Spark), TESSERA-Agent (trazas de ejecucion de agentes de IA, con monitorizacion experimental) y TESSERA-Everyday (flujos de eventos personales y ambientales, con ajuste local por usuario).

La tarea principal declarada es la prediccion causal del siguiente evento semantico en un flujo estructurado. En la evaluacion v1.2 de TESSERA-Log, el modelo procesa 31.874.118 eventos de LogHub-2.0 con 6.374.825 eventos reservados para test, y se compara frente a referencias simbolicas (Static-VOM, PPM-C-style) y neuronales (GRU online, Transformer online). Los resultados muestran un comportamiento competitivo en HDFS y BGL y una desventaja clara en Spark, con la advertencia explicita del autor de que las referencias neuronales usan actualizaciones por lotes con retraso (batch 512) mientras TESSERA actualiza evento a evento, por lo que las comparativas no estan igualadas en cadencia.

El proyecto es relevante ahora por su propuesta de computacion adaptativa simbolica, aprendizaje online y ajuste local sin checkpoint universal, en un momento de interes creciente por la monitorizacion de agentes de IA y el analisis de flujos de eventos. El repositorio esta publicado con licencia Apache 2.0, pero el propio autor lo califica de artefactos de investigacion, no de sistemas certificados para monitorizacion o seguridad en produccion, y el estado del candidato TESSERA-Log v0.1.2 tiene la revision de licencia aun abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Simbolica adaptativa no-gradient (nucleo BioUM02): estructuras acotadas de atomos y contextos complejos, contadores, retroalimentacion, recencia/decaimiento y estado tipo energia |
| Parametros totales | No disponible (no se declaran parametros; el repositorio ocupa 0.0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (estructuras de contexto acotadas, sin ventana declarada) |
| Tipos de cuantizacion | No disponible (no hay pesos neurales que cuantizar) |
| Idiomas soportados | No disponible (el modelo no opera sobre texto libre, sino sobre IDs de eventos) |
| Licencia | Apache 2.0 (revision de licencia abierta segun el autor para TESSERA-Log v0.1.2) |
| Formato de pesos | Checkpoints propios del autor (`BioUM02`/TESSERA) y paquetes Python de inferencia (`src/tessera`, `src/tessera_agent`, `src/tessera_everyday`); no se declara safetensors ni GGUF |

Componentes y versiones declaradas:

| Componente | Dominio | Tarea principal | Estado |
|---|---|---|---|
| TESSERA-Log | Logs de software (HDFS, BGL, Spark) | Prediccion causal del siguiente evento semantico | v0.1.2 research-preview, revision de licencia abierta |
| TESSERA-Agent | Trazas de ejecucion de agentes de IA | Modelado de secuencias de eventos y monitorizacion experimental de ejecucion | v0.3 research checkpoint; evaluacion offline de monitorizacion v0.4 |
| TESSERA-Everyday | Flujos de eventos personales/ambientales | Modelado del siguiente evento con ajuste local y transferencia entre hogares | v0.3.0 runtime local; evaluacion CASAS v0.2 |

## Arquitectura y entrenamiento

TESSERA no usa un transformer ni un modelo de lenguaje neural. El nucleo BioUM02 mantiene un conjunto acotado de atomos y de contextos complejos, con contadores de ocurrencia, retroalimentacion, recencia y decaimiento, y un estado de tipo energia que regula su ciclo de vida. La configuracion Full habilita composicion y retroalimentacion, y la ablacion v1.2 reporta que Full mejora a Primary en configuraciones igualadas, con el mayor efecto estimado puntual en Spark. El aprendizaje es online y no se realiza por gradientes: el modelo se actualiza conforme recibe eventos.

La entrada al modelo es siempre un ID de evento semantico producido por el adaptador del dominio correspondiente. El adaptador incluido mapea plantillas exactas de entrenamiento y puede incrustar una plantilla no vista ya parseada mediante una revision fijada de MiniLM. El parseo de lineas de log en bruto es un paso separado y no se aceptan lineas arbitrarias sin un parser compatible. En la ejecucion de investigacion v1.2 sobre TESSERA-Log, los centroides semanticos y el parser se ajustaron solo con datos de entrenamiento y los eventos de test se puntuaron antes de las actualizaciones online; los checkpoints seleccionados usan semilla 137, mientras que las referencias neuronales usan tres semillas. No se dispone de informacion sobre volumen de entrenamiento en tokens, composicion del dataset ni el uso de RLHF o DPO, que no aplican a esta familia.

## Capacidades

- Prediccion causal del siguiente evento semantico en flujos de eventos estructurados (logs HDFS, BGL y Spark en TESSERA-Log).
- Aprendizaje online evento a evento, sin necesidad de reentrenamiento por lotes.
- Composicion y retroalimentacion de contextos en la configuracion Full del nucleo BioUM02.
- Adaptacion local por usuario en TESSERA-Everyday: el runtime se ajusta a los flujos del usuario y no se distribuye un checkpoint universal de hogar.
- Monitorizacion experimental de ejecucion de agentes de IA en TESSERA-Agent, con evaluacion offline en la version 0.4.
- Aprendizaje por transferencia entre hogares como linea de investigacion (evaluacion CASAS v0.2).
- No soporta generacion de texto libre ni de codigo, ni tool calling, ni vision, ni audio.

## Casos de uso

- Monitorizacion de logs de infraestructura: usar TESSERA-Log con el adaptador HDFS para puntuar en linea la probabilidad del siguiente evento semantico y detectar desviaciones del flujo esperado en pipelines de fiabilidad de software, siempre como componente de investigacion.
- Analisis de trazas de agentes de IA: TESSERA-Agent modela secuencias de eventos de ejecucion de agentes y soporta evaluacion offline de monitorizacion, util para estudiar cuando una traza se aparta de un patron normal o previsto.
- Investigacion sobre aprendizaje online: la actualizacion evento a evento (con `model.observe` y `model.step`) permite estudiar adaptacion continua en flujos no estacionarios, por ejemplo cambios de distribucion en cargas de trabajo Spark.
- Evaluacion prequencial causal: la API `model.step(actual_event_id)` esta pensada para protocolos de evaluacion en los que cada evento se predice antes de observarlo, util en articulos y replicaciones de resultados.
- Analisis de registros de clusters (BGL y Spark): comparar el coste de prediccion del nucleo simbolico frente a referencias PPM-C y VOM en corpus de LogHub-2.0 con los manifiestos y metricas provistos en `evaluation/`.
- Investigacion en inteligencia ambiental: TESSERA-Everyday se ajusta localmente a flujos de eventos personales o de sensores del hogar y permite estudiar la transferencia entre hogares sobre CASAS, sin enviar datos a un modelo centralizado.
- Personalizacion local con persistencia minima: el runtime de Everyday declara persistencia de datos unicamente locales ("data-only persistence"), lo que facilita experimentos con datos sensibles sin depender de un modelo preentrenado compartido.

## Benchmarks y rendimiento

Resultados de la ejecucion v1.2 de TESSERA-Log sobre LogHub-2.0 (31.874.118 eventos procesados, 6.374.825 reservados). Metrica: NLL online en nats por evento, menor es mejor.

| Corpus | TESSERA-Log Full | Static-VOM | PPM-C-style | GRU online* | Transformer online* |
|---|---:|---:|---:|---:|---:|
| HDFS | 0.45581 | 0.44895 | 0.60340 | 0.44124 | 0.44037 |
| BGL | 0.33076 | 0.31354 | 0.41676 | 0.32685 | 0.33235 |
| Spark | 0.40483 | 0.36213 | 0.34753 | 0.25551 | 0.26349 |

*Las referencias neuronales usan actualizaciones online por lotes con retraso (batch 512), mientras que TESSERA-Log y las referencias simbolicas actualizan evento a evento; no son comparaciones igualadas en cadencia. Los checkpoints de TESSERA-Log usan semilla 137 y las referencias neuronales tres semillas. Las metricas completas, manifiestos y notas de protocolo estan en `evaluation/`.

Lectura de los resultados: TESSERA-Log Full queda por detras de Static-VOM en HDFS, BGL y Spark, por delante de PPM-C-style en HDFS y BGL, y muy por detras de GRU y Transformer online en Spark (0.40483 frente a 0.25551). No se han publicado resultados de benchmarks para TESSERA-Agent ni para TESSERA-Everyday en la informacion disponible, salvo la referencia a evaluaciones CASAS v0.2 y la evaluacion offline de monitorizacion v0.4, sin cifras proporcionadas.

## Requisitos de hardware

- VRAM estimada: no disponible. El sistema es simbolico y no distribuye pesos tensoriales que requieran GPU; el repositorio ocupa 0.0 GB y la inferencia se realiza en Python (`pip install -e .`) con el nucleo BioUM02 y adaptadores.
- GPU recomendadas: no disponibles ni declaradas. El autor no presenta requisitos de GPU para ningun componente.
- Compatibilidad con GPU de consumo: no se documenta soporte ni requisito de CUDA; no hay evidencia de despliegue en RTX 4090 ni en tarjetas similares.
- Opciones de despliegue: paquetes Python de inferencia por componente (`src/tessera`, `src/tessera_agent`, `src/tessera_everyday`) y runtime local para TESSERA-Everyday. No se declara integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor procesa 31.874.118 eventos en la ejecucion investigadora, pero no publica cifras de latencia por evento ni eventos por segundo.
- Despliegue en ARM y eficiencia energetica: el autor indica explicitamente que las pruebas actuales no establecen despliegue en ARM ni superioridad en eficiencia energetica.

## Comparativa con modelos similares

La comparativa con otros sistemas de prediccion de eventos en logs procede de las propias referencias del autor en la ejecucion v1.2 (NLL online, nats/evento):

| Sistema | Tipo | HDFS | BGL | Spark | Licencia / disponibilidad |
|---|---:|---:|---:|---:|---|
| TESSERA-Log Full | Simbolico adaptativo, actualizacion por evento | 0.45581 | 0.33076 | 0.40483 | Apache 2.0; repo publico en HF, revision de licencia abierta para v0.1.2 |
| Static-VOM | Simbolico | 0.44895 | 0.31354 | 0.36213 | No disponible |
| PPM-C-style | Simbolico | 0.60340 | 0.41676 | 0.34753 | No disponible |
| GRU online | Red neuronal recurrente, batch 512 con retraso | 0.44124 | 0.32685 | 0.25551 | No disponible |
| Transformer online | Red neuronal transformer, batch 512 con retraso | 0.44037 | 0.33235 | 0.26349 | No disponible |

Nota: las filas de referencia no son modelos del mismo formato ni despliegues publicados por el autor, y las neuronas no siguen la misma cadencia de actualizacion; la tabla sirve como contexto de evaluacion, no como ranking definitivo.

## Limitaciones y advertencias

- Estado experimental: el autor declara que son artefactos de investigacion, no sistemas certificados para monitorizacion o seguridad en produccion. TESSERA-Log v0.1.2 es un candidato research-preview con la revision de licencia aun abierta.
- No es un modelo de lenguaje: no realiza generacion general de texto ni de codigo, no tiene tool calling, ni multimodalidad, ni soporte de agentes conversacionales.
- No se ha establecido analisis de causa raiz validado, correccion automatica de errores, deteccion de anomalias lista para produccion ni superioridad general sobre Transformers, GRU, VOM o PPM.
- No hay evidencia de transferencia a corpus de logs no vistos, ni de despliegue en ARM, ni de eficiencia energetica superior.
- Las comparativas frente a referencias neuronales no estan igualadas en cadencia (TESSERA actualiza evento a evento; las neuronas, por lotes de 512 con retraso).
- Los IDs de evento no son intercambiables entre TESSERA-Log, TESSERA-Agent y TESSERA-Everyday; cada componente exige su propio adaptador, vocabulario y estado local.
- El adaptador incluido solo mapea plantillas exactas de entrenamiento; las plantillas no vistas requieren incrustacion con la revision fijada de MiniLM, y el parseo de lineas de log en bruto es un paso externo obligatorio.
- TESSERA-Everyday no distribuye un checkpoint universal de hogar: cada usuario debe ajustar el modelo localmente sobre sus propios flujos.
- No hay informacion publicada sobre sesgos, tasas de alucinacion, idiomas ni restricciones adicionales de uso comercial distintas de la licencia Apache 2.0; ante un repo de 0.0 GB y 0 descargas, la practica de replicacion es limitada.
- El estado de los checkpoints (v0.3 research, v0.4 offline) no equivale a una version estable para inferencia en entornos criticos.

## Enlaces

- Hugging Face: https://huggingface.co/ThakurLabsAI/TESSERA
- README de TESSERA-Agent: `tessera-agent/README.md` (en el repositorio de Hugging Face)
- README de TESSERA-Everyday: `tessera-everyday/README.md` (en el repositorio de Hugging Face)
- Directorio de evaluacion y manifiestos: `evaluation/` (en el repositorio de Hugging Face)
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.

# VikasGupta700/voice-agent-intent-router

## Resumen

Voice Agent Intent & Cost Router es un clasificador de texto de 5 clases publicado por VikasGupta700 en Hugging Face. Su funcion es enrutar cada turno de conversacion de un agente de voz (entornos CPaaS) hacia uno de cuatro destinos de ejecucion: IVR determinista, SLM rapido, LLM de frontera o transferencia a agente humano. El problema que aborda es el coste de enviar todos los turnos a un LLM de frontera, cuando una parte de ellos puede resolverse con logica determinista o modelos pequenos.

El modelo se presenta como un router de "sub-milisegundo": la model card declara una latencia media de 0,060 ms y un P95 de 0,089 ms, con una reduccion de coste simulada del 74,22 % frente a enviar todo el trafico a un LLM de frontera. Se distribuye con licencia MIT y esta etiquetado como `text-classification` en el pipeline de Hugging Face, con soporte unicamente para ingles.

Es relevante para equipos que construyen agentes de voz en produccion y necesitan una capa de decision barata y de baja latencia antes de invocar modelos generativos. El repositorio tiene un tamano declarado de 0,0 GB y 34 descargas en el momento de la consulta, lo que sugiere un artefacto ligero, probablemente basado en reglas o en un clasificador clasico serializado, aunque la model card no especifica la arquitectura interna.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (la model card no describe la arquitectura interna; se etiqueta como `text-classification` y depende de `numpy` y `fastapi`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara como MoE) |
| Longitud de contexto | no disponible (opera sobre turnos individuales de voz transcritos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | no disponible (tamano del repo declarado: 0,0 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del modelo. La model card lo describe como un router de intencion y coste de 5 clases para agentes de voz en tiempo real, con dependencias declaradas de `numpy` y `fastapi`, lo que apunta a un componente de inferencia ligero integrado en un servicio HTTP. No se especifica si se trata de un transformer, un modelo lineal, un conjunto de reglas o un clasificador clasico serializado.

Tampoco se documentan el volumen de datos de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO. La evaluacion publicada se realizo mediante validacion cruzada de 5 pliegues sobre 250 enunciados de voz, usando el dataset `VikasGupta700/voice-agent-intent-eval`. La model card advierte que el resultado de precision y F1 macro del 100,0 % corresponde a un "template benchmark", es decir, un conjunto de plantillas, por lo que no debe interpretarse como rendimiento sobre trafico real de produccion.

## Capacidades

- Clasificacion de intencion en 5 clases sobre transcripciones de turnos de voz.
- Enrutamiento por coste: decision entre IVR determinista, SLM rapido, LLM de frontera y transferencia a agente humano.
- Inferencia de latencia muy baja: 0,060 ms de media y 0,089 ms en P95 segun la model card.
- Integracion como servicio: el autor publica un repositorio en GitHub con una API FastAPI.
- Soporte exclusivo de ingles.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo thinking.

## Casos de uso

- Enrutamiento de turnos en un agente de voz CPaaS: cada transcripcion entrante se clasifica y se deriva al destino adecuado, evitando invocar un LLM de frontera para consultas que puede resolver un IVR determinista.
- Reduccion de coste en atencion telefonica automatizada: la model card estima una reduccion del 74,22 % frente a un esquema "todo a frontera", al reservar los LLM grandes solo para turnos complejos.
- Escalado a agente humano: la clase de transferencia permite detectar turnos que requieren intervencion humana y derivarlos sin pasar por un modelo generativo.
- Prefiltro en pipelines de voz en tiempo real: con latencias por debajo del milisegundo, el router puede colocarse delante de cualquier SLM o LLM sin anadir latencia perceptible al turno.
- Despliegue como microservicio: el repositorio GitHub incluye una API FastAPI, lo que facilita exponer el clasificador como endpoint interno en una arquitectura de agentes de voz.
- Evaluacion y benchmarking interno: el dataset `voice-agent-intent-eval` y el esquema de validacion cruzada de 5 pliegues sirven como base para comparar variantes del router antes de desplegarlas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy / Macro F1 (5-fold CV, 250 enunciados) | 100,0 % / 1,000 (template benchmark) |
| Latencia media | 0,060 ms |
| Latencia P95 | 0,089 ms |
| Reduccion de coste simulada vs. todo a frontera | 74,22 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El 100 % de accuracy corresponde a un benchmark de plantillas, segun advierte el propio autor, y no a trafico real.

## Requisitos de hardware

- VRAM estimada: no disponible; el repo ocupa 0,0 GB y las dependencias declaradas son `numpy` y `fastapi`, lo que sugiere ejecucion en CPU sin GPU dedicada.
- GPU recomendadas: no se requiere GPU segun la informacion disponible.
- Cabida en GPU de consumo: irrelevante para este componente; esta pensado para CPU.
- Opciones de despliegue: API FastAPI publicada en el repositorio GitHub del autor; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencia declarada de 0,060 ms de media y 0,089 ms en P95; el throughput no esta disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Voice Agent Intent & Cost Router | Clasificador de intencion / router | no disponible | no disponible | en | MIT | Hugging Face + GitHub |
| DeepL AI Platform | Plataforma de traduccion y voz | no disponible | no disponible | multiidioma | comercial | API comercial |

No se dispone de informacion sobre otros routers de intencion comparables en la busqueda realizada. La comparacion con DeepL AI Platform es solo orientativa de categoria (procesamiento de voz y lenguaje), no de tarea ni de rendimiento.

## Limitaciones y advertencias

- El resultado del 100 % de accuracy procede de un benchmark de plantillas (250 enunciados), no de trafico real; el rendimiento en produccion puede ser sustancialmente inferior.
- Solo soporta ingles; no hay evidencia de comportamiento en otros idiomas.
- No se documenta la arquitectura ni el proceso de entrenamiento, lo que dificulta auditar sesgos o robustez.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificacion erronea: un turno mal enrutado puede degradar la experiencia del usuario o incrementar el coste.
- No se especifican sesgos conocidos; al no publicarse datos de entrenamiento, no es posible evaluarlos.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El modelo tiene 34 descargas y 0 likes en el momento de la consulta; es un artefacto con poca validacion externa.
- La reduccion de coste del 74,22 % es una simulacion del autor, no una medicion en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/VikasGupta700/voice-agent-intent-router
- Dataset de evaluacion: https://huggingface.co/datasets/VikasGupta700/voice-agent-intent-eval
- Repositorio GitHub: https://github.com/VikasGupta-700/voice-agent-intent-router
- DeepL AI Platform (referencia de categoria): https://www.deepl.com/en

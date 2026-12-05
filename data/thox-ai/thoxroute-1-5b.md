# Thox-ai/ThoxRoute-1.5B

## Resumen

ThoxRoute-1.5B es un adaptador LoRA de rango 16 desarrollado por Thox-ai sobre el modelo base Qwen/Qwen2.5-1.5B-Instruct. Su funcion no es generar respuestas finales, sino clasificar peticiones (intencion y preferencia del usuario) para que la pila de enrutamiento de THOX (ThoxOS y MeshStack) decida a que modelo o herramienta derivar cada solicitud. Es, por tanto, un componente de orquestacion dentro de un sistema multi-modelo, no un asistente conversacional de proposito general.

El adaptador se distribuye en formato safetensors mediante PEFT, con un peso de aproximadamente 73,9 MB (unos 74 millones de parametros adicionales sobre los 1.500 millones del modelo base). El repositorio incluye ademas ficheros de taxonomia de rutas (`taxonomy/routes.json`), scripts de evaluacion (`eval.py`, `ood_probe.py`), un conversor a GGUF (`to_gguf.py`) y el script de entrenamiento (`train.py`). Existe una version fusionada y cuantizada en el repositorio Thox-ai/ThoxRoute-1.5B-GGUF para su uso con llama.cpp y Ollama.

La relevancia del modelo reside en su enfoque "local-first": al ser un adaptador pequeno sobre un modelo de 1,5B, puede ejecutarse en dispositivos de borde o en local dentro de la arquitectura THOX, permitiendo enrutar peticiones sin depender de un servicio en la nube. La licencia Apache-2.0 y la disponibilidad publica lo hacen integrable en productos comerciales, aunque el autor advierte explicitamente que no esta alineado en seguridad para exposicion publica directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA de rango 16 |
| Parametros totales | 1,5B (modelo base) + ~74M en el adaptador LoRA |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-1.5B-Instruct; no especificada en la model card) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repositorio ThoxRoute-1.5B-GGUF; otros tipos no disponibles |
| Idiomas soportados | en (ingles; el autor indica que el entrenamiento es mayoritariamente en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA (rango 16) del modelo Qwen2.5-1.5B-Instruct, que emplea una arquitectura transformer decoder-only con atencion causal estandar. El adaptador no modifica la arquitectura del modelo base; anade matrices de bajo rango en las capas del transformer para especializar el comportamiento hacia la clasificacion de intenciones y preferencias. El repositorio incluye el fichero `adapter_config.json` con la configuracion exacta del adaptador y `configs/train.yaml` con los hiperparametros de entrenamiento, aunque la model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset.

La model card indica que el corpus y el procedimiento "se describen en esta tarjeta tal como se publicaron en el lanzamiento", pero no proporciona cifras concretas de tokens, mezcla de datos ni si hubo RLHF o DPO. Tampoco se publica un resultado de evaluacion GATE49 de THOX para este modelo. La innovacion principal no es arquitectonica sino de proposito: el adaptador actua como clasificador de rutas dentro de un sistema de orquestacion, con una taxonomia de rutas definida en `taxonomy/routes.json` y pruebas de deteccion fuera de distribucion (OOD) incluidas en `eval/ood_report.txt` y `eval/ood_v2_report.txt`.

## Capacidades

- Clasificacion de intencion y preferencia del usuario para enrutamiento a modelos o herramientas.
- Enrutamiento dentro de la pila THOX (ThoxOS, MeshStack) como componente de orquestacion.
- Deteccion de peticiones fuera de distribucion mediante los probes OOD incluidos en el repositorio.
- Generacion de texto basica heredada del modelo base Qwen2.5-1.5B-Instruct (aunque el autor insiste en que no es un asistente general).
- Soporte de plantilla de chat con formato ChatML (`<|im_start|>` / `<|im_end|>`).
- Capacidades multilingues limitadas: entrenado principalmente en ingles, con calidad inferior en otros idiomas segun el propio autor.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Enrutamiento de peticiones en un sistema multi-modelo: el adaptador clasifica cada solicitud entrante y la deriva al modelo especializado adecuado (por ejemplo, codigo, matematicas o conversacion general) dentro de la pila THOX, reduciendo el coste de invocar siempre el modelo mas grande.
- Despliegue en dispositivos de borde: al ser un adaptador de ~74 MB sobre un modelo de 1,5B, puede ejecutarse en hardware modesto (incluida la build GGUF Q4_K_M) para decidir localmente si una peticion requiere un modelo remoto o puede resolverse en el dispositivo.
- Clasificacion de intenciones en asistentes locales: integrado en un asistente de escritorio o movil, decide si la consulta es una pregunta factual, una tarea de codigo o una peticion de herramienta, antes de invocar el componente correspondiente.
- Filtrado y preprocesado en pipelines de agentes: en un flujo multi-paso, el router decide que sub-agente o herramienta debe ejecutar el siguiente paso, actuando como capa de despacho ligera.
- Enrutamiento de preferencias de usuario: si el usuario ha configurado preferencias (por ejemplo, respuestas concisas frente a detalladas, o un modelo concreto para ciertos temas), el adaptador clasifica la peticion segun esas preferencias antes de derivar.
- Prototipado de arquitecturas de orquestacion: los ficheros de taxonomia, scripts de evaluacion y probes OOD incluidos permiten a investigadores reproducir y extender el esquema de enrutamiento en sus propios sistemas.
- Control de acceso a herramientas en entornos con guardrails: al clasificar la intencion antes de invocar una herramienta sensible, sirve como primera capa de decision, siempre con verificacion humana para acciones criticas segun las propias advertencias del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente: "No THOX GATE49 result is published for this model". El repositorio incluye informes de evaluacion propios (`eval/eval_report.txt`, `eval/ood_report.txt`, `eval/ood_v2_report.txt`) y un fichero de desacuerdos OOD (`eval/ood_disagreements.jsonl`), pero sus cifras no se detallan en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA requiere cargar el modelo base Qwen2.5-1.5B-Instruct (aproximadamente 3 GB en fp16, ~1 GB en cuantizacion de 4 bits) mas el adaptador (~74 MB). La build GGUF Q4_K_M del repositorio ThoxRoute-1.5B-GGUF reduce el requisito a alrededor de 1 GB.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM para fp16 (RTX 3060, RTX 4060, etc.); para cuantizacion Q4_K_M basta con 2 GB. En entornos de servidor, A100 o H100 no son necesarias para este tamano, pero pueden usarse para lotes grandes.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer moderna e incluso en CPU mediante llama.cpp.
- Opciones de despliegue: Transformers + PEFT (ruta oficial documentada), llama.cpp y Ollama mediante la build GGUF, y cualquier framework compatible con LoRA/PEFT (vLLM y TGI no se mencionan en la model card, aunque tecnicamente podrian soportar el modelo base con el adaptador).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxRoute-1.5B | 1,5B + LoRA r16 | no disponible | Enrutamiento de intencion/preferencia | Apache-2.0 | Publico (HF) |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | 32.768 tokens (segun Qwen) | Asistente general | Apache-2.0 | Publico (HF) |
| Modelos de enrutamiento comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros modelos de enrutamiento especializados directamente comparables en la documentacion proporcionada. La comparacion mas directa es con su propio modelo base, Qwen2.5-1.5B-Instruct, del que hereda arquitectura, tokenizador y capacidades generales, y al que anade la especializacion en clasificacion de rutas.

## Limitaciones y advertencias

- Es un enrutador, no un respondedor: la calidad de la respuesta final depende del modelo al que se derive la peticion.
- Los modelos pequenos cometen errores; el autor recomienda verificar las decisiones de enrutamiento que controlan acciones sensibles.
- El comportamiento y los sesgos reflejan los datos de entrenamiento, mayoritariamente en ingles; la calidad en otros idiomas es inferior.
- No esta alineado en seguridad para exposicion publica directa; debe desplegarse detras de los guardrails de THOX en cualquier ruta publica.
- Fuera de alcance: decisiones medicas, legales, financieras, de seguridad critica o de alto riesgo sin revision humana; control no supervisado de dispositivos fisicos sin paso de confirmacion.
- No se publican resultados de benchmarks ni de la evaluacion GATE49 de THOX, lo que limita la verificacion independiente de su rendimiento.
- La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset, lo que dificulta evaluar la cobertura de la taxonomia de rutas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero la licencia y el NOTICE del modelo base se mantienen y deben conservarse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxRoute-1.5B
- Build GGUF: https://huggingface.co/Thox-ai/ThoxRoute-1.5B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catalogo de modelos THOX: https://www.thox.ai/models
- Sitio de THOX: https://www.thox.ai

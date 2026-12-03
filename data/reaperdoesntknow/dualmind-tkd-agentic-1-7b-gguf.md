# reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF

## Resumen

DualMind-TKD-Agentic-1.7B-GGUF es un modelo de lenguaje de 1.720.574.976 parametros (aproximadamente 1,7 mil millones) publicado por el usuario reaperdoesntknow en Hugging Face. Se distribuye exclusivamente en formato GGUF, lo que indica que esta pensado para inferencia local mediante llama.cpp y herramientas compatibles, no para entrenamiento ni para despliegue en frameworks de servidor de alto rendimiento. El modelo se presenta con la etiqueta "agentic" y "conversational", lo que sugiere un ajuste fino orientado a dialogos multi-turno y a tareas de agente, aunque la model card no documenta el proceso de entrenamiento ni los datos utilizados.

La unica informacion tecnica verificable procede de los metadatos del repositorio: el tag `qwen3` apunta a que la arquitectura base es la familia Qwen3, y el tag `unsloth` indica que el ajuste fino y la conversion a GGUF se realizaron con la libreria Unsloth. El nombre "DualMind-TKD" no se explica en la documentacion disponible; no hay referencia a que significa TKD ni en que consiste el componente "DualMind". No se publican resultados de benchmarks, idiomas soportados, licencia ni detalles del dataset de entrenamiento.

El modelo resulta relevante por su tamano reducido (1,7B) y su empaquetado GGUF, que lo hacen candidato a ejecucion en hardware de consumo, pero la ausencia de documentacion tecnica, de licencia explicita y de evaluaciones publicadas limita seriamente su uso en produccion. Con 2896 descargas y un solo "like" en el momento de la consulta, se trata de un modelo de nicho, probablemente un experimento personal o un ajuste comunitario, no un lanzamiento corporativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3, segun tag del repositorio); detalles no disponibles |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (unico formato publicado) |

## Arquitectura y entrenamiento

La informacion disponible no permite reconstruir la arquitectura con detalle. El tag `qwen3` del repositorio sugiere que el modelo parte de un checkpoint de la familia Qwen3, que emplea transformers decoder-only con atencion por grupos (GQA) y, en algunas variantes, modulos de atencion lineal; sin embargo, no se confirma cual de las variantes Qwen3 se uso como base ni si se modifico la arquitectura. El tag `unsloth` indica que el ajuste fino se realizo con Unsloth, una libreria de entrenamiento optimizada en memoria, y que la conversion a GGUF se genero con el mismo ecosistema.

No se documenta el numero de tokens de entrenamiento, la composicion del dataset, si hubo RLHF, DPO u otra etapa de alineamiento, ni que significa "TKD" o "DualMind" en el nombre del modelo. Tampoco se especifica si se aplicaron tecnicas de decodificacion especulativa, atencion lineal u otras innovaciones. Toda esta seccion queda, por tanto, sin datos verificables.

## Capacidades

- Generacion de texto conversacional: el tag `conversational` y el nombre "Agentic" indican un ajuste orientado a dialogo, aunque no se documenta su calidad.
- Uso previsto como agente: el sufijo "Agentic" sugiere entrenamiento para tareas multi-paso, pero no se detalla el formato de tool calling ni si soporta function calling estructurado.
- Compatibilidad con llama.cpp: la model card proporciona comandos `llama-cli` y `llama-mtmd-cli` con la bandera `--jinja`, lo que implica soporte de plantillas de chat Jinja en llama.cpp.
- Posible soporte multimodal: la mencion a `llama-mtmd-cli` en la model card es generica (aparece como ejemplo estandar de Unsloth) y no confirma que el modelo tenga vision; no hay evidencia de capacidades multimodales.
- Capacidades multilingues: no disponibles.
- Modo "thinking" o razonamiento extendido: no disponible.
- Capacidades de codigo, matematicas o vision: no documentadas.

## Casos de uso

- Prototipado local de agentes conversacionales: con 1,7B de parametros y cuantizacion Q4_K_M, el modelo puede ejecutarse en portatiles modestos para probar flujos de agente antes de migrar a modelos mayores; su tamano permite iteraciones rapidas sin coste de API.
- Asistente de chat embebido en aplicaciones de escritorio: el formato GGUF y la integracion con llama.cpp permiten distribuirlo dentro de una aplicacion sin dependencias de red, siempre que se aclare la licencia (actualmente no disponible).
- Generacion de texto offline en entornos sin conectividad: al ser un modelo local, es adecuado para escenarios de privacidad estricta donde los datos no pueden salir del dispositivo, aunque la falta de evaluacion de calidad limita su uso a tareas no criticas.
- Experimentacion academica con ajuste fino de modelos pequenos: sirve como caso de estudio de un pipeline Unsloth + GGUF, util para investigadores que quieran reproducir el flujo de cuantizacion y publicacion.
- Filtrado y clasificacion de texto en lotes: con 1,7B de parametros, el throughput en CPU/GPU de consumo es alto, lo que permite procesar volumenes moderados de texto para tareas simples de etiquetado, siempre que se valide la calidad previamente.
- Base para ajustes finos adicionales orientados a un dominio: al ser un modelo pequeno y con pesos GGUF, puede servir de punto de partida para LoRA sobre la version original en safetensors (no publicada en este repositorio), aunque requeriria localizar el checkpoint base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos, sin overhead de contexto):
  - Q4_K_M: aproximadamente 1,0-1,1 GB.
  - Q6_K: aproximadamente 1,4 GB.
  - Q8_0: aproximadamente 1,8-1,9 GB.
- Con overhead de contexto y cache KV, el consumo real puede situarse entre 1,5 y 3 GB segun la longitud de contexto configurada.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090); tambien es viable en CPU con llama.cpp, aunque con menor throughput.
- Cabe holgadamente en GPU consumer: si, en practicamente todas las GPU dedicadas modernas y en muchas integradas con memoria unificada.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), Ollama (mediante importacion del GGUF), LM Studio y cualquier runtime compatible con GGUF. No se distribuyen pesos safetensors, por lo que vLLM y TGI no son opciones directas sin reconvertir.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| DualMind-TKD-Agentic-1.7B | 1,72B | no disponible | no disponible | GGUF | Hugging Face (reaperdoesntknow) |
| Qwen3-1.7B | 1,7B | no disponible en esta ficha | Apache 2.0 (familia Qwen3) | safetensors, GGUF | Hugging Face (Qwen) |
| Llama 3.2 1B | 1,24B | 128k (version Instruct) | Llama 3.2 Community License | safetensors, GGUF | Hugging Face (Meta) |
| Gemma 3 1B | 1B | 32k | Gemma Terms of Use | safetensors, GGUF | Hugging Face (Google) |

La comparativa se limita a parametros, licencia y formato porque no hay benchmarks publicados para DualMind-TKD. Frente a Qwen3-1.7B, del que probablemente deriva, la diferencia principal es la disponibilidad de pesos solo en GGUF y la ausencia de licencia explicita, lo que complica su adopcion comercial frente a las alternativas con licencias claras.

## Limitaciones y advertencias

- Licencia no disponible: no se puede determinar si el uso comercial esta permitido; esto es un bloqueo para produccion.
- Ausencia total de benchmarks: no hay evidencia de calidad en ninguna tarea (razonamiento, codigo, matematicas, dialogo).
- Documentacion minima: la model card es una plantilla de Unsloth sin informacion sobre datos de entrenamiento, alineamiento o limitaciones conocidas.
- Riesgo de alucinacion: inherente a modelos de 1,7B, especialmente sin evaluacion publicada; no se recomienda para tareas factuales sin verificacion.
- Idiomas no declarados: no se puede asumir un buen rendimiento en castellano ni en otros idiomas distintos del ingles.
- "Agentic" sin especificacion: no se documenta el formato de tool calling ni si el ajuste realmente mejora capacidades de agente; el nombre puede ser marketing.
- Posible confusion con multimodalidad: la model card menciona `llama-mtmd-cli` como ejemplo generico, pero no hay evidencia de vision; conviene verificar antes de asumir capacidades multimodales.
- Un solo "like" y autor sin historial verificable: senal de baja validacion comunitaria; conviene tratar el modelo como experimental.
- Solo GGUF: la ausencia de safetensors en este repositorio impide reentrenamiento directo o despliegue en vLLM/TGI sin localizar el checkpoint original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DualMind-TKD-Agentic-1.7B-GGUF
- Unsloth (libreria usada para el ajuste fino y la conversion): https://github.com/unslothai/unsloth
- llama.cpp (runtime de inferencia GGUF): https://github.com/ggml-org/llama.cpp
- Familia Qwen3 (base probable, segun tag): https://huggingface.co/Qwen

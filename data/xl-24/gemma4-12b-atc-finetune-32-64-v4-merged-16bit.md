# xl-24/gemma4-12b-atc-finetune-32-64-v4-merged-16bit

## Resumen

El modelo `xl-24/gemma4-12b-atc-finetune-32-64-v4-merged-16bit` es un ajuste fino (finetune) del modelo base `unsloth/gemma-4-12b-it`, desarrollado por el usuario xl-24. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta tanto texto como imagenes como entrada y genera texto. El nombre del repositorio sugiere un ajuste orientado a una tarea concreta (el sufijo "atc" y "32-64" apuntan a una configuracion especifica de entrenamiento, probablemente relacionada con atencion al cliente o clasificacion de tickets, aunque la model card no lo detalla).

El modelo cuenta con 11.959.730.224 parametros totales (aproximadamente 12 mil millones) y se distribuye en formato safetensors de 16 bits, con un tamano de repositorio de 24 GB. La arquitectura declarada es `gemma4_unified`, propia de la familia Gemma 4 de Google, e incluye soporte para inferencia mediante text-generation-inference y transformers. El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, lo que indica un flujo de ajuste supervisado (SFT) o posiblemente DPO sobre el modelo instruct base.

La relevancia de este modelo radica en que es un ejemplo de ajuste fino comunitario sobre una base multimodal reciente, con licencia Apache 2.0, lo que permite uso comercial. Sin embargo, la documentacion publicada es minima: no se detallan los datos de entrenamiento, los benchmarks ni las capacidades especificas adquiridas tras el ajuste, por lo que su evaluacion practica requiere pruebas directas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma4_unified (transformer multimodal, familia Gemma 4) |
| Parametros totales | 11.959.730.224 (~12B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en 16 bits; compatible con cuantizacion via Unsloth/GGUF segun herramienta, no confirmado en la card) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (16 bits) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura `gemma4_unified` de la familia Gemma 4, un transformer multimodal que procesa entradas de imagen y texto (pipeline image-text-to-text). El modelo base es `unsloth/gemma-4-12b-it`, la version instruct de 12 mil millones de parametros publicada por Unsloth a partir de Gemma 4. El ajuste fino se realizo con Unsloth y TRL, lo que sugiere un entrenamiento supervisado (SFT) con posible uso de LoRA/QLoRA y posterior fusion (merge) de los adaptadores en los pesos finales, de ahi el sufijo "merged-16bit".

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas especificas del ajuste. La model card unicamente indica que el entrenamiento fue "2x faster" gracias a Unsloth, sin aportar metricas de perdida, evaluacion o detalles del corpus. El sufijo "32-64" en el nombre del repositorio podria referirse a una configuracion de longitud de secuencia o de rango LoRA, pero no se confirma en la documentacion.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base instruct.
- Procesamiento de entradas multimodales image-text-to-text (vision + lenguaje).
- Razonamiento y respuesta a instrucciones propias de un modelo instruct ajustado.
- Soporte de tool calling / function calling: no confirmado en la card (el modelo base Gemma 4 IT suele soportarlo, pero no se documenta aqui).
- Capacidades de agente y razonamiento multi-paso: no documentadas para este ajuste.
- Capacidades multilingues: limitadas al ingles segun la etiqueta `language: en`.
- Capacidades especiales (modo thinking, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada en ingles: el modelo puede gestionar conversaciones multi-turno y, al ser multimodal, procesar capturas de pantalla o imagenes enviadas por el usuario (por ejemplo, recibos o errores) para dar respuestas contextualizadas.
- Clasificacion y enrutado de tickets: el sufijo "atc" sugiere un ajuste orientado a tareas de atencion al cliente; el modelo puede usarse para etiquetar consultas por categoria o urgencia antes de derivarlas a un agente humano.
- Extraccion de informacion de documentos con imagen: al aceptar image-text-to-text, puede procesar formularios, facturas o capturas y devolver campos estructurados en texto.
- Asistente de soporte tecnico con contexto visual: integrado en un chat de helpdesk, puede interpretar capturas de pantalla de errores y proponer pasos de resolucion.
- Generacion de respuestas borrador para agentes humanos: el modelo redacta respuestas en ingles que un operador revisa antes de enviar, reduciendo el tiempo de primera respuesta.
- Prototipado de pipelines multimodales: al estar en safetensors y ser compatible con transformers y TGI, sirve para validar rapidamente flujos de image-text-to-text en entornos de investigacion o demos internas.
- Fine-tuning posterior o destilacion: al tener licencia Apache 2.0, puede usarse como punto de partida para ajustes adicionales en dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en 16 bits: aproximadamente 24 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 32 GB o mas para secuencias largas.
- VRAM estimada con cuantizacion a 8 bits: en torno a 12-14 GB de pesos, viable en GPUs de 16-24 GB.
- VRAM estimada con cuantizacion a 4 bits: en torno a 7-8 GB de pesos, viable en GPUs consumer de 12 GB o superiores (sujeto a soporte de cuantizacion del modelo, no confirmado en la card).
- GPUs recomendadas: A100 40/80 GB, H100, L40S para produccion en 16 bits; RTX 4090 (24 GB) para inferencia en 16 bits con secuencias moderadas o en 8 bits con holgura.
- GPU consumer: cabe en RTX 4090 en 16 bits con contexto limitado; en RTX 3090/4080 (16-24 GB) es recomendable cuantizar a 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y Unsloth para carga y cuantizacion; llama.cpp/Ollama requeririan conversion a GGUF, no confirmada en la card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xl-24/gemma4-12b-atc-finetune-32-64-v4-merged-16bit | ~12B | no disponible | Si (image-text-to-text) | Apache 2.0 | Hugging Face |
| unsloth/gemma-4-12b-it (base) | ~12B | no disponible | Si | Apache 2.0 (segun base) | Hugging Face |
| Gemma 3 12B IT (generacion anterior) | ~12B | 128K (segun documentacion publica de Gemma 3) | Si | Gemma license (uso comercial permitido con restricciones) | Hugging Face |
| Llama 3.2 11B Vision Instruct | ~11B | 128K | Si | Llama 3.2 Community License | Hugging Face |

La comparativa se limita a modelos de tamano y categoria similares; no se dispone de datos de rendimiento de este ajuste para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Documentacion minima: la model card no describe el dataset de ajuste, la tarea objetivo ni las metricas, lo que dificulta evaluar su calidad frente al modelo base.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido incorrecto, especialmente en dominios especializados no cubiertos por el ajuste.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo base puede arrastrar sesgos de sus datos de preentrenamiento.
- Idioma: soporte declarado unicamente en ingles; el rendimiento en castellano no esta garantizado.
- Contexto: longitud de contexto no disponible; no se debe asumir una ventana larga sin verificacion empirica.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar que el modelo base y los datos de ajuste no impongan restricciones adicionales.
- Produccion: al ser un ajuste comunitario con 24 descargas y sin evaluaciones publicadas, se recomienda validacion exhaustiva antes de desplegarlo en entornos criticos.
- Compatibilidad: el pipeline declarado es image-text-to-text; no se confirma soporte de tool calling ni de modo thinking en este ajuste concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xl-24/gemma4-12b-atc-finetune-32-64-v4-merged-16bit
- Modelo base: https://huggingface.co/unsloth/gemma-4-12b-it
- Unsloth (repositorio): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl

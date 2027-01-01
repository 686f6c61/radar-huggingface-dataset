# Xylolabs/Qwen3.5-2B-Uncensored-EXL3-6.0bpw

## Resumen

Xylolabs/Qwen3.5-2B-Uncensored-EXL3-6.0bpw es una version cuantizada a 6 bits del modelo Qwen3.5-2B de Qwen, publicada por el usuario Xylolabs. El artefacto se distribuye en formato EXL3, el formato de cuantizacion de la libreria exllamav3, y esta pensado para su carga directa en ExLlamaV3. El repositorio ocupa 3,0 GB y los metadatos del Hub declaran 1.498.354.496 parametros de pesos completos.

La propuesta del modelo es doble: por un lado ofrece una quant de 6,0 bits por peso (bpw) que reduce el peso del modelo base (2B parametros) para ejecutarlo en GPU de consumo con mayor throughput que un modelo en punto flotante; por otro, la etiqueta "Uncensored" indica que se ha aplicado un procedimiento de desbloqueo de contenido sobre el modelo base, aunque no se documenta en la informacion disponible en que ha consistido ese procedimiento.

Es relevante ahora para desarrolladores que necesitan desplegar generacion de texto y conversacion con un modelo pequeño en hardware modesto usando ExLlamaV3, con licencia Apache 2.0. Advertencia inmediata: el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de Qwen/Qwen3.5-2B) |
| Parametros totales | 1.498.354.496 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3, 6,0 bits por peso (6-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen/Qwen3.5-2B, del que este repositorio es una derivacion cuantizada; en la informacion proporcionada no se detallan el tipo de bloque, la profundidad, el numero de cabezas de atencion ni la ventana de contexto. Los tags de la ficha indican la familia qwen3_5 y el formato de cuantizacion exl3.

El artefacto es una cuantizacion post-entrenamiento a 6,0 bpw: los pesos originales del modelo base se han convertido a formato EXL3, que almacena matrices en safetensors con escalas y metadatos propios de exllamav3. No se documenta en la informacion disponible ningun proceso adicional de fine-tuning sobre el modelo cuantizado, ni datos de entrenamiento (tokens, composicion del dataset, RLHF o DPO). La denominacion "Uncensored" sugiere un ajuste orientado a eliminar rechazos de contenido, pero no se especifica el metodo (abliteration, fine-tuning con dataset sin censura u otro) ni el impacto sobre capacidades.

## Capacidades

- Generacion de texto y modo conversacional, segun los tags text-generation y conversational.
- Compatible con el formato EXL3 y con la libreria exllamav3; las capacidades especificas de tool calling, function calling y agentes no constan en la informacion disponible.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).
- No se documentan capacidades de vision, audio, modo de razonamiento explicito ni etiquetas think.
- No se documentan resultados de evaluacion de seguridad ni de contenido tras el procedimiento de "uncensoring".

## Casos de uso

- **Asistente conversacional local en GPU de consumo**: con 1.498 M de parametros cuantizados a 6,0 bpw, el modelo cabe en tarjetas como RTX 3060 12 GB o superiores y puede servir un asistente multi-turno para uso individual con ExLlamaV3.
- **Prototipado rapido de aplicaciones de chat**: al cargarse con exllamav3 y estar cuantizado, permite iterar sobre prompts y flujos conversacionales sin necesidad de GPU de datacenter.
- **Generacion de texto en lote para investigacion**: util para estudios de generacion controlada en entornos academicos donde se analiza el efecto de quitar censura en modelos pequenos, siempre que se cumpla la licencia Apache 2.0.
- **Base para experimentos de cuantizacion**: comparar el impacto de 6,0 bpw EXL3 frente a otros formatos (GGUF, AWQ, GPTQ) sobre el mismo modelo base Qwen3.5-2B en tareas de generacion.
- **Servicio de chat en aplicaciones embebidas o edge**: el tamano del repositorio (3,0 GB) permite almacenarlo en dispositivos con 8 GB o mas de VRAM para aplicaciones offline.
- **Evaluacion de riesgos de modelos "uncensored"**: como material de partida para red teams que quieran medir con que facilidad se generan contenidos que el modelo base rechazaria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Peso aproximado de los pesos en memoria: los metadatos Hub declaran 1.498.354.496 parametros a 6,0 bpw, lo que supone aproximadamente 1,12 GB de pesos mas overhead de escalas y metadatos EXL3; el repositorio ocupa 3,0 GB en disco.
- GPU recomendadas: no especificadas por el autor. Por tamano, cualquier GPU con 6-8 GB de VRAM o mas deberia poder alojar los pesos; se puede prever holgura en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100.
- Cabe en GPU de consumo con 8 GB de VRAM o mas; no se recomienda en GPUs con menos de 6 GB si se anade la KV cache del contexto.
- Opciones de despliegue: exllamav3 (libreria oficial del formato); convertirmodelos a GGUF, Ollama, vLLM o TGI no esta verificado para este artefacto y requiere reconversion desde el modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-Uncensored-EXL3-6.0bpw | 1.498.354.496 | EXL3 6,0 bpw | no disponible | Apache 2.0 | Gated (requiere aceptar condiciones) |
| Qwen/Qwen3.5-2B (base) | no disponible | no cuantizado (FP/BF16) | no disponible | Apache 2.0 | Publico en Hugging Face |
| Otras cuantizaciones de Qwen3.5-2B (GGUF/AWQ) | no disponibles | GGUF/AWQ | no disponible | Apache 2.0 | No verificadas en esta informacion |

## Limitaciones y advertencias

- El acceso esta restringido (gated): hay que aceptar condiciones en Hugging Face antes de descargar; no es un artefacto de uso inmediato.
- El modelo se presenta como "Uncensored": no hay documentacion del procedimiento aplicado ni evaluaciones de seguridad, por lo que se desaconseja su uso en aplicaciones orientadas al publico sin una capa de moderacion adicional.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados.
- Idiomas soportados no disponibles; no se puede asumir un buen rendimiento multilingue sin evaluacion.
- La cuantizacion a 6,0 bpw introduce perdida respecto al modelo base en punto flotante; se desconoce su magnitud al no haber benchmarks.
- El formato EXL3 solo es consumible por exllamav3; no es compatible directamente con vLLM, TGI, llama.cpp u Ollama sin reconversion.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de evaluacion de contenido "uncensored" puede vulnerar politicas de plataformas o normativa aplicable.
- Repositorio con 0 descargas y 0 likes en la fecha de la informacion: se desconoce si el autor ofrece mantenimiento o soporte.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-Uncensored-EXL3-6.0bpw
- Modelo base referenciado: https://huggingface.co/Qwen/Qwen3.5-2B
- Libreria exllamav3: no disponible en la informacion proporcionada.

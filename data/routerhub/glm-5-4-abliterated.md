# routerhub/GLM-5.4-Abliterated

## Resumen

routerhub/GLM-5.4-Abliterated es un repositorio de configuracion, tokenizer y plantilla de chat para la variante "abliterated" (sin rechazos) de GLM-5.4, el modelo de lenguaje de Z.AI basado en su arquitectura Loop Transformer (`GlmLoopForConditionalGeneration`). Lo publica el usuario routerhub como finetune del modelo base `zai-org/GLM-5.4`.

El aspecto critico de este repositorio es que **no contiene pesos ni adaptadores**: unicamente incluye `config.json`, `generation_config.json`, `tokenizer.json`, `tokenizer_config.json`, `chat_template.jinja` y `processor_config.json`. Los ficheros de configuracion por si solos no alteran el comportamiento de rechazo del modelo; para ejecutar la variante abliterated hace falta el checkpoint correspondiente o un endpoint alojado en la plataforma RouterHub.

Su relevancia es limitada y de nicho: sirve como referencia de formato de prompt y tokenizacion para quien quiera reproducir o consumir la variante sin censura de GLM-5.4, pero no es un modelo descargable y utilizable de forma autonoma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer (`GlmLoopForConditionalGeneration`), segun la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (mencionado en los ajustes de `config.json`) |
| Idiomas soportados | en, zh |
| Licencia | other (GLM-5.4 License, (c) 2026 Z.AI) |
| Formato de pesos | no disponible (el repositorio no contiene pesos; tamano del repo 0.0 GB) |

## Arquitectura y entrenamiento

La model card indica que GLM-5.4 emplea la arquitectura Loop Transformer de Z.AI, implementada en la clase `GlmLoopForConditionalGeneration`. Los ficheros del repositorio provienen de la release de `zai-org/GLM-5.4` en la revision `cd20088dd857fdd2f08cf7a040e7d82a1133e32c`. El repositorio incluye `processor_config.json`, lo que sugiere soporte de preprocesamiento de imagen y video en el modelo base, aunque no se detallan las capacidades multimodales.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF, DPO u otras. Tampoco se documenta el procedimiento de "abliteration" empleado para eliminar los rechazos (tipicamente una modificacion de pesos que suprime direcciones de activacion asociadas a la negativa), ni que capas o parametros se modificaron. El repositorio en si no contiene pesos, por lo que no es posible verificar el efecto de la abliteration a partir de los ficheros publicados.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Formato de chat mediante `chat_template.jinja`, con soporte de parsing de respuestas.
- Preprocesamiento de imagen y video segun `processor_config.json` (capacidades del modelo base, no verificables en este repositorio).
- Variante "uncensored"/"abliterated": el autor declara la intencion de reducir los rechazos, pero el repositorio no incluye los pesos necesarios para ello.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- No se documenta soporte de tool calling, agentes, modo thinking ni razonamiento multi-paso.

## Casos de uso

- Referencia de tokenizacion y plantilla de chat: usar `tokenizer.json` y `chat_template.jinja` para formatear prompts destinados a GLM-5.4 o a su variante abliterated en un pipeline propio, garantizando consistencia con el formato esperado por el modelo base.
- Integracion via API de RouterHub: consumir la variante abliterated a traves del endpoint alojado en routerhub.si cuando se necesite un asistente conversacional en ingles o chino con menos rechazos, sin desplegar infraestructura propia.
- Evaluacion comparativa de abliteration: emplear la configuracion como punto de partida para reproducir experimentos sobre supresion de rechazos en GLM-5.4, comparando el modelo base con la variante modificada.
- Investigacion sobre seguridad y alineacion: disponer de la configuracion de referencia para estudiar como se comporta una variante sin censura frente al modelo original en tareas de red teaming.
- Preprocesamiento multimodal: reutilizar `processor_config.json` para preparar entradas de imagen y video en flujos que alimenten a GLM-5.4.
- Prototipado de chat multi-turno en ingles y chino: validar el formato de conversacion y el parseo de respuestas antes de conectar con el checkpoint o el endpoint real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el repositorio no contiene pesos, por lo que no se puede estimar a partir de los ficheros publicados).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformadores (libreria `transformers`), endpoints compatibles segun los tags; no se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| routerhub/GLM-5.4-Abliterated | no disponible | no disponible | other (GLM-5.4) | No (solo configuracion y tokenizer) |
| zai-org/GLM-5.4 (base) | no disponible | no disponible | other (GLM-5.4) | Si, en el repositorio oficial de Z.AI |
| Otras variantes abliterated de la familia GLM | no disponible | no disponible | variable | no disponible |

La unica comparacion directa posible es con el modelo base `zai-org/GLM-5.4`, del que este repositorio hereda arquitectura, tokenizer y licencia, pero del que se diferencia unicamente por la intencion declarada de eliminar rechazos, no verificable sin los pesos.

## Limitaciones y advertencias

- El repositorio no contiene pesos ni adaptadores: no es un modelo ejecutable por si mismo. Los ficheros de configuracion no modifican el comportamiento de rechazo.
- La abliteration puede degradar la calidad general, aumentar la probabilidad de contenido danino o reducir la coherencia; no se aportan evaluaciones que cuantifiquen el impacto.
- Riesgo de alucinacion no evaluado en la informacion disponible.
- Soporte linguistico limitado a ingles y chino; no se declara castellano.
- Licencia "other" (GLM-5.4 License): es necesario revisar el archivo LICENSE antes de cualquier uso comercial, ya que las condiciones no se detallan en la ficha.
- Repositorio con 0 descargas y 1 like en el momento de la consulta; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El autor es un tercero (routerhub) y no Z.AI; la calidad y fidelidad de la variante no estan auditadas por el desarrollador original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/routerhub/GLM-5.4-Abliterated
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Revision de origen de los ficheros: https://huggingface.co/zai-org/GLM-5.4/tree/cd20088dd857fdd2f08cf7a040e7d82a1133e32c
- Anuncio de arquitectura de Z.AI: https://z.ai/blog/glm-5.4
- Plataforma RouterHub: https://routerhub.si/models
- Licencia: archivo LICENSE en el propio repositorio

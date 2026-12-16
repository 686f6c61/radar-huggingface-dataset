# postrational/upload-test

## Resumen

Satyrn upload-test es un ajuste fino (fine-tune) del modelo JetBrains/Mellum2.1-12B-A2.5B-Thinking, publicado por el equipo de Satyrn bajo el identificador postrational/upload-test en Hugging Face. Se trata de un modelo de generacion de texto en ingles con arquitectura de mezcla de expertos (MoE), segun se deduce de la nomenclatura del modelo base (12B-A2.5B, es decir, aproximadamente 12.150 millones de parametros totales y unos 2.500 millones activos). El modelo se distribuye con licencia Apache 2.0 y en formato safetensors, con un tamano de repositorio de 24,3 GB.

El modelo ha sido entrenado con el pipeline de Satyrn Models sobre Unsloth, usando la configuracion experiment/py3.15-mellum2.1-12b-a2.5b. En esta release la etapa de RL fue desactivada (datasets.rl=null) y las etapas de CPT y SFT tambien aparecen como nulas en los overrides del comando de entrenamiento, lo que sugiere que se trata de una publicacion de prueba o de validacion del pipeline mas que de un modelo final pulido. El nombre "upload-test" y las fechas de creacion y actualizacion (9 de diciembre de 2026, con apenas dos minutos de diferencia) refuerzan esta interpretacion.

Su relevancia es limitada como modelo de produccion, pero resulta util como referencia para evaluar la cadena de entrenamiento de Satyrn y como ejemplo de fine-tune sobre un modelo MoE de JetBrains orientado a razonamiento ("Thinking"). El modelo base pertenece a la familia Mellum, orientada a generacion de codigo y tareas de razonamiento, y este fine-tune hereda esas capacidades, aunque la model card no documenta cambios especificos sobre el comportamiento del base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), inferida de la nomenclatura 12B-A2.5B del modelo base; detalles de capas y atencion no disponibles |
| Parametros totales | 12.149.923.072 (aproximadamente 12,15 mil millones) |
| Parametros activos | Aproximadamente 2,5 mil millones (inferido de la nomenclatura A2.5B del modelo base; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo contiene pesos safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la model card. Por la nomenclatura del modelo base (Mellum2.1-12B-A2.5B-Thinking) se infiere una arquitectura transformer con mezcla de expertos, con 12,15 mil millones de parametros totales y aproximadamente 2,5 mil millones activos por token. El sufijo "Thinking" del modelo base indica que este ha sido entrenado para modos de razonamiento extendido, probablemente mediante etiquetas think en la plantilla de chat, aunque la model card de este fine-tune no lo confirma explicitamente.

El entrenamiento se realizo con el pipeline de Satyrn Models sobre Unsloth, con la configuracion experiment/py3.15-mellum2.1-12b-a2.5b y la rama git mk/stage-processes (commit 6a43c898868e48697a5a21b5c5bd44842c27a0d2). Los overrides del comando de entrenamiento indican que se cargaron checkpoints de RL (checkpoint-30) pero que las etapas de CPT, SFT y RL se pasaron como nulas (datasets.cpt=null, datasets.sft=null, datasets.rl=null) y la evaluacion quedo vacia (eval_stages=[]). No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo DPO o RLHF efectivos en esta release. El run de MLflow esta enlazado en la model card para consulta.

## Capacidades

- Generacion de texto en ingles con plantilla de chat (apply_chat_template).
- Razonamiento extendido heredado del modelo base "Thinking" (etiquetas think en la plantilla, segun el nombre del base; no confirmado en la model card de este fine-tune).
- Generacion de codigo, dado que el modelo base Mellum esta orientado a codigo y la model card incluye un ejemplo de generacion de una funcion Python.
- Capacidades conversacionales (tag conversational en el Hub).
- Compatibilidad con text-generation-inference y transformers.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Evaluacion de pipelines de fine-tune: el modelo sirve como caso de prueba para validar la cadena de entrenamiento de Satyrn Models con Unsloth sobre un MoE de 12B, comprobando que el checkpoint se carga, se publica en el Hub y responde a inferencia basica con transformers.
- Generacion de codigo en entornos de desarrollo: al heredar el modelo base Mellum, puede usarse para autocompletar funciones y generar fragmentos de codigo Python en herramientas de asistencia al desarrollador, siempre que se valide su calidad frente al base.
- Prototipado de asistentes conversacionales en ingles: la plantilla de chat y la compatibilidad con TGI permiten desplegar un endpoint de texto para pruebas internas de conversacion multi-turno.
- Experimentacion con razonamiento extendido: si el modo "Thinking" se conserva tras el fine-tune, puede emplearse para tareas que requieren cadenas de razonamiento largas, como depuracion de codigo o explicaciones paso a paso.
- Base para nuevos fine-tunes: al estar bajo Apache 2.0 y en safetensors, puede usarse como punto de partida para ajustes especificos de dominio con Unsloth o TRL.
- Benchmarking comparativo de modelos MoE: util como referencia para medir el impacto de un fine-tune sobre un MoE de 12B en tareas de codigo y conversacion en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 24-26 GB solo para pesos (12,15 mil millones de parametros a 2 bytes), mas overhead de KV cache y activaciones, por lo que se recomienda al menos 40 GB para contexto moderado.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 12-14 GB de pesos, viable en GPUs de 24 GB como la RTX 4090 con contexto limitado.
- VRAM estimada en cuantizacion 4 bits (si se genera GGUF con llama.cpp o se usa bitsandbytes): aproximadamente 7-9 GB de pesos, viable en GPUs consumer de 12-16 GB.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB o L40S para inferencia en precision completa; RTX 4090 o RTX 3090 para cuantizacion 8 bits; GPUs de 12-16 GB para 4 bits.
- Opciones de despliegue: transformers con device_map="auto", text-generation-inference (tag text-generation-inference), vLLM (compatible con safetensors y arquitecturas MoE estandar, aunque no confirmado para este modelo), llama.cpp/Ollama solo si se generan pesos GGUF (no publicados).
- Latencia y throughput estimados: no disponibles. Con 2,5 mil millones de parametros activos, el throughput deberia ser considerablemente mayor que el de un modelo denso de 12B, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| postrational/upload-test | 12,15B totales / ~2,5B activos (MoE) | No disponible | Apache 2.0 | Hugging Face, 86 descargas, 0 likes | Fine-tune de prueba sobre Mellum2.1-12B-A2.5B-Thinking |
| JetBrains/Mellum2.1-12B-A2.5B-Thinking | 12B totales / ~2,5B activos (MoE) | No disponible | No disponible en esta ficha | Hugging Face (modelo base) | Modelo base oficial con modo Thinking y orientacion a codigo |
| Modelos MoE de ~12B de otras familias (p. ej. Mixtral 8x7B, Qwen MoE) | ~12-47B totales | 32K-128K segun modelo | Apache 2.0 o similar | Hugging Face | Alternativas de la misma categoria; datos concretos no disponibles en esta busqueda |

La comparativa se limita al modelo base y a alternativas genericas de la categoria MoE, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de prueba: el nombre "upload-test", las fechas de creacion (9 de diciembre de 2026) y los overrides con datasets nulos indican que es una publicacion de validacion, no un modelo listo para produccion.
- Sin benchmarks publicados: no hay evidencia de rendimiento frente al modelo base ni frente a alternativas.
- Solo ingles: no se declara soporte multilingue, por lo que su uso en castellano no esta garantizado.
- Riesgo de alucinacion: no cuantificado; al ser un fine-tune sin evaluacion documentada, el riesgo es desconocido.
- Sesgos conocidos: no documentados en la model card.
- Longitud de contexto no disponible: limita el diseno de aplicaciones que requieran ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base JetBrains/Mellum2.1-12B-A2.5B-Thinking, no incluida en esta ficha.
- Sin soporte documentado de tool calling ni de agentes: no apto para pipelines agenticos sin validacion previa.
- Repositorio de 24,3 GB: requiere espacio en disco y ancho de banda considerables para descarga y despliegue.
- Etapas de entrenamiento desactivadas: al haberse anulado CPT, SFT y RL en los overrides, el fine-tune podria no aportar mejoras reales sobre el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/postrational/upload-test
- Modelo base: https://huggingface.co/JetBrains/Mellum2.1-12B-A2.5B-Thinking
- Web de Satyrn: https://satyrn.ai/
- Repositorio de Satyrn Models: https://github.com/satyrn-ai/satyrn-models
- Configuracion de entrenamiento: https://github.com/satyrn-ai/satyrn-models/blob/6a43c898868e48697a5a21b5c5bd44842c27a0d2/trainer/unsloth/configs/experiment/py3.15-mellum2.1-12b-a2.5b.yaml
- Run de MLflow: https://mlflow.satyrn.ai/#/experiments/13/runs/a8c89b406f3b46b4aba4339005665c31
- Equipo de Satyrn: https://satyrn-ai.github.io/team-compass/team/
- Unsloth: https://github.com/unslothai/unsloth

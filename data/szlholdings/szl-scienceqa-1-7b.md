# SZLHOLDINGS/SZL-ScienceQA-1.7B

## Resumen

SZL-ScienceQA-1.7B es un adaptador PEFT/LoRA publicado por la organizacion SZLHOLDINGS sobre el modelo base Qwen/Qwen3-1.7B. El repositorio contiene unicamente los pesos del adaptador en formato safetensors junto con la configuracion de LoRA, el tokenizador y la plantilla de chat, no el modelo completo. Por el nombre y la organizacion se infiere un ajuste orientado a preguntas y respuestas de ciencia, aunque la model card no documenta el dataset de entrenamiento ni el procedimiento seguido.

El artefacto es relevante como ejemplo de adaptador ligero sobre un modelo de 1.7B parametros, lo que permite aplicar un ajuste especifico de dominio sin duplicar el coste de almacenamiento ni de inferencia del modelo base. La model card es una tarjeta generada automaticamente por la organizacion (sweep G114) que solo declara lo que muestra la API de Hugging Face: no afirma resultados de benchmarks, verificacion de licencia ni procedencia de los datos.

La licencia declarada en el Hub es Apache 2.0, el pipeline es text-generation y el repositorio registra 134 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT/LoRA sobre Qwen/Qwen3-1.7B (transformer decoder-only) |
| Parametros totales | No disponible (el adaptador no declara su numero de parametros; el modelo base tiene 1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors) + adapter_config.json |

## Arquitectura y entrenamiento

El repositorio contiene un adaptador PEFT de estilo LoRA (`adapter_config.json` presente, `adapter_model.safetensors`) que se aplica sobre el modelo base Qwen/Qwen3-1.7B. No se incluyen los pesos del modelo base, por lo que para la inferencia es necesario cargar Qwen3-1.7B y superponer el adaptador. La libreria declarada en el Hub es `peft`.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas del ajuste. El repositorio incluye ficheros `training_receipt.json` y `training_receipt.unsloth.json`, lo que sugiere que el ajuste se realizo con Unsloth, pero la model card advierte explicitamente que la presencia de estos ficheros no constituye verificacion de su contenido. Tampoco se documenta la procedencia de los datos de entrenamiento.

## Capacidades

- Generacion de texto en el dominio de preguntas y respuestas de ciencia, segun sugiere el nombre del adaptador; no hay evaluacion publicada que lo confirme.
- Hereda las capacidades del modelo base Qwen3-1.7B: generacion de texto, razonamiento basico y generacion de codigo, en la medida en que el adaptador no las degrade.
- Soporte de tool calling / function calling: no disponible de forma especifica en la informacion proporcionada; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado para este adaptador.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

- Asistente de preguntas y respuestas cientificas: el adaptador puede superponerse a Qwen3-1.7B para responder consultas de ciencia en un entorno de bajo coste, siempre que se valide previamente la calidad del ajuste con una bateria propia de preguntas.
- Prototipado academico y educativo: util para experimentar con ajuste fino ligero sobre un modelo de 1.7B en aulas o laboratorios con recursos limitados, ya que solo se almacena y distribuye el adaptador.
- Integracion en pipelines de generacion de texto: al ser un adaptador PEFT, puede cargarse con la libreria `peft` junto al modelo base en servicios de inferencia que soporten LoRA (por ejemplo, vLLM con adaptadores), sin duplicar el peso del modelo.
- Evaluacion comparativa de adaptadores: sirve como punto de partida para comparar tecnicas de ajuste (LoRA frente a otros metodos) sobre el mismo modelo base Qwen3-1.7B.
- Generacion de contenido divulgativo: redaccion de explicaciones y resumenes de conceptos cientificos en aplicaciones de bajo trafico, con verificacion humana obligatoria por el riesgo de alucinacion.
- Base para ajustes posteriores: el adaptador puede servir como inicializacion para nuevos ajustes de dominio en ciencia, reduciendo el coste frente a partir del modelo base sin ajustar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no afirma ningun resultado de benchmark, eval o gate de capacidades, y que si tal resultado existe se encuentra en los ficheros de recibos o wave logs de la organizacion, no en la tarjeta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica. Al tratarse de un adaptador sobre Qwen3-1.7B, los requisitos coinciden con los del modelo base: aproximadamente 3.5-4 GB en FP16 y en torno a 1.2-1.5 GB en cuantizacion de 4 bits, mas el pequeno sobrecoste del adaptador.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para el modelo base en FP16; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes y sobradas para el modelo base.
- Cabe en GPU de consumo: si, en tarjetas de gama media con 6 GB o mas en FP16, y en tarjetas de 4 GB con cuantizacion.
- Opciones de despliegue: carga mediante la libreria `peft` sobre Transformers; despliegue con vLLM (soporte de adaptadores LoRA), TGI o llama.cpp si se fusiona el adaptador con el modelo base y se convierte a GGUF. No hay configuracion de despliegue documentada en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SZL-ScienceQA-1.7B | Adaptador sobre 1.7B | No disponible | apache-2.0 | Hugging Face (134 descargas) | Adaptador LoRA, sin benchmarks publicados |
| Qwen/Qwen3-1.7B | 1.7B | No disponible en esta ficha | No disponible en esta ficha | Hugging Face | Modelo base sobre el que se aplica el adaptador |
| Adaptadores PEFT genericos sobre Qwen3-1.7B | Variable | Heredado del base | Variable | Hugging Face | Categoria comparable; rendimiento no verificable sin evaluacion propia |

No se dispone de datos de rendimiento del adaptador que permitan una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La model card es autogenerada y declara explicitamente que no afirma resultados de benchmark, evaluacion, licencia ni procedencia de datos; la licencia Apache 2.0 consta en el Hub, pero la tarjeta no la respalda.
- No hay informacion sobre sesgos conocidos; al heredar el comportamiento del modelo base Qwen3-1.7B, arrastra los sesgos de este.
- Riesgo de alucinacion: no evaluado para este adaptador; en un dominio cientifico el riesgo es relevante y exige verificacion humana.
- Limitaciones de contexto e idioma: no documentadas; dependen del modelo base.
- Restricciones de licencia para uso comercial: la licencia declarada es Apache 2.0, pero la tarjeta no la afirma y no se documenta la licencia del modelo base ni de los datos de entrenamiento, por lo que conviene verificar ambos antes de un uso comercial.
- El repositorio no incluye los pesos del modelo base; es imprescindible descargar Qwen3-1.7B por separado.
- La presencia de ficheros de recibos (`training_receipt.json`, `training_receipt.unsloth.json`) no constituye verificacion de su contenido, segun la propia tarjeta.
- No se declara que el artefacto este desplegado ni listo para produccion en ningun entorno.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/SZL-ScienceQA-1.7B
- Organizacion SZLHOLDINGS: https://huggingface.co/SZLHOLDINGS
- Indice del estate: https://huggingface.co/datasets/SZLHOLDINGS/estate-index
- Wave logs: https://huggingface.co/datasets/SZLHOLDINGS/wave-logs
- GitHub de la organizacion: https://github.com/szl-holdings
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B

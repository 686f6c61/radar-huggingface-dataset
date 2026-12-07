# samuelwillyanto/apache-hop-coder-7b-gguf

## Resumen

Apache Hop Coder 7B es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-7B-Instruct de Alibaba, especializado en la generacion y edicion de artefactos de Apache Hop 2.20+, la plataforma de orquestacion de datos y ETL de codigo abierto. Lo desarrolla el usuario samuelwillyanto y se distribuye unicamente en formato GGUF, pensado para su ejecucion local mediante Ollama e integracion directa con el asistente de IA que Apache Hop incorpora en su interfaz grafica.

El modelo resuelve un problema muy concreto: que un LLM local sea capaz de producir propuestas validas para el asistente de Hop en modo Markdown por defecto y en modo Structured Answers (JSON), gestionar ediciones multi-turno sobre el lienzo (canvas), emitir la instruccion SAVE_METADATA y generar XML crudo de pipelines (.hpl) y workflows (.hwf), ademas de asistir en migraciones desde Pentaho. Se construye sobre una base de 7.615.616.512 parametros con arquitectura transformer densa y se entrena mediante QLoRA.

Su relevancia es acotada pero clara: cubre un nicho de automatizacion ETL con despliegue 100% local, sin dependencia de APIs externas, bajo licencia Apache 2.0. El repositorio ocupa 4,7 GB y no registra descargas ni interacciones en el momento de la consulta, por lo que debe considerarse un artefacto experimental de nicho mas que un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen2.5-Coder-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 16.384 tokens (valor recomendado en la model card para Ollama) |
| Tipos de cuantizacion | GGUF; se documenta Q4_K_M (otras variantes no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 4,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-7B-Instruct, un transformer decoder-only denso de aproximadamente 7.600 millones de parametros. Sobre esa base se aplica un ajuste fino supervisado con QLoRA (cuantizacion de bajo rango durante el entrenamiento), segun indican las etiquetas de la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO adicionales.

La innovacion tecnica no reside en la arquitectura, sino en la especializacion: el modelo se entrena para respetar el contrato de salida del asistente de Apache Hop 2.20+, incluyendo el modo Markdown por defecto (`hop_proposals`), el modo Structured Answers en JSON, las ediciones de canvas multi-turno, la emision de `SAVE_METADATA` y la generacion de XML nativo de pipelines y workflows. Tambien se orienta a la conversion de artefactos Pentaho a Hop. No se documentan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion y edicion de pipelines (.hpl) y workflows (.hwf) de Apache Hop en XML crudo.
- Produccion de propuestas en modo Markdown por defecto y en modo Structured Answers (JSON).
- Edicion multi-turno sobre el lienzo del asistente de Hop, manteniendo coherencia entre iteraciones.
- Emision de la instruccion `SAVE_METADATA` para persistir cambios de metadatos.
- Asistencia en migraciones de transformaciones y jobs desde Pentaho a Apache Hop.
- Generacion de codigo y razonamiento general heredados de Qwen2.5-Coder-7B-Instruct (no validados especificamente en esta ficha).
- Integracion con Ollama como proveedor de IA dentro de la GUI de Hop 2.20.0.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible`) y uso conversacional.

## Casos de uso

- Asistencia ETL dentro de la GUI de Hop: el modelo se conecta como proveedor Ollama en Metadata -> AI Provider y responde a las peticiones del asistente directamente en el editor, generando propuestas que el usuario aplica sobre el canvas.
- Generacion de pipelines desde descripcion: un ingeniero de datos describe la transformacion deseada y el modelo emite el XML .hpl correspondiente, listo para importar en Hop 2.20+.
- Migracion desde Pentaho: el modelo traduce definiciones de transformaciones y jobs de Pentaho a sus equivalentes en Hop, reduciendo el trabajo manual de reescritura.
- Edicion iterativa de flujos: gracias al soporte multi-turno, el usuario refina un pipeline en varias rondas (anadir una transformacion, cambiar conexiones) sin perder el contexto del canvas, con 16.384 tokens de ventana.
- Automatizacion de metadatos: el modelo emite `SAVE_METADATA` para que los cambios de metadatos se persistan de forma controlada dentro del flujo de trabajo del asistente.
- Despliegue local en entornos con restricciones de datos: al ejecutarse via Ollama en hardware propio, es adecuado para equipos que no pueden enviar definiciones de ETL a APIs en la nube por motivos de cumplimiento.
- Generacion de workflows de orquestacion: produce archivos .hwf para encadenar pipelines y programar ejecuciones dentro de Hop.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en torno a 4,5-5 GB para la cuantizacion Q4_K_M (repo de 4,7 GB); otras cuantizaciones no estan documentadas.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas de VRAM (RTX 3060 Ti, RTX 4060 Ti, RTX 4070, RTX 4090) puede ejecutar la variante Q4_K_M; para contextos largos de 16.384 tokens conviene margen adicional de VRAM.
- Cabe en GPU consumer: si, con la cuantizacion Q4_K_M en tarjetas de 8 GB o superiores.
- Opciones de despliegue: Ollama es la via documentada (`ollama run hf.co/samuelwillyanto/apache-hop-coder-7b-gguf:Q4_K_M`); al ser GGUF, tambien es compatible con llama.cpp y otros runners GGUF, aunque no se detallan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| Apache Hop Coder 7B (este) | 7.615.616.512 | 16.384 (recomendado) | Asistente Apache Hop / ETL | Apache 2.0 | GGUF |
| Qwen2.5-Coder-7B-Instruct (base) | ~7.600 millones | 32.768 (modelo base) | Codigo general | Apache 2.0 | safetensors, GGUF |
| Qwen2.5-Coder-14B-Instruct | ~14.700 millones | 32.768 (modelo base) | Codigo general | Apache 2.0 | safetensors, GGUF |

El modelo base ofrece mayor contexto nativo y capacidades de codigo general mas amplias, mientras que este ajuste gana en adherencia al contrato de salida de Apache Hop a costa de perder generalidad. No se dispone de datos de rendimiento comparativo para cuantificar esa diferencia.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste QLoRA puede degradar el rendimiento en tareas de codigo general respecto al modelo base Qwen2.5-Coder-7B-Instruct.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en la generacion de XML de Hop ni en migraciones Pentaho.
- Riesgo de alucinacion en XML: el modelo puede generar etiquetas o atributos no validos para el esquema de Hop 2.20+; conviene validar los artefactos antes de aplicarlos en produccion.
- Idiomas no declarados: la model card no especifica cobertura linguistica; el uso en castellano no esta garantizado.
- Adopcion nula: cero descargas y cero likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Dependencia de version: el ajuste esta orientado a Apache Hop 2.20+; su comportamiento con versiones anteriores o posteriores no esta verificado.
- Cuantizacion limitada: solo se documenta Q4_K_M, lo que puede afectar a la precision en generacion de estructuras largas.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/samuelwillyanto/apache-hop-coder-7b-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Apache Hop: https://hop.apache.org/
- Ollama: https://ollama.com/

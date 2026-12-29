# OctoReasoner/EXAONE-Deep-7.8B-CodeGen-RL

## Resumen

EXAONE-Deep-7.8B-CodeGen-RL es un ajuste fino (fine-tuning con refuerzo) de LGAI-EXAONE/EXAONE-Deep-7.8B publicado por el usuario OctoReasoner el 25 de diciembre de 2026. El modelo parte de la arquitectura EXAONE Deep de LG AI Research (LG Electronics) y se especializa en generacion y razonamiento de codigo mediante tecnicas de reinforcement learning, concretamente CISPO sobre el framework verl, segun los metadatos del repositorio.

El modelo cuenta con aproximadamente 7.818 millones de parametros (7,8 B) en precision completa y se distribuye en formato safetensors a traves de transformers, con codigo personalizado (custom_code) para cargar la arquitectura EXAONE. Su problema objetivo es el de asistencia y razonamiento de codigo: generacion, explicacion y resolucion de problemas de programacion con pasos intermedios de razonamiento (el modelo base EXAONE Deep esta disenado para razonamiento con etiquetas think, aunque la informacion disponible no confirma como afecta el ajuste de RL a este comportamiento).

Es relevante porque combina un modelo de razonamiento de 7,8 B con un pipeline de RL basado en CISPO y verl, una combinacion poco habitual en modelos open de codigo de ese tamano. Sin embargo, el repositorio presenta senales de baja adopcion (9 descargas, 0 likes, creado apenas dos dias antes de la fecha de esta ficha), acceso restringido (gated) y ausencia de datos de benchmarks, idiomas o contexto en la informacion disponible, por lo que su evaluacion en produccion requiere validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia EXAONE Deep; detalles finos no disponibles) |
| Parametros totales | 7.818.448.896 (~7,8 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | EXAONE (licencia EXAONE de LG; acceso gated con condiciones) |
| Formato de pesos | safetensors (repo de 15,6 GB; requiere custom_code) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo deriva de LGAI-EXAONE/EXAONE-Deep-7.8B, un modelo de ~7,8 B parametros de la familia EXAONE Deep de LG AI Research. Los metadatos del repositorio apuntan a code-generation, code-reasoning, reinforcement-learning, cispo y verl, lo que sugiere que el ajuste se realizo mediante aprendizaje por refuerzo con el algoritmo CISPO sobre el framework de entrenamiento verl, partiendo del modelo base EXAONE-Deep-7.8B y utilizando el dataset listado OctoReasoner/FinalMix3.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset FinalMix3, el uso de SFT/RLHF/DPO previo ni innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal u otras). El modelo requiere codigo personalizado (custom_code) para su carga, lo que implica que la implementacion de la arquitectura EXAONE no es nativa en transformers y puede requerir la version adecuada de la libreria para evitar errores de carga.

## Capacidades

- Generacion de texto y de codigo (pipeline text-generation, tags code y code-generation).
- Razonamiento sobre codigo (tag code-reasoning), presumiblemente con pasos intermedios que el modelo base EXAONE Deep soporta con etiquetas think.
- Generacion conversacional (tag conversational), lo que indica formato apto para dialogos multi-turno.
- Entrenamiento con refuerzo (CISPO sobre verl), orientado a mejorar la calidad de las respuestas de generacion de codigo.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el tag code-reasoning sugiere razonamiento encadenado, pero no se detalla.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Otras capacidades especiales (vision, audio, modo thinking explicito): no disponible.

## Casos de uso

- Autocompletado y generacion de funciones en el editor: para integrarse en plugins de IDE o extensiones que completen funciones a partir de una firma o un comentario, gracias a la especializacion del ajuste en generacion de codigo con RL.
- Resolucion de problemas de programacion en competiciones o practicas: el modelo puede usarse como asistente que propone soluciones paso a paso; el tag code-reasoning indica que el entrenamiento prioriza el razonamiento antes de la respuesta.
- Revision y explicacion de codigo heredado: dado su perfil conversacional, puede formularse como chat para que explique fragmentos o proponga refactorizaciones, siempre con validacion humana.
- Generacion de pruebas unitarias: el modelo puede producir tests a partir del codigo fuente o de la especificacion; util como borrador en pipelines de desarrollo antes de la revision.
- Tutoria y formacion en programacion: conversaciones en las que se pide al modelo que explique conceptos con ejemplos de codigo, apoyandose en el formato conversacional.
- Integracion en pipelines internos de generacion de codigo: con las cuantizaciones adecuadas (no disponibles en la ficha) y acceso gated resuelto, puede servirse con vLLM o TGI en un entorno privado para sugerencias de codigo en herramientas internas.
- Generacion de consultas SQL o scripts de automatizacion: como caso particular de generacion de codigo, cuando el dataset de entrenamiento contemple esos dominios (no confirmado en la informacion disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision bf16/fp16: ~15,6 GB de pesos (7,8 B x 2 bytes), por lo que se necesita al menos una GPU con ~16 GB de VRAM o mas, con margen para el contexto y el KV cache.
- VRAM estimada en cuantizacion 8 bits: ~8 GB de pesos aproximadamente; en 4 bits, ~4-5 GB. No obstante, los formatos de cuantizacion disponibles no estan documentados en la informacion proporcionada.
- GPUs recomendadas: A100 40 GB o H100 para servidores; en consumidor, RTX 4090 (24 GB) o RTX 3090 (24 GB) para bf16 con contexto moderado; GPUs de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) solo con cuantizacion o contexto corto.
- Cabe en GPU de consumidor: si, en RTX 4090/3090 en bf16 con margen, y en GPUs de 8-12 GB solo si se cuantiza (formatos no disponibles).
- Opciones de despliegue: transformers con trust_remote_code y la implementacion custom_code del modelo; vLLM, TGI, llama.cpp u Ollama no muestran soporte confirmado en la informacion disponible, aunque el repo apunta a transformers como libreria principal.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OctoReasoner/EXAONE-Deep-7.8B-CodeGen-RL | ~7,8 B | no disponible | sin benchmarks publicados | EXAONE (gated) | HF, acceso restringido, 9 descargas |
| LGAI-EXAONE/EXAONE-Deep-7.8B | ~7,8 B (modelo base) | no disponible en la informacion | no disponible en la informacion | EXAONE | HF, modelo oficial de LG AI Research |
| Otros modelos de codigo ~7 B (p. ej. Qwen2.5-Coder-7B) | ~7 B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion |

La comparacion se limita al modelo base porque no se ha aportado informacion sobre benchmarks ni caracteristicas de los alternativos; conviene contrastar el modelo base EXAONE-Deep-7.8B y otros modelos de codigo de ~7 B con datos propios antes de decidir.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay evidencia objetiva del rendimiento en tareas de codigo o razonamiento; debe evaluarse internamente antes de usarlo en produccion.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face y puede no estar disponible automaticamente para descargas masivas o pipelines automatizados.
- Licencia EXAONE con condiciones: la licencia del modelo base impone restricciones de uso; es imprescindible revisar los terminos de la licencia EXAONE antes de cualquier uso comercial.
- Riesgo de alucinacion de codigo: como modelo de lenguaje, puede generar APIs inexistentes, dependencias inventadas o codigo sintacticamente valido pero incorrecto; se recomienda ejecutar tests automaticamente.
- Idiomas y contexto no declarados: la informacion no especifica la longitud de contexto soportada ni los idiomas cubiertos, lo que limita el diseno de aplicaciones con ventanas largas.
- Requiere custom_code: la carga del modelo depende de codigo personalizado (EXAONE) en la version correcta de transformers; versiones incompatibles pueden fallar.
- Adopcion muy baja: 9 descargas y 0 likes a dos dias de su publicacion; no hay evidencia de comunidad, soporte o mantenimiento continuado.
- Procedencia del ajuste: el autor OctoReasoner no es el desarrollador original (LG AI Research); conviene validar la calidad del dataset FinalMix3 y del proceso CISPO antes de confiar en el modelo.
- Riesgo de sesgos: no disponible en la informacion proporcionada; se recomienda auditar las salidas en dominios sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OctoReasoner/EXAONE-Deep-7.8B-CodeGen-RL
- Modelo base: https://huggingface.co/LGAI-EXAONE/EXAONE-Deep-7.8B
- Dataset de entrenamiento declarado: https://huggingface.co/datasets/OctoReasoner/FinalMix3
- Repositorio de verl (framework de RL citado en tags): no disponible en la informacion proporcionada (buscar "verl" en GitHub)
- Paper o blog de EXAONE Deep: no disponible en la informacion proporcionada
- Otros enlaces (demos, papers): no disponibles en la informacion proporcionada

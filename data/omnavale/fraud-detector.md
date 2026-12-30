# OmNavale/fraud-detector

## Resumen

`OmNavale/fraud-detector` es un ajuste fino (SFT) del modelo `Qwen/Qwen2.5-1.5B-Instruct`, publicado por el usuario OmNavale en Hugging Face. A pesar de su nombre, la model card publicada no describe ninguna tarea de deteccion de fraude: se limita a indicar que se trata de una version fine-tuned de Qwen2.5-1.5B-Instruct entrenada con TRL, sin documentar el dataset, los hiperparametros ni el objetivo del entrenamiento. El ejemplo de uso incluido en la model card es una pregunta generica de generacion de texto, lo que refuerza la ausencia de informacion sobre la especializacion declarada.

El modelo hereda la arquitectura del Qwen2.5-1.5B-Instruct original: un transformer decoder-only con 1.5B parametros y una ventana de contexto de 32.768 tokens, optimizado para instrucciones y con soporte multilingue. Al estar publicado en formato safetensors y ser compatible con `transformers`, puede cargarse con la libreria estandar y desplegarse en herramientas como vLLM, TGI o llama.cpp tras conversion a GGUF.

Es relevante principalmente como ejemplo de fine-tuning ligero con TRL sobre un modelo pequeno y abierto, pero su utilidad en produccion es dudosa dada la falta total de documentacion sobre datos de entrenamiento, evaluacion y licencia. El repositorio muestra 0 descargas y 0 likes, y el tamano reportado es 0.0 GB, lo que sugiere un repositorio vacio o incompleto en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.5B (heredados del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | No disponible (safetensors en el repo; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponibles (heredados del modelo base, multilingue) |
| Licencia | No disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning por supervised fine-tuning (SFT) de `Qwen/Qwen2.5-1.5B-Instruct` realizado con TRL 1.21.0, Transformers 5.24.1, PyTorch 2.14.1+cu130, Datasets 5.0.1 y Tokenizers 0.23.3, segun la model card. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, la duracion del entrenamiento, la tasa de aprendizaje ni si se aplicaron tecnicas adicionales como LoRA, DPO o RLHF. La etiqueta `sft` confirma que el entrenamiento fue supervisado.

Al heredar la arquitectura de Qwen2.5-1.5B-Instruct, se asume que mantiene las innovaciones del modelo base: atencion con query-key value grouping (GQA), tokenizacion BPE con soporte multilingue mejorado y entrenamiento post-entrenamiento con instrucciones. No obstante, no hay informacion sobre si el fine-tuning preservo, degrado o modifico estas capacidades, ni sobre la existencia de una fase de alineacion posterior.

## Capacidades

- Generacion de texto conversacional en formato de chat (el ejemplo de la model card usa mensajes con rol `user`).
- Capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct: razonamiento basico, generacion de codigo, matematicas elementales y comprension multilingue, aunque no verificadas en esta version fine-tuned.
- Soporte de tool calling y function calling: no documentado en esta version; el modelo base lo soporta.
- Soporte de agentes y razonamiento multi-paso: no documentado para esta version.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- A pesar del nombre `fraud-detector`, no se documenta ninguna capacidad especifica de deteccion de fraude.

## Casos de uso

- Prototipado de clasificadores de texto en castellano o ingles: el modelo puede usarse como base para tareas de generacion condicionada, aunque su nombre sugiere una especializacion no documentada que no se puede validar.
- Asistente conversacional ligero en entornos con recursos limitados: con 1.5B parametros, cabe en GPUs de consumo y sirve para demos de chat multi-turno con la ventana de 32.768 tokens heredada del modelo base.
- Clasificacion o etiquetado asistido de transacciones o descripciones textuales: si el fine-tuning realmente se realizo sobre datos de fraude (no documentado), podria emplearse para etiquetar texto; sin esas datos, no es recomendable en produccion.
- Generacion de resumenes o extraccion de entidades en textos financieros: siempre que se verifique la calidad del ajuste en una evaluacion propia.
- Estudio de pipelines de SFT con TRL: el repo sirve como referencia de como se publica un modelo fine-tuned con `generated_from_trainer` y la plantilla de model card que genera TRL.
- Integracion en pipelines de CI/CD para pruebas de inferencia: puede cargarse con `transformers.pipeline` y usarse para validar flujos de despliegue en entornos de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3-4 GB para los pesos de 1.5B parametros mas overhead de KV cache.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 2 GB; en 4 bits: aproximadamente 1-1.5 GB (nociones generales para modelos de 1.5B, no verificadas para esta version).
- GPU recomendadas: cualquier GPU con >=4 GB VRAM, incluidas RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 si se quiere servir a gran escala.
- Cabe en GPU de consumo: si, en cualquier GPU moderna con 4 GB o mas de VRAM.
- Opciones de despliegue: `transformers` con `pipeline` (documentado por el autor); vLLM, TGI, Ollama y llama.cpp requieren verificacion o conversion a GGUF, no documentadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OmNavale/fraud-detector | 1.5B | 32.768 tokens (heredado) | No publicado | No disponible | 0 descargas, 0 likes |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32.768 tokens | Publicado por el autor del modelo base | Apache-2.0 (segun el modelo base) | Amplia, muy usado |
| Qwen/Qwen2.5-3B-Instruct | 3B | 32.768 tokens | Publicado por el autor | Apache-2.0 | Ampla, muy usado |
| Otros fine-tunes SFT de Qwen2.5-1.5B | 1.5B | 32.768 tokens | Variable, rara vez publicado | Variable | Depende del autor |

## Limitaciones y advertencias

- La model card no documenta el dataset, el objetivo ni la licencia, por lo que no se puede verificar que el modelo detecte fraude realmente.
- El repositorio reporta 0.0 GB de tamano y 0 descargas; es posible que los pesos no esten subidos o esten incompletos.
- Riesgo de alucinacion heredado del modelo base y no evaluado tras el fine-tuning.
- La licencia es "no disponible": no se puede asumir uso comercial permitido. La del modelo base Qwen2.5-1.5B-Instruct es Apache-2.0, pero el autor del fine-tune no la ha declarado.
- No hay evaluacion de sesgos, seguridad ni rendimiento en tareas de fraude.
- El ejemplo de la model card es una pregunta generica, no relacionada con fraude, lo que induce a pensar que el fine-tuning pudo ser minimo o con datos no relacionados.
- No se documentan los idiomas soportados en esta version; se asumen los del modelo base (multilingue) pero sin garantia.

## Enlaces

- Hugging Face: https://huggingface.co/OmNavale/fraud-detector
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Repositorio TRL: https://github.com/huggingface/trl

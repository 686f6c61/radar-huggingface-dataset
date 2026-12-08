# sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3

## Resumen

Este modelo es un ajuste fino supervisado (SFT) publicado por el usuario sanggusti bajo el identificador `gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3`. El nombre sugiere un entrenamiento orientado a razonamiento matematico sobre el conjunto GSM8K en indonesio ("id"), partiendo de un modelo base de la familia Qwen de aproximadamente 2.000 millones de parametros (etiqueta de arquitectura `qwen3_5_text`). El entrenamiento se ha realizado con la libreria TRL de Hugging Face, segun las etiquetas del repositorio.

El modelo cuenta con 1.881.825.088 parametros reales segun los pesos en safetensors, y el repositorio ocupa 3,9 GB. Es un modelo denso (no MoE) de tipo decoder-only para generacion de texto, empaquetado en formato transformers con pesos safetensors.

La relevancia de esta ficha es limitada: se trata de un experimento de ajuste fino con cero descargas y cero likes en el momento de la consulta, y la model card es la plantilla autogenerada de Hugging Face sin informacion sustantiva. La mayor parte de los datos tecnicos (licencia, idiomas, contexto, datos de entrenamiento, benchmarks) no estan disponibles publicamente, por lo que esta ficha documenta lo que se puede verificar y marca explicitamente el resto como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (etiqueta `qwen3_5_text`) |
| Parametros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parametros activos | no disponible (no es MoE segun los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el nombre sugiere indonesio para la tarea de entrenamiento, sin confirmacion oficial) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La etiqueta de arquitectura del repositorio es `qwen3_5_text`, lo que apunta a un transformer decoder-only de la familia Qwen. El recuento real de parametros (1.881.825.088) es coherente con un modelo denso de aproximadamente 2B, aunque no se especifica el numero de capas, dimension oculta ni cabezas de atencion. No hay informacion sobre si emplea atencion con RoPE, GQA u otras variantes propias de la familia Qwen.

El entrenamiento se realizo mediante SFT (supervised fine-tuning) con la libreria TRL, segun las etiquetas `trl` y `sft`. El nombre del modelo indica un ajuste sobre GSM8K en indonesio, con una variante de prompt o configuracion etiquetada como "language_medium" y una revision "r3". No se documentan el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO, hiperparametros ni la infraestructura de computo. La model card no aporta ningun detalle adicional: es la plantilla autogenerada con campos "[More Information Needed]".

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el repositorio).
- Razonamiento matematico orientado a problemas tipo GSM8K, segun el nombre del modelo (no verificado con evaluacion publica).
- Generacion de texto en formato instruct/chat mediante plantillas de transformers.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible` en las etiquetas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el nombre sugiere foco en indonesio pero no hay confirmacion.
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Experimentacion academica con SFT sobre GSM8K en indonesio: el modelo sirve como punto de partida para reproducir o comparar recetas de ajuste fino en razonamiento matematico con modelos de ~2B, dado que el identificador describe explicitamente la configuracion ("s01b", "language_medium", "r3").
- Generacion de soluciones paso a paso a problemas aritmeticos de nivel escolar en indonesio: adecuado por el dominio de entrenamiento declarado en el nombre, aunque sin validacion publica de precision.
- Base para nuevos ajustes finos: al ser un modelo pequeno (1,88B) con pesos safetensors y licencia no especificada, puede servir como inicializacion para tareas derivadas, siempre que se aclare la licencia antes de uso comercial.
- Prototipado local en entornos con recursos limitados: con 1,88B de parametros, cabe en GPUs de consumo en cuantizaciones de 8 o 4 bits (aunque no se publican variantes GGUF oficiales).
- Evaluacion de tecnicas de SFT con TRL: util para investigadores que quieran inspeccionar como afecta una receta concreta de SFT al comportamiento en matematicas de un modelo Qwen pequeno.
- Comparacion de recetas de entrenamiento (ablations): el sufijo "r3" sugiere una tercera repeticion o revision, lo que permite comparar contra otras variantes del mismo autor si estan publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye seccion de evaluacion con datos, y el repositorio no referencia ningun resultado de GSM8K, MMLU u otras pruebas.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 3,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 5 y 7 GB para contextos moderados.
- VRAM estimada en cuantizacion 8 bits: alrededor de 2 GB para pesos.
- VRAM estimada en cuantizacion 4 bits: alrededor de 1,2 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para FP16 (RTX 3060 Ti, RTX 4060, RTX 4070, A10, L4). Para cuantizacion 4/8 bits, GPUs con 4-6 GB pueden ser suficientes.
- Cabe en GPU de consumo: si, en la mayoria de GPUs modernas de consumo con 8 GB o mas en FP16, y en GPUs de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (soporte nativo, dado que el repo es de transformers); vLLM y TGI si la arquitectura `qwen3_5_text` esta soportada por esas herramientas (no confirmado); llama.cpp/Ollama solo si se generan conversiones GGUF, que no se publican en el repositorio.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este modelo (gsm8k-id-s01b-qwen35-2b-sft-r3) | 1,88B | no disponible | no disponible | Hugging Face, 0 descargas |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B-Instruct | 1,54B | 4.096 tokens | Apache 2.0 | Hugging Face, orientado a matematicas |
| SmolLM2-1.7B-Instruct | 1,71B | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparacion es aproximada: no se dispone de datos de rendimiento del modelo evaluado, y la familia base exacta (`qwen3_5_text`) no esta confirmada como Qwen2.5. Los modelos alternativos se incluyen por tamano y orientacion a matematicas, no por equivalencia verificada.

## Limitaciones y advertencias

- La model card es la plantilla autogenerada de Hugging Face y no contiene informacion sustantiva sobre el modelo.
- Licencia no especificada: no se puede garantizar el uso comercial sin consultar al autor.
- Idiomas soportados no documentados: el nombre sugiere indonesio, pero no hay confirmacion oficial ni evaluacion multilingue.
- Longitud de contexto no disponible: no se puede planificar su uso en tareas de contexto largo.
- Riesgo de alucinacion: inherente a los modelos de ~2B, especialmente en razonamiento matematico multi-paso; no hay evaluacion publica que lo cuantifique.
- Sesgos conocidos: no documentados; al derivar de un modelo base no identificado con certeza, hereda los sesgos de este.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion por la comunidad.
- No se publican variantes cuantizadas (GGUF, AWQ, GPTQ): el despliegue en entornos de bajos recursos requeriria conversion manual.
- El sufijo "r3" y la nomenclatura "s01b"/"language_medium" sugieren un experimento interno; no hay garantia de estabilidad ni de reproducibilidad del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01b_language_medium-qwen35-2b-sft-r3
- Libreria TRL: https://github.com/huggingface/trl
- Paper de TRL (Transformer Reinforcement Learning): https://arxiv.org/abs/1910.09700 (referenciado en las etiquetas del repositorio; corresponde al paper de Lacoste et al. sobre impacto ambiental, no a TRL)
- Documentacion de transformers: https://huggingface.co/docs/transformers

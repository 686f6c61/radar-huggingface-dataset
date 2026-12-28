# yanhongxi/WORDS-4B

## Resumen

WORDS-4B es un modelo de lenguaje de 4.000 millones de parametros especializado en generacion de texto creativo y escritura, desarrollado por yanhongxi (repositorio Y-Claw) como ajuste fino de Qwen/Qwen3-4B. La modelo card lo presenta como un checkpoint entrenado con SECRL (Self-Evolving Contrastive Reward Learning), el algoritmo introducido en el trabajo *WORDS: Writing Optimization across Diverse Tasks with Self-evolving Reward*, un metodo de aprendizaje por refuerzo pensado para optimizar tareas de escritura diversas sin depender de un unico reward estatico.

El modelo resuelve el problema de alinear un modelo base generalista hacia tareas de redaccion (ensayos, articulos, textos argumentativos) aplicando GRPO junto a seleccion de anclas por similitud (SAS), juicio pairwise bidireccional y una penalizacion de longitud a nivel de token. Es relevante ahora porque los metodos de RL para escritura son escasos en la comunidad abierta en comparacion con los de matematicas o codigo, y porque reutiliza un backbone pequeno (4B) que cabe en GPU de consumo.

La ficha se elabora con la informacion disponible en Hugging Face y la model card; no se ha encontrado informacion adicional en busquedas web. No se publican datos sobre idiomas, cuantizaciones ni evaluaciones cuantitativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B) con modo de razonamiento por etiquetas think |
| Parametros totales | 4.000 millones (4B, segun denominacion del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (heredada de Qwen/Qwen3-4B: 32.768 tokens nativos, no confirmado para este checkpoint) |
| Tipos de cuantizacion | no disponible (pesos en su formato original; admite cuantizacion estandar de transformers/vLLM) |
| Idiomas soportados | no disponibl e en la model card (herencia de Qwen3, multilingue, no confirmado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (formato por defecto de transformers; no se detalla en la card) |

## Arquitectura y entrenamiento

La arquitectura corresponde al backbone de Qwen/Qwen3-4B, un transformer decoder-only de 4.000 millones de parametros con atencion causal estandar y soporte nativo de modo de razonamiento mediante etiquetas think, lo que se ha mantenido tras el ajuste fino (el ejemplo de la model card usa `apply_chat_template` con `add_generation_prompt=True`, coherente con plantillas de chat con modo pensamiento). El modelo hereda las capas de embedding, MLP y atencion del base sin cambios estructurales.

El entrenamiento usa GRPO (Group Relative Policy Optimization) combinado con SECRL, un esquema de reward contrastivo y auto-evolutivo. El pipeline descrito en la card incluye Similarity-based Anchor Selection (SAS) para seleccionar pares de referencia, juicio pairwise bidireccional (comparacion A contra B y B contra A para reducir sesgo de posicion) y una penalizacion de longitud a nivel de token que evita que el optimizador premie respuestas artificialmente largas. No se especifican el numero de pasos, el tamano del dataset de RL, la composicion de prompts ni si hubo etapas previas de SFT.

## Capacidades

- Generacion de texto en tareas de escritura: ensayos, articulos, textos argumentativos y contenido creativo, orientacion principal del fine-tuning.
- Modo de razonamiento con etiquetas think heredado de Qwen3 (no verificado explicitamente en la card).
- Generacion de codigo y matematicas como capacidades residuales del Qwen3-4B base, no optimizadas por este fine-tuning.
- Soporte de conversaciones multi-turno mediante `apply_chat_template` (se muestra en el ejemplo de uso).
- Multilingue por herencia del Qwen3-4B (no confirmado en la card).
- No se documentan capacidades de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Generacion de ensayos y articulos de opinion: el modelo esta optimizado para redaccion argumentativa; el prompt de ejemplo ("Write an insightful essay...") ilustra el patron de uso con `max_new_tokens=4096`, adecuado para textos largos.
- Creacion de contenido editorial para blogs y newsletters: el fine-tuning con reward contrastivo sobre calidad de escritura lo hace mas adecuado que el base para produccion de textos largos con evaluacion humana en bucle.
- Redaccion asistida en aplicaciones de chat: puede integrarse via `transformers` con `apply_chat_template`, lo que permite exponerlo como endpoint compatible con la API de chat en entornos con GPU de consumo.
- Generacion de guiones y textos creativos: la penalizacion de longitud a nivel de token evita la verbosidad excesiva, util para formatos con limites de palabras.
- Prototipado de investigacion en RL para escritura: al ser un checkpoint de 4B con receta SECRL/GRPO, sirve como punto de partida reproducible para experimentos academicos sobre recompensas en generacion de texto.
- Edicion y reescritura de textos existentes: prompts con instrucciones de reescritura sobre pasajes dados aprovechan la ventana de contexto del base; probablemente adecuado para parrafos y secciones completas, no para documentos enteros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~8 GB en fp16 (4B parametros) y ~4-5 GB en cuantizacion 4-bit, sin contar el overhead de cache KV; estimaciones propias basadas en el tamano, no publicadas por el autor.
- GPU recomendadas: A100 (40/80 GB), H100, L40S y RTX 4090 para servir en fp16; RTX 3090, RTX 4070 Ti o superiores si se usa cuantizacion 4-bit/8-bit.
- Cabe en GPU de consumo: si, con cuantizacion de 8 bits o 4 bits en GPUs con 8 GB o mas de VRAM; en fp16 encaja en 4090 y 3090 sin problemas.
- Opciones de despliegue: transformers (metodo documentado en la card), vLLM, llama.cpp/Ollama (si se generan pesos GGUF) y TGI, aunque la card solo documenta el uso via transformers.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WORDS-4B (este modelo) | 4B | no disponible (herencia Qwen3 ~32k no confirmada) | Escritura / RL con SECRL | Apache 2.0 | Hugging Face + GitHub |
| Qwen/Qwen3-4B | 4B | 32.768 tokens (nativo) | Modelo general chat/razonamiento | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-4B-Thinking-2507 | 4B | 262.144 tokens (version 2507) | Razonamiento extendido | Apache 2.0 | Hugging Face |
| Modelos de escritura 4B en abierto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han encontrado otras alternativas especializadas en escritura de tamano 4B en la informacion disponible; los comparables disponibles son variantes del propio Qwen3-4B.

## Limitaciones y advertencias

- Sesgos de generacion heredados del Qwen3-4B base (idioma, tema, estilo) no auditados en la card.
- Riesgo de alucinacion: no se documenta evaluacion de factualidad; el entrenamiento se centra en calidad de escritura, no en correccion factual, por lo que conviene revisar textos generados que contengan datos concretos.
- No se documentan idiomas soportados tras el fine-tuning; aunque el base es multilingue, el reward de escritura pudo entrenarse solo con prompts en ingles (el ejemplo de uso es en ingles).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion; al derivar de Qwen3-4B (tambien Apache 2.0) no hay restricciones adicionales documentadas.
- Es un modelo base/checkpoint experimental sin evaluaciones publicas ni validacion independiente; no se recomienda usar como modelo unico sin evaluacion propia en la tarea objetivo.
- No hay informacion sobre soporte de tool calling, agentes ni vision; no asumir estas capacidades.
- El tamano de contexto descrito para el base puede verse afectado por el entrenamiento RL si este se hizo con secuencias mas cortas; no existen datos al respecto.

## Enlaces

- Hugging Face: https://huggingface.co/yanhongxi/WORDS-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Codigo del proyecto: https://github.com/Y-Claw/WORDS

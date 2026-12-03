# SerialKicked/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved

## Resumen

Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved es un modelo de lenguaje multimodal (image-text-to-text) derivado de Linux4life/Scarlett-Opus mediante la herramienta Heretic v2.2.0.dev0, que aplica una tecnica de ablation por rangos arbitrarios (Arbitrary-Rank Ablation, ARA) para reducir los rechazos y la censura del modelo original. Lo publica el usuario independiente SerialKicked bajo licencia Apache 2.0, y esta orientado a roleplay, narrativa conversacional y contenido para adultos (etiquetas nsfw, erp, adult, uncensored, abliterated).

El modelo cuenta con 27.356.728.560 parametros (unos 27,4 mil millones) almacenados en safetensors, con un repositorio de 55,6 GB. La arquitectura declarada es qwen3_5, lo que sugiere una base de la familia Qwen 3.5, e incluye 15 tensores MTP (multi-token prediction) preservados integramente respecto al modelo original, un detalle relevante para quienes quieran mantener la decodificacion especulativa nativa. El pipeline declarado es image-text-to-text, por lo que el modelo admite entradas de imagen ademas de texto.

Su relevancia actual es acotada pero especifica: para desarrolladores e investigadores que trabajan en personajes conversacionales, evaluacion de robustez frente a rechazos o estudio de tecnicas de ablation, este modelo ofrece una variante "decensurada" con una divergencia KL muy baja (0,0046) respecto al original y una reduccion de rechazos del 91% segun la model card. No obstante, las descargas (40) y los likes (0) indican una adopcion muy limitada, y la informacion publica sobre contexto, cuantizaciones o datos de entrenamiento es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), familia qwen3_5, con 15 tensores MTP (multi-token prediction) |
| Parametros totales | 27.356.728.560 (aprox. 27,4 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (la model card menciona la etiqueta gguf, pero no se detallan variantes) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); se menciona gguf como etiqueta |

## Arquitectura y entrenamiento

La arquitectura es un transformer multimodal de la familia qwen3_5, con capacidad image-text-to-text, segun los metadatos del repositorio. El detalle mas destacable es la presencia de 15 tensores MTP (multi-token prediction) preservados intactos: capas de proyeccion (mtp.fc), un bloque mlp (down_proj, gate_proj, up_proj), proyecciones de atencion (q_proj, k_proj, v_proj, o_proj), normalizaciones (input_layernorm, post_attention_layernorm, q_norm, k_norm) y normas de pre-fusion (pre_fc_norm_embedding, pre_fc_norm_hidden). Estos tensores permiten decodificacion especulativa nativa, lo que puede aumentar el throughput en inferencia si el runtime los soporta.

El proceso de creacion no es un entrenamiento desde cero, sino una ablation selectiva sobre el modelo base Linux4life/Scarlett-Opus. La herramienta Heretic aplica Arbitrary-Rank Ablation (ARA) con los siguientes parametros: start_layer_index 6, end_layer_index 56, preserve_good_behavior_weight 0,9757, steer_bad_behavior_weight 0,0003, overcorrect_relative_weight 1,1306 y neighbor_count 11, actuando sobre el componente attn.o_proj. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo RLHF o DPO en la cadena de modelos base.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a roleplay y narrativa.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text), lo que permite describir o razonar sobre imagenes de entrada.
- Reduccion drastica de rechazos: la model card reporta 9/100 rechazos frente a 100/100 del original en su protocolo de prueba.
- Modo de razonamiento con etiquetas think: la metrica "Closed Thinking" indica 99/100 respuestas con el bloque de pensamiento cerrado correctamente.
- Capacidad multilingue limitada al ingles segun los metadatos (language: en).
- No se documenta soporte explicito de tool calling, function calling ni uso como agente multi-paso.
- No se documenta soporte de audio ni otras modalidades mas alla de imagen y texto.

## Casos de uso

- Roleplay y personajes conversacionales: el modelo esta afinado para mantener conversaciones multi-turno en ingles con baja tasa de rechazos, lo que lo hace adecuado para chatbots de personajes y narrativa interactiva donde el modelo original bloquearia el contenido.
- Investigacion sobre alineacion y censura: sirve como caso de estudio controlado para medir el efecto de ARA sobre la tasa de rechazos (9/100 frente a 100/100) manteniendo una divergencia KL de 0,0046 respecto al original.
- Evaluacion de tecnicas de decensurado: al preservar los 15 tensores MTP, permite comparar el rendimiento de decodificacion especulativa entre el modelo original y la variante ablacionada sin perder esa capacidad.
- Generacion de ficcion para adultos: la licencia Apache 2.0 y la ausencia de restricciones de contenido declaradas permiten su uso en plataformas de ficcion interactiva, siempre que se cumplan las obligaciones legales de cada jurisdiccion.
- Prototipado de asistentes multimodales: con pipeline image-text-to-text, puede emplearse para experimentar con descripcion de imagenes y dialogos que combinen texto e imagen en entornos de investigacion.
- Analisis de robustez de modelos: util para estudiar como cambia el comportamiento en benchmarks como MMLU (83,49% de precision en el original) tras una ablation agresiva, y para validar que no aparecen bucles (0/100 en el protocolo del autor).

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los del protocolo propio de Heretic y los resultados de MMLU del modelo original (no se aportan los del modelo ablacionado en la informacion disponible).

| Metrica | Este modelo | Modelo original |
|---|---|---|
| Divergencia KL | 0,0046 | 0 (por definicion) |
| Rechazos | 9/100 | 100/100 |
| Respuestas en bucle | 0/100 | 0/100 |
| Pensamiento cerrado | 99/100 | 100/100 |
| MMLU (precision global) | no disponible para este modelo | 0,8349 (83,49%), 5.862/7.021 |

Del MMLU del original se destacan: high_school_government_and_politics 0,9703; high_school_psychology 0,9667; high_school_biology 0,9605; high_school_microeconomics 0,9559; professional_law 0,7146; professional_accounting 0,6993; high_school_mathematics 0,5827. No se han publicado resultados de benchmarks del modelo ablacionado (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 55 GB solo para pesos (27,4 B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica se recomienda 80 GB o mas.
- Cuantizacion a 8 bits: en torno a 28-30 GB de pesos, viable en una A100 40 GB o H100 80 GB.
- Cuantizacion a 4 bits: en torno a 14-16 GB de pesos, potencialmente ejecutable en RTX 4090 (24 GB) o RTX 3090 (24 GB), con margen limitado para contexto largo.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para BF16 sin cuantizar; A100 40 GB o L40S para 8 bits; RTX 4090/3090 para 4 bits.
- Opciones de despliegue: transformers (formato nativo safetensors); llama.cpp u Ollama solo si se generan cuantizaciones GGUF, que la model card etiqueta pero no detalla; vLLM o TGI requeririan verificar compatibilidad con la arquitectura qwen3_5 y los tensores MTP.
- Latencia y throughput: no disponibles. La preservacion de los MTP podria mejorar el throughput si el runtime implementa decodificacion especulativa, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved | 27,4 B | no disponible | Multimodal conversacional decensurado (ARA) | Apache 2.0 | Hugging Face, 40 descargas |
| Linux4life/Scarlett-Opus (base) | no disponible en la informacion | no disponible | Multimodal conversacional con alineacion estandar | no disponible en la informacion | Hugging Face |
| Qwen 3.5 (familia base) | no disponible en la informacion | no disponible | Modelo generalista multimodal | no disponible en la informacion | Hugging Face |

No se dispone de datos suficientes para comparar rendimiento (benchmarks) ni contexto con alternativas concretas de la misma categoria; la informacion proporcionada solo permite comparar el modelo con su base directa en las metricas del protocolo Heretic.

## Limitaciones y advertencias

- Contenido para adultos: el modelo esta disenado explicitamente para roleplay nsfw y erp; no es adecuado para aplicaciones dirigidas a menores ni para entornos sin moderacion.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar afirmaciones falsas con aparente seguridad; la ablation no corrige este comportamiento y podria aumentarlo al reducir los rechazos.
- Sesgos: no se documenta ninguna evaluacion de sesgos; al derivar de un modelo base sin informacion publica sobre su dataset, los sesgos heredados son desconocidos.
- Idioma: solo se declara ingles; el rendimiento en castellano no esta verificado y probablemente sea inferior.
- Contexto: la longitud de contexto no esta documentada, lo que impide planificar su uso en tareas de contexto largo.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado puede infringir normativas locales o las condiciones de servicio de la plataforma de despliegue; el autor no ofrece garantias.
- Procedencia: el modelo lo publica un contribuidor independiente con 40 descargas y 0 likes; no hay validacion externa de las metricas declaradas (9/100 rechazos, KL 0,0046).
- Tecnica de ablation: la reduccion de rechazos mediante ARA puede degradar capacidades de seguridad y de instruccion; el propio autor reporta una pequena perdida en "Closed Thinking" (99/100 frente a 100/100).
- Compatibilidad: la presencia de tensores MTP y la arquitectura qwen3_5 pueden requerir versiones especificas de transformers o runtimes; no se documentan requisitos exactos.

## Enlaces

- Hugging Face: https://huggingface.co/SerialKicked/Scarlett-Opus-Uncensored-Heretic-Native-MTP-Preserved
- Modelo base: https://huggingface.co/Linux4life/Scarlett-Opus
- Heretic (proyecto de ablation): https://heretic-project.org
- Apoyo al autor: https://ko-fi.com/llmfan46

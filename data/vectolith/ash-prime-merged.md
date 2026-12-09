# vectolith/ash-prime-merged

## Resumen

Ash Prime (merged full weights) es un fine-tune del modelo Qwen3-8B desarrollado por el usuario vectolith. Se distribuye como pesos completos ya fusionados (merged), de modo que el adaptador LoRA original publicado en vectolith/ash-prime ha sido integrado en los pesos del modelo base, eliminando la necesidad de cargar PEFT o una libreria de adaptadores. El resultado es un modelo causal de lenguaje autonomo que se carga directamente con `transformers`.

El modelo conserva la arquitectura de Qwen3-8B: 36 capas, tamano oculto de 4096, 32 cabezas de atencion con 8 cabezas KV (GQA) y un vocabulario de 151.936 tokens, con una longitud de contexto de 40.960 tokens. Los pesos se distribuyen en 5 shards de safetensors en bfloat16, con un total de 8.190.735.360 parametros (16,38 GB). De los 399 tensores, 252 recibieron el delta del LoRA durante la fusion, mientras que el resto se mantiene identico al modelo base.

La relevancia de esta publicacion es practica: simplifica el despliegue del fine-tune al eliminar la dependencia de adaptadores y facilita su integracion en pipelines de inferencia estandar (text-generation-inference, vLLM, llama.cpp mediante los GGUF publicados aparte). No obstante, se trata de un modelo recien publicado, sin descargas ni validacion comunitaria, y sin datos publicados sobre el dataset de entrenamiento del adaptador original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only, GQA) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | bfloat16 en el repo principal; GGUF cuantizado publicado aparte (vectolith/ash-prime-GGUF) |
| Idiomas soportados | no disponible (heredados de Qwen3-8B, no declarados en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (5 shards, bf16) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso basado en Qwen3-8B, con 36 capas, hidden size de 4096, 32 cabezas de atencion y 8 cabezas KV (Grouped-Query Attention), vocabulario de 151.936 tokens y contexto de 40.960 tokens. La plantilla de chat de Qwen3 esta incluida en el repositorio.

El entrenamiento consistio en un fine-tuning mediante LoRA sobre el modelo base, cuyo adaptador se publico en vectolith/ash-prime y posteriormente se fusiono en los pesos completos. El `merge_manifest.json` documenta el sha256 de cada shard y confirma que 252 de los 399 tensores recibieron el delta del LoRA. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detalla la innovacion tecnica del adaptador mas alla de la propia fusion de pesos.

## Capacidades

- Generacion de texto conversacional con plantilla de chat incluida (roles user/assistant).
- Razonamiento y generacion de codigo y matematicas, heredados de la base Qwen3-8B (no verificados especificamente para este fine-tune).
- Soporte de contexto largo: hasta 40.960 tokens por ventana.
- Capacidades multilingues: no declaradas explicitamente; dependen de las del modelo base.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking especifico para este fine-tune.

## Casos de uso

- Asistente conversacional de dominio especifico: al ser un fine-tune con plantilla de chat, puede desplegarse como chatbot con `apply_chat_template` para conversaciones multi-turno, aprovechando los 40.960 tokens de contexto para mantener historial extenso.
- Prototipado rapido de aplicaciones LLM: al cargarse directamente con `from_pretrained` sin PEFT, reduce la friccion para integrarlo en notebooks y entornos de experimentacion.
- Procesamiento de documentos largos: la ventana de 40.960 tokens permite resumir o extraer informacion de contratos, informes o transcripciones extensas en una sola pasada.
- Generacion y revision de codigo en pipelines de desarrollo: si el fine-tune preserva las capacidades de Qwen3-8B, puede integrarse en herramientas de asistencia a la programacion mediante la API de transformers o TGI.
- Despliegue en infraestructura propia con cuantizacion: los GGUF publicados aparte permiten ejecutar el modelo en llama.cpp u Ollama para entornos sin GPU de datacenter.
- Servicio de inferencia con text-generation-inference: el tag `endpoints_compatible` y `text-generation-inference` indica que puede servirse mediante TGI para APIs compatibles con endpoints de Hugging Face.
- Base para nuevos fine-tunes: al estar ya fusionado y en safetensors estandar, sirve como punto de partida para entrenamientos posteriores sin gestionar adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,4 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 20-24 GB para contexto moderado y mas para contextos cercanos a 40.960 tokens.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bf16 con contexto limitado.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con margen ajustado; en GPUs de 16 GB o menos sera necesario recurrir a las builds GGUF cuantizadas (Q4, Q5, Q8) publicadas en vectolith/ash-prime-GGUF.
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM, llama.cpp y Ollama mediante GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vectolith/ash-prime-merged | 8,19 B | 40.960 | Apache-2.0 | HF, safetensors + GGUF |
| Qwen/Qwen3-8B (base) | 8,19 B | 40.960 | Apache-2.0 | HF, safetensors + GGUF |
| Llama 3.1 8B | 8,03 B | 131.072 | Llama 3.1 Community License | HF, safetensors + GGUF |
| Mistral 7B v0.3 | 7,24 B | 32.768 | Apache-2.0 | HF, safetensors + GGUF |

La comparativa de rendimiento frente a estos modelos no esta disponible, ya que no se han publicado benchmarks del fine-tune. En terminos de licencia y formato, ash-prime-merged es equivalente a Qwen3-8B (Apache-2.0, safetensors y GGUF), mientras que Llama 3.1 8B ofrece mayor contexto pero con licencia mas restrictiva.

## Limitaciones y advertencias

- Modelo recien publicado (0 descargas, 0 likes) y sin validacion de la comunidad; no hay evidencia publica de su calidad frente al base.
- No se documenta el dataset de fine-tuning ni el proceso de alineacion, por lo que se desconocen sesgos introducidos por el adaptador.
- Riesgo de alucinacion inherente a los modelos de 8B, no evaluado en esta publicacion.
- Idiomas soportados no declarados; el comportamiento multilingue depende del base Qwen3-8B y no esta verificado para este fine-tune.
- La licencia Apache-2.0 se hereda de Qwen3-8B; se debe conservar el aviso del modelo base en los pesos subyacentes.
- El contexto de 40.960 tokens es el del base; no se confirma que el fine-tune mantenga calidad en contextos muy largos.
- No se documentan capacidades de tool calling ni de agentes; no asumirlas en produccion sin evaluacion previa.
- El nombre "Ash Prime" no aporta informacion sobre el dominio de especializacion del fine-tune; conviene evaluarlo en la tarea objetivo antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vectolith/ash-prime-merged
- Adaptador LoRA original: https://huggingface.co/vectolith/ash-prime
- GGUF cuantizados: https://huggingface.co/vectolith/ash-prime-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

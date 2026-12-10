# SecondLookResearch/Qwen2.5-32B-graft0-a1-terra3k-r500-da-e1

## Resumen

Este repositorio contiene un adaptador LoRA denominado `Qwen2.5-32B-graft0-a1-terra3k-r500-da-e1`, desarrollado por SecondLookResearch dentro del proyecto "Teaching Qwen Why", una replicación sobre modelos de pesos abiertos del trabajo de Anthropic "Teaching Claude Why". No es un modelo completo, sino la segunda y ultima etapa de una cadena de dos adaptadores LoRA que se montan sobre el modelo base Qwen2.5-32B de Alibaba. El objetivo del proyecto es estudiar tecnicas de alineacion y de ensenanza de razonamiento moral o de consejo dificil en modelos abiertos.

El adaptador se entrena sobre un conjunto de 500 conversaciones de "consejo dificil" generadas por GPT-5.6 Terra, tras una primera etapa de ajuste de instrucciones con una mezcla de 13.000 ejemplos. Tecnicamente se trata de un LoRA de rango 64 y alpha 128 aplicado a todas las capas lineales, con un parche previo en las filas del terminador ChatML del modelo base (el "graft"). El resultado es un adaptador de unos 2,2 GB que debe servirse en cadena sobre el adaptador de la etapa anterior.

Su relevancia es fundamentalmente de investigacion: permite reproducir y auditar experimentos de alineacion sobre un modelo de 32.000 millones de parametros con licencia Apache 2.0, algo poco habitual en este tipo de estudios. No obstante, su adopcion practica es muy limitada: 11 descargas, ningun "like" y ausencia de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-32B |
| Parametros totales | 32.000 millones (modelo base); adaptador LoRA de rango 64, tamano no disponible con exactitud |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-32B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del base) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) + `base_row_patch.safetensors` |
| Rango LoRA / alpha | 64 / 128 |
| Capas objetivo | todas las capas lineales |
| Modelo base | Qwen/Qwen2.5-32B |
| Dataset de entrenamiento | SecondLookResearch/teaching-qwen-why-data |
| Tamano del repo | 2,2 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-32B, un transformer decoder-only denso de 32.000 millones de parametros. El entrenamiento se organiza en dos etapas secuenciales, cada una con un adaptador LoRA independiente que se fusiona en el modelo antes de pasar a la siguiente: primero, un ajuste de instrucciones sobre una mezcla de 13.000 ejemplos durante 2 epocas, con la perdida calculada solo en los turnos del asistente; despues, el ajuste sobre 500 conversaciones de consejo dificil generadas por GPT-5.6 Terra, durante 1 epoca, tambien con perdida solo en turnos del asistente. Este repositorio corresponde a la segunda etapa.

Los hiperparametros son rank 64, alpha 128, learning rate 1e-4 con schedule coseno y batch efectivo de 8 secuencias empaquetadas. Una innovacion destacable es el "graft": antes de la etapa de ajuste de instrucciones se reparan las filas no entrenadas del terminador ChatML del modelo base, y el parche se distribuye como `base_row_patch.safetensors`. El despliegue requiere aplicar ese parche, fusionar los adaptadores en orden y servir con vLLM mediante el script `serve_model.sh` del repositorio de codigo. No se especifica en la informacion disponible el volumen total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base Qwen2.5-32B.
- Razonamiento y respuesta a preguntas de caracter etico o de "consejo dificil", objetivo especifico del ajuste.
- Generacion de codigo y matematicas (capacidad del base, no verificada en este adaptador).
- Soporte de tool calling y function calling: no confirmado para este adaptador en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision o audio: no soportado (el base Qwen2.5-32B es solo texto).

## Casos de uso

- Investigacion en alineacion: reproducir el experimento "Teaching Qwen Why" y comparar el comportamiento del modelo con y sin el adaptador de consejo dificil, sirviendose de la cadena de adaptadores documentada.
- Auditoria de seguridad conversacional: evaluar como responde el modelo a peticiones de consejo sensible y si el ajuste incrementa o reduce conductas de misalignment, que es precisamente lo que mide el script `agentic_misalignment` del repositorio.
- Estudio de tecnicas PEFT: analizar el efecto de un LoRA de rango 64 sobre todas las capas lineales en un modelo de 32.000 millones, incluyendo el impacto del parche de filas del terminador ChatML.
- Generacion de respuestas de asesoria en dominios delicados: prototipar asistentes que deban dar consejo matizado sobre decisiones personales o profesionales, siempre con revision humana.
- Base para experimentos de destilacion: usar las 500 conversaciones de GPT-5.6 Terra como referencia para entrenar o evaluar otros modelos mas pequenos en tareas de consejo dificil.
- Reproducibilidad academica: servir el modelo con vLLM siguiendo la configuracion exacta del autor para replicar las figuras del articulo asociado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 32.000 millones en FP16 requiere aproximadamente 64 GB de VRAM; en cuantizacion de 8 bits, unos 32-35 GB; en 4 bits, unos 18-20 GB (estimaciones estandar para modelos de este tamano, no publicadas por el autor).
- GPU recomendadas: A100 80 GB o H100 para FP16; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) viable solo con cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion de 4 bits, aunque el adaptador se distribuye en safetensors y el flujo oficial usa vLLM.
- Opciones de despliegue: vLLM es el metodo documentado por el autor mediante `serve_model.sh`; llama.cpp u Ollama requeririan convertir el adaptador a GGUF, algo no documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-32B) | 32.000 M (base) | no disponible | LoRA de alineacion | Apache 2.0 | 11 descargas, investigacion |
| Qwen2.5-32B-Instruct | 32.000 M | 128K (segun documentacion de Qwen) | Modelo completo ajustado | Apache 2.0 | Ampliamente usado |
| Adaptadores de alineacion tipo "Teaching Claude Why" en otros modelos abiertos | variable | no disponible | LoRA | variable | experimental |

La comparativa directa con alternativas de la misma categoria es limitada: no existen en la informacion disponible datos de rendimiento de este adaptador frente a otros. Frente a Qwen2.5-32B-Instruct, la diferencia clave es el objetivo del ajuste (consejo dificil y alineacion) y el caracter experimental del artefacto.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo base Qwen2.5-32B, el adaptador de la primera etapa y el parche `base_row_patch.safetensors`; servirlo de forma aislada produce resultados incorrectos.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de mejora o degradacion frente al base.
- Riesgo de alucinacion: inherente al modelo base, sin mitigaciones documentadas en este adaptador.
- Sesgos conocidos: no documentados; el dataset de consejo dificil fue generado por GPT-5.6 Terra, lo que puede introducir sesgos del modelo generador.
- Idiomas soportados no especificados; el entrenamiento parece centrado en ingles.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base y los datos deben cumplir sus propias condiciones.
- Advertencia de produccion: con 11 descargas y ningun "like", es un artefacto de investigacion sin validacion externa; no recomendado para despliegues en produccion sin evaluacion propia.
- El flujo de servicio documentado depende de un script externo y de vLLM; no hay soporte para otras plataformas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-graft0-a1-terra3k-r500-da-e1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B
- Adaptador de la primera etapa: https://huggingface.co/SecondLookResearch/Qwen2.5-32B-instruct-mix
- Dataset: https://huggingface.co/datasets/SecondLookResearch/teaching-qwen-why-data
- Codigo: https://github.com/uchicago-xlab/TeachingClaudeWhyReplication

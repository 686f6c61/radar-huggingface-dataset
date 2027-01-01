# vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-30-LoRA

## Resumen

LLaDA-8B-Instruct-LLMSurgeon-30-LoRA es un adaptador LoRA secuencial publicado por el usuario vanshnawander sobre el checkpoint podado vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-30, derivado a su vez de LLaDA-8B-Instruct. LLaDA es una familia de modelos de difusion para lenguaje (no autorregresivos) de 8.000 millones de parametros; este repositorio contiene el adaptador entrenado en tres fases (WikiText-2, C4 y Alpaca) y ya fusionado en el checkpoint podado, con los factores LoRA enmascarados para que las filas y columnas eliminadas por la poda permanezcan exactamente a cero.

La relevancia de esta ficha es metodologica: documenta una receta reproducible de poda estructural (LLM Surgeon) combinada con ajuste fino secuencial mediante LoRA sobre un modelo de difusion de lenguaje, e incluye evaluaciones completas en BF16 con semilla fija y configuracion de muestreo registrada (MC=128, batch 32, 512 pasos de denoising para generacion). El autor advierte que las puntuaciones de benchmarks se publican por separado y que los pesos evaluados estan fijados por revision.

El repositorio ocupa 16,3 GB, cuenta con 153 descargas y 1 me gusta en el momento de la consulta, y no declara licencia ni idiomas soportados en los metadatos. Requiere cargarse con `trust_remote_code=True` por el codigo personalizado asociado a la arquitectura LLaDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusion para lenguaje (LLaDA), no autorregresiva; adaptador LoRA fusionado sobre checkpoint podado con LLM Surgeon |
| Parametros totales | No disponible (el ID sugiere 8B en el modelo base, pero el recuento del checkpoint podado no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base LLaDA-8B-Instruct usa bloques de 512 tokens en la evaluacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (con codigo personalizado, `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El modelo parte de LLaDA, un transformer de difusion enmascarada para generacion de texto que produce secuencias mediante pasos iterativos de denoising en lugar de decodificacion autorregresiva token a token. La evaluacion del autor indica que HumanEval y tinyGSM8k se generan con 512 tokens y 512 pasos de denoising, con un unico bloque de 512 tokens para LLaDA.

Sobre el checkpoint podado con LLM Surgeon se entrenó un adaptador LoRA de forma secuencial en tres conjuntos: primero WikiText-2, despues C4 y finalmente Alpaca. El adaptador final se fusiona en el checkpoint podado y los factores LoRA se enmascaran para preservar en cero exacto las filas y columnas eliminadas por la poda, replicando el comportamiento del LoRA propio de LLM Surgeon. Los adaptadores intermedios y finales se conservan bajo `adapters/`, y la configuracion y las revisiones de codigo fuente quedan registradas en `finetune_manifest.json`. El autor indica que la verificacion de recarga y forward paso correctamente.

## Capacidades

- Generacion de texto mediante difusion de tokens (denoising iterativo), no decodificacion autorregresiva clasica.
- Evaluacion en tareas de comprension lectora y sentido comun (ARC-Challenge, ARC-Easy, BoolQ, OpenBookQA, PIQA, WinoGrande) y modelado de lenguaje (perplejidad en C4 y WikiText-2).
- Evaluacion en razonamiento matematico elemental (tinyGSM8k en modo 5-shot integrado).
- Evaluacion en generacion de codigo (HumanEval, con 512 tokens y 512 pasos de denoising), aunque sin resultado publicado en la tabla.
- Ajuste de instrucciones mediante la fase Alpaca del adaptador LoRA.
- Soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en modelos de difusion para lenguaje: permite reproducir la receta de poda (LLM Surgeon) y el ajuste LoRA secuencial sobre LLaDA-8B-Instruct para estudiar el impacto de la poda en perplejidad y tareas de sentido comun.
- Experimentos de eficiencia computacional: el checkpoint podado reduce el coste de inferencia respecto al modelo base, por lo que resulta util para medir calidad frente a ahorro de memoria y latencia en entornos de investigacion.
- Estudio de tecnicas de adaptacion no autorregresivas: la fusion con enmascarado de filas y columnas provee un caso real de como combinar poda estructural con LoRA sin reintroducir pesos en canales eliminados.
- Evaluacion comparativa de benchmarks con protocolo estricto: las tablas incluyen configuracion completa (BF16, semilla 42, MC=128, batch 32, zero-shot y 5-shot), util para auditorias y replicaciones.
- Generacion de codigo asistida en entornos controlados: aunque el resultado de HumanEval no esta publicado en la tabla, el modelo provee infraestructura para ejecutar evaluaciones generativas con 512 pasos de denoising y comparar coste frente a modelos autorregresivos.
- Base para proyectos de ajuste de dominio sobre tareas de texto en espanol o multilingues: el autor no documenta idiomas, por lo que conviene validar el comportamiento con C4/WikiText-2 y datos propios antes de usar en produccion.

## Benchmarks y rendimiento

Evaluaciones completadas en BF16, semilla 42, MC=128 y batch 32, con pesos fijados en la revision e2d1e845cb37. Zero-shot salvo tinyGSM8k (5-shot integrado).

| Benchmark | Metrica | Valor |
|---|---|---:|
| ppl:c4 | perplexity | 24,092057 |
| ppl:wikitext2 | perplexity | 12,080866 |
| arc_challenge | acc | 0,411263 |
| arc_challenge | acc_norm | 0,446246 |
| arc_easy | acc | 0,650673 |
| arc_easy | acc_norm | 0,622054 |
| boolq | acc | 0,835168 |
| openbookqa | acc | 0,266000 |
| openbookqa | acc_norm | 0,386000 |
| piqa | acc | 0,695865 |
| piqa | acc_norm | 0,684984 |
| tinyGSM8k | exact_match (strict) | 0,105210 |
| tinyGSM8k | exact_match (flexible) | 0,108887 |
| winogrande | acc | 0,657459 |

Los archivos JSON crudos por benchmark estan disponibles en el repositorio. Segun la model card, un benchmark ausente esta pendiente, no es cero. No hay comparativa con modelos similares publicada en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 16,3 GB y el ID apunta a un modelo base tipo 8B podado, pero el recuento de parametros del checkpoint no esta verificado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; para modelos de este orden (checkpoint de 16,3 GB en BF16) suele requerir GPUs de al menos 24-48 GB o cuantizacion, pero no hay datos en la fuente.
- Opciones de despliegue: carga mediante `transformers` con `AutoModel.from_pretrained(..., trust_remote_code=True)`; soporte para vLLM, llama.cpp, Ollama o TGI no documentado.
- Latencia y throughput: no disponibles; la generacion con 512 pasos de denoising implica un coste sustancialmente mayor que la decodificacion autorregresiva de 512 tokens, aunque no se publican tiempos medidos.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en el repositorio para contrastar este checkpoint con modelos equivalentes (LLaDA-8B-Instruct sin podar, u otros modelos podados). La siguiente tabla resume los datos disponibles para la comparacion.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---:|---|---|---|
| LLaDA-8B-Instruct-LLMSurgeon-30-LoRA | no disponible (base 8B) | no disponible | no disponible | Hugging Face |
| LLaDA-8B-Instruct | no disponible | no disponible | no disponible | Hugging Face (referencia) |
| Otros modelos podados con LLM Surgeon | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no declara licencia ni idiomas soportados; antes de un uso comercial conviene confirmar la licencia del modelo base y de los datasets (WikiText-2, C4, Alpaca).
- El checkpoint ha sido podado con LLM Surgeon: la poda estructural puede degradar capacidades en tareas no evaluadas y, sobre todo, en generacion generativa, donde no hay resultado publicado de HumanEval.
- La evaluacion en razonamiento matematico (tinyGSM8k) es baja (exact-match en torno al 10 %), lo que indica limitaciones en aritmetica de varios pasos.
- El autor indica que los benchmarks se publican por separado y que los pesos evaluados dependen de la revision fijada; actualizar la model card no cambia los pesos evaluados.
- La arquitectura LLaDA requiere `trust_remote_code=True`, lo que implica ejecutar codigo personalizado del repositorio.
- El proceso de denoising con 512 pasos y 512 tokens puede ser lento y costoso frente a modelos autorregresivos; el autor no publica latencia ni throughput.
- No hay datos sobre sesgos, alucinacion ni cobertura multilingue en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-30-LoRA
- Modelo base intermedio: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-LLMSurgeon-30
- Archivos de evaluacion (JSON crudos): incluidos en el repositorio bajo `eval/e2d1e845cb37f8a8c8a78adc2e537f40246f7c37/fcd7a3a2c0cc/`
- Adaptadores intermedios y finales: directorio `adapters/` del repositorio
- Manifiesto de entrenamiento: `finetune_manifest.json` del repositorio
- Otros enlaces (paper, blog, repositorio de codigo, demo): no disponibles en la informacion proporcionada.

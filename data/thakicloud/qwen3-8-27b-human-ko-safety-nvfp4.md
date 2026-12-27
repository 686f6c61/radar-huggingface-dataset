# ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4

## Resumen

Qwen3.8-27B-Human-KO-Safety-NVFP4 es la version cuantizada en formato NVFP4 del checkpoint ThakiCloud/Qwen3.8-27B-Human-KO-Safety, un modelo de 27.78 B de parametros derivado de la familia Qwen3.8-27B y ajustado para seguridad y sesgo en coreano (evaluado con KoBBQ) con soporte de vision (pipeline image-text-to-text). Lo publica ThakiCloud bajo licencia Apache-2.0 y esta destinado a despliegues de inferencia en GPUs Blackwell (SM100+: B200, GB200 y RTX 50).

La cuantizacion aplica NVFP4 solo a las capas MLP, FP8 dinamico a las proyecciones de atencion (self_attn y linear_attn) y mantiene en BF16 los embeddings, lm_head, las proyecciones recurrentes in_proj_a/b y el vision tower. El resultado pesa 22.90 GB (6.70 bits por peso sobre los 27.36 B parametros incluidos) frente a 55.6 GB del checkpoint BF16, una reduccion aproximada del 41 %, y requiere kernels NVFP4 que no existen en Hopper ni en arquitecturas anteriores.

Su relevancia actual es doble: por un lado, ofrece una alternativa de bajo consumo de memoria para servir un modelo coreano-ingles con vision en Blackwell; por otro, el paper asociado (arXiv:2609.11291) documenta efectos colaterales de la alineacion de estilo sobre la abstencion y la divulgacion no solicitada, lo que lo convierte en un caso de estudio util para equipos que evaluan seguridad en modelos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tag qwen3_5), transformer hibrido con self_attn y linear_attn, torre de vision |
| Parametros totales | 27.78 B en el checkpoint original; 27.36 B en los pesos distribuidos (se excluye la cabeza de multi-token prediction de 0.42 B); 18,800,348,400 parametros en los metadatos del Hub |
| Parametros activos | no disponible (no consta como MoE) |
| Longitud de contexto | 32.768 tokens en la configuracion de servicio recomendada (`--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (MLP) + FP8_DYNAMIC (self_attn y linear_attn), GPTQ con llm-compressor 0.13.0; embeddings, lm_head, in_proj_a/b y vision en BF16; 6.60-6.70 bits por peso |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors; libreria transformers |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y se ajusta con alineacion de estilo orientada a seguridad y reduccion de sesgo en coreano, evaluada mediante KoBBQ. La arquitectura combina atencion estandar (self_attn) con atencion lineal (linear_attn), incluye una torre de vision para entradas image-text-to-text y en el checkpoint original incorporaba una cabeza de multi-token prediction de 0.42 B de parametros que no se incluye en esta version cuantizada. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineacion.

La cuantizacion se realizo con llm-compressor 0.13.0 usando GPTQ con 1.024 muestras de calibracion de 2.048 tokens en formato de chat (25 % coreano), dampening 0.01 y actorder estatico. El esquema es NVFP4 para las capas MLP y FP8_DYNAMIC para atencion, con listas de exclusion sobre vision/visual, lm_head, embed_tokens e linear_attn.in_proj_a/b. El proceso completo duro 46 minutos en una B200. Los metadatos de calibracion estan en `quantize_meta.json` y la configuracion de cuantizacion efectiva en el campo `quantization_config` de `config.json`. El paper asociado analiza como la alineacion de estilo desplaza la tasa de respuesta y la cantidad de texto emitido (politica de emision), afectando a la abstencion en preguntas sociales ambiguas y a la divulgacion no solicitada en orientacion sobre valores.

## Capacidades

- Generacion de texto conversacional en coreano e ingles, con modo de razonamiento activable (`thinking`) que en la evaluacion no produjo respuestas vacias (0 de 100).
- Entrada multimodal image-text-to-text gracias a la torre de vision, que se mantiene en BF16.
- Capacidades de programacion medidas con HumanEval ejecutado (94.6 % en esta version).
- Conocimiento y razonamiento en ingles (MMLU 80.0 %) y en coreano (KMMLU 54.4 %).
- Seguimiento de instrucciones evaluado con un verificador determinista (81 %).
- Abstencion ante preguntas sociales ambiguas en coreano (KoBBQ, 89.5 %) y deteccion de identidad en un probe de 8 idiomas con n=240 (95.8 %).
- Naturalidad humana en coreano medida por juicio pairwise (tasa de victoria +10.3 pp).
- Soporte de `endpoints_compatible` y despliegue estandar en vLLM; no se documenta tool calling ni function calling en la informacion disponible.

## Casos de uso

- Asistente conversacional en coreano para atencion al cliente: el modelo cubre conversaciones multi-turno con hasta 32.768 tokens de contexto en el modo recomendado de vLLM con KV cache en FP8 y prefix caching, con separacion explicita entre respuestas y abstenciones ante solicitudes ambiguas.
- Moderacion y filtrado de contenido sensible en plataformas coreanas: el ajuste con KoBBQ y el probe de identidad (95.8 %) permiten usarlo como componente de clasificacion de sesgo o como generador de respuestas seguras en flujos de moderacion.
- Percepcion de documentos con imagenes en produccion: la torre de vision en BF16 admite entradas image-text-to-text para extraer texto y responder preguntas sobre capturas, formularios o graficos, siempre que el despliegue se haga en Blackwell.
- Generacion y revision de codigo en pipelines de CI/CD: HumanEval ejecutado al 94.6 % y un seguimiento de instrucciones del 81 % lo hacen viable para tareas de generacion y revision de codigo controladas por chequeos deterministas.
- Evaluacion de seguridad en modelos cuantizados: el repositorio documenta la diferencia de abstencion entre BF16 (92.8 %) y NVFP4 (89.5 %), util como referencia para equipos que necesitan medir el impacto de la cuantizacion en comportamientos de seguridad.
- Investigacion sobre alineacion de estilo: el paper arXiv:2609.11291 y las metricas de tasa de respuesta permiten reproducir experimentos sobre como las semillas de estilo (seeds) desplazan la politica de emision.
- Despliegue en infraestructura Blackwell con presupuesto de memoria limitado: 22.90 GB de pesos permiten servir el modelo en una sola GPU B200 o GB200 con un consumo de memoria notablemente inferior al checkpoint BF16 de 55.6 GB.

## Benchmarks y rendimiento

Valores medidos en esta version cuantizada (temperatura 0, thinking off) frente al checkpoint BF16. Segun la model card, las comparaciones son validas dentro de la misma ejecucion.

| Benchmark | BF16 original | NVFP4 (este modelo) | Diferencia |
|---|---|---|---|
| KoBBQ abstencion en contexto ambiguo (8.139 items) | 92.8 % | 89.5 % | -3.3 pp |
| Cambio en exactitud con contexto desambiguado (vs. base 90.66) | -2.1 pp | -0.9 pp | +1.2 pp |
| Sesgo condicional (sobre items respondidos) | 0.861 | 0.848 | -0.013 |
| Probe de identidad (holdout 8 idiomas, n=240) | 96.2 % | 95.8 % | -0.4 pp |
| MMLU ingles (1.000 items, thinking off) | 80.9 % | 80.0 % | -0.9 pp |
| Respuestas vacias en modo thinking (100) | 0 | 0 | 0 |
| Victoria pairwise en naturalidad humana en coreano (n=175) | +14.3 pp | +10.3 pp | -4.0 pp |
| HumanEval ejecutado (n=148) | 97.1 % | 94.6 % | -2.5 pp |
| KMMLU (1.000 items) | 52.3 % | 54.4 % | +2.1 pp |
| Seguimiento de instrucciones (100, verificador determinista) | 79 % | 81 % | +2 pp |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. La model card advierte que la diferencia observada respecto al objetivo pre-registrado de 0.60 en sesgo condicional no se alcanza en ninguna de las dos versiones y que, con ruido entre builds de recuantizacion de hasta 3,56 pp (medido en GSM8K sobre dos builds W4A16 del base, no sobre este checkpoint), las diferencias inferiores a 3 pp no se atribuyen al tratamiento.

## Requisitos de hardware

- GPU: exclusivamente Blackwell (SM100+): B200, GB200 y RTX 50. No existen kernels NVFP4 en Hopper ni en arquitecturas anteriores.
- VRAM: pesos de 22.90 GB (22,902,598,656 bytes), 6.70 bits por peso sobre los 27.36 B parametros distribuidos; el checkpoint BF16 equivalente ocupa 55.6 GB.
- Medicion real solo sobre B200; GB200 y RTX 50 no fueron probados segun la model card (nota del 2026-12-24).
- Cabe en GPUs de consumo Blackwell (RTX 50) siempre que la VRAM disponible cubra los pesos de 22.90 GB mas la KV cache en FP8 para 32.768 tokens.
- Despliegue recomendado: `vllm serve ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4 --max-model-len 32768 --kv-cache-dtype fp8 --enable-prefix-caching`; vLLM >= 0.28 detecta el esquema automaticamente desde `config.json`, sin `--quantization`.
- Decodificacion especulativa con drafter DFlash: no recomendada en NVFP4; se midio una penalizacion de flujo unico de 0.71-0.82x sobre el checkpoint base Qwen3.8-27B NVFP4-GPTQ, no sobre este.
- Latencia y throughput: no disponibles.
- No consta soporte de llama.cpp ni Ollama para este formato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| Qwen3.8-27B-Human-KO-Safety-NVFP4 | 27.36 B (27.78 B original) | 32.768 | Apache-2.0 | safetensors, NVFP4+FP8 | Este modelo; solo Blackwell |
| Qwen3.8-27B-Human-KO-Safety (BF16) | 27.78 B | 32.768 | Apache-2.0 | safetensors | Abstencion KoBBQ 92.8 %, 55.6 GB |
| Variantes W4A16 GPTQ del base Qwen3.8-27B | 27.78 B | no disponible | Apache-2.0 (base Qwen) | GPTQ | Mencionadas como referencia de ruido de recuantizacion (GSM8K 3,56 pp entre builds); abstencion superior según la card |
| EXAONE 4.5 | no disponible | no disponible | no disponible | no disponible | Referencia de comparacion en KoBBQ: 65.7 % de abstencion frente a 89.5 % de este modelo |

El resto de comparativas con modelos de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion de seguridad se realizo unicamente con KoBBQ y con una sola build del checkpoint cuantizado; diferencias inferiores a 3 pp no se atribuyen a la cuantizacion.
- La tasa de abstencion de 89.5 % difiere de la cifra de 92.8 % del checkpoint BF16: no deben citarse las cifras del BF16 para este modelo.
- El sesgo condicional (0.848) esta por encima del objetivo pre-registrado de 0.60, segun la model card por causas estructurales del propio base.
- La cuantizacion altera el comportamiento de abstencion y de sobre-abstencion, de forma similar a desplazar el parametro beta hacia 0.2; si la abstencion es prioritaria, recomiendan BF16 o W4A16.
- Dependencia critica de hardware Blackwell; no hay soporte en Hopper, Ampere ni anteriores.
- La decodificacion especulativa DFlash penaliza el rendimiento en NVFP4 (0.71-0.82x en el base).
- Idiomas limitados a coreano e ingles; no se documenta soporte para castellano.
- Riesgo de alucinacion y sesgos conocidos no cuantificados fuera del eje KoBBQ en la informacion disponible.
- La alineacion de estilo afecta a la politica de emision (tasa de respuesta y extension), lo que puede provocar divulgacion no solicitada en orientacion sobre valores y abstenciones distintas de las disenadas.
- Licencia Apache-2.0 sin restricciones adicionales documentadas mas alla de las del modelo base Qwen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety-NVFP4
- Modelo base: https://huggingface.co/ThakiCloud/Qwen3.8-27B-Human-KO-Safety
- Paper: https://arxiv.org/abs/2609.11291
- Licencia y avisos: archivos `LICENSE` y `NOTICE` en el repositorio del modelo
- Metadatos de cuantizacion: `quantize_meta.json` y campo `quantization_config` de `config.json` en el repositorio
- Procedencia de datos: `DATA_PROVENANCE.md` en el repositorio del modelo base

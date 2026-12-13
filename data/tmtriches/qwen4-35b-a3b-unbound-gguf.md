# TmTriches/Qwen4-35B-A3B-Unbound-GGUF

## Resumen

Qwen4-35B-A3B-Unbound-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-Unbound, una variante "abliterated" (sin capa de rechazo) del Qwen4-35B-A3B de Alibaba. La publica el usuario TmTriches a partir de los pesos BF16 de nokeepai/Qwen4-35B-A3B-Unbound, que a su vez deriva del modelo base de Qwen. El modelo esta pensado para ejecucion local con llama.cpp, LM Studio, Ollama o Unsloth Desktop, con soporte de vision (image-text-to-text) y decodificacion especulativa MTP.

La relevancia de esta ficha es doble: por un lado documenta una cuantizacion GGUF con separacion Main/PLE (per-layer embeddings o Engram) que permite reutilizar tablas de embeddings y torre de vision sin redescargar; por otro lado advierte de que el modelo ha sido "abliterated", es decir, se le ha eliminado la capa de seguridad, y responde a instrucciones daninas que el modelo original rechaza. Esto lo hace inadecuado para despliegue directo a usuarios finales sin moderacion propia.

El nombre comercial indica 35B-A3B (35 mil millones de parametros totales, 3 mil millones activos, arquitectura MoE), pero el dato real de safetensors reportado en Hugging Face es de 56.376.690.560 parametros totales, discrepancia que conviene tener en cuenta. La longitud de contexto anunciada en la model card es de 1M tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con vision tower y MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 56.376.690.560 (dato real de safetensors); el nombre comercial indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la informacion disponible) |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_M, Q3_K_M, Q3_K_S, RCO-IQ3_S, IQ3_XXS, RCO-IQ3_XXS, IQ2_M; PLE en BF16, Q8_0, Q5_1, Q5_0, IQ4_NL; vision en BF16 y Q8_0; MTP en Q8_0 |
| Idiomas soportados | 18 idiomas segun la model card (correccion multilingue con 0.0% de chino residual); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE), en la que solo una fraccion de los parametros se activa por token (3B activos sobre 35B nominales, aunque el recuento real de safetensors asciende a 56.376.690.560). Incorpora una torre de vision para entrada image-text-to-text y un modulo MTP (multi-token prediction) que actua como drafter para decodificacion especulativa, identificado en la model card como actualizacion "1207" con el bloque blk.40 embebido en cada cuantizacion y un drafter MTP independiente.

La variante Unbound ha sido sometida a un proceso de "abliteration", que elimina o neutraliza la capa de rechazo del modelo original. La model card reporta una correccion multilingue con 0.0% de chino residual en 18 idiomas, 4.19 en RP-Bench R4 y 78.9% en unboundBench v3 con 0.2% de rechazos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional y roleplay, con ajuste especifico para personajes y dialogos multi-turno.
- Razonamiento y codigo con contexto de hasta 1M tokens, segun la model card.
- Vision: pipeline image-text-to-text, con torre de vision intacta respecto al modelo stock (ChartQA 80%, MMMU 52% reportados).
- Decodificacion especulativa mediante MTP "1207" para acelerar la inferencia.
- Capacidades multilingues en 18 idiomas con correccion de deriva linguistica.
- Modo "uncensored": responde a instrucciones que el modelo stock rechaza, sin capa de seguridad.
- Compatibilidad con llama.cpp, LM Studio, Ollama y Unsloth Desktop.
- Soporte de separacion Main/PLE (Engram) para intercambiar precision de embeddings sin redescargar el modelo completo.
- No se especifica soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Roleplay y narrativa interactiva local: el modelo esta ajustado para conversaciones de personaje con contexto largo (1M tokens) y una puntuacion de 4.19 en RP-Bench R4, adecuado para SillyTavern (la model card incluye un preset listo para importar).
- Investigacion sobre seguridad y alineacion: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin capa de rechazo y evaluar mecanismos de moderacion externos.
- Despliegue local en estaciones de trabajo con 24-32 GB de VRAM: la cuantizacion Q4_K_M (34.74 GiB totales, 23.2 GB en el shard principal) es la recomendada como "daily driver" para uso personal.
- Procesamiento de documentos largos con vision: la torre de vision permite extraer informacion de graficos e imagenes (ChartQA 80%) combinada con contexto de 1M tokens para analisis de informes extensos.
- Generacion de codigo en local con contexto amplio: util para repositorios grandes donde se necesita arrastrar mucho contexto, aunque sin garantias de tool calling.
- Experimentacion con decodificacion especulativa: el MTP "1207" independiente permite medir aceleraciones en llama.cpp con distintas configuraciones de drafter.
- Prototipado de asistentes multilingues: los 18 idiomas con 0.0% de deriva al chino facilitan pruebas de conversacion en varios idiomas sin fugas linguisticas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| RP-Bench R4 | 4.19 | Reportado en model card |
| unboundBench v3 | 78.9% | Con 0.2% de rechazos |
| ChartQA (vision) | 80% | Torre de vision stock |
| MMMU (vision) | 52% | Torre de vision stock |
| Deriva linguistica | 0.0% chino residual | En 18 idiomas |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada segun cuantizacion (total Main + PLE):
  - Q8_0: 55.88 GiB (64-96 GB unificados o multi-GPU).
  - Q6_K: 49.68 GiB (64 GB RAM o 48-64 GB VRAM).
  - Q5_K_M: 40.19 GiB (48 GB VRAM o 64 GB RAM).
  - Q4_K_M: 34.74 GiB (24-32 GB VRAM + 32-64 GB RAM), recomendado.
  - IQ4_XS: 30.01 GiB (12-24 GB VRAM + 32 GB RAM).
  - IQ3_M: 29.30 GiB (16-24 GB VRAM).
  - IQ2_M: 23.77 GiB (24-32 GB en portatiles de gama alta).
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K; RTX 4090 (24 GB) o RTX 3090 para Q4_K_S, IQ4_XS e IQ3_M con offload parcial a RAM; configuraciones multi-GPU para precisiones altas.
- Cabe en GPU de consumo: si, en RTX 4090/3090 con cuantizaciones de 4 bits o inferiores, apoyandose en RAM del sistema para el shard PLE.
- Opciones de despliegue: llama.cpp (verificado con llama-completion), LM Studio, Ollama, Unsloth Desktop; soporte de `--ple` para intercambiar tablas Engram y `--mmproj` para vision.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound (este) | 56.4B reales (3B activos) | 1M | Apache-2.0 | Abliterated, vision, MTP, GGUF |
| Qwen4-35B-A3B (stock) | 35B nominales (3B activos) | 1M | Apache-2.0 | Con capa de seguridad, sin abliteration |
| Modelos MoE abliterated comparables | no disponible | no disponible | no disponible | No se dispone de datos de alternativas equivalentes en la informacion |

No se dispone de informacion suficiente para comparar rendimiento numerico con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo abliterated: responde a instrucciones daninas que el modelo stock rechaza; no debe desplegarse a usuarios finales sin una capa de moderacion propia.
- Riesgo elevado de alucinacion y de contenido inapropiado en produccion.
- Sesgos: no documentados en la informacion disponible, pero heredados del modelo base y potencialmente amplificados por la eliminacion de la capa de rechazo.
- Discrepancia entre el nombre comercial (35B) y el recuento real de safetensors (56.4B), lo que afecta a la estimacion de memoria.
- La lista concreta de los 18 idiomas no esta disponible.
- Requiere gestion manual de dos shards (Main + PLE) y, opcionalmente, del drafter MTP y del proyector de vision.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de capa de seguridad traslada al desplegador toda la responsabilidad legal y etica.
- No se especifica soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/TmTriches/Qwen4-35B-A3B-Unbound-GGUF
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Labs del autor del modelo base: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Banner del modelo: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/resolve/main/assets/qwen4-unbound-banner-16x9.png

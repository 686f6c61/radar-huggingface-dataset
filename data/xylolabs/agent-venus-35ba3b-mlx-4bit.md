# Xylolabs/Agent-Venus-35BA3B-MLX-4bit

## Resumen

Agent-Venus-35BA3B-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo inclusionAI/Agent-Venus-35BA3B, publicada por Xylolabs para su uso con mlx-lm y oMLX en hardware de Apple Silicon. El modelo base pertenece a la familia Agent-Venus del Venus Team de Ant Group, pensada para agentes multimodales con mezcla de expertos (MoE) orientados al uso de herramientas, ficheros, navegadores y aplicaciones de escritorio.

El modelo base deriva de Qwen4-35B-A3B y cuenta con 35 000 millones de parametros totales y 3 000 millones activos por token, lo que reduce el coste computacional por paso de generacion. Incluye un drafter MTP (multi-token prediction) de 913 MB en `model-mtp.safetensors` para decodificacion especulativa, y el repositorio ocupa 35,73 GB, repartido en pesos safetensors en 4 bits.

Esta version cuantizada es relevante porque permite ejecutar en equipos Apple de memoria unificada un agente de 35B de parametros totales con calidad cercana al modelo original en BF16: la divergencia KL media frente al BF16 es de 0,1305 y la coincidencia top-1 del siguiente token es del 89,3 %. La cuantizacion es solo de texto, aunque el modelo base se describe como multimodal en su model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) derivada de Qwen4-35B-A3B |
| Parametros totales | 35B (segun la model card del modelo base) |
| Parametros activos | 3B (segun la model card del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (esta version); cuantizaciones adicionales del modelo base, no disponible |
| Idiomas soportados | Ingles y chino (en, zh); el modelo base se declara multimodal, esta version es solo texto |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (model-mtp.safetensors incluido para el drafter) |

## Arquitectura y entrenamiento

El modelo base Emplea una arquitectura MoE con 35B de parametros totales y 3B activos por token, partiendo de Qwen4-35B-A3B. La familia Agent-Venus se define como multimodal de mezcla de expertos orientada a agentes, entrenada para completar tareas con herramientas, ficheros, navegadores y aplicaciones de escritorio respetando el alcance de la peticion del usuario. No se dispone en la informacion proporcionada del numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La version de Xylolabs no reentrena el modelo: aplica cuantizacion de 4 bits del checkpoint BF16 (`b462b7c0`) y anade un drafter MTP en un fichero separado (`model-mtp.safetensors`, 913 MB) que oMLX 0.8.6rc1 o superior puede activar mediante `mtp_enabled = true` para decodificacion especulativa. La evaluacion de la cuantizacion se hace por divergencia KL frente al BF16 sobre cuatro tipos de texto (WikiText-2 y texto reservado): chat, uso de herramientas, codigo y textos largos.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles y chino.
- Soporte de uso de herramientas (tool-use / function calling), segun la model card y la evaluacion especifica de "Tool use KL".
- Capacidades agenticas: operacion con ficheros, navegadores y aplicaciones de escritorio descritas en la familia Agent-Venus, con un "CUA Skill" publicado para comprobaciones de herramientas de escritorio y demo de clic en macOS.
- Razonamiento multitarea segun la evaluacion del modelo base en 20 benchmarks de capacidad en cuatro dominios (no se proporciona el desglose de puntuaciones).
- Generacion de codigo (evaluada en la cuantizacion con divergencia KL sobre codigo de 0,0268, la mas baja de las categorias).
- En el modelo base se declara multimodalidad; esta cuantizacion MLX es solo texto.
- No se documenta en la informacion disponible un modo de razonamiento con etiquetas think, soporte de audio ni de vision para esta version.

## Casos de uso

- Agentes de escritorio en macOS: con oMLX y el drafter MTP activado, el modelo puede ejecutar tareas de automatizacion de escritorio (clics, ficheros, aplicaciones) en equipos Apple con memoria unificada, aprovechando el CUA Skill publicado por el equipo del modelo base.
- Automatizacion de navegador y tareas de investigacion: el entrenamiento agentico en el uso de navegadores permite flujos de extraccion y navegacion guiada; 3B de parametros activos mantienen el coste por token bajo en ejecuciones largas.
- Integracion en agentes de programacion: el modelo puede usarse como backend de un agente de codigo mediante tool calling, con evaluacion de fidelidad en codigo (KL 0,0268, la mejor de las cuatro categorias).
- Atencion al cliente multilingue ingles-chino: conversaciones multi-turno en ambos idiomas con calidad de chat cuantificada (KL de chat 0,1273 frente al BF16).
- Ejecucion local en portatiles Apple: el formato MLX 4-bit esta pensado para mlx-lm en Apple Silicon, lo que permite inferencia local sin GPU NVIDIA.
- Prototipado rapido de agentes con function calling: la cuantizacion evalua explicitamente la categoria de tool use (KL 0,4019, la mas alta, indicando mayor degradacion que en otras categorias) y sirve para pruebas de integracion de herramientas antes de pasar al modelo BF16.
- Generacion de codigo asistida en local: uso con mlx_lm.generate o `mlx_lm.server` para autocompletado y generacion de codigo; no se proporcionan datos de latencia ni throughput.

## Benchmarks y rendimiento

La informacion disponible incluye unicamente metricas de fidelidad de cuantizacion frente al modelo BF16, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| Tamano de la cuantizacion | 35,73 GB |
| Divergencia KL en chat | 0,1273 |
| Divergencia KL en uso de herramientas | 0,4019 |
| Divergencia KL en codigo | 0,0268 |
| Divergencia KL en textos largos | 0,0599 |
| Divergencia KL media | 0,1305 |
| Coincidencia top-1 del siguiente token | 89,3 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible; la model card del modelo base menciona 20 benchmarks de capacidad en cuatro dominios y un `BENCHMARKS.md` en el repositorio, pero sin cifras en la informacion proporcionada.

## Requisitos de hardware

- Memoria: el repositorio pesa 35,73 GB (incluido el drafter de 913 MB); en Apple Silicon se necesita memoria unificada suficiente para cargar los pesos mas la cache KV, que no se ha cuantificado en la informacion disponible.
- GPU: esta optimizado para Apple Silicon mediante MLX; no hay soporte documentado para GPU CUDA en esta version.
- Cabe en hardware de consumo Apple con memoria unificada de 48 GB o mas (estimacion basada en el tamano de los pesos, no confirmada por el autor; no hay datos oficiales de requisitos).
- Despliegue: mlx-lm (requiere la pull request 2140 para leer esta arquitectura y una version de MLX reciente) y oMLX 0.8.6rc1 o superior, con soporte opcional del drafter MTP mediante `mtp_enabled = true`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Parametros activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Agent-Venus-35BA3B-MLX-4bit (esta ficha) | 35B | 3B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face (Xylolabs) |
| inclusionAI/Agent-Venus-35BA3B (base BF16) | 35B | 3B | no disponible | safetensors | Apache 2.0 | Hugging Face (inclusionAI) |
| inclusionAI/Agent-Venus-125BA6B | 125B | 6B | no disponible | safetensors | no disponible (se referencia Apache 2.0 en el modelo de 35B) | Hugging Face (inclusionAI) |

Comparativa de rendimiento frente a modelos de terceros: no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser una cuantizacion de 4 bits, hay perdida de fidelidad frente al BF16: la mayor degradacion se observa en uso de herramientas (KL 0,4019), por lo que el comportamiento de tool calling puede ser menos fiable que en el modelo original.
- Esta version es solo texto; no hereda las capacidades multimodales declaradas para el modelo base.
- Idiomas: solo ingles y chino; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion: no se documentan tasas ni evaluaciones de seguridad especificas para esta cuantizacion.
- Requiere una version de mlx-lm que incluya la pull request 2140, y MLX actualizado; es un requisito tecnico no trivial para entornos de produccion.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus clausulas; deben revisarses `LICENSE` y `NOTICE` del repositorio.
- El recuento de parametros de la ficha de Hugging Face no esta verificado; los datos de 35B y 3B provienen de la model card del modelo base.
- La longitud de contexto no esta documentada y no debe asumirse.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Modelo base hermano (125BA6B): https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Informe tecnico (PDF): https://arxiv.org/pdf/2612.39625
- Pagina del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- Repositorio GitHub del modelo base: https://github.com/inclusionAI/Agent-Venus/
- Resultados completos de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- CUA Skill: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Pull request de mlx-lm 2140: https://github.com/ml-explore/mlx-lm/pull/2140

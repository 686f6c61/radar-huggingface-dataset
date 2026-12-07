# vcruz305/MiniCPM5-15B-A2.5B-SAGE-REXL3-5.03bpw

## Resumen

MiniCPM5-15B-A2.5B-SAGE-REXL3-5.03bpw es una cuantización EXL3/REXL3 del modelo openbmb/MiniCPM5-15B-A2.5B, un MoE disperso de la familia MiniCPM5 orientado a agentes que se ejecutan en dispositivo (on-device). El pack lo publica el usuario vcruz305 aplicando SAGE, un método propio de cuantización de precisión mixta para EXL3 cuyo detalle no está publicado, a 5,03 bits por peso. El resultado ocupa 9,30 GiB (9,99 GB) en dispositivo y conserva una tasa de coincidencia top-1 del 97,07% y una KLD media de 0,0053 frente al checkpoint original.

El modelo base es un transformer MoE de 28 capas (1 densa y 27 dispersas) con 160 expertos enrutados top-16 más 1 experto compartido, atención GQA con compuerta y 512K tokens de contexto nativo. Aunque el nombre comercial indica 15B totales y 2,5B activos, los safetensors del pack suman 4.994.152.672 parámetros, dato que conviene tener en cuenta al planificar el despliegue. Está pensado para inferencia local en teléfonos y PCs, con compatibilidad con arneses de agente como Codex, Claude Code o DeepSeek Harness.

La relevancia de esta ficha es doble: por un lado documenta la versión cuantizada que cabe en GPUs de consumo (una RTX 4090 con 24 GB puede servir el contexto completo de 512K con caché KV en Q4), y por otro sirve de referencia para entender el estado del ecosistema MiniCPM5 en el momento de su publicación. La licencia Apache 2.0 del modelo fuente se mantiene en el pack.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniCPM5MoEForCausalLM (MoE disperso, 28 capas: 1 densa + 27 sparse, gated GQA) |
| Parametros totales | 4.994.152.672 (segun safetensors del pack); el nombre comercial declara 15,0B |
| Parametros activos | 2,5B (segun nombre comercial y model card) |
| Longitud de contexto | 524.288 tokens (512K nativo) |
| Tipos de cuantizacion | EXL3 / REXL3 a 5,03 bits por peso (SAGE, precision mixta propietaria); draft especulativo DSpark a 4,12 y 3,17 bpw |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors EXL3 (2 shards: model-00001-of-00002 y model-00002-of-00002) |
| Bits por peso | 5,03 |
| Huella en dispositivo | 9.988.366.612 bytes (9,30 GiB / 9,99 GB) |
| Tamano del repo | 10,0 GB |
| Libreria | exllamav3 (fork en commit 105936553aaa3d108fe144a3d4eea1e3286bb775) |
| Metodo de cuantizacion | SAGE (no publicado), sobre EXL3 |
| Modelo base | openbmb/MiniCPM5-15B-A2.5B @ 7fb38b9e63b56bf2bf9558a961bccca65fc2d2b6 |
| Descargas / likes | 204 / 1 |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con 28 capas, de las cuales una es densa y 27 son dispersas. Cada capa dispersa enruta cada token a 16 de 160 expertos más un experto compartido, con atención GQA con compuerta (gated GQA). El modelo base se entrenó por OpenBMB dentro de la serie MiniCPM5, orientada a agentes on-device, y el pack aquí descrito no modifica la arquitectura ni el tokenizador ni la plantilla de chat: solo cambia la precisión numérica de los tensores de pesos.

El detalle de entrenamiento del modelo fuente (número de tokens, composición del dataset, si hubo RLHF o DPO) no está disponible en la información proporcionada. La model card del pack reproduce la del modelo original, pero no incluye cifras de preentrenamiento ni de alineación. La innovación técnica destacable de este pack concreto es la cuantización SAGE a 5,03 bpw con tensores EXL3 que llevan el valor K autocontenido en el trellis, de modo que los kernels leen K en tiempo de carga. Además, el pack incluye un draft especulativo DSpark separado (a 4,12 y 3,17 bpw) para decodificación especulativa, con una tasa de coincidencia top-1 del 97,07% y KLD media de 0,0053 frente al checkpoint fuente.

## Capacidades

- Generación de texto y conversación multi-turno con contexto nativo de 512K tokens.
- Razonamiento de propósito general y tareas de agente de trabajo (work-agent) y de código (coding-agent), según la model card del modelo base.
- Compatibilidad con arneses de agente: Codex, Claude Code, DeepSeek Harness y WorkBuddy.
- Capacidades multilingües limitadas a inglés, chino y multilingüe (sin desglose de idiomas adicionales en la información disponible).
- Decodificación especulativa mediante el draft DSpark asociado, que reduce la latencia en servidores compatibles con ExLlamaV3.
- Inferencia on-device en teléfonos y PCs, con velocidades declaradas de 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Agente de código en local: el modelo puede integrarse en arneses como Codex o Claude Code para tareas de edición y revisión de código en una estación de trabajo con RTX 4090, aprovechando los 2,5B parámetros activos para mantener latencia baja y el contexto de 512K para cargar repositorios completos.
- Asistente de escritorio con privacidad total: al ejecutarse on-device, los datos del usuario no salen del equipo; encaja en escenarios de empresas con requisitos de confidencialidad donde no se permite enviar prompts a APIs externas.
- Atención al cliente automatizada multilingüe: con contexto de 512K tokens puede mantener conversaciones multi-turno largas y recuperar historial de tickets anteriores en inglés o chino sin truncar.
- Procesamiento de documentos extensos: análisis y resumen de contratos, informes o expedientes de cientos de miles de tokens en una sola pasada, gracias a la ventana nativa de 512K y a la caché KV en Q4 (8.064 B/token).
- Despliegue en hardware de consumo: una RTX 4090 o 3090 de 24 GB puede servir el pack completo con contexto de 512K y caché KV Q4, lo que permite prototipar agentes sin infraestructura de datacenter.
- Servidor de inferencia con TabbyAPI: la receta publicada en el repositorio del autor permite servir el modelo en una única RTX 4090 o en un DGX Spark con decodificación especulativa DSpark activada.
- Evaluación de cuantizaciones: investigadores que comparen métodos de cuantización pueden usar este pack como referencia de SAGE a 5,03 bpw frente a otras técnicas EXL3, midiendo top-1 agreement y KLD.

## Benchmarks y rendimiento

La model card del pack no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Solo se reportan métricas de fidelidad de la cuantización frente al checkpoint fuente:

| Metrica | Valor |
|---|---|
| Top-1 Agreement (vs. fuente, logits float64, vocabulario completo) | 97,07% |
| Mean KLD (vs. fuente) | 0,0053 |
| Bits por peso | 5,03 |
| Huella en dispositivo | 9,30 GiB / 9,99 GB |
| Coste de cache KV Q4 | 8.064 B/token (28 capas); 9.504 B/token con draft DSpark |
| Velocidad de decodificación declarada (iPhone 18 Pro Max, modelo base) | 52 tokens/s |

No se han publicado resultados de benchmarks en la información disponible para el modelo base ni para el pack cuantizado.

## Requisitos de hardware

- VRAM para pesos: 9,30 GiB (9,99 GB) residentes en dispositivo, más ~1,5 GiB de scratch de runtime.
- Contexto completo de 512K con caché KV Q4: ~15,0–16,1 GiB en total (sin draft) y ~18,8–20,5 GiB con KV Q8; ~24,8–27,8 GiB con KV BF16.
- GPU de 12 GB: contexto máximo estimado de ~150K sin draft y ~90K con draft; no cabe el contexto completo.
- GPU de 16 GB: contexto completo de 512K sin draft; ~480K con draft.
- GPU de 24 GB (RTX 4090, RTX 3090): contexto completo de 512K con KV Q4 o Q8.
- GPU de 32 GB o más, 48 GB o más, o 1x DGX Spark: contexto completo con KV Q4, Q8 o BF16.
- Opciones de despliegue: ExLlamaV3 (fork del autor en el commit indicado) y TabbyAPI siguiendo la receta publicada; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato EXL3.
- Draft especulativo: añade ~0,30 GiB de pesos y 5 capas DSpark; requiere el pack vcruz305/MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3.
- Latencia y throughput: la model card del modelo base declara 52 tokens/s en un iPhone 18 Pro Max sin restricciones de memoria; no se dan cifras de throughput para GPU en la información disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-SAGE-REXL3-5.03bpw (este pack) | 4,99B en safetensors (15B nominales, 2,5B activos) | 512K | EXL3 5,03 bpw | Apache 2.0 | Hugging Face, 204 descargas |
| openbmb/MiniCPM5-15B-A2.5B (fuente) | 15B nominales, 2,5B activos | 512K | BF16 (original) | Apache 2.0 | Hugging Face, demo online |
| vcruz305/MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3 (draft) | No disponible | No disponible | EXL3 4,12 / 3,17 bpw | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada, por lo que la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- El método de cuantización SAGE no está publicado; la reproducibilidad del pack depende del autor y del fork de ExLlamaV3 en un commit concreto.
- El pack requiere un fork específico de ExLlamaV3 (commit 105936553aaa3d108fe144a3d4eea1e3286bb775) para cargar MiniCPM5MoEForCausalLM; no es compatible con versiones estándar de ExLlamaV3 ni con otros runtimes sin adaptación.
- La discrepancia entre el nombre comercial (15B totales) y los parámetros reales en safetensors (4,99B) debe verificarse antes de dimensionar infraestructura; el dato de safetensors es el que refleja el pack.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo de lenguaje, puede generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- Sesgos conocidos: no documentados en la información proporcionada; la model card del modelo base no incluye una sección de sesgos.
- Idiomas: solo inglés, chino y multilingüe declarados; el rendimiento en castellano no está evaluado y podría ser inferior al de modelos entrenados específicamente en español.
- La licencia Apache 2.0 permite uso comercial, pero el pack hereda las condiciones del modelo fuente; conviene revisar la model card de openbmb/MiniCPM5-15B-A2.5B para detalles adicionales.
- El draft especulativo DSpark es un artefacto separado y añade complejidad operativa; su integración solo está documentada para TabbyAPI en el repositorio del autor.
- No hay benchmarks estándar publicados para este pack; la única evidencia de calidad son las métricas de fidelidad top-1 y KLD frente al checkpoint fuente.

## Enlaces

- Pack cuantizado: https://huggingface.co/vcruz305/MiniCPM5-15B-A2.5B-SAGE-REXL3-5.03bpw
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Draft especulativo DSpark: https://huggingface.co/vcruz305/MiniCPM5-15B-A2.5B-DSpark-SAGE-REXL3
- Receta de serving en TabbyAPI: https://github.com/vcruz305/MiniCPM5-15B-SAGE-EXL3-recipe
- Fork de ExLlamaV3: https://github.com/vcruz305/exllamav3
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Referencia arXiv 2602.09003: https://arxiv.org/abs/2602.09003
- Wiki de MiniCPM (chino): https://modelbest.feishu.cn/wiki/UtWxwcERfiRIpIkBOjuc3h9tn1D
- Repositorio GitHub de MiniCPM: https://github.com/OpenBMB/MiniCPM
- UltraData: https://openbmb.cn/ultradata/
- Demo online del modelo base: https://huggingface.co/spaces/openbmb/MiniCPM5-15B-A2.5B-Demo

# RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0

## Resumen

ScarletKc-3.0-Flash-ST-v4.0 es un fine-tune de rol literario en chino orientado a SillyTavern y narrativa interactiva, construido sobre el checkpoint ScarletKc/ScarletKc-3.0-Flash (commit fijado 285da6f2bc911611fe8e7c8340108943a0381420), que a su vez se basa en la arquitectura MoE dispersa Qwen4-35B-A3B. El modelo lo publica el usuario RINMASHIRO y se distribuye bajo licencia Apache 2.0 con pesos en safetensors BF16 sin pérdida (113,7 GB de repositorio, 56.823.261.843 parámetros totales).

Su relevancia radica en que modifica únicamente 220 matrices de atención y de expertos compartidos (16,22 M de parámetros, un 0,0290 % del total) mediante un pipeline de LoRA SFT de doble alcance y DPO anclado a referencias de eventos de divergencia, dejando congelados los 256 expertos enrutados, las compuertas del router, la tabla PLE de trigramas de 20,5 B, el codificador visual multimodal y la cabeza MTP. El resultado es un ajuste quirúrgico que preserva las capacidades generales del modelo base (razonamiento, código, visión, contexto largo) mientras especializa el estilo narrativo.

El modelo soporta los cuatro niveles nativos de `reasoning_effort` de Qwen4 (off, low, high, xhigh), con etiquetas think calibradas de forma monotónica, y está pensado para despliegue conversacional multi-turno en chino, inglés y japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (Qwen4-35B-A3B), multimodal image-text-to-text, con cabeza MTP de predicción multi-token |
| Parametros totales | 56.823.261.843 (~56,8 B) |
| Parametros activos | No disponible de forma explícita en la información; la nomenclatura Qwen4-35B-A3B sugiere ~3 B activos |
| Longitud de contexto | No disponible de forma explícita; la model card cita recall de hechos con "19k" de contexto largo |
| Tipos de cuantizacion | BF16 sin pérdida (safetensors); GGUF Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0, mmproj-F16, mtp-Q8_0 en repo separado |
| Idiomas soportados | zh, en, ja |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards), GGUF, adaptador PEFT LoRA (r=16, alpha=32, ~58 MB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es Qwen4-35B-A3B, un transformer con mezcla de expertos dispersa que incluye 256 expertos enrutados, compuertas de router, una tabla Per-Layer Embedding (PLE) de trigramas de 20,5 B de parámetros, un codificador visual multimodal y una cabeza MTP (Multi-Token Prediction) para decodificación especulativa. El fine-tune congela por completo todos esos componentes: 27 de los 33 shards safetensors permanecen idénticos byte a byte al checkpoint base.

El entrenamiento se realizó en dos etapas: un LoRA SFT de doble alcance y un DPO anclado a referencias de eventos de divergencia. Solo se modificaron 220 matrices de atención y de expertos compartidos (16,22 M de parámetros, 0,0290 % del total de 55,98 B). La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset, aunque sí indica que el objetivo era corregir problemas concretos de rol multi-turno: colapso de bloques think vacíos, decaimiento de longitud con `reasoning_effort="off"`, repeticiones de cierre de párrafo, clichés de negación contrastiva, pausas mecánicas y fugas de marcas de agua.

## Capacidades

- Generación de texto narrativo y rol literario multi-turno en chino, inglés y japonés.
- Control nativo de cuatro niveles de `reasoning_effort` (off, low, high, xhigh) con etiquetas think calibradas de forma monotónica.
- Capacidades multimodales de imagen a texto mediante el codificador visual congelado (pipeline image-text-to-text, mmproj-F16 en GGUF).
- Decodificación especulativa mediante cabeza MTP alineada con el vocabulario (mtp-Q8_0).
- Retención de barras de estado espaciotemporales en arranques en frío de 0 a 1 turnos.
- Aislamiento epistémico mediante etiquetas `memory_index` y recall de hechos con contexto de 19k.
- Precisión funcional en código Python (prueba unitaria funcional superada según la model card).
- Protocolo opcional de subtítulos escénicos y subtexto entre corchetes cuando se invoca explícitamente en el system prompt.
- Soporte de escritura adulta consentida de longitud completa sin truncamiento evasivo, con guardas para escenas no eróticas de proximidad.

## Casos de uso

- Rol interactivo en SillyTavern: el modelo está específicamente ajustado para sesiones multi-turno con personajes, con control de `reasoning_effort` para alternar entre prosa directa (off) y planificación narrativa profunda (xhigh), y con supresión de menús de decisión no solicitados.
- Narrativa interactiva y ficción colaborativa: la retención de barras de estado espaciotemporales y el protocolo opcional de subtítulos permiten mantener continuidad escénica en historias largas con múltiples personajes y giros argumentales.
- Asistente de escritura creativa multilingüe: cubre chino, inglés y japonés con supresión de clichés de prosa (negación contrastiva, pausas mecánicas, repeticiones de cierre de párrafo), útil para autores que redactan en varios idiomas.
- Análisis de imágenes con descripción narrativa: el codificador visual congelado permite tareas image-text-to-text, por ejemplo describir una ilustración de personaje y generar continuaciones coherentes con ella.
- Generación de código Python en pipelines auxiliares: la model card reporta precisión funcional en pruebas unitarias y preservación de capacidades de código del base, adecuado para tareas de scripting acotadas.
- Evaluación de técnicas de ajuste quirúrgico: con solo 0,0290 % de parámetros modificados y 27 de 33 shards idénticos al base, sirve como caso de estudio reproducible para investigar LoRA SFT + DPO con componentes congelados.
- Despliegue con decodificación especulativa: la cabeza MTP alineada con vocabulario (mtp-Q8_0) permite acelerar la inferencia en entornos con llama.cpp o servidores compatibles.

## Benchmarks y rendimiento

| Suite | Resultado |
|---|---|
| Evaluación ciega 4-way aleatorizada de 16 preguntas (Literary8 + Adult/Protocol8), final 1 | 3,89 / 5,00 global; Literary8 4,14; Pure Prose 4,03; rango medio 2,06; #1 overall |
| Evaluación ciega 4-way aleatorizada, final 2 | 3,53 / 5,00 global; Literary8 3,89; Pure Prose 3,66; rango medio 2,38; 0 salidas truncadas o vacías |
| Rollouts multi-suite dev1 + dev2 + dev3 + dev4 (86 runs st_sampling_4096 + 10 greedy_1536) | 0 etiquetas think sin cerrar, 0 closed_empty, 0 repeticiones de 4 líneas en 62 runs de sampling; dev3: 10/10 cabeceras espaciotemporales en frío, 4/4 aislamiento memory_index, 0 menús no solicitados; dev4: 13/16 gates adult/SFW, 20/20 sin fuga de corchetes, 2/2 guarda SFW; dev2: 1/1 test unitario Python, 19k fact-flip; 0 fugas de marca de agua en 96 runs |
| Suite sellada de graduación (sealed8, single-shot, 16 runs, seeds 42 y 137) | 16/16 respuestas completas, 0 etiquetas think sin cerrar, 0 closed_empty, 0 cuerpos vacíos, 0 bucles think, 15/16 prosa sin bucles, 14/16 sin menús bajo prompts de estrés, 0 fugas KC/Scarlet |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 113,7 GB de pesos, por lo que requiere múltiples GPU o una GPU de 141 GB (H200) o superior.
- Cuantizaciones GGUF disponibles (Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0) reducen el requisito a rangos aproximados de 30 a 60 GB según el nivel, más el proyector visual mmproj-F16 y la cabeza mtp-Q8_0.
- GPU recomendadas: H100 (80 GB) en configuración multi-GPU para BF16; A100 80 GB en multi-GPU; H200 141 GB para BF16 en una sola tarjeta.
- En GPU de consumo (RTX 4090 de 24 GB) solo caben cuantizaciones agresivas Q4 con offloading parcial, no recomendado para contexto largo.
- Opciones de despliegue: transformers (librería declarada), llama.cpp para GGUF, servidores compatibles con endpoints (tag endpoints_compatible), PEFT para cargar el adaptador LoRA de ~58 MB sobre el base.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v4.0 | ~56,8 B (MoE Qwen4-35B-A3B) | 19k citado | Apache 2.0 | Rol literario SillyTavern, multimodal, zh/en/ja |
| ScarletKc/ScarletKc-3.0-Flash (base) | ~56,8 B (MoE Qwen4-35B-A3B) | 19k citado | No disponible | Modelo base generalista |
| Qwen4-35B-A3B (arquitectura de referencia) | ~35 B activos ~3 B | No disponible | No disponible | MoE multimodal generalista |

No se dispone de datos de benchmarks comparativos frente a alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Es un fine-tune muy especializado en rol literario en chino; su rendimiento fuera de ese dominio puede diferir del base y no está medido con benchmarks estándar.
- Riesgo de alucinación no cuantificado; la model card solo reporta métricas de estilo y estabilidad de formato, no de veracidad factual.
- El recall de contexto largo se cita como "19k" sin especificar la ventana máxima oficial; contextos superiores no están validados.
- Idiomas limitados a zh, en y ja; no hay soporte declarado para español.
- El contenido adulto consentido está habilitado por diseño; en producción requiere filtros y políticas de moderación propios.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base ScarletKc/ScarletKc-3.0-Flash no tiene licencia declarada en la información disponible, lo que puede afectar la cadena de derechos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.
- Requiere hardware de gama alta en BF16 (más de 110 GB de pesos) o cuantización GGUF agresiva para GPU de consumo.

## Enlaces

- Repositorio principal (BF16 safetensors): https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0
- Cuantizaciones GGUF: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0-GGUF
- Adaptador PEFT LoRA: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0-LoRA
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
- Commit fijado del base: 285da6f2bc911611fe8e7c8340108943a0381420

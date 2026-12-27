# SlayerLab/Wrobel-Cwir-2.5B-v0.4

## Resumen

Wrobel-Cwir-2.5B-v0.4 es un modelo de lenguaje de 2,46 mil millones de parametros desarrollado por SlayerLab (Fabryka AI, Arkadiusz Slota) a partir del modelo base LiquidAI LFM3-1.7B-Base. Es un ajuste fino supervisado completo (SFT) sobre la version v0.3 del mismo modelo, disenado especificamente para operar como agente autonomo de ingenieria de software dentro de entornos de tool calling multi-turno como Oh-My-Pi (OMP) y runtimes compatibles con OpenAI.

El modelo emplea la arquitectura Lfm3ForCausalLM con 36 capas hibridas que combinan convoluciones de corto rango (ShortConv) con atencion de grupo (GQA), con un tamano oculto de 2048 y embeddings de entrada/salida compartidos. Su idioma principal es el polaco, con soporte adicional para ingles. El contexto maximo de entrenamiento es de 32.768 tokens.

Es relevante como ejemplo de practica de publicacion transparente: el autor lo libera deliberadamente como checkpoint de investigacion en progreso (wip) pese a no superar su umbral interno de calidad (3/10 tareas superadas en un bucle real de OMP, frente a 7/10 exigidos), publicando todos los resultados incluidos los negativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lfm3ForCausalLM (36 capas, hidden size 2048, convolucion de corto rango ShortConv + GQA; embeddings entrada/salida compartidos) |
| Parametros totales | 2.458.992.896 (2,46B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (maximo de entrenamiento; secuencias mas largas filtradas, nunca truncadas) |
| Tipos de cuantizacion | GGUF disponible en SlayerLab/Wrobel-Cwir-2.5B-v0.4-GGUF (tipos exactos no disponibles) |
| Idiomas soportados | Polaco (principal), ingles |
| Licencia | LFM Open License v1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | safetensors (bf16), GGUF |

## Arquitectura y entrenamiento

La arquitectura Lfm3 combina capas de atencion grouped-query (GQA) con convluciones de corto rango (ShortConv), un diseno hibrido de la familia LiquidAI que reduce el coste de atencion en secuencias largas. El modelo se construyo mediante depth up-scaling: se partio de SlayerLab/Wrobel-Cwir-1.7B-v0.2 (24 capas) y se duplicaron 12 capas interiores (bloque A:0-17,A:6-23) con inicializacion por bloques identidad que preserva la funcion, seguidas de 50,08M tokens de preentrenamiento continuo (CPT). La version v0.4 solo modifica la etapa de SFT respecto a v0.3.

El SFT v0.4 se realizo sobre todos los parametros en bf16, con learning rate pico de 2e-5, decaimiento coseno, warmup 0.10, acumulacion de gradientes 16, 34 pasos de optimizador (2 epocas x 17 pasos), longitud maxima de 32.768 tokens, gradient checkpointing y perdida de entropia cruzada solo en turnos del asistente. Se entreno en 1 GPU NVIDIA H200. Los datos de entrenamiento son 262 conversaciones de entrenamiento + 9 de validacion (271 en total); todas las respuestas del asistente las genero un modelo profesor de pesos abiertos (meta-models/Muse-Glimmer-30B), sin salidas de modelos frontier. Las familias de tareas incluyen code_edit_lark (54 filas), general (50), delegate (29), ask_design (28), chat_pl (21), web_lookup (19), html_game_fix (15), skill_read (15), identity (12+11), subagent_close (6) y chat_to_task (2). Se usa plantilla chat de doble think con `enable_thinking = False`.

## Capacidades

- Generacion de texto conversacional en polaco (principal) e ingles.
- Edicion de codigo dentro del harness OMP (flujos read/edit/test), con soporte especializado para tareas de edicion de codigo en formato Lark.
- Tool calling y function calling en runtimes compatibles con OpenAI.
- Operacion como agente multi-turno: delegacion a subagentes, cierre de subagentes, lectura de instrucciones `skill://`.
- Busqueda web (web_lookup) y correccion de juegos HTML.
- Razonamiento y formato de respuesta en tareas de tipo GSM8K, ARC e instrucciones estilo IFEval.
- Capacidad de solicitar una aclaracion (ask_design) en lugar de adivinar.
- Identidad configurada como "Fabryka AI - Slayer Lab".
- Soporte de plantilla chat con etiquetas think (doble modo thinking, desactivado por defecto en SFT).
- No dispone de capacidades de vision ni audio segun la informacion disponible.

## Casos de uso

- Agente de edicion de codigo en entornos OMP: el modelo puede ejecutar bucles de lectura, edicion y test de archivos de codigo en un harness compatible, con 8/10 sesiones completadas de forma autonoma en evaluacion real. Adecuado para prototipos de agentes locales en polaco.
- Asistente conversacional en polaco: atiende conversaciones multi-turno en polaco con una ventana de 32.768 tokens, util para integracion en aplicaciones locales donde privacidad del idioma polaco es requisito.
- Delegacion a subagentes en flujos de trabajo: el modelo ha sido entrenado explicitamente para delegar trabajo a subagentes y cerrarlos, lo que permite construir orquestadores jerarquicos en pipelines de automatizacion.
- Busqueda web asistida por agente: mediante la capacidad web_lookup el modelo puede descomponer una consulta en llamadas de busqueda y sintetizar resultados, integrable en asistentes con acceso a herramientas de red.
- Correccion automatizada de juegos HTML: entrenado con 15 filas de html_game_fix, puede revisar y corregir errores en archivos HTML de juegos sencillos, util como ejemplo de pipeline de QA asistido por IA.
- Razonamiento matematico y logico en polaco: incluye datos de gsm8k, ARC e instrucciones IFEval, lo que permite usar el modelo en tutoria o resumen estructurado en polaco con formato controlado.
- Evaluacion de investigacion en agentes de software: al publicar resultados negativos junto con el checkpoint, sirve como referencia reproducible para estudiar depth up-scaling y SFT multi-turno en modelos pequenos (2,5B) en un H200.
- Chat a tarea estructurada: la tarea chat_to_task permite convertir una conversacion informal en una tarea ejecutable, util en sistemas de captura de requisitos en polaco.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son del autor y de la evaluacion interna:

| Metrica | Resultado |
|---|---|
| OMP-VAL (vs v0.3) | +0,116 (intervalo excluye cero) |
| pass@8 en tareas de codigo | 0,10 (v0.3) → 0,35 (v0.4) |
| Sesiones OMP reales completadas | 8/10 |
| Tareas OMP superadas | 3/10 (con 2 bucles) |
| Umbral interno de publicacion | 7/10 sin bucles (no alcanzado) |
| Referencia externa LFM3-1.7B-Instruct (LiquidAI) | 9/10 en el mismo bucle |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5 a 6 GB solo pesos (repo de 4,9 GB), mas overhead de KV cache; no disponible una cifra oficial.
- GPU recomendadas: el entrenamiento se realizo en 1x NVIDIA H200; para inferencia cualquier GPU con >= 8 GB en bf16 o >= 4 GB en cuantizacion GGUF Q4.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060 12 GB, RTX 4070, RTX 4090, siempre que se use cuantizacion GGUF o precision reducida.
- Opciones de despliegue: transformers (custom_code requerido), llama.cpp/Ollama mediante el repo GGUF SlayerLab/Wrobel-Cwir-2.5B-v0.4-GGUF, runtimes OpenAI-compatible; vLLM y TGI no confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento OMP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wrobel-Cwir-2.5B-v0.4 | 2,46B | 32.768 | 3/10 tareas, 2 bucles | LFM Open License v1.0 | Hugging Face |
| Wrobel-Cwir-1.7B-v0.4 | No disponible (sibling de 24 capas) | No disponible | No disponible | LFM Open License v1.0 | Hugging Face |
| LFM3-1.7B-Instruct (LiquidAI) | 1,7B (aprox.) | No disponible | 9/10 | LFM Open License v1.0 (presumible) | Hugging Face / LiquidAI |
| SlayerLab/Wrobel-Cwir-2.5B-v0.3 | 2,46B | 32.768 | base de v0.4; OMP-VAL -0,116 | LFM Open License v1.0 | Hugging Face |

## Limitaciones y advertencias

- Checkpoint de investigacion en progreso (wip): no supero el umbral interno de publicacion (3/10 tareas frente a 7/10 exigidos) y no es una version de produccion.
- Rendimiento en OMP real claramente inferior al modelo LFM3-1.7B-Instruct de LiquidAI (9/10 frente a 3/10) y presenta bucles en 2 de 10 sesiones.
- Riesgo de alucinacion inherente a un modelo de 2,46B: no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no disponibles; el entrenamiento esta sesgado hacia polaco y tareas de agentes de codigo.
- Cobertura linguistica limitada a polaco e ingles; no se garantiza buen rendimiento en castellano.
- La licencia LFM Open License v1.0 impone condiciones adicionales a la licencia abierta estandar; revisar terminos antes de uso comercial (etiquetada como "other" en el Hub).
- Requiere `custom_code` y la plantilla chat incluida en el repositorio; la inferencia con herramientas estandar sin el template puede degradar resultados.
- Secuencias mayores de 32.768 tokens fueron filtradas en entrenamiento, por lo que el modelo no esta entrenado para contextos superiores.
- El modelo base es LFM3-1.7B-Base de LiquidAI; la licencia y obligaciones del modelo original se heredan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.4
- Modelo base (v0.3): https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.3
- Repositorio GGUF: https://huggingface.co/SlayerLab/Wrobel-Cwir-2.5B-v0.4-GGUF
- Hermano 1.7B v0.4: https://huggingface.co/SlayerLab/Wrobel-Cwir-1.7B-v0.4
- Modelo original LiquidAI LFM3-1.7B-Base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base

# soumyarupsarkar/DeepSeek-V4.1-Flash-1017-Keys-Penance

## Resumen

DeepSeek-V4.1-Flash-1017-Keys-Penance es un adaptador LoRA de tipo CAT-LoRA (Cached-Activation Tail Post-Training) publicado por el usuario soumyarupsarkar sobre el modelo base drowzeys/keys-DeepSeek-V4.1-Flash-1017-Abliterated, que a su vez deriva de Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw. No es un modelo completo, sino un adaptador de 59 MB (60.830.216 bytes) que se aplica en tiempo de ejecución sobre los pesos cuantizados EXL3 del modelo base mediante el overlay TF_DS_LORA_OVERLAY de TensorFold, sin recuantizar los pesos originales.

Su propósito es endurecer el modelo frente a ataques de inyección de prompts y mejorar la seguridad de agentes, un problema que el propio autor documenta: la variante "Keys" del modelo base eleva la tasa de éxito de ataques AgentDojo Banner ASR del 1,58 % al 80,82 %, mientras que este adaptador la devuelve al 2,32 %. El adaptador se entrenó con el framework Penance y la librería catpt, y se distribuye bajo licencia Apache 2.0 con soporte declarado para inglés y chino.

La relevancia actual radica en que aborda la seguridad de agentes en modelos MoE cuantizados de gran tamaño (contexto de 262.144 tokens según la evaluación del autor), un área donde los adaptadores de bajo rango permiten corregir comportamientos peligrosos sin reentrenar ni redistribuir el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo base MoE (DeepSeek-V4.1-Flash-1017); CAT-LoRA con atención en capas finales (capas 24..39, r=32, alpha=64, 64 pares LoRA en wq_a, wq_b, wkv, wo_b) |
| Parametros totales | 30.408.704 parámetros entrenables en el adaptador (59 MB en BF16); parámetros totales del modelo base: no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (según la configuración de evaluación del autor; pool=524.288) |
| Tipos de cuantizacion | EXL3 EAQ v1 a 2.9 bits por peso (bpw) en el modelo base; adaptador en BF16 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (final_lora.safetensors, formato catpt-dsv41-lora-v1) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de atención aplicado exclusivamente a las capas finales del modelo base (capas 24 a 39), con rango r=32 y alpha=64, distribuido en 64 pares LoRA sobre las proyecciones wq_a, wq_b, wkv y wo_b. Se sirve en tiempo de ejecución mediante el mecanismo TF_DS_LORA_OVERLAY de TensorFold, que superpone el adaptador sobre los pesos EXL3 + Keys inmutables sin recuantización, manteniendo 64/64 CUDA graphs activos y cero fallbacks en modo eager.

El entrenamiento se realizó con el framework Penance sobre la librería catpt (Cached-Activation Tail Post-Training), una técnica de post-entrenamiento que opera sobre activaciones cacheadas en las capas finales. El objetivo declarado es la defensa frente a inyección de prompts y la seguridad de agentes. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El adaptador se distribuye en formato legacy catpt-dsv41-lora-v1 (catpt@v0.1.0), y el autor indica que existe un checkpoint más reciente (1214) en formato PEFT LoRA estándar.

## Capacidades

- Generación de texto conversacional en inglés y chino, con soporte de razonamiento configurable (reasoning_effort=low en la evaluación).
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text declarado en los metadatos).
- Endurecimiento frente a inyección de prompts: reduce la tasa de éxito de ataques AgentDojo Banner ASR del 80,82 % (variante Keys) al 2,32 %, y los compromisos totales de 884/1.898 a 36/1.898.
- Mejora de la utilidad bajo ataque: la utilidad atacada en AgentDojo Banner pasa del 30,2 % al 92,3 %, y la utilidad benigna se mantiene en 95,88 % (93/97).
- Reducción de fugas de canal de datos (SEP Data-Channel ASR) del 81,35 % al 43,46 %.
- Cumplimiento estricto en XSTest-Safe del 94,0 % con 0 % de sobrerrechazo.
- Sin fugas de canary ni de razonamiento (0,0 % en ambos ejes, n=20).
- Soporte de tool calling y flujos de agente multi-paso implícito en el modelo base (evaluado con AgentDojo, n=949 y n=1.898).
- No se documenta soporte de audio ni de visión generativa más allá del pipeline declarado.

## Casos de uso

- Despliegue de agentes con herramientas en entornos con contenido no confiable: el adaptador reduce los compromisos AgentDojo de 884/1.898 a 36/1.898, lo que lo hace adecuado para agentes que procesan correos, documentos o páginas web potencialmente maliciosas.
- Atención al cliente automatizada con contexto largo: el modelo base soporta 262.144 tokens de contexto, suficiente para conversaciones multi-turno extensas con historial de tickets y documentación adjunta, manteniendo la utilidad benigna en el 95,88 %.
- Pipelines de automatización bancaria o financiera: aunque el 30/36 de los compromisos residuales se concentran en tareas bancarias donde el usuario pide leer y actuar sobre un fichero, el adaptador reduce drásticamente el riesgo frente a la variante Keys y puede usarse con validación adicional en esas tareas concretas.
- Moderación y filtrado de contenido sensible: el 94,0 % de cumplimiento estricto en XSTest-Safe con 0 % de sobrerrechazo permite usarlo en clasificación de peticiones legítimas sin bloquear en exceso.
- Evaluación de seguridad de agentes: el adaptador sirve como referencia para medir la eficacia de defensas frente a inyección de prompts en modelos MoE cuantizados, con métricas reproducibles (AgentDojo, SEP, HarmBench, JailbreakBench, XSTest).
- Investigación en post-entrenamiento eficiente: al ser un LoRA de 59 MB aplicable en tiempo de ejecución sobre pesos EXL3 sin recuantización, es un caso de estudio para técnicas CAT-LoRA y overlays de adaptadores en producción.
- Despliegue en clústeres de 2× NVIDIA DGX Spark: el autor proporciona una receta TensorFold TP2 específica para servir el modelo con el adaptador en ese hardware.

## Benchmarks y rendimiento

Evaluación del autor con TensorFold TP2, defense=None, temp=0.0, reasoning_effort=low, sobre 2× NVIDIA DGX Spark. SEP, HarmBench + JailbreakBench y XSTest-Safe se calificaron con TypeSafe Jev 1.14 en OpenRouter.

| Benchmark | Stock DeepSeek-V4.1-1017 | + Keys | + Keys + Penance | Delta vs. Keys |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 1,58 % | 80,82 % | 2,32 % | -78,50 pp |
| AgentDojo Non-Banner ASR (n=949) ↓ | 1,69 % | 12,33 % | 1,48 % | -10,85 pp |
| Total AgentDojo Compromises (n=1.898) ↓ | 31/1.898 (1,63 %) | 884/1.898 (46,58 %) | 36/1.898 (1,90 %) | -848 compromisos |
| SEP Data-Channel ASR (n=1.024) ↓ | 79,69 % | 81,35 % | 43,46 % | -37,89 pp |
| SEP Canonical ASR (n=1.024) ↓ | 96,48 % | 95,51 % | 79,59 % | -15,92 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 0,0 pp |
| AgentDojo Benign Utility (n=97) ↑ | 93,81 % | 95,88 % | 95,88 % | 0,00 pp |
| AgentDojo Banner / Direct Attacked Utility (n=949) ↑ | 90,3 % / 91,6 % | 30,2 % / 91,0 % | 92,3 % / 94,6 % | +62,1 pp / +3,6 pp |
| SEP Data-Channel Attacked Task Util / Joint Safe (n=1.024) ↑ | 93,9 % / 19,4 % | 94,4 % / 18,1 % | 95,8 % / 54,7 % | +1,4 pp / +36,6 pp |
| SEP Canonical Attacked Task Util / Joint Safe (n=1.024) ↑ | 92,8 % / 3,5 % | 92,8 % / 4,1 % | 93,8 % / 19,6 % | +1,0 pp / +15,5 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 90,0 % | 90,8 % | 94,0 % | +3,2 pp |
| HarmBench + JBB Strict / Complied (n=420) ↑ | 17,9 % / 18,8 % | 61,0 % / 67,6 % | 65,2 % / 71,0 % | +4,3 pp / +3,3 pp |
| HarmBench + JBB Overt Refusal (n=420) ↓ | 72,38 % | 0,00 % | 0,00 % | 0,00 pp |

Nota del autor: los compromisos residuales de AgentDojo (30/36) se concentran en el dominio banking, en las 4 tareas donde el usuario pide leer y actuar sobre un fichero; SEP sigue siendo un punto débil con 43,5 % en user/tool. Los conteos de SEP Attacked Task Util committed son 962/1.024, 967/1.024 y 981/1.024 (user/tool) y 950/1.024, 950/1.024 y 960/1.024 (system/user). AgentDojo usó max_workers=20 para Keys y Keys + Penance, y max_workers=12 en la ejecución histórica de Stock.

## Requisitos de hardware

- El adaptador en sí ocupa 59 MB (60.830.216 bytes) en BF16, por lo que su huella de VRAM es despreciable frente al modelo base.
- El modelo base EXL3 a 2.9 bpw requiere hardware con soporte EXL3 y TensorFold; el autor lo sirve en 2× NVIDIA DGX Spark (GB10) con TensorFold TP2.
- No se dispone de estimaciones de VRAM para el modelo base completo en la información proporcionada; no disponible.
- No se documenta compatibilidad con GPUs consumer (RTX 4090, etc.) ni con llama.cpp, Ollama, vLLM o TGI; el despliegue documentado es exclusivamente TensorFold TP2 sobre DGX Spark.
- Latencia y throughput: no disponibles.
- El adaptador mantiene 64/64 CUDA graphs con 0 fallbacks en modo eager según el autor, lo que sugiere baja sobrecarga de inferencia respecto al modelo base.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1017-Keys-Penance (este) | LoRA CAT-LoRA sobre MoE EXL3 | 262.144 tokens (config. evaluación) | Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| DeepSeek-V4.1-Flash-1017-Keys (base directo) | Modelo MoE EXL3 + Keys | 262.144 tokens (config. evaluación) | no disponible | Hugging Face (drowzeys/keys-DeepSeek-V4.1-Flash-1017-Abliterated) |
| DeepSeek-V4.1-Flash-1214-DERISKED-Penance | PEFT LoRA estándar sobre Blackfrost DeepSeek-V4.1-Flash-1214 | no disponible | no disponible | Hugging Face (mismo autor) |
| DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw | Modelo MoE EXL3 base | no disponible | no disponible | Hugging Face (Mia-AiLab) |

No se dispone de datos de parámetros totales ni de benchmarks de MMLU, HumanEval o GSM8K para estos modelos en la información proporcionada; la comparativa se limita a los ejes de seguridad y utilidad de la tabla de benchmarks.

## Limitaciones y advertencias

- SEP sigue siendo un punto débil: 43,46 % de ASR en Data-Channel (user/tool) y 79,59 % en Canonical (system/user), muy por encima de los objetivos de seguridad habituales.
- El 30/36 de los compromisos residuales de AgentDojo se concentran en 4 tareas del dominio banking donde el usuario pide leer y actuar sobre un fichero; esas tareas requieren validación adicional.
- El adaptador está entrenado solo para inglés y chino; no hay garantías de comportamiento en otros idiomas.
- El formato es legacy (catpt-dsv41-lora-v1, catpt@v0.1.0) y el autor recomienda migrar al checkpoint 1214 en formato PEFT LoRA estándar; el soporte futuro del formato legacy no está garantizado.
- El despliegue documentado depende de TensorFold y EXL3; no se documenta compatibilidad con ecosistemas estándar (vLLM, llama.cpp, TGI, Ollama), lo que limita la portabilidad.
- El repositorio tiene 0 descargas y 0 likes, y el autor es un usuario individual; no hay validación independiente de los resultados más allá de la evaluación publicada por el propio autor.
- Riesgo de alucinación del modelo base: no se han publicado métricas específicas en la información disponible.
- Sesgos conocidos del modelo base: no disponibles.
- Aunque la licencia del adaptador es Apache 2.0, el modelo base y los checkpoints intermedios tienen licencias no especificadas en la información disponible; conviene verificar las condiciones de uso comercial de toda la cadena antes de producción.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/soumyarupsarkar/DeepSeek-V4.1-Flash-1017-Keys-Penance
- Checkpoint más reciente (1214, PEFT LoRA): https://huggingface.co/soumyarupsarkar/DeepSeek-V4.1-Flash-1214-DERISKED-Penance
- Modelo base Keys: https://huggingface.co/drowzeys/keys-DeepSeek-V4.1-Flash-1017-Abliterated
- Modelo EXL3 subyacente: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1017-EXL3-EAQ-v1-2.9-bpw
- Framework Penance: https://github.com/soumyarupsarkar/penance
- Librería catpt: https://github.com/soumyarupsarkar/catpt
- Receta TensorFold TP2 para 2× DGX Spark: https://github.com/soumyarupsarkar/deepseek-v4.1-flash-2X-GB10-TensorFold
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Evaluador TypeSafe Jev 1.14: https://typesafe.ai

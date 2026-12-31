# Sajjadur/Qwen3-4B-Memento-SFT

## Resumen

Qwen3-4B-Memento-SFT es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario Sajjadur para la White Circle Halo Competition (pista de post-entrenamiento ft-hf). El objetivo concreto del modelo es dotar a un LLM de 4B parametros de memoria a largo plazo persistente mediante cinco herramientas: `memory_save`, `memory_update`, `memory_forget`, `memory_search` y `profile_write`.

Se trata de la primera etapa (SFT) del proyecto Qwen3-4B-Memento: sobre este checkpoint se aplicaron posteriormente 75 pasos de GRPO. El entrenamiento consistio en un LoRA SFT fusionado con los pesos base, usando 12.860 filas de datos derivadas de trayectorias de profesores (gpt-oss-120b y Mistral Large 3) y datos de auto-destilacion general.

Su relevancia reside en que demuestra que un modelo de tan solo 4.000 millones de parametros puede gestionar operaciones de memoria a largo plazo con una precision de acciones del 84,4 %, frente al 60,7 % del modelo base. El contexto de servicio recomendado por el autor es de 32.768 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3), ajuste LoRA SFT fusionado sobre Qwen3-4B-Instruct-2507 |
| Parametros totales | 4B (modelo base Qwen3-4B); recuento no verificado en el repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (via `--max-model-len 32768` en vLLM) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 y aplica un LoRA SFT fusionado posteriormente en los pesos base. El entrenamiento se realizo con Halo, el toolkit de post-entrenamiento abierto de White Circle, siguiendo la configuracion `memory-agent/sft/sft-memory-v3.yaml` sobre 12.860 filas de Sajjadur/memento-train (config `sft-v3`). La composicion del dataset es: 8.104 filas de trayectorias del profesor gpt-oss-120b (via Nebius Token Factory), 2.934 filas de trayectorias de Mistral Large 3 (via Mistral API) y 1.822 filas auto-destiladas de proposito general (instrucciones estilo IFEval y GSM8K train) para preservar las capacidades base del modelo.

La especializacion tecnica consistente en ensenar al modelo a invocar de forma fiable las cinco herramientas de memoria dentro de un sistema de prompt y busqueda concretos, que se incluyen en la carpeta `memory-agent/` de la submission de la competicion. El modelo depende de ese harness (prompt de sistema y busqueda de memoria); el autor advierte que otros prompts o herramientas de memoria no han sido probados.

## Capacidades

- Gestion de memoria a largo plazo mediante cinco herramientas: guardar, actualizar, olvidar, buscar y escribir perfil de usuario.
- Uso de herramientas (tool calling) en formato Hermes, compatible con el parser de vLLM.
- Razonamiento multi-paso orientado a agentes con estado persistente entre turnos.
- Generacion de texto conversacional y seguimiento de instrucciones (IFEval se degrada 1,3 puntos respecto al base).
- Preservacion parcial de habilidades generales del modelo base mediante datos auto-destilados (IMEval-style y GSM8K).
- Soporte solo en ingles.

## Casos de uso

- Asistentes conversacionales con memoria de usuario persistente: el modelo registra preferencias y datos del usuario con `profile_write` y los recupera con `memory_search` entre sesiones, evitando repetir preguntas.
- Agentes de atencion al cliente multi-sesion: permite recordar incidencias anteriores con `memory_save` y actualizarlas con `memory_update`, aunque el autor advierte que las actualizaciones son la accion mas debil.
- Sistemas de recomendacion personalizada: el perfil de usuario persistente alimenta recomendaciones coherentes a lo largo del tiempo en un contexto de 32K tokens.
- Automatizacion de flujos de trabajo con estado: en pipelines donde el agente debe recordar decisiones previas entre ejecuciones, usando la memoria como almacen externo consultable.
- Prototipos de investigacion en memoria a largo plazo: base reproducible para evaluar tecnicas de memoria de agentes sobre el benchmark ConvoMem (Sajjadur/convomem-memops).
- Integracion en entornos de desarrollo local: al ser un modelo de 4B con licencia Apache-2.0, puede desplegarse en estaciones de trabajo para experimentar con agentes con memoria sin coste de API.
- Evaluacion comparativa de SFT frente a RL: sirve como referencia del efecto de 75 pasos de GRPO dentro del proyecto Memento.

## Benchmarks y rendimiento

Test split de Sajjadur/convomem-memops (300 episodios, herramientas y prompt finales, temperatura 0, media ± sd sobre 3 semillas):

| Modelo | MemScore judged | MemScore code-only | Action correctness |
|---|---:|---:|---:|
| Qwen3-4B-Memento (este modelo + 75 pasos GRPO) | 72,4 ± 0,2 | 78,3 ± 0,3 | 84,7 ± 0,5 |
| Qwen3-4B-Memento-SFT (este modelo) | 71,4 ± 0,4 | 77,6 ± 0,3 | 84,4 ± 0,2 |
| Qwen3-4B-Instruct-2507 (base) | 39,6 ± 0,4 | 42,6 ± 0,3 | 60,7 ± 0,5 |

Dato adicional del autor: IFEval baja 1,3 puntos respecto al modelo base. En evaluaciones externas (LongMemEval-100) se reporta 38,0 para Qwen3-4B-Memento frente a 22,0 del base, aunque este dato corresponde al modelo con GRPO, no al SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada (el alcance del recuento de parametros no esta verificado; el repo ocupa 8,1 GB, lo que sugiere pesos en precision alta; en BF16, un 4B requiere en torno a 8-10 GB incluyendo KV cache para contextos largos, estimacion orientativa no confirmada por el autor).
- GPU recomendadas: no indicadas por el autor; el despliegue documentado usa vLLM, que aprovecha GPUs como A100, H100 o L40S.
- Encaje en GPU consumer: no confirmado; por tamano (4B), cabria en GPUs de 24 GB como RTX 4090 en cuantizaciones de 8 o 16 bits, aunque no se publican cuantizaciones.
- Opciones de despliegue: vLLM con `--enable-auto-tool-choice --tool-call-parser hermes --max-model-len 32768`. Otras opciones (llama.cpp, Ollama, TGI) no estan documentadas; el repo es de transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MemScore (judged) | Licencia |
|---|---:|---:|---:|---|
| Qwen3-4B-Memento-SFT | 4B | 32.768 | 71,4 | Apache-2.0 |
| Qwen3-4B-Memento (con GRPO) | 4B | 32.768 | 72,4 | Apache-2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4B | no indicado en la info | 39,6 | Apache-2.0 |

No se dispone de comparativas frente a otros modelos de memoria de agentes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia critica del harness: el modelo fue entrenado y puntuado con un prompt de sistema y una busqueda de memoria concretos (carpeta `memory-agent/`). Otros prompts o herramientas de memoria no han sido probados.
- Actualizaciones y olvidos son las acciones mas debiles: solo el 61 % de las actualizaciones dejan un unico valor vigente (el resto mantiene el valor antiguo en una segunda nota) y el 72 % de los olvidos eliminan el valor de todas las notas. Un modelo que responde correctamente puede conservar valores obsoletos o supuestamente olvidados en su almacen.
- Datos de test basados en plantillas: los episodios combinan conversaciones ConvoMem con turnos de plantilla insertados; frases como "next Friday" pueden ser ambiguas entre fechas de sesion. En conjuntos externos las ganancias son menores.
- Solo ingles: el modelo no esta entrenado para otros idiomas.
- Riesgo de errores propio de un modelo de 4B; el autor desaconseja usarlo para memoria en contextos medicos, legales o criticos para la seguridad.
- Licencia de los datos: el modelo es Apache-2.0, pero el dataset de entrenamiento (Sajjadur/memento-train) se publica aparte bajo CC-BY-NC-4.0 por derivar de ConvoMem, lo que puede restringir el uso comercial de derivados del entrenamiento.
- Benchmark de memoria con MemScore propio del proyecto; la comparabilidad con metricas externas es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sajjadur/Qwen3-4B-Memento-SFT
- Modelo con GRPO: https://huggingface.co/Sajjadur/Qwen3-4B-Memento
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de entrenamiento: https://huggingface.co/datasets/Sajjadur/memento-train
- Dataset de evaluacion (MemScore): https://huggingface.co/datasets/Sajjadur/convomem-memops
- Evaluaciones externas: https://huggingface.co/datasets/Sajjadur/memento-external-evals
- Trayectorias del agente: https://huggingface.co/datasets/Sajjadur/Qwen3-4B-Memento-trajectories
- Writeup: https://huggingface.co/spaces/Sajjadur/Qwen3-4B-Memento
- Demo en vivo: https://memento-agent.lovable.app/
- Codigo y receta: https://github.com/rahmansunny071/memento
- Receta del release: https://github.com/rahmansunny071/memento/blob/main/recipes/memento/README.md
- Competicion White Circle Halo: https://github.com/whitecircle/halo/tree/competition
- Halo (toolkit de post-entrenamiento): https://github.com/whitecircle/halo
- Paper de ConvoMem: https://arxiv.org/abs/2511.10523

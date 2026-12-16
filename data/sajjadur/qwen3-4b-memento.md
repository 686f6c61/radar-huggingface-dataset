# Sajjadur/Qwen3-4B-Memento

## Resumen

Qwen3-4B-Memento es un ajuste fino (post-entrenamiento) de Qwen/Qwen3-4B-Instruct-2507 desarrollado por Sajjadur para la competicion White Circle Halo (pista ft-hf). El modelo convierte un asistente conversacional de 4.000 millones de parametros en un agente con memoria a largo plazo persistente entre conversaciones, capaz de gestionar su propio almacen de memoria mediante cinco herramientas: `memory_save`, `memory_update`, `memory_forget`, `memory_search` y `profile_write`.

Su relevancia radica en que demuestra que un modelo pequeno (4B) puede superar ampliamente a su base en tareas de memoria conversacional: en el split de test de ConvoMem-memops obtiene un MemScore juzgado de 72,4 frente a 39,6 del modelo base, y se situa segundo en el leaderboard completo por detras de GLM 5.4 (76,6), ejecutandose en un portatil. El entrenamiento combina SFT con LoRA (12.860 filas, incluyendo trayectorias de profesores como gpt-oss-120b y Mistral Large 3) y 75 pasos de GRPO multi-turno en un entorno Halo.

La arquitectura subyacente es la de Qwen3-4B-Instruct-2507 (transformer denso, contexto nativo de 32.768 tokens segun el comando de despliegue recomendado), con pesos en safetensors y licencia Apache-2.0. Esta orientado exclusivamente a ingles y su uso en produccion depende del harness de memoria con el que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (modelo base Qwen3-4B-Instruct-2507) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun `--max-model-len 32768` en el comando de despliegue) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (pesos); datos de entrenamiento bajo CC-BY-NC-4.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros, y se post-entrena en dos fases con el toolkit Halo de White Circle. La primera fase es SFT con LoRA fusionado sobre 12.860 filas del dataset `Sajjadur/memento-train` (config `sft-v3`), compuesto por trayectorias generadas por profesores (gpt-oss-120b y Mistral Large 3) y un 14% de filas generales auto-destiladas para preservar las capacidades del modelo base. Esta fase por si sola esta publicada como `Sajjadur/Qwen3-4B-Memento-SFT`.

La segunda fase es GRPO multi-turno de 75 pasos en un entorno Halo, sobre 400 episodios de entrenamiento (config `rl-v2`), 100 de cada una de las cuatro areas mas debiles: restricciones proactivas, fechas relativas, borrados y memoria conversacional. La recompensa es por categoria y combina comprobaciones de codigo con un juez LLM. El resultado son pesos fusionados que gestionan memoria mediante llamadas a herramientas, con un prompt de sistema y una busqueda de memoria especificos que forman parte del harness `memory-agent/` de la competicion.

## Capacidades

- Generacion de texto conversacional multi-turno con memoria persistente entre sesiones.
- Gestion de memoria a largo plazo mediante cinco herramientas: `memory_save`, `memory_update`, `memory_forget`, `memory_search` y `profile_write`.
- Recuperacion de hechos almacenados y uso del valor mas reciente tras una actualizacion.
- Borrado de informacion a peticion del usuario (`memory_forget`).
- Aplicacion proactiva de restricciones permanentes (por ejemplo, alergias) sin necesidad de que el usuario las repita.
- Reconocimiento de desconocimiento: responde "I don't know" cuando nunca se le ha informado de un dato.
- Soporte de tool calling / function calling (parser `hermes` en vLLM).
- Capacidades generales del modelo base preservadas: instrucciones (IFEval), matematicas (GSM8K), conocimiento (MMLU) y llamada a funciones (BFCL), con cambios dentro del intervalo de confianza del 95% respecto al base.
- Capacidad de agente con razonamiento multi-paso dentro del bucle de herramientas de memoria.
- Multilingue: no, solo ingles.

## Casos de uso

- Asistente personal con memoria entre sesiones: el modelo guarda preferencias, datos biograficos y contexto del usuario con `memory_save` y `profile_write`, y los recupera con `memory_search` en conversaciones posteriores, algo que el modelo base no hace de forma fiable (MemScore 72,4 frente a 39,6).
- Atencion al cliente con historial persistente: permite recordar incidencias previas, cambios de datos de contacto o restricciones del cliente entre tickets, aplicando actualizaciones con `memory_update` y borrados con `memory_forget` cuando el cliente lo solicita.
- Agentes de soporte con restricciones permanentes: el modelo aplica condiciones fijas (alergias, preferencias de idioma, limitaciones contractuales) sin que el usuario tenga que repetirlas en cada turno, gracias al entrenamiento en "proactive constraints".
- Gestion de privacidad en asistentes conversacionales: la capacidad de `memory_forget` y la regla de "nunca almacenar un secreto" (evaluada en action correctness) lo hacen adecuado para flujos donde el usuario pide eliminar datos sensibles.
- Evaluacion e investigacion en memoria conversacional: sirve como baseline reproducible en ConvoMem-memops, LongMemEval-100 y LoCoMo, con harness y datos publicados, para comparar tecnicas de memoria a largo plazo en modelos pequenos.
- Despliegue en portatil o edge para demos de agentes con memoria: con 4B parametros y cuantizacion adecuada, el modelo puede ejecutarse en hardware consumer, como demuestra la propia model card al senalar que "runs on a laptop".
- Integracion en pipelines de agentes con tool calling: al soportar el parser `hermes` en vLLM, puede conectarse a orquestadores que expongan las cinco herramientas de memoria como funciones.

## Benchmarks y rendimiento

Resultados en el split de test de `Sajjadur/convomem-memops` (300 episodios, temperatura 0, media ± desviacion estandar sobre 3 semillas, mismo harness para todos):

| Modelo | MemScore juzgado | MemScore solo codigo | Correccion de accion |
|---|---:|---:|---:|
| Qwen3-4B-Memento | 72,4 ± 0,2 | 78,3 ± 0,3 | 84,7 ± 0,5 |
| Qwen3-4B-Memento-SFT | 71,4 ± 0,4 | 77,6 ± 0,3 | 84,4 ± 0,2 |
| Qwen3-4B-Instruct-2507 (base) | 39,6 ± 0,4 | 42,6 ± 0,3 | 60,7 ± 0,5 |

Cambio en capacidades generales respecto al modelo base (bootstrap pareado, IC del 95%, mismos items):

| Benchmark | Cambio |
|---|---:|
| IFEval | −1,1 [−3,3; +1,1] |
| GSM8K | +1,6 [+0,0; +3,4] |
| MMLU | +0,2 [−0,6; +1,0] |
| BFCL | +0,7 [−0,3; +1,8] |

Conjuntos externos no vistos en entrenamiento:

| Benchmark | Qwen3-4B-Memento | Base |
|---|---:|---:|
| LongMemEval-100 | 38,0 | 22,0 |
| LoCoMo (preguntas respondibles) | 29,9 | 21,0 |

En el leaderboard completo de la competicion, Qwen3-4B-Memento ocupa la segunda posicion en MemScore juzgado (GLM 5.4 lidera con 76,6), por delante de gpt-5-mini, GPT-6 Luna, gpt-oss-120b/20b, Ministral 3 8B y Muse Spark 1.3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo denso de 4B en safetensors (repo de 8,1 GB, probablemente con pesos en precision alta), se requiere aproximadamente 8-10 GB en FP16/BF16 y menos con cuantizacion, pero el autor no publica cifras.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor indica que "runs on a laptop", lo que sugiere viabilidad en GPU consumer, aunque no especifica modelos.
- Cabe en GPU consumer: si, segun la afirmacion del autor de que funciona en un portatil; no se detallan modelos concretos.
- Opciones de despliegue: vLLM es la opcion documentada, con el comando `vllm serve Sajjadur/Qwen3-4B-Memento --enable-auto-tool-choice --tool-call-parser hermes --max-model-len 32768`. Tambien es compatible con transformers y text-generation-inference segun los tags del repo. No se documentan llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MemScore (juzgado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Memento | 4B | 32.768 | 72,4 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible en la informacion | 39,6 | Apache-2.0 | Hugging Face |
| Qwen3-4B-Memento-SFT | 4B | No disponible en la informacion | 71,4 | Apache-2.0 | Hugging Face |
| GLM 5.4 | No disponible | No disponible | 76,6 | No disponible | Leaderboard de la competicion |

Otras alternativas presentes en el leaderboard (gpt-5-mini, GPT-6 Luna, gpt-oss-120b/20b, Ministral 3 8B, Muse Spark 1.3) no tienen resultados numericos detallados en la informacion proporcionada.

## Limitaciones y advertencias

- El harness importa: el modelo fue entrenado y evaluado con una busqueda de memoria y un prompt de sistema concretos (carpeta `memory-agent/`). Otras herramientas de memoria o prompts no han sido probadas.
- Actualizaciones y borrados son las acciones mas debiles: el 60% de las actualizaciones dejan un unico valor vigente (el resto conserva el valor antiguo en una segunda nota) y el 75% de los borrados eliminan el valor de todas las notas. Un modelo que responde correctamente puede mantener un valor obsoleto u olvidado en su almacen.
- Los datos de test son basados en plantillas: episodios de ConvoMem con turnos insertados; frases como "next Friday" pueden ser ambiguas segun las fechas de sesion.
- En conjuntos externos las ganancias son menores (LongMemEval-100: 38,0 frente a 22,0 del base; LoCoMo: 29,9 frente a 21,0).
- Solo ingles: no soporta otros idiomas.
- Modelo de 4B con errores: no debe usarse para memoria en contextos medicos, legales o criticos para la seguridad.
- Licencia: los pesos son Apache-2.0, pero los datos de entrenamiento se publican bajo CC-BY-NC-4.0 (derivados de ConvoMem), lo que restringe su uso comercial.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; el modelo puede responder "I don't know" cuando no tiene el dato, pero no hay garantia sistematica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sajjadur/Qwen3-4B-Memento
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Version SFT: https://huggingface.co/Sajjadur/Qwen3-4B-Memento-SFT
- Writeup en Hugging Face Spaces: https://huggingface.co/spaces/Sajjadur/Qwen3-4B-Memento
- Dataset de entrenamiento: https://huggingface.co/datasets/Sajjadur/memento-train
- Episodios de test y dev (MemScore): https://huggingface.co/datasets/Sajjadur/convomem-memops
- Evaluaciones externas: https://huggingface.co/datasets/Sajjadur/memento-external-evals
- Trayectorias del agente: https://huggingface.co/datasets/Sajjadur/Qwen3-4B-Memento-trajectories
- Demo en vivo: https://memento-agent.lovable.app/
- Competicion White Circle Halo: https://github.com/whitecircle/halo/tree/competition
- Toolkit Halo: https://github.com/whitecircle/halo
- Paper ConvoMem: arXiv:2511.10523

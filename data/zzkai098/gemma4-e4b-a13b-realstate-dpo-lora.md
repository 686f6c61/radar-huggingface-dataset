# zzkai098/gemma4-e4b-a13b-realstate-dpo-lora

## Resumen

El modelo `zzkai098/gemma4-e4b-a13b-realstate-dpo-lora` es un adaptador LoRA (PEFT) desarrollado por el usuario zzkai098 sobre el checkpoint base `google/gemma-4-e4b-it-qat-q4_0-unquantized`. Se trata de un ajuste fino mediante DPO (Direct Preference Optimization) orientado especificamente a tareas de agente de codigo, concretamente a la correccion de llamadas fallidas en la herramienta `edit_file` dentro de trayectorias de agente multi-turno.

El adaptador fue entrenado con 252 pares de correccion extraidos de 720 trayectorias reales de agente, donde cada prompt reconstruye token a token el contexto exacto que el arnes de competicion enviaba en el paso de edicion de fichero. La respuesta elegida (chosen) es la edicion exitosa posterior del propio modelo o una edicion reparada, mientras que la rechazada (rejected) es la llamada fallida original. El adaptador se inicializa desde el adaptador SFT previo A12a.

Este adaptador se presento como solucion para la pista E4B de la competicion Kaggle Gemma 4 Developer Agent. Su relevancia es acotada: es un artefacto de investigacion de un participante de competicion, con mejoras marginales en una metrica especifica de copia de estado de agente (del 75,0% al 80,2%) pero sin mejora medible en tareas resueltas. Es util como referencia metodologica para quienes trabajen en ajuste fino de agentes de codigo con DPO sobre contextos reales de ejecucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 (adaptador de bajo rango) |
| Parametros totales | no disponible (adaptador de 18 MB; el modelo base no se detalla) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base Gemma 4 E4B) |
| Tipos de cuantizacion | El adaptador se sirve sobre checkpoint QAT: `gemma-4-e4b-it-qat-w4a16-ct` (w4a16) o `q4_0-unquantized` en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Gemma Terms of Use (codigo del repo GitHub bajo MIT) |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango r=8, alpha=16 y dropout 0,05 aplicado exclusivamente a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` del modelo de lenguaje (no a modulos de vision ni a otras capas). El fichero del adaptador ocupa 18 MB y sus nombres de tensor siguen el formato de competicion (`base_model.model.model.language_model.layers.N...`).

El entrenamiento emplea DPO sobre 252 pares de correccion minados de 720 trayectorias reales de agente. Cada prompt se reconstruyo token a token para coincidir con el contexto exacto enviado por el arnes en el paso `edit_file`, y se valido contra las longitudes de prompt registradas. Los pares se inicializan a partir del adaptador SFT de span-loss A12a. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset mas alla de las trayectorias de agente, ni si se aplicaron otras tecnicas de alineacion adicionales.

## Capacidades

- Generacion y edicion de codigo en el contexto de un agente de desarrollo (herramienta `edit_file`).
- Correccion de llamadas de edicion fallidas en trayectorias multi-turno de agente.
- Copia fiel de estado de agente: localizacion de `old_string` en contextos previamente exitosos.
- Mantenimiento del formato de tool calling del modelo base (a diferencia de la variante SFT A13a).
- Razonamiento multi-paso dentro de bucles de agente con herramienta de edicion de ficheros.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en ajuste fino de agentes de codigo: el adaptador sirve como referencia reproducible de como minar pares DPO desde trayectorias reales de agente y reconstruir contextos exactos de prompt, util para equipos que disenen pipelines de datos de preferencia para agentes.
- Correccion de errores de edicion en agentes SWE: se puede integrar en un arnes de agente que use la herramienta `edit_file` para reducir llamadas fallidas cuando el modelo intenta aplicar un parche sobre un bloque ya modificado, aprovechando la mejora del 75,0% al 80,2% en la metrica de copia de estado.
- Servicio de inferencia con vLLM y LoRA dinamico: el adaptador se puede cargar junto al modelo base en vLLM 0.19.1 mediante `--enable-lora --max-lora-rank 8`, permitiendo alternar entre el modelo base y el adaptador en produccion sin duplicar pesos.
- Experimentacion con PEFT en bf16: mediante `PeftModel.from_pretrained` sobre el checkpoint `q4_0-unquantized`, util para entornos de investigacion que no dispongan de vLLM.
- Benchmarking de adaptadores sobre Gemma 4 E4B: sirve como punto de comparacion para otros adaptadores DPO o SFT en tareas de agente de codigo, dado que el autor publica el codigo y el pipeline de evaluacion.
- Docencia y divulgacion sobre DPO aplicado a agentes: el repositorio de GitHub con pipeline y evaluacion completa permite reproducir el proceso de minado de pares y entrenamiento como caso de estudio.

## Benchmarks y rendimiento

| Metrica | Base | A13b |
|---|---|---|
| Agent-state copy eval, estados previamente exitosos (`old_string` encontrado) | 75,0% | 80,2% |
| Agente multi-turno, 80 tareas FreshSWE (emparejadas) | 19 | 20 (no significativo) |
| Kaggle leaderboard (enviado como a17) | public 0,05 (a15, sin adaptador) | public 0,05 / private 0,03 |

El autor indica que el adaptador mantuvo intacto el formato de tool calling (a diferencia de la variante SFT A13a) pero no mejoro de forma medible las tareas resueltas. La mejora en la metrica de copia de estado es de 5,2 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; depende del modelo base Gemma 4 E4B, cuyo tamano no se detalla en la informacion proporcionada. El adaptador en si ocupa 18 MB.
- GPU recomendadas: no disponible. El autor indica servir el modelo en vLLM 0.19.1 sobre el checkpoint QAT `gemma-4-e4b-it-qat-w4a16-ct`, lo que sugiere despliegue en GPU, pero no especifica modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: vLLM 0.19.1 con `--enable-lora --max-lora-rank 8 --lora-modules main_lora=<ruta>`; PEFT en bf16 con `PeftModel.from_pretrained` sobre `google/gemma-4-e4b-it-qat-q4_0-unquantized`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zzkai098/gemma4-e4b-a13b-realstate-dpo-lora` (este) | adaptador LoRA r=8 (18 MB) | no disponible | 80,2% copy eval; 20/80 FreshSWE | Gemma Terms of Use | Hugging Face (0 descargas) |
| Variante SFT A13a (mismo autor) | adaptador LoRA | no disponible | no disponible | Gemma Terms of Use | no disponible en la informacion |
| Modelo base `google/gemma-4-e4b-it-qat-q4_0-unquantized` | no disponible | no disponible | 75,0% copy eval; 19/80 FreshSWE | Gemma Terms of Use | Google / Hugging Face |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Mejora marginal y no significativa: el autor reconoce que el adaptador no mejoro de forma medible las tareas resueltas (20 frente a 19 sobre 80 tareas FreshSWE, marcado como no significativo).
- Alcance muy restringido: el adaptador esta especializado en la herramienta `edit_file` y en contextos de agente reconstruidos de una competicion concreta; su generalizacion a otros arneses o herramientas no esta demostrada.
- Licencia Gemma: el uso esta sujeto a los Gemma Terms of Use, que imponen restricciones de uso comercial y obligaciones de atribucion; el codigo del repositorio GitHub es MIT, pero los pesos derivados de Gemma no.
- Idiomas soportados no documentados: no se especifica que idiomas cubre el adaptador ni el modelo base en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentado por el autor; al ser un adaptador de agente, los fallos se manifiestan como ediciones incorrectas o llamadas de herramienta mal formadas.
- Dependencia de version concreta: el autor especifica vLLM 0.19.1 y el checkpoint QAT `gemma-4-e4b-it-qat-w4a16-ct`; otras versiones o checkpoints pueden no ser compatibles.
- Artefacto de competicion con nula traccion: 0 descargas y 0 likes en Hugging Face, sin validacion externa independiente.
- Sin datos de contexto, parametros totales ni requisitos de hardware del modelo base en la informacion proporcionada, lo que impide estimar costes de despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/zzkai098/gemma4-e4b-a13b-realstate-dpo-lora
- Repositorio GitHub (codigo, pipeline de datos y evaluacion): https://github.com/zzkai098/gemma4-dev-agent
- Competicion Kaggle Gemma 4 Developer Agent: https://www.kaggle.com/competitions/gemma-4-developer-agent
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Modelo base: https://huggingface.co/google/gemma-4-e4b-it-qat-q4_0-unquantized

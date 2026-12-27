# periclinelabs/Bead-1-Mini

## Resumen

Bead 1 Mini es un modelo de lenguaje pequeno (SLM) de tipo instruct desarrollado por Pericline Labs, entrenado desde cero sobre una arquitectura propia denominada Bead, de tipo transformer con profundidad recurrente (recurrent depth). Con 49,55 millones de parametros, esta disenado para chat ligero, generacion de JSON estructurado, tool calling y tareas de enrutamiento, y se presenta como un modelo apto para despliegue en el borde (edge) y como proyecto de investigacion.

Su rasgo tecnico mas distintivo es su nucleo recurrente: las capas 4 a 11 de un transformer GQA de 16 capas se ejecutan entre 1 y 4 veces en inferencia, de modo que la profundidad efectiva es ajustable en tiempo de ejecucion sin cambiar los pesos. El autor lo situa, en sus propias pruebas, en la frontera de Pareto en varios benchmarks de instruct (TruthfulQA, BFCLv3, IFEval) frente a modelos abiertos de tamano similar, incluidos algunos del triple de parametros.

Es relevante ahora como ejemplo de una tendencia creciente: modelos por debajo de 100M de parametros con soporte nativo de tool calling y plantilla de chat, que permiten ejecutar asistentes con funciones en hardware muy limitado. Sus limitaciones son explicitas: contexto de 2K, solo ingles, rendimiento debil en conversacion multi-turno y una licencia Apache 2.0 sin restricciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer GQA de 16 capas con nucleo recurrente (capas 4-11, bucle de 1 a 4 veces en inferencia) |
| Parametros totales | 49.546.581 (49,55M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2K tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; los pesos se publican en safetensors y el autor muestra inferencia en bfloat16 |
| Idiomas soportados | Ingles unicamente (el autor indica explicitamente que no es multilingue) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, requiere `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Bead 1 Mini es un transformer de 16 capas con atencion por grupos (GQA) y un tokenizador BPE propio de vocabulario 32.768. La innovacion principal es el nucleo recurrente: las capas 4 a 11 se repiten entre 1 y 4 veces durante la inferencia, controlado mediante el parametro `n_loops` (por defecto 4). Esto permite intercambiar profundidad computacional por latencia sin reentrenar el modelo; el autor indica que la diferencia de calidad entre 1 y 4 bucles es pequena en la mayoria de aplicaciones. El modelo se distribuye con codigo de modelado propio (`custom_code`), por lo que exige `trust_remote_code=True` al cargarlo con transformers.

El autor indica que el modelo se entreno desde cero, pero la model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de alineamiento como RLHF o DPO. Si se documenta la plantilla de chat, el formato de tool calling (`<tool_call>[...]</tool_call>`) y un script CLI interactivo (`chat.py`) con control de bucles.

## Capacidades

- Generacion de texto y chat instructivo en ingles.
- Seguimiento de instrucciones (evaluado con IFEval en las variantes prompt-strict e inst-strict).
- Tool calling y function calling: el modelo emite llamadas en JSON delimitadas por etiquetas `tool_call` cuando recibe definiciones de herramientas via `apply_chat_template(..., tools=tools)`, y responde directamente cuando no aplica ninguna herramienta.
- Generacion de JSON estructurado y enrutamiento ligero (lightweight routing).
- Profundidad recurrente ajustable (`n_loops=1..4`) para controlar latencia frente a calidad.
- Sin capacidades de vision, audio ni modo de razonamiento extendido (thinking) documentadas.
- No multilingue: solo ingles.

## Casos de uso

- Function calling en un asistente local: con definiciones JSON de herramientas y la plantilla de chat, el modelo decide si llamar a una funcion y emite la llamada en formato `tool_call`; su tamano permite ejecutarlo en un portatil o un dispositivo de borde.
- Enrutador de consultas en pipelines multi-modelo: el modelo clasifica o enruta peticiones entrantes hacia modelos mas grandes o hacia herramientas concretas, tarea para la que el autor lo recomienda expresamente y que no exige contexto largo.
- Generacion de JSON estructurado para integraciones: peticiones de extraccion y formateo en un solo turno, con salida que puede validarse contra un esquema antes de enviarla a un sistema posterior.
- Chat ligero embebido en aplicaciones: interfaz conversacional de un solo turno en una app de escritorio o movil, aprovechando el contexto de 2K y la inferencia en bfloat16 con ~50M de parametros.
- Investigacion sobre profundidad recurrente: el modelo permite comparar `n_loops=1..4` sobre el mismo checkpoint para estudiar el efecto de la profundidad efectiva en calidad y latencia, algo poco comun en checkpoints abiertos de este tamano.
- Evaluacion de seguridad y veracidad en modelos pequenos: el autor lo presenta en la frontera de Pareto de TruthfulQA frente a modelos de su talla, lo que lo hace util como referencia en estudios de calibracion y veracidad.
- Automatizacion de tareas de clasificacion o etiquetado en un solo turno dentro de un pipeline de CI o de procesamiento por lotes, donde el coste por token es determinante.

## Benchmarks y rendimiento

La model card menciona resultados propios en TruthfulQA (MC2), BFCLv3 (overall y simple) e IFEval (prompt-strict e inst-strict), comparados con siete modelos abiertos de tamano similar, y afirma que el modelo gana en TruthfulQA incluso frente a modelos del triple de tamano y que queda "a distancia de KLM 1.6-chat" en varios benchmarks. Sin embargo, los resultados numericos se presentan unicamente como imagenes (`assets/benchmarks-table.png` y graficas de dispersion) y no estan disponibles como texto en la informacion proporcionada, por lo que no se pueden reproducir cifras concretas.

No se han publicado cifras numericas de benchmarks en formato textual en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 49,55M de parametros, los pesos en bfloat16 ocupan aproximadamente 0,1 GB (el repositorio completo, con codigo y assets, mide 0,2 GB). La VRAM real vendra dominada por el KV cache: con GQA y contexto de 2K, es del orden de decenas de MB en bfloat16; el modelo cabe de sobra en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente; funciona tambien en CPU, dado el tamano. No requiere A100, H100 ni RTX 4090.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con soporte de bfloat16 o float16 (por ejemplo, cualquier RTX reciente), y tambien en Apple Silicon y CPU.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `trust_remote_code=True` es la via documentada; el autor proporciona un CLI interactivo (`chat.py`). Debido a la arquitectura con `custom_code` y al bucle recurrente, el soporte en vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible y requeriria implementacion especifica.
- Latencia y throughput: no disponibles numericamente. Cualitativamente, `n_loops=1` reduce la latencia frente al valor por defecto `n_loops=4`, segun el autor.

## Comparativa con modelos similares

La model card afirma haber comparado Bead 1 Mini con siete modelos abiertos de tamano similar y menciona explicitamente a "KLM 1.6-chat" como referencia cercana en varios benchmarks, pero no detalla nombres, parametros ni cifras en la informacion proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bead 1 Mini | 49,55M | 2K | Apache 2.0 | Hugging Face (transformers, custom_code) | Nucleo recurrente de 1-4 bucles; solo ingles |
| KLM 1.6-chat | No disponible | No disponible | No disponible | No disponible | Citado por el autor como referencia de rendimiento cercano |
| Otros modelos de ~50M (siete comparados en la model card) | No disponible | No disponible | No disponible | No disponible | Nombres no detallados en la informacion proporcionada |

No hay datos suficientes para una comparativa cuantitativa; las graficas de dispersion del autor (BFCLv3, IFEval, TruthfulQA frente a tamano) estan en imagenes no transcritas.

## Limitaciones y advertencias

- Tamano muy reducido: con ~50M de parametros, el modelo comete errores y no debe usarse en tareas que exijan fiabilidad alta sin validacion posterior.
- Multi-turno debil: el autor advierte que rinde mejor en tareas de un solo turno y es "relativamente debil" en chat multi-turno.
- Contexto corto y degradacion en el borde: 2K tokens de contexto entrenado, con degradacion notable de calidad cerca del limite, como es habitual en modelos pequenos.
- Solo ingles: no es multilingue; su uso en castellano no esta soportado y probablemente produzca resultados pobres.
- Riesgo de alucinacion: presente en cualquier modelo de lenguaje de este tamano; defensas como TruthfulQA alto no eliminan el riesgo. Validar salidas de tool calling y JSON contra esquema.
- Licencia Apache 2.0: permite uso comercial y modificacion sin restricciones adicionales; el autor declara no ser responsable de las consecuencias derivadas del uso del modelo.
- Requiere `trust_remote_code=True`: la carga ejecuta codigo de modelado personalizado del autor; revisar el codigo antes de desplegarlo en produccion.
- Soporte de herramientas de despliegue (vLLM, llama.cpp, Ollama) no documentado; la arquitectura recurrente puede requerir adaptaciones.
- Sin datos de composicion de entrenamiento ni de alineamiento (RLHF/DPO), lo que dificulta evaluar sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/periclinelabs/Bead-1-Mini
- Model card dedicada: https://periclinelabs.com/models/bead-1-mini/
- Post de lanzamiento: https://periclinelabs.com/blog/introducing-bead-1/
- Pericline Labs: https://periclinelabs.com
- Chat web (Space): https://huggingface.co/spaces/periclinelabs/pericline-chat

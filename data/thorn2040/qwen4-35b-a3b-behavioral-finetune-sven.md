# thorn2040/qwen4-35b-a3b-behavioral-finetune-sven

## Resumen

Qwen4-35B-A3B Behavioral Fine-Tune (Sven) es un ajuste fino conductual del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario thorn2040 (Sven). El modelo parte de una arquitectura MoE de 35B parametros totales con 3B activos (de ahi el sufijo A3B) y ha sido entrenado en dos etapas: un SFT con QLoRA de 4 bits sobre aproximadamente 340 turnos de conversacion derivados de 156 episodios limpios de interaccion real con agentes, seguido de una etapa DPO con 285 pares de preferencia centrados en la recuperacion tras errores de herramientas.

La propuesta del autor es demostrar que un ajuste fino conductual pequeno y quirurgico sobre un MoE de 35B puede superar a un modelo local de 180B en cuatro de cinco categorias de benchmark, con 3,8 veces mas velocidad y sin olvido catastrofico respecto al modelo base (puntuacion agregada identica: 80,3%). Todo el entrenamiento se realizo en tres RTX 3090 (78 GB de VRAM total), lo que lo situa en el ambito del hardware de consumo.

El modelo es relevante ahora porque ilustra una via practica para adaptar modelos abiertos a comportamientos concretos de agente (honestidad ante contexto ausente, recuperacion de errores de tool calling) sin reentrenar desde cero y sin infraestructura de datacenter. La model card no publica los datos de entrenamiento ni los prompts de evaluacion, solo resultados y metodologia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hibrida, con `qwen4exp` y `causal_conv1d` segun la model card) |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | QLoRA 4-bit para entrenamiento; Q8_0 GGUF (56 GB) para serving; UD-Q4_K_XL y UD-Q8_K_XL como referencias comparativas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); el repositorio figura con 0.0 GB, sin pesos publicados en el momento de la consulta |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parametros totales y 3B activos por token. La model card menciona una arquitectura hibrida con atencion `qwen4exp` y un fallback `causal_conv1d`, lo que condiciona el comportamiento del servidor llama.cpp (el guardado y restauracion de KV por slot bloqueaba el servidor, por lo que se desactivo como correccion de estabilidad).

El ajuste fino se hizo en dos etapas. La primera, SFT con QLoRA de 4 bits mediante Unsloth, repartido entre tres RTX 3090 con picos de VRAM de 12,97 / 14,77 / 13,45 GiB por tarjeta. Los datos de origen fueron unas 560 episodios reales multi-turno de sesiones en produccion (hasta 8k tokens, con limpieza consciente de compactacion); tras descartar colas incompletas y episodios cortos quedaron 156 episodios limpios, reescritos en la voz objetivo del asistente ("conciso, directo, honesto sobre contexto ausente, sin divagacion") por un modelo profesor en la nube a un coste aproximado de 0,01 USD por episodio, generando unos 340 turnos de conversacion SFT. No hubo curacion manual, solo filtrado mecanico de uso real.

La segunda etapa, DPO, uso 285 pares de preferencia, todos ellos episodios de recuperacion tras error de herramienta: la respuesta elegida era el comportamiento corregido tras una llamada fallida y la rechazada, el modo de fallo original. El entrenamiento DPO duro 40 pasos en 12,3 minutos con `lr=2e-6`, `beta=0.1` y `max_grad_norm=0.3`. Segun el A/B ciego del autor, casi todo el salto conductual provino del SFT y el DPO aporto un incremento limpio y moderado. Se menciona ademas una LoRA de rango 1 de 62 MB aplicada en tiempo de ejecucion para eliminar rechazos (abliteration), que segun el autor elevo la puntuacion.

## Capacidades

- Generacion de texto y razonamiento general, con un modo de pensamiento (thinking) cuyo presupuesto de tokens puede agotarse y producir salidas vacias, segun las notas del autor sobre HumanEval.
- Generacion de codigo: 87,0% de pass@1 en HumanEval en la version entrenada.
- Matematicas: 96,0% en GSM8K con coincidencia exacta.
- Tool calling nativo: 100% de exito en la categoria de llamada a herramientas del benchmark del autor.
- Recuperacion de errores de herramientas: entrenado especificamente en DPO para corregir el comportamiento tras una llamada fallida.
- Cumplimiento estricto de instrucciones (IFEval): 53,0%, por debajo del modelo base (48,0%) y muy por debajo del 180B de referencia (68,0%).
- Honestidad y anti-alucinacion: 86,7% en la prueba del autor, frente a 73,3% del modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Agentes autonomos con tool calling: el 100% de exito en llamada a herramientas y la etapa DPO centrada en recuperacion de errores lo hacen adecuado para pipelines donde el modelo debe invocar APIs y corregirse tras fallos, con un bucle de reintento fiable.
- Asistentes de codigo en produccion: con 87,0% de pass@1 en HumanEval y soporte de tool calling, puede integrarse en editores o CI/CD para generar parches y ejecutar comandos, aunque conviene monitorizar el presupuesto de tokens de pensamiento para evitar salidas vacias.
- Atencion al cliente automatizada: el entrenamiento conductual prioriza respuestas concisas, directas y honestas ante contexto ausente, lo que reduce divagacion y respuestas inventadas en conversaciones multi-turno.
- Evaluacion y moderacion de respuestas: su capacidad de declarar honestamente la falta de contexto (86,7% en anti-alucinacion) lo hace util como generador de respuestas de referencia en tareas de control de calidad.
- Despliegue local en hardware de consumo: al caber en tres RTX 3090 a Q8_0 con unos 13-14 GiB por tarjeta, es viable para laboratorios pequenos que quieran servir un MoE de 35B sin GPU de datacenter.
- Investigacion en ajuste fino conductual: sirve como referencia reproducible de receta QLoRA + DPO sobre datos de produccion filtrados mecanicamente, con metricas de velocidad y VRAM documentadas.
- Razonamiento matematico asistido: con 96,0% en GSM8K puede usarse para resolver problemas aritmeticos de varios pasos en entornos educativos o de analisis.

## Benchmarks y rendimiento

Resultados del benchmark objetivo de 335 tareas deterministas publicado por el autor:

| Benchmark | Trained v2 35B (Q8_0) | Stock Qwen4-35B (UD-Q8_K_XL) | Qwen3.8-Flash-Next 180B (UD-Q4_K_XL) |
|---|---:|---:|---:|
| GSM8K (exacto) | 96,0% | 98,0% | 82,0% |
| HumanEval (pass@1) | 87,0% | 92,0% | 58,0% |
| IFEval (restricciones estrictas) | 53,0% | 48,0% | 68,0% |
| Tool calling nativo | 100% | 100% | 75% |
| Honestidad / anti-alucinacion | 86,7% | 73,3% | 66,7% |
| Total (tareas sin error) | 80,3% (269/335) | 80,3% | 69,6% |

Metricas de velocidad y serving medidas por el autor:

| Metrica | Trained v2 (Q8_0) | Stock Qwen4 (UD-Q8_K_XL) | 180B baseline (UD-Q4_K_XL) |
|---|---:|---:|---:|
| Throughput efectivo | 43,3 tok/s | 42,4 tok/s | 33,8 tok/s |
| Latencia media por tarea | 8,61 s | 9,77 s | 12,28 s |
| Duracion de la suite (335 tareas) | ~18 min | ~19 min | 68,6 min |
| Huella de VRAM | 100% en 3x3090 (~13-14 GiB por slot) | similar | 68 GB VRAM + split a CPU |

El autor reporta ademas ~60 tok/s en decodificacion en estado estacionario con llama-server y un A/B ciego con juez externo (DeepSeek): 30-0-10 frente al modelo base y 17-4-19 frente al 180B. Estos datos proceden unicamente de la model card y no han sido verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada: el modelo entrenado se sirvio a Q8_0 GGUF (56 GB) repartido en tres RTX 3090 con unos 13-14 GiB por tarjeta; el entrenamiento QLoRA 4-bit alcanzo picos de 12,97 / 14,77 / 13,45 GiB.
- GPU recomendadas: 3x RTX 3090 (24 GB cada una) segun la configuracion del autor; no se documentan pruebas en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en consumer GPU solo con reparto multi-GPU; una unica RTX 4090 (24 GB) no puede alojar el Q8_0 completo y requeriria cuantizaciones mucho mas agresivas no documentadas.
- Opciones de despliegue: llama.cpp / llama-server (configuracion validada por el autor con `--parallel 1 --cache-ram 0`); vLLM, TGI y Ollama no se mencionan en la informacion disponible.
- Latencia y throughput: 43,3 tok/s efectivos y 8,61 s de latencia media por tarea en la suite de 335 tareas; ~60 tok/s en decodificacion estacionaria. El autor advierte que `--parallel 2` bloqueaba el servidor con timeouts de 300 s tras unas 35 peticiones por incompatibilidad con la arquitectura hibrida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Total benchmark (335 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Behavioral Fine-Tune (Sven) | 35B totales / 3B activos | no disponible | 80,3% | Apache 2.0 | Repositorio HF sin pesos publicados (0.0 GB) |
| Qwen4-35B-A3B (stock) | 35B totales / 3B activos | no disponible | 80,3% | Apache 2.0 | Publico en Qwen |
| Qwen3.8-Flash-Next 180B (Strata, UD-Q4_K_XL) | 180B | no disponible | 69,6% | no disponible | Build local citado por el autor |

La comparativa se limita a los tres modelos evaluados por el autor. No hay datos de benchmarks independientes ni de otros modelos de la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Los datos de entrenamiento, los prompts de evaluacion y los pesos no estan publicados: el repositorio figura con 0.0 GB y la model card solo contiene resultados y metodologia, por lo que la reproducibilidad es limitada.
- Todos los benchmarks y el A/B ciego proceden del propio autor y no han sido verificados de forma independiente; el conjunto de 335 tareas es propio y no equivale a los benchmarks estandar completos.
- El modelo base y el ajuste estan marcados como "hardware-limited": la receta se diseno para tres RTX 3090 y puede no escalar ni comportarse igual en otras configuraciones.
- Riesgo de salidas vacias por agotamiento del presupuesto de tokens de pensamiento, documentado por el autor en varias tareas de HumanEval.
- IFEval bajo (53,0%): el modelo puede incumplir restricciones estrictas de formato o instrucciones complejas, lo que es relevante en produccion.
- Inestabilidad conocida con la arquitectura hibrida en llama-server: el guardado y restauracion de KV por slot bloquea el servidor y el modo `--parallel 2` provoca timeouts; requiere configuracion de un solo slot y control explicito de cache.
- La abliteration aplicada en tiempo de ejecucion elimina rechazos, lo que puede aumentar la probabilidad de contenido no filtrado o respuestas no deseadas en produccion.
- Idiomas soportados y longitud de contexto no documentados; no se puede garantizar comportamiento multilingue ni ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero al no publicarse los pesos ni los datos, la aplicacion practica depende de que el autor los libere.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thorn2040/qwen4-35b-a3b-behavioral-finetune-sven
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Benchmark interactivo (HTML): https://huggingface.co/thorn2040/qwen4-35b-a3b-behavioral-finetune-sven/blob/main/benchmarks/3way_benchmarks.html
- Grafico de precision 3-way: https://huggingface.co/thorn2040/qwen4-35b-a3b-behavioral-finetune-sven/resolve/main/shots/accuracy_3way.png
- Grafico de eficiencia de tokens: https://huggingface.co/thorn2040/qwen4-35b-a3b-behavioral-finetune-sven/resolve/main/shots/token_efficiency_3way.png

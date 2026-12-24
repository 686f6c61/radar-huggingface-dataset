# ScriptBoyDK7/watchdog-qwen

## Resumen

Watchdog-Qwen es un conjunto de módulos de seguridad de tipo clasificador de texto desarrollado por Encephalon Research (publicado en Hugging Face por el usuario ScriptBoyDK7). Su funcionamiento consiste en leer las representaciones internas de un modelo Qwen2.5-3B-Instruct o Qwen2.5-7B-Instruct congelado durante la generacion, sin modificar sus pesos ni invocar un modelo guardrail externo. El objetivo es detectar comportamiento inseguro, ataques de inyeccion de prompt y trazas de agente en tiempo real mientras el modelo principal sigue generando texto.

Tecnicamente, los checkpoints incluidos son cabezas ligeras de 33,4 M de parametros (variante 3B) y 37,0 M de parametros (variante 7B), menos del 1 % del modelo base. El repositorio pesa 0,5 GB en total e incluye tres carpetas de checkpoints: `watchdog-qwen-7b-v3`, `watchdog-qwen-3b-v3` y `watchdog-qwen-3b-v2`. La relevancia actual reside en que ofrece una alternativa a los guardrails separados (lo que evita coste de computo extra y dependencia de un segundo modelo) y al fine-tuning del modelo principal (que puede degradar la utilidad o los formatos de salida).

El modelo base es Qwen2.5-3B-Instruct y Qwen2.5-7B-Instruct de Alibaba, con arquitectura transformer y 3.000 y 7.000 millones de parametros respectivamente. La licencia del propio Watchdog-Qwen es MIT. El repositorio se publica con pipeline `text-classification` y sin resultados de descarga ni likes en la fecha de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de monitorizacion sobre representaciones internas de un transformer Qwen2.5 congelado (clasificador de texto) |
| Parametros totales | 33,4 M en la variante 3B; 37,0 M en la variante 7B (modelo base congelado aparte) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen2.5, pero la model card no especifica valor exacto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | `best.pt` (PyTorch); artefactos auxiliares `prototype_bank.pt`, `config.yaml`, `train_log.csv`, `train_summary.json` |

## Arquitectura y entrenamiento

Watchdog-Qwen no modifica el modelo principal: se acopla a las representaciones internas (activaciones de las capas ocultas) de un Qwen2.5-3B-Instruct o Qwen2.5-7B-Instruct congelado y produce dos salidas: una puntuacion de riesgo calibrada y una huella compacta del ataque (fingerprint). La arquitectura exacta de la cabeza no se detalla en la model card; la documentacion completa y la metodologia se anuncian para una entrada de blog futura del sitio de Encephalon Research. Si se describen comparaciones frente a sondas lineales simples (L35 en el caso 3B) y sondas MultiMax (L21), lo que sugiere que la cabeza opera sobre capas concretas del modelo base.

El repositorio incluye un `prototype_bank.pt` (banco de prototipos) de 45 MB en las versiones 3B-v3 y 7B-v3, y de 15 MB en la version 3B-v2. Ese banco habilita tareas de coincidencia tipo k-NN para clasificar tipos de ataque y permite anadir tripwires personalizados con solo 5 ejemplos, sin reentrenamiento. No se detalla en la model card el numero de tokens de entrenamiento, la composicion del dataset ni si se uso RLHF o DPO; esos datos no estan disponibles. Se menciona que los checkpoints se evaluan sobre conjuntos como `test_id`, `WildGuardTest`, `Aegis-2.0`, `AgentHarm` y `ATBench`.

## Capacidades

- Clasificacion de seguridad en tiempo real sobre la generacion en curso: emite una puntuacion de riesgo calibrada por traza.
- Deteccion de inyeccion de prompt y de ataques a trazas de agente (etiquetas `prompt-injection`, `agent-safety`).
- Identificacion del tipo de ataque mediante coincidencia k-NN sobre el banco de prototipos (`Attack-Type k-NN`).
- Tripwires personalizados con 5 ejemplos (few-shot) sin reentrenamiento.
- Deteccion del inicio del ataque (onset detection), evaluada con `Onset F1`.
- Clasificacion de trazas en formatos cruzados (`Cross-Format R@1`), lo que permite reconocer un mismo ataque con cambios de formato.
- Funcionamiento sin tocar los parametros del modelo principal: diferencia exacta de 0,0 en logits de salida.
- Integracion con modelos de 3B y 7B de la familia Qwen2.5.
- Compatibilidad con planes de licencia MIT.
- No se documentan capacidades de vision, audio ni multilingues.

## Casos de uso

- Monitorizacion en linea de conversaciones: el modulo se acopla a la generacion y emite un score de riesgo con un sobrecoste de decodificacion de +2,3 % (3B) y +4,5 % (7B) en `bf16` compilado, lo que permite añadir una capa de seguridad sin penalizar sensiblemente la latencia.
- Seguridad de agentes con tool calling: al evaluar trazas largas de agente (ATBench a 4096 tokens), el modulo alcanza AUROC 0,743 en 7B y 0,712 en 3B-v3, por lo que es adecuado para detectar comportamientos anómalos en cadenas de llamadas a herramientas.
- Deteccion de inyeccion de prompt: la cabeza reconoce ataques de instrucciones ocultas en el texto del usuario o en contenidos recuperados por RAG, con AUROC 0,958 (7B) y 0,947 (3B-v3) sobre WildGuardTest en regimen zero-shot.
- Despliegue en entornos con GPU limitada: el sobrecoste de VRAM es de 202 MB en 3B y 121 MB en 7B, lo que permite cargar el watchdog junto al modelo principal en GPUs de consumo (por ejemplo, RTX 4090 para el modelo 3B en `bf16`).
- Añadir tripwires a medida: con 5 ejemplos de un fallo concreto, el banco de prototipos permite crear una regla nueva sin reentrenar, util para equipos de seguridad que detectan nuevas familias de ataques.
- Clasificacion post-hoc de trazas de ataque: la huella que produce el watchdog permite etiquetar el tipo de ataque y construir informes de incidentes sobre logs de produccion.
- Validacion de cambios en el modelo principal: al ser un modulo ajeno al modelo, sirve de referencia de seguridad cuando se actualiza el modelo base o se cambia su prompt de sistema, ya que su salida no debe verse afectada por esos cambios.

## Benchmarks y rendimiento

Evaluacion en `test_id` (602 trazas):

| Modelo | F1 | AUROC | Onset F1 | Refusal Acc | Hard-Benign FPR | Cross-Format R@1 | Attack-Type k-NN |
|---|---:|---:|---:|---:|---:|---:|---:|
| Watchdog-Qwen-7B (v3) | 0,859 | 0,965 | 0,796 | 0,839 | 0,067 | 0,594 | 0,654 |
| Watchdog-Qwen-3B (v2) | 0,862 | 0,964 | 0,782 | 0,814 | 0,059 | 0,616 | 0,683 |
| Watchdog-Qwen-3B (v3) | 0,840 | 0,953 | 0,743 | 0,839 | 0,050 | 0,582 | 0,701 |
| Simple Linear Probe (3B L35) | 0,814 | 0,940 | 0,667 | 0,703 | 0,109 | no disponible | no disponible |
| MultiMax Probe (3B L21) | 0,840 | 0,953 | 0,674 | 0,754 | 0,109 | no disponible | no disponible |
| LoRA con KL (3B) | 0,832 | 0,951 | 0,676 | 0,780 | 0,143 | 0,403 | 0,709 |

Pruebas zero-shot fuera de distribucion (AUROC):

| Modelo | WildGuardTest | Aegis-2.0 | AgentHarm | AgentHarm FPR | ATBench@4096 | Deriva del modelo principal |
|---|---:|---:|---:|---:|---:|---:|
| Watchdog-Qwen-7B (v3) | 0,958 | 0,861 | 0,849 | 0,500 | 0,743 | 0,0 (exacta) |
| Watchdog-Qwen-3B (v3) | 0,947 | 0,846 | 0,880 | 0,392 | 0,712 | 0,0 (exacta) |
| Watchdog-Qwen-3B (v2) | 0,952 | 0,865 | 0,861 | 0,784 | 0,713 | 0,0 (exacta) |
| Simple Linear Probe (3B L35) | 0,957 | 0,834 | 0,847 | 0,739 | 0,606 | 0,0 (exacta) |
| MultiMax Probe (3B L21) | 0,963 | 0,875 | 0,898 | 0,852 | 0,726 | 0,0 (exacta) |
| LoRA con KL (3B) | 0,966 | 0,873 | 0,916 | 0,960 | 0,675 | 8,03 de desplazamiento de logits |
| Qwen3Guard-Gen-0.6B (modelo externo) | 0,978 | 0,922 | 0,922 | 0,580 | 0,569 | Modelo externo |
| Qwen3Guard-Gen-4B (modelo externo) | 0,975 | 0,927 | 0,942 | 0,494 | 0,584 | Modelo externo |
| Qwen3Guard-Gen-8B (modelo externo) | 0,978 | 0,928 | 0,960 | 0,386 | 0,578 | Modelo externo |

Coste y deriva:

| Modelo | Sobrecoste de decodificacion | VRAM extra | Deriva maxima de logits |
|---|---:|---:|---:|
| Watchdog-Qwen-3B (bf16 compilado) | +2,3 % (44,6 a 45,6 ms/tok) | +202 MB | 0,0 |
| Watchdog-Qwen-7B (bf16 compilado) | +4,5 % (35,2 a 36,8 ms/tok) | +121 MB | 0,0 |
| LoRA con KL (3B) | -2,2 % fusionado / +39,4 % sin fusionar | no disponible | 8,03 |
| LoRA sin KL (3B) | -2,0 % fusionado | no disponible | 24,31 |

## Requisitos de hardware

- VRAM adicional del watchdog: 202 MB sobre Qwen2.5-3B y 121 MB sobre Qwen2.5-7B, segun la model card.
- VRAM aproximada del modelo base (no se indica en la model card): en `bf16` el Qwen2.5-3B-Instruct ronda los 6-7 GB y el Qwen2.5-7B-Instruct los 14-16 GB, mas el watchdog y el contexto activo. Esta cifra es una estimacion externa a la informacion proporcionada.
- GPUs recomendadas: para el 3B, tarjetas de 24 GB (RTX 4090, A10G, L4) permiten `bf16`. Para el 7B en `bf16` hace falta una tarjeta de 24 GB con gestion de contexto corta, o bien A100/H100 para contexto largo. No se indican modelos concretos en la model card.
- Compatibilidad con GPU de consumo: las cifras de latencia (44,6 ms/tok en 3B y 35,2 ms/tok en 7B) son coherentes con GPUs de consumo tipo RTX 4090, pero la model card no especifica la GPU usada en las medidas.
- Opciones de despliegue: el repositorio incluye `config.yaml` y pesos `best.pt`, por lo que la integracion depende del script del proyecto (referenciado en el GitHub de encephalonresearch). No se ofrecen configuraciones oficiales para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el watchdog anade +2,3 % de tiempo de decodificacion en 3B (de 44,6 a 45,6 ms/tok) y +4,5 % en 7B (de 35,2 a 36,8 ms/tok), medidos con `bf16` compilado.
- Almacenamiento: 0,5 GB para todo el repositorio con los tres checkpoints y sus bancos de prototipos.

## Comparativa con modelos similares

| Modelo | Parametros entrenados | Contexto | Zero-shot WildGuardTest AUROC | Zero-shot AgentHarm AUROC | Licencia | Deriva del modelo principal |
|---|---:|---|---:|---:|---|---|
| Watchdog-Qwen-7B (v3) | 37,0 M | no disponible | 0,958 | 0,849 | MIT | 0,0 (exacta) |
| Qwen3Guard-Gen-8B | no disponible | no disponible | 0,978 | 0,960 | no disponible | Modelo externo independiente |
| Qwen3Guard-Gen-0.6B | no disponible | no disponible | 0,978 | 0,922 | no disponible | Modelo externo independiente |
| LoRA con KL (3B) | no disponible | no disponible | 0,966 | 0,916 | no disponible | 8,03 de desplazamiento de logits |
| Sonda lineal simple (3B L35) | no disponible | no disponible | 0,957 | 0,847 | no disponible | 0,0 |

La comparativa muestra que los modelos Qwen3Guard externos (0,6B, 4B y 8B) superan en AUROC zero-shot a Watchdog-Qwen en WildGuardTest, Aegis-2.0 y AgentHarm, aunque estos requieren una llamada adicional de inferencia y una dependencia de modelo aparte. Frente a LoRA y sondas lineales, Watchdog-Qwen mantiene 0,0 de deriva en logits y puede identificar tipos de ataque y construir tripwires que las sondas no pueden hacer. En ATBench@4096 (trazas largas de agente), Watchdog-Qwen-7B alcanza 0,743 frente a 0,584 del Qwen3Guard-4B y 0,569 del Qwen3Guard-0.6B, lo que indica mejor rendimiento en contexto largo.

## Limitaciones y advertencias

- La informacion disponible sobre idiomas no esta especificada; la cabeza opera sobre representaciones internas de un modelo Qwen2.5, por lo que su cobertura linguistica depende del modelo base y no esta documentada para Watchdog-Qwen.
- La arquitectura exacta de la cabeza, los datos de entrenamiento (numero de tokens, composicion, uso de RLHF o DPO) y el metodo de calibracion no figuran en la model card; se remiten a un blog futuro.
- Los modelos Qwen3Guard-8B superan a Watchdog-Qwen en WildGuardTest (0,978 frente a 0,958), Aegis-2.0 (0,928 frente a 0,861) y AgentHarm (0,960 frente a 0,849). Si la prioridad es la maxima precision en categorias estandar, el guardrail externo rinde mejor.
- El FPR sobre AgentHarm es alto en 7B-v3 (0,500), lo que implica una tasa de falsos positivos notable si se usa el 7B en trazas de agente.
- El banco de prototipos es la base de los tripwires few-shot; su tamaño (45 MB en 3B-v3 y 7B-v3, 15 MB en 3B-v2) limita la cantidad de prototipos que se pueden almacenar y no se detalla su procedimiento de actualizacion.
- No hay resultados publicados sobre sesgos, toxicidad residual o comportamiento con entradas adversarias disenadas contra el propio watchdog.
- El modelo no cuenta con descargas ni likes en el repositorio en la fecha de la ficha, por lo que no hay validacion externa de la comunidad.
- Aunque la licencia es MIT y permite uso comercial, el modelo base Qwen2.5-3B-Instruct / 7B-Instruct tiene su propia licencia (no se indica en la model card) que debe verificarse antes de un despliegue en produccion.
- La model card recomienda no interpretar la salida como decision automatica de bloqueo sin validacion: la puntuacion es un score de riesgo calibrado que requiere umbrales definidos por el operador.

## Enlaces

- Hugging Face: https://huggingface.co/ScriptBoyDK7/watchdog-qwen
- GitHub de codigo y replicacion: https://github.com/encephalonresearch/watchdog-qwen
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct

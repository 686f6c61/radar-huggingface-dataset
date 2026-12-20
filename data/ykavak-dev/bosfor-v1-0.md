# ykavak-dev/Bosfor-v1.0

## Resumen

Bosfor v1.0 es un sistema de IA neuro-simbolica de ejecucion local desarrollado por Yiğit Kavak (ykavak-dev), publicado como adaptador LoRA (formato PEFT) sobre el modelo base Qwen/Qwen3-0.6B. No es un checkpoint de generacion de texto convencional: la model card indica explicitamente que requiere su propio runtime (Bosfor Core, backend neuronal congelado, adaptador de tarea D14 sin fusionar, enrutador autonomo de habilidades y una maquina virtual nativa en Rust denominada Axiom Stack VM). Su propuesta central es compilar soluciones candidatas generadas por el modelo a bytecode tipado de pila, verificarlas y almacenarlas como habilidades persistentes que se ejecutan de forma determinista sin llamadas neuronales en la ruta caliente.

El proyecto se orienta a IA local y offline, sin dependencias de APIs externas de LLM. El adaptador entrenado ocupa 17,53 MB con rango r=16, y el nucleo Bosfor Core pesa 27,37 MiB. La model card reporta resultados internos como paridad 4.500/4.500 en la VM Rust con 320,0 ns de ejecucion compilada media, 0/10.000 habilidades envenenadas aceptadas en una suite adversarial controlada y almacenamiento de 100.000 habilidades en 12,131 MB. No se ha publicado informacion sobre parametros totales del adaptador ni sobre benchmarks estandar de generacion de texto (MMLU, HumanEval, GSM8K) mas alla de una evaluacion interna de GSM8K sobre el modelo base.

Es relevante ahora porque explora una via distinta a la del escalado puro de modelos: separar razonamiento neuronal de ejecucion simbolica verificada y persistente, con el objetivo de reducir coste computacional en inferencia repetida. La licencia es Apache-2.0, aunque la model card excluye explicitamente dos artefactos (un parser estructural CC-BY-SA-4.0 y el dataset ASDiv CC BY-NC 4.0) de esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer Qwen/Qwen3-0.6B, integrado en un sistema neuro-simbolico con VM de pila en Rust |
| Parametros totales | No disponible (el adaptador D14 ocupa 17,53 MB en safetensors; el modelo base Qwen3-0.6B tiene 0,6 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q8_0 (609,82 MB) y BF16 evaluados en la model card; no se documenta una matriz completa de cuantizaciones |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | Apache-2.0 (con exclusiones: acie_structural_parser_v1.axsp CC-BY-SA-4.0 y ASDiv CC BY-NC 4.0) |
| Formato de pesos | safetensors (adaptador PEFT), adapter_config.json; GGUF para el backend neuronal en ejecucion local |

## Arquitectura y entrenamiento

Bosfor v1.0 combina un backend neuronal congelado (Qwen/Qwen3-0.6B, Apache-2.0, nunca modificado de forma permanente) con un adaptador LoRA dinamico sin fusionar denominado D14 (r=16, 17,53 MB). El adaptador se activa para tareas de herramientas y compilacion y se desactiva para razonamiento general; la model card reporta 10/10 en empaquetado y 16/16 en herramientas con el adaptador activo, y 3/3 bit-exact con el adaptador desactivado. Un variante fusionada D14 5K provoco una caida de 17,5 puntos porcentuales en GSM8K (de 24/40 a 17/40) y fue rechazada automaticamente por una guarda de regresion de 2 puntos porcentuales.

El componente simbolico es una maquina virtual de pila tipada escrita en Rust (Axiom Stack VM), sin dependencias externas, que ejecuta bytecode compilado a partir de soluciones candidatas. El flujo incluye compilacion neuronal a simbolico, verificacion de casos limite e invariantes antes de almacenar una habilidad, memoria persistente en JSON con comprobaciones SHA-256/BLAKE3, desambiguacion activa entre hipotesis competidoras y verificacion adversarial. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; tampoco documenta innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y razonamiento general mediante el modelo base Qwen3-0.6B en modo sin adaptador.
- Compilacion de soluciones candidatas a bytecode de pila tipado y ejecucion determinista en la VM Rust.
- Aprendizaje de habilidades ejecutables verificadas con memoria persistente entre reinicios de proceso.
- Enrutamiento autonomo de habilidades (Autonomous Skill Router) con desambiguacion activa entre hipotesis.
- Soporte de herramientas (16/16 en la evaluacion interna del adaptador D14) y empaquetado de tareas (10/10).
- Ejecucion local y offline sin APIs externas de LLM.
- Capacidades multilingues limitadas a ingles y turco.
- Modo de razonamiento desactivable (la model card menciona ejecuciones con razonamiento desactivado en las pruebas GGUF).
- No se documentan capacidades de vision, audio ni tool calling en el sentido convencional de APIs de chat.

## Casos de uso

- Automatizacion de tareas repetitivas en local: el sistema puede aprender una habilidad una vez, verificarla y ejecutarla de forma determinista en la ruta caliente sin llamadas neuronales, lo que reduce el coste de inferencia en flujos repetidos.
- Asistentes offline en entornos sin conectividad: Bosfor Core (27,37 MiB) y el backend neuronal cuantizado en GGUF Q8_0 (609,82 MB) permiten despliegue en equipos locales sin acceso a APIs externas.
- Generacion y verificacion de programas pequenos: el pipeline de compilacion a bytecode tipado y verificacion de invariantes es adecuado para sintetizar funciones acotadas con casos limite comprobados antes de almacenarlas.
- Gestion de conocimiento operativo persistente: la memoria de habilidades en JSON con checksums SHA-256/BLAKE3 permite conservar procedimientos verificados entre reinicios, con 100.000 habilidades en 12,131 MB segun la model card.
- Filtrado adversarial de habilidades: la verificacion adversarial reportada (0/10.000 habilidades envenenadas aceptadas en suite controlada) encaja en pipelines donde se ingieren habilidades generadas automaticamente y se requiere descartar entradas maliciosas.
- Procesamiento bilingue ingles-turco: el soporte declarado de en y tr permite atender consultas y tareas en esos dos idiomas, con 2.000 consultas no vistas EN/TR evaluadas en la cadena entre procesos (1.400/1.600, 87,50%).
- Investigacion en IA neuro-simbolica: el codigo y los artefactos publicados sirven como banco de pruebas para estudiar compilacion neuronal a simbolico y ejecucion verificada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K completos) en la informacion disponible. La model card incluye metricas internas del sistema:

| Metrica | Resultado | Alcance / notas |
|---|---|---|
| VM de pila Rust nativa | 4.500/4.500 (100,00%), 320,0 ns media | Solo ejecucion de habilidad compilada, no latencia neuronal extremo a extremo |
| Verificacion adversarial (D5-R) | 0/10.000 habilidades envenenadas aceptadas | Cota superior unilateral al 95% <= 0,030% (suite controlada) |
| Almacenamiento compacto (D5-R) | 12,131 MB para 100.000 habilidades | 127,2 B/habilidad, p50=0,250 µs, 0 colisiones |
| Cadena entre procesos (D12-R) | 0/1.600 -> 1.400/1.600 (87,50%) | 2.000 consultas EN/TR no vistas, 0/400 llamadas falsas, punto de equilibrio en 2 llamadas |
| LoRA dinamico sin fusionar (D14) | ON: 10/10 empaquetado, 16/16 herramientas; OFF: 3/3 bit-exact | 17,53 MB, r=16, abstain_ok=8, parse_err=0 |
| Energia | No medida | Sin contadores de energia de hardware |
| GSM8K (variante fusionada D14 5K) | 24/40 -> 17/40 (-17,5 pp) | Variante rechazada por la guarda de regresion de 2 pp |
| GSM8K (GGUF Q8_0, M4 Metal) | 8/20 = 40,0% | n=20, razonamiento desactivado, -n 384 |
| GSM8K (BF16, Colab T4) | 24/40 = 60,0% | n=40, 512 tokens sin modo think |

La propia model card advierte que las ejecuciones GGUF Q8_0 y BF16 se realizaron en hardware, tamanos de muestra y presupuestos de tokens distintos, por lo que no son comparaciones directas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia, el backend neuronal en GGUF Q8_0 ocupa 609,82 MB en disco, lo que sugiere un requisito de memoria moderado para el modelo base de 0,6 mil millones de parametros; Bosfor Core pesa 27,37 MiB.
- GPU recomendadas: no se especifican. La model card menciona ejecuciones en Apple M4 Metal (GGUF Q8_0) y en Colab T4 (BF16).
- Cabe en GPU de consumo: si, segun los tamanos de artefacto reportados (adaptador de 17,53 MB y backend cuantizado de 609,82 MB); no se detalla una lista de GPUs verificadas.
- Opciones de despliegue: runtime propio Bosfor Core con backend neuronal congelado, adaptador D14 sin fusionar y Axiom Stack VM en Rust. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; la model card indica que no es compatible con la API estandar de inferencia de Hugging Face.
- Latencia y throughput: 320,0 ns de ejecucion media compilada en la VM Rust (solo ruta simbolica); p50 de 0,250 µs en almacenamiento de habilidades. No se reporta latencia extremo a extremo del pipeline neuronal.

## Comparativa con modelos similares

No se dispone de modelos comparables directos en la informacion proporcionada: Bosfor v1.0 no es un checkpoint de generacion de texto al uso, sino un sistema neuro-simbolico con runtime propio. Como referencia del componente neuronal, se compara con el modelo base:

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bosfor v1.0 (sistema) | Adaptador 17,53 MB sobre base de 0,6 mil millones | No disponible | Neuro-simbolico con VM Rust y memoria persistente | Apache-2.0 (con exclusiones) | Hugging Face (PEFT) y GitHub |
| Qwen/Qwen3-0.6B | 0,6 mil millones | No disponible en la informacion | Transformer de generacion de texto | Apache-2.0 | Hugging Face |
| Alternativas neuro-simbolicas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es compatible con la API estandar de inferencia de Hugging Face: requiere el runtime Bosfor Core y la Axiom Stack VM; su uso como checkpoint de texto convencional no esta soportado.
- El modelo base Qwen3-0.6B es pequeno (0,6 mil millones de parametros), lo que limita el rendimiento en tareas abiertas de razonamiento y generacion; las cifras internas de GSM8K reportadas oscilan entre 40,0% y 60,0% segun configuracion.
- Las metricas de la model card provienen de suites controladas y splits marcados como REUSED_EXPOSED_EVAL_SPLITS (blind_fresh_250 y wall_400), por lo que pueden no generalizar a datos nuevos.
- Las comparaciones GGUF Q8_0 y BF16 no son directas (hardware, n y presupuesto de tokens distintos), segun admite el propio autor.
- La medicion de energia figura como NOT_MEASURED: no hay datos de eficiencia energetica.
- Idiomas limitados a ingles y turco; no se documenta soporte de castellano.
- Riesgo de alucinacion no cuantificado para la parte neuronal; la verificacion simbolica solo cubre las habilidades compiladas y verificadas.
- Exclusiones de licencia: acie_structural_parser_v1.axsp (CC-BY-SA-4.0, TD-19: UNRESOLVED) y ASDiv (CC BY-NC 4.0) quedan fuera de esta release; revisar antes de uso comercial.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario muy limitados.
- El adaptador D14 debe permanecer sin fusionar; la variante fusionada degrada GSM8K en 17,5 puntos porcentuales segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/ykavak-dev/Bosfor-v1.0
- Repositorio GitHub: https://github.com/ykavak-dev/bosfor
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Citacion: CITATION.cff en el repositorio GitHub (autor: Yiğit Kavak, 2026)

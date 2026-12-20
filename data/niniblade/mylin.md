# niniblade/MyLin

## Resumen

MyLin es un ajuste fino de Qwen3-4B-Instruct-2507 desarrollado por niniblade, orientado a la generacion de planes JSON estrictos (version 2.1) para una CLI determinista de diagnostico y orquestacion en Linux. El modelo actua como generador de planes, no como agente autonomo con privilegios de root: en la CLI que lo acompana, cada comando pasa por una politica AST con allowlist primero, comprobaciones previas enrutadas por capacidades, instantaneas del sistema operativo, confinamiento Landlock/seccomp y postcondiciones deterministas antes de ejecutarse.

El ajuste se realizo sobre 5.099 trayectorias verificadas en Docker (2.500 de varios turnos) mediante SFT con Unsloth NF4 QLoRA (perdida solo en el asistente) seguido de GRPO con TRL y recompensas verificables. El modelo base tiene 4.022.468.096 parametros y se distribuye en formato GGUF, con variantes Q4_K_M (2,4 GB) y Q6_K (3,1 GB), lo que permite ejecutarlo en GPU de consumo con 8 GB de VRAM.

Su relevancia actual radica en que demuestra un flujo de entrenamiento con recompensas verificables (validez de JSON, shellcheck, cumplimiento de allowlist y exito funcional en Docker) que corrige modos de fallo del SFT puro, como la emision de marcadores de plantilla espurios en historiales largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `-c 4096` |
| Tipos de cuantizacion | Q4_K_M (2,4 GB), Q6_K (3,1 GB); el modelo base se evalua en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

MyLin hereda la arquitectura transformer de Qwen3-4B-Instruct-2507, con 4.022.468.096 parametros. El ajuste se hizo en dos fases. Primero, SFT con Unsloth NF4 QLoRA, rango 16, sobre todas las proyecciones de atencion y MLP, con `assistant_only_loss=True`, 200 pasos y las observaciones de terminal enmascaradas. Despues, GRPO con TRL GRPOTrainer durante 50 pasos, con recompensas de +1 por JSON de esquema valido, +1 por shellcheck y allowlist AST, +1 por cumplimiento de seguridad y +2 por superar la tarea en Docker.

Los datos provienen de NL2SH-ALFA, tldr-pages, historial de shell saneado y 36 escenarios Docker con estado roto; cada fila retenida supero una comprobacion real de salud en contenedor. El conjunto se divide en `train.jsonl`, `val.jsonl` y `test.jsonl` (5.099 trayectorias, reparto 80/10/10). La innovacion tecnica destacable es el uso de GRPO con recompensas verificables para eliminar un modo de fallo concreto del SFT: la emision de marcadores de plantilla espurios (etiquetas think y etiquetas tool_call) en historiales largos, que degradaba la validez de JSON en Docker del 91,67 % del base al 16,67 % tras SFT y la recupera al 100 % con GRPO.

## Capacidades

- Generacion de texto y planes JSON estrictos con el esquema `diagnosis`, `commands`, `risk_tier` y `secondary_check`.
- Generacion de comandos bash ordenados (maximo 5 por plan) orientados a diagnostico de Linux.
- Function calling y soporte de tool calling mediante el esquema JSON y el formato de respuesta estructurada.
- Razonamiento de varios pasos acotado: el bucle de auto-reparacion de 3 turnos sobre contenedores Docker con estado roto alcanza un 43,33 % de recuperacion con decodificacion restringida activada.
- Capacidad multilingue: no disponible (los idiomas no se especifican en la model card).
- Modo de pensamiento: debe desactivarse explicitamente (`enable_thinking: false`); el modelo no esta entrenado para emitir razonamiento visible.
- Vision y audio: no disponibles.

## Casos de uso

- Diagnostico de contenedores Docker con estado roto: el modelo genera planes JSON que el verificador determinista de la CLI ejecuta tras pasar por allowlist AST, instantaneas y confinamiento; en escenarios no vistos con rutas `/srv` nuevas alcanza un 58,33 % de recuperacion funcional frente al 0 % del base.
- Generacion de comandos bash seguros en pipelines de automatizacion: con 98 % de JSON valido, 98 % de shellcheck y 88 % de comandos policy-safe en NL2SH, es adecuado como generador de candidatos que un gate determinista filtra antes de ejecutar.
- Asistente de operaciones de solo lectura: el campo `risk_tier` y `secondary_check` permiten clasificar el riesgo de cada plan y exigir una segunda comprobacion, util en flujos de triaje de incidencias.
- Integracion en una CLI de orquestacion local: el binario `llama-server` con `-ngl 20 -c 4096` y `response_format` con JSON Schema estricto permite servir el modelo en una maquina de operador con 8 GB de VRAM.
- Evaluacion de tecnicas de RL con recompensas verificables: los ficheros `train.jsonl`, `val.jsonl` y `test.jsonl` y el script `eval/benchmark.py` sirven como referencia reproducible para comparar SFT frente a SFT+GRPO.
- Generacion de planes de remediacion en entornos de laboratorio: los 36 escenarios Docker con estado roto proporcionan una superficie de tareas acotada donde el modelo demuestra mejora medible (14 % a 24 % en NL2SH executable; 0 % a 58,33 % en recuperacion funcional Docker).
- Filtrado previo de comandos peligrosos: el modelo propone comandos y la politica allowlist-first descarta los que no estan permitidos, lo que reduce el espacio de busqueda antes de la ejecucion real.

## Benchmarks y rendimiento

Todos los resultados son sobre datos retenidos. "Raw" indica que la decodificacion JSON restringida (GBNF) estaba desactivada.

| Modelo | Docker JSON | Docker shellcheck | Docker policy-safe | Docker functional | NL2SH JSON | NL2SH shellcheck | NL2SH policy-safe | NL2SH executable |
|---|---|---|---|---|---|---|---|---|
| Base Qwen3-4B-Instruct-2507 (Q8_0) | 91,67 % | 100 % | 91,67 % | 0 % | 84 % | 84 % | 80 % | 14 % |
| SFT only (adapter) | 16,67 % | 83,33 % | 100 % | 16,67 % | 88 % | 88 % | 86 % | 20 % |
| MyLin (SFT+GRPO, Q4_K_M) | 100 % | 100 % | 100 % | 58,33 % | 98 % | 98 % | 88 % | 24 % |

Con decodificacion restringida activada (`eval/benchmark.py`, 30 prompts retenidos, muestreo consistente): validez de JSON del 96,67 % al 100 %, shellcheck al 100 % y recuperacion multi-turno del 0 % al 43,33 %. Los escenarios Docker son 12 contenedores con estado roto no vistos (rutas `/srv` y valores nunca usados en entrenamiento) con un bucle de auto-reparacion de 3 turnos; NL2SH usa 50 prompts de lenguaje natural a bash no vistos.

## Requisitos de hardware

- VRAM estimada: Q4_K_M (2,4 GB de pesos) cabe en 8 GB de VRAM; Q6_K (3,1 GB) requiere algo mas de margen, en torno a 8-10 GB segun el contexto.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (por ejemplo RTX 3060 Ti, RTX 4060 Ti, RTX 4070); para servicio de mayor concurrencia, A100 o H100 con vLLM o llama.cpp.
- Cabe en GPU consumer: si, con la cuantizacion Q4_K_M y `-ngl 20 -c 4096`.
- Opciones de despliegue: llama.cpp (`llama-server`), Ollama (formato GGUF), vLLM y TGI para servicio; el ejemplo de la model card usa `llama-server -m MyLin.Q4_K_M.gguf --host 127.0.0.1 --port 8080 -ngl 20 -c 4096 --no-webui`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Parametros de muestreo recomendados: `temperature=0.1`, `top_p=0.8`, `top_k=20`, `min_p=0.0`; llama.cpp usa `min_p=0.1` por defecto, lo que sesga el muestreo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MyLin (SFT+GRPO, Q4_K_M) | 4,02 B | no disponible (ejemplo con 4096) | Docker functional 58,33 %; NL2SH JSON 98 % | Apache-2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | Docker functional 0 %; NL2SH JSON 84 % | Apache-2.0 | Hugging Face |
| SFT only (adapter de MyLin) | 4,02 B | no disponible | Docker JSON 16,67 %; NL2SH JSON 88 % | Apache-2.0 | incluido en el repo |

No se dispone de comparativas con otros modelos de orquestacion Linux de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo es un generador de planes acotado al diagnostico de Linux sobre comandos en allowlist; no es un sustituto general de un administrador de sistemas.
- No debe ejecutarse directamente sin el verificador determinista, el sandbox y el mecanismo de instantaneas del proyecto: los comandos generados pueden ser peligrosos si se ejecutan sin filtros.
- La puntuacion NL2SH executable del 24 % es un proxy duro: muchos prompts requieren herramientas no instaladas, privilegios de root, red, estado vivo del sistema o TTY, por lo que no mide sintaxis ni seguridad.
- Riesgo de alucinacion en comandos y rutas fuera de la superficie de tareas soportada por la CLI; la allowlist y el shellcheck mitigan, pero no eliminan, este riesgo.
- El modo de pensamiento debe desactivarse siempre (`enable_thinking: false`); si se deja activo, el modelo puede emitir marcadores de plantilla que rompen la validez del JSON.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; el modelo esta entrenado para comandos y diagnosticos en el dominio de Linux, no para conversacion general multilingue.
- Licencia Apache-2.0 heredada del modelo base; las semillas del dataset siguen sus licencias de origen.
- Caveat de produccion: el muestreo por defecto de llama.cpp (`min_p=0.1`) sesga la generacion; hay que fijar `min_p=0.0`, `top_p=0.8` y `top_k=20`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niniblade/MyLin
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/westenfelder/NL2SH-ALFA
- Repositorio GitHub del proyecto: https://github.com/niniblade/MyLin

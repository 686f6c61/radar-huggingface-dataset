# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7

## Resumen

Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7 es un *drafter* de decodificacion especulativa (DFlash-2) entrenado por nxtlvltech para acelerar la inferencia de Muse-Glimmer-1.5-30B-assistant, un modelo base de la familia Qwen3. No es un modelo generativo autonomo: es un modulo auxiliar de 2.772.159.744 parametros (5,5 GB en safetensors) que propone tokens candidatos para que el modelo principal los verifique en paralelo, reduciendo el numero de pasos de decodificacion necesarios.

Su relevancia radica en que fue entrenado integramente en VRAM de GPU Intel Arc Pro B70 (12 unidades, sin GPU Nvidia ni offload a CPU) mediante *on-policy* con temperatura 1.0, usando una perdida de KL forward mass-covering y datos estrictamente libres de contaminacion (6.000 prompts publicos de 11 datasets permisivos). El autor reporta mejoras de entre +6,3 y +24,6 tok/s frente al asistente oficial de Meta en 20 prompts de GSM8K retenidos, con un pico de 682,8 tok/s en configuracion de 4x B70.

El modelo se distribuye bajo licencia Apache 2.0 y esta pensado para el motor propietario `xenithium-server` de B-Line, por lo que su utilidad practica esta ligada a ese stack de inferencia y al hardware Intel Arc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Drafter especulativo DFlash-2 sobre base Qwen3 (etiqueta `qwen3`) |
| Parametros totales | 2.772.159.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo principal; el autor cita ventanas de 128K y 1M en el stack B-Line) |
| Tipos de cuantizacion | no disponible (el repo pesa 5,5 GB; el autor menciona `--drafter-int4 1` en el motor) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un drafter de decodificacion especulativa basado en DFlash-2, disenado para emparejarse con Muse-Glimmer-1.5-30B-assistant. En decodificacion especulativa, un modelo pequeno propone varios tokens por paso y el modelo grande los valida en una sola pasada, de modo que el rendimiento se mide en tokens por paso (`tok/step`) y en tokens por segundo. El autor reporta 6,08-7,29 tok/step con este drafter frente a 5,69-6,85 del asistente oficial de Meta.

El entrenamiento se realizo *on-policy* con temperatura 1.0 sobre 6.000 trayectorias capturadas del motor cuantizado de B-Line, con una funcion de perdida de KL forward mass-covering (`token: kl` + `selector: kl`) mas `dpal`. Los datos provienen de 11 datasets publicos permisivos: NuminaMath-CoT (solo shards 0 a 3), microsoft/orca-math-word-problems-200k, nvidia/OpenCodeInstruct, Magicoder-Evol-Instruct-110K, nebius/SWE-agent-trajectories, SWE-bench/SWE-smith-trajectories, Salesforce/xlam-function-calling-60k, Team-ACE/ToolACE, NousResearch/hermes-function-calling-v1, tulu-3-sft-mixture y smollm-corpus. El autor declara una auditoria `ZERO_CONTAMINATION_AUDIT=PASS` con exclusion de las 168.880 filas del shard train-00004 de NuminaMath-CoT, los 20 prompts de GSM8K retenidos y los 60 prompts retenidos de cinco dominios.

## Capacidades

- Decodificacion especulativa: propone multiples tokens candidatos por paso para el modelo principal, con soporte de arbol de borradores (`--drafter-tree 7`, `--drafter-tree-wide 15`).
- Optimizado para muestreo `temp=1.0, p=0.95, k=64` y para decodificacion greedy (`temp=0.0`).
- Entrenado sobre dominios de matematicas, codigo, chat, prosa y tool calling, segun los datasets de entrenamiento.
- Integracion con el motor `xenithium-server` mediante flags `--drafter-model`, `--drafter-wide`, `--drafter-cut`, `--drafter-tree`, `--drafter-tree-wide`, `--draft-vocab` y `--drafter-int4`.
- Soporte de vocabulario completo de 202K tokens (`--draft-vocab 0`).
- No es un modelo de proposito general: no genera respuestas finales ni ejecuta tool calling por si mismo; su funcion es acelerar al modelo principal.

## Casos de uso

- Servicio de inferencia de alto throughput con Muse-Glimmer-1.5-30B: el drafter se carga junto al modelo principal en `xenithium-server` y eleva los tokens por segundo medidos en GSM8K de 158,4 a 164,7 tok/s (1x B70, temp 1.0) y de 270,2 a 294,8 tok/s (2x B70, greedy).
- Despliegue en hardware Intel Arc Pro B70: el drafter fue entrenado y validado en 1, 2 y 4 unidades B70, por lo que encaja en infraestructura Intel sin GPU Nvidia.
- Atencion multiusuario: con `--slots 8` el autor reporta 507,8 tok/s agregados con contextos de 8K y 323,1 tok/s con 128K en 2x B70, escenario util para servir varios usuarios concurrentes.
- Edicion de codigo asistida: combinado con `--copy-lookup 1`, el stack alcanza 1.165-1.781 tok/s y 33,2 tok/step en tareas de edicion de codigo, adecuado para asistentes de IDE.
- Reduccion de latencia en generacion greedy: en modo `temp=0.0` el drafter mejora el rendimiento en +9,5% (1x B70) y +9,1% (2x B70), util para pipelines deterministas de generacion de codigo o extraccion estructurada.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repo documenta metodologia de entrenamiento on-policy, auditoria de contaminacion y metricas por paso, lo que lo hace util como referencia reproducible para investigadores.

## Benchmarks y rendimiento

Los datos publicados por el autor comparan el drafter Muse DBlaze P7 con el asistente oficial de Meta sobre 20 prompts de GSM8K retenidos, con vocabulario completo de 202K y 0 fallos:

| Configuracion | Meta Stock | Muse DBlaze P7 | Ganancia |
|---|---:|---:|---:|
| 1x B70, temp=1.0, p=0.95, k=64 (K=15) | 158,4 tok/s (5,81 tok/step) | 164,7 tok/s (6,08 tok/step) | +6,3 tok/s |
| 1x B70, greedy (temp=0.0) | 177,0 tok/s (6,85 tok/step) | 193,9 tok/s (7,29 tok/step) | +16,9 tok/s (+9,5%) |
| 2x B70, temp=1.0, p=0.95, k=64 (K=15) | 227,5 tok/s (5,69 tok/step) | 243,6 tok/s (6,06 tok/step) | +16,1 tok/s (+7,1%) |
| 2x B70, greedy (HTTP server) | 270,2 tok/s (6,83 tok/step) | 294,8 tok/s (7,23 tok/step) | +24,6 tok/s (+9,1%) |
| 2x B70, CLI directo greedy (256 tok) | 378,9 tok/s (9,11 med/step) | 385,3 tok/s (9,62 med/step) | pico 524,0 tok/s |
| 4x B70, temp=1.0 / temp=0.0 (HTTP) | no disponible | 317,9 / 399,4 tok/s med | picos 413,6 / 444,6 tok/s |
| 4x B70, CLI directo greedy (256 tok) | no disponible | 471,9 tok/s med | pico 682,8 tok/s |

En la evaluacion de cinco dominios retenidos (1x B70, temp=1.0), el autor reporta una mejora media del +3,4%: +9,9% en chat, +7,2% en tool calling, +4,4% en prosa y valores no desglosados para matematicas y codigo. No se han publicado resultados de benchmarks de calidad del modelo principal (MMLU, HumanEval, GSM8K accuracy) en la informacion disponible; todas las cifras son de rendimiento de decodificacion.

## Requisitos de hardware

- El repo ocupa 5,5 GB en safetensors; el autor menciona una opcion `--drafter-int4 1` en el motor, pero no detalla el peso resultante en 4 bits.
- Hardware de referencia: Intel Arc Pro B70, validado en configuraciones de 1, 2 y 4 unidades. El autor indica que el entrenamiento se hizo en 12x B70 sin GPU Nvidia ni offload a CPU.
- No hay datos de ejecucion en GPU Nvidia ni en GPU de consumo; el stack `xenithium-server` y los flags de B-Line estan orientados a Intel Arc.
- Opciones de despliegue: `xenithium-server` con `--drafter-model ./Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7 --drafter-wide 15 --drafter-cut 0 --drafter-tree 7 --drafter-tree-wide 15 --draft-vocab 0 --drafter-int4 1`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput reportado: 164,7-200,2 tok/s con 1x B70, 243,6-298,9 tok/s con 2x B70 y 317,9-399,4 tok/s con 4x B70 en servidor HTTP; hasta 682,8 tok/s de pico en CLI directo con 4x B70.
- El autor indica que el modelo principal con KV en int4 usa aproximadamente 526 MB por usuario a 128K de contexto (frente a unos 965 MB en int8), dato relevante para dimensionar VRAM junto al drafter.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7 | 2.772.159.744 | no disponible | 164,7-399,4 tok/s segun GPUs (GSM8K, 20 prompts) | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Asistente oficial de Meta (stock) | no disponible | no disponible | 158,4-270,2 tok/s en el mismo banco | no disponible | incluido con Muse-Glimmer-1.5-30B |
| Mix-B22 / Mix-A18 / W4-g32 / IQ4-XS | pesos cuantizados del modelo principal (14,83-21,85 GB) | no disponible | no aplica (no son drafters) | apache-2.0 | misma coleccion B-Line en Hugging Face |

No se dispone de datos de otros drafters especulativos comparables (por ejemplo, drafters de Qwen3 o de Llama) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin el modelo principal Muse-Glimmer-1.5-30B y el motor `xenithium-server` no produce respuestas utiles.
- Las metricas publicadas son del autor, sobre 20 prompts de GSM8K y 60 prompts de cinco dominios; no hay evaluacion independiente ni resultados de benchmarks de calidad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion de la comunidad.
- Los datos de idiomas no estan disponibles; no se puede asumir soporte multilingue verificado.
- El entrenamiento se realizo con muestreo a temperatura 1.0; el comportamiento fuera de esa configuracion (otras temperaturas, top-p o top-k) no esta documentado.
- La integracion depende de flags y rutas especificas del stack B-Line (`XEN_MUSE_WIRE_I8`, `XEN_MUSE_QAT_FULL`, `--drafter-tree`, etc.), lo que limita la portabilidad a otros motores de inferencia.
- Aunque la licencia es Apache 2.0, el modelo base declarado (`meta-models/Muse-Glimmer-1.5-30B-assistant`) tiene condiciones propias que deben verificarse antes de uso comercial.
- El autor declara ausencia de contaminacion en los datos de entrenamiento, pero no se aporta la auditoria completa en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-DBlaze-P7
- Repo Mix-B22: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-B22
- Repo Mix-A18: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Mix-A18
- Repo W4-g32: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-W4-g32
- Repo IQ4-XS: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-IQ4-XS
- Repo Vision-Q8: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-Vision-Q8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.

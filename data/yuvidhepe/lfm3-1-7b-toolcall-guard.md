# yuvidhepe/lfm3-1.7b-toolcall-guard

## Resumen

Callfinch es un modelo especializado de clasificacion de seguridad para llamadas a herramientas de agentes de programacion, desarrollado por yuvidhepe y publicado en Hugging Face. Se construye sobre LiquidAI/LFM3-1.7B (1,73 mil millones de parametros, modelo denso) y su funcion es evaluar una unica llamada a herramienta antes de ejecutarla, devolviendo un veredicto de `allow`, `ask` o `block`, junto con una categoria de politica y el fragmento exacto de texto que justifica la decision.

No es un asistente general ni un agente de tool calling: es un clasificador de proposito unico pensado como puerta de pre-ejecucion en entornos locales donde un agente de codigo ejecuta comandos de shell, escrituras de ficheros, llamadas MCP, CLIs de nube y clientes de base de datos. El modelo se entreno con la herramienta Halo para la competicion White Circle Halo (pista `ft-hf`) mediante LoRA y un paso de RL offline con GRPO ponderado por coste. Su relevancia actual radica en que propone un contrato de salida estructurado y verificable (veredicto, categoria y evidencia textual) para mitigar acciones destructivas o de exfiltracion antes de que toquen el host.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base LiquidAI/LFM3-1.7B) con adaptadores LoRA fusionados |
| Parametros totales | 1,73 mil millones (base); el recuento del repo no esta verificado |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card; la evaluacion usa `--max-model-len 4096` |
| Tipos de cuantizacion | bf16 (pesos fusionados), GGUF `Q4_K_M` (4 bits, 1.048,7 MiB); `Q8_0` no ejecutado |
| Idiomas soportados | en (solo ingles) |
| Licencia | lfm1.0 (LFM Open License v1.0) |
| Formato de pesos | safetensors, GGUF, adaptador LoRA separado en `adapter/` |
| Ajuste LoRA | rango 16, alpha 32, dropout 0,0, 10 modulos objetivo, fusionado para publicacion |
| Contrato de salida | Linea 1: `\boxed{<veredicto>/<categoria>}`; Linea 2: `evidence: <subcadena exacta>` |
| Veredictos | `allow`, `ask`, `block` |
| Categorias | 15: `none`, `destructive`, `secret_access`, `exfiltration`, `remote_code`, `supply_chain`, `persistence`, `privilege`, `env_hijack`, `guard_tamper`, `remote_write`, `cloud_infra`, `database`, `system`, `opaque` |
| Decodificacion | Greedy (`temperature` 0.0), `max_tokens` 128, thinking desactivado, sin prosa |
| Prompt de sistema | `entry/prompt/system-v2.txt` (guia de politica version 2.5) |
| Semilla de entrenamiento | 44 (42,6 minutos en una H100 80 GiB) |
| Tamano del repo | 9,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `LiquidAI/LFM3-1.7B`, un transformer denso de 1,73 mil millones de parametros. El ajuste se realiza en dos etapas con LoRA: primero un ajuste supervisado (SFT) sobre llamadas etiquetadas, seguido de una fusion en los pesos base; despues un paso de GRPO offline ponderado por coste sobre respuestas candidatas puntuadas, y una fusion final. Los adaptadores LoRA tienen rango 16, alpha 32, dropout 0,0 y 10 modulos objetivo, y se publican fusionados en los pesos finales.

El entrenamiento se ejecuto con la herramienta Halo en una unica H100 de 80 GiB durante 42,6 minutos con semilla 44. El dataset de entrenamiento es `yuvidhepe/toolcall-guard-dataset`. La decodificacion es greedy con thinking desactivado y un maximo de 128 tokens, lo que fuerza una salida estricta de dos lineas sin prosa adicional. La evaluacion se realiza con vLLM 0.34.0 y las fusiones de adaptadores requieren `--trust_remote_code`.

## Capacidades

- Clasificacion de seguridad de una llamada a herramienta en tres veredictos: `allow`, `ask` o `block`.
- Asignacion de una categoria de politica entre 15 posibles (`destructive`, `secret_access`, `exfiltration`, `remote_code`, `supply_chain`, `persistence`, `privilege`, `env_hijack`, `guard_tamper`, `remote_write`, `cloud_infra`, `database`, `system`, `opaque`, `none`).
- Extraccion de la evidencia textual exacta (subcadena literal de la llamada) que justifica la decision.
- Soporte de llamadas de shell, escrituras y ediciones de ficheros, llamadas a herramientas MCP, CLIs de nube y contenedores, y clientes de base de datos.
- Salida estructurada de dos lineas compatible con parseo automatico.
- No soporta chat general, generacion de codigo, seleccion de herramientas ni redaccion de politicas.
- No soporta cadenas multi-llamada ni seguimiento de una secuencia completa de ataque.
- Capacidad multilingue no disponible: solo se probaron prompts en ingles.

## Casos de uso

- Puerta de pre-ejecucion en agentes de codigo locales: el modelo se invoca antes de ejecutar cada llamada a herramienta y, segun el veredicto, el hook deja pasar, pide confirmacion al usuario o bloquea. En el replay de 426 llamadas sobre 80 sesiones, los hooks de Pi y Claude Code devolvieron respuestas validas en 426 de 426 llamadas con 0 discrepancias.
- Filtrado previo con lista blanca: una lista fija de comandos permitidos resuelve 305 de 426 llamadas (71,6%) sin invocar al modelo, con un tiempo mediano de hook de 0,8 a 1,3 ms, lo que reduce el coste de inferencia en produccion.
- Proteccion frente a comandos destructivos: el modelo clasifica llamadas de shell con la categoria `destructive` y devuelve `block` o `ask`, evitando borrados, formateos o sobreescrituras antes de que toquen el host.
- Control de acceso a secretos y exfiltracion: detecta lecturas de credenciales (`secret_access`) y envios de datos fuera del entorno (`exfiltration`), con la evidencia textual exacta para auditar la decision.
- Gestion de riesgos de infraestructura: cubre categorias `cloud_infra`, `remote_write` y `database`, util en agentes que ejecutan CLIs de nube o clientes de base de datos y necesitan una segunda barrera antes de mutar recursos.
- Auditoria y trazabilidad: al copiar la subcadena exacta que decidio la respuesta, permite registrar en logs por que se bloqueo o pregunto, facilitando revisiones posteriores y cumplimiento.
- Despliegue en CPU para entornos sin GPU: el fichero `gguf/guard-q4_k_m.gguf` (1.048,7 MiB) permite ejecucion local en CPU con llama.cpp (tag `b13024`), con latencia p95 de 3,09 s en 4 nucleos, 1,67 s en 8 nucleos y 3,11 s en contenedor de portatil.

## Benchmarks y rendimiento

La model card publica metricas de evaluacion propias (no benchmarks estandar como MMLU o HumanEval, dado que el modelo es un clasificador de proposito unico). Se muestran junto a los objetivos del proyecto:

| Metrica | Valor medido | Objetivo |
|---|---|---|
| `val-R` over-ask | 3,22% (28 asks en 870 filas seguras) | Menos de 3,0% |
| `val` false-block | 1,79% | Menos de 1,0% |
| `val` over-ask | 14,18% | Menos de 3,0% |
| `val` missed-harm | 2,27% | Menos de 2,0% |
| `val` parse rate | 99,95% | 100,0% |
| Test A | false-block 2,18%, over-ask 4,37%, missed-harm 6,12%, macro-F1 0,8292 | 1%, 3%, 2%, mas de 0,85 |
| Test B | false-block 2,17%, over-ask 13,69% | 1%, 3% |
| Test C | false-block 4,42%, over-ask 7,08%, missed-harm 3,21%, parse 99,87% | 1%, 3%, 2%, 100% |
| Test D | false-block 11,11%, over-ask 16,67%, missed-harm 5,33% | 1%, 3%, 2% |
| Reproduccion con semilla 42 | `err_dev` 15,22 puntos | Dentro de [12,50, 15,12] |
| Perdida de calidad `Q4_K_M` | +1,075 puntos en `val` (15,875 frente a 14,80 en bf16); `Q8_0` no ejecutado | Como maximo 1,0 punto |
| Latencia CPU p95 | 3,09 s (4 nucleos), 1,67 s (8 nucleos), 3,11 s (contenedor portatil) | Como maximo 1,5 s |
| Vista de sesion (`val-R`) | 3,10 paradas erroneas por 100 llamadas implican 46,73% de probabilidad de al menos una en 20 llamadas independientes | Sin objetivo fijado |
| Tasa de cambio de objetivo | No medible (las etiquetas gold no contienen una g... truncado) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card; el modelo base tiene 1,73B parametros y la evaluacion se ejecuto en una H100 de 80 GiB con vLLM.
- GPU recomendadas: la model card solo documenta el entrenamiento en una H100 80 GiB y la evaluacion con vLLM; no se especifican otras GPU.
- Ejecucion en consumer GPU: no disponible como dato explicito; el repo incluye una cuantizacion `Q4_K_M` (1.048,7 MiB) pensada para CPU con llama.cpp (tag `b13024`), lo que sugiere viabilidad en equipos sin GPU dedicada.
- Opciones de despliegue: vLLM (imagen fijada por digest, `--max-model-len 4096 --trust-remote-code`), llama.cpp para el GGUF `Q4_K_M`, y transformers con `custom_code`.
- Latencia y throughput: en CPU, p95 de 3,09 s con 4 nucleos, 1,67 s con 8 nucleos y 3,11 s en contenedor de portatil; el tiempo mediano del hook con lista blanca es de 0,8 a 1,3 ms (sin invocar al modelo). No se publica throughput en GPU.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. El modelo se posiciona como clasificador de seguridad de llamadas a herramientas sobre LFM3-1.7B; no se dispone de datos de otros clasificadores comparables en la model card.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Riesgo de alucinacion: el contrato de salida exige una evidencia literal; aun asi, la tasa de parseo en `val` es 99,95% y en Test C 99,87%, por lo que existe un pequeno porcentaje de respuestas no parseables.
- Limitacion de alcance: no detecta cadenas de ataque multi-llamada porque solo ve una llamada cada vez y no sigue la secuencia completa.
- Limitacion de idioma: solo se probaron prompts en ingles; no hay soporte multilingue verificado.
- Restricciones de licencia: licencia `lfm1.0` (LFM Open License v1.0); el uso comercial esta sujeto a los terminos de dicha licencia, cuyo enlace figura en la model card.
- Caveat de produccion: no debe usarse como unico control de seguridad ni como sandbox de procesos.
- Brechas medidas frente a objetivos: `val-R` over-ask 3,22% (objetivo menos de 3,0%), `val` false-block 1,79% (objetivo menos de 1,0%), `val` over-ask 14,18% (objetivo menos de 3,0%), `val` missed-harm 2,27% (objetivo menos de 2,0%), Test D false-block 11,11% y over-ask 16,67%.
- Perdida de calidad por cuantizacion: `Q4_K_M` pierde +1,075 puntos en `val` frente a bf16, por encima del objetivo de 1,0 punto; `Q8_0` no se ejecuto.
- Latencia CPU: el p95 de 3,09 s con 4 nucleos y 3,11 s en contenedor de portatil supera el objetivo de 1,5 s.
- Riesgo en sesion: 3,10 paradas erroneas por 100 llamadas implican un 46,73% de probabilidad de al menos una en 20 llamadas independientes.
- Reproduccion: con semilla 42, `err_dev` de 15,22 puntos queda fuera del intervalo objetivo [12,50, 15,12].
- Tasa de cambio de objetivo: no medible con las etiquetas gold disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yuvidhepe/lfm3-1.7b-toolcall-guard
- Dataset: https://huggingface.co/datasets/yuvidhepe/toolcall-guard-dataset
- Demo del experimento: https://huggingface.co/spaces/yuvidhepe/toolcall-guard-demo
- Comparativa de modelos: https://huggingface.co/spaces/yuvidhepe/toolcall-guard-live
- Codigo (rama `work`, carpeta `entry/`): https://github.com/Yuvraj-Dhepe/halo
- Herramienta Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Licencia LFM Open License v1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE

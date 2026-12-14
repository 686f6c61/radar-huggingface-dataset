# shreku/policyforge-inkling2-mini-egca-cispo-v2

## Resumen

`policyforge-inkling2-mini-egca-cispo-v2` es un adaptador LoRA entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini` (un MoE recurrente de 24 capas con 128 expertos y `P=3`, equivalente a 48 capas efectivas). Lo desarrolla el usuario `shreku` como participacion en la competicion White Circle Halo 2026, en la pista de post-entrenamiento `ft-inkling`, y se publica bajo licencia Apache-2.0 en formato PEFT/safetensors.

El adaptador resuelve un problema muy concreto: la compilacion de politicas legales verificables por ejecucion ("policy compilation"), es decir, transformar enmiendas o estatutos en representaciones ejecutables y comprobables. Para ello emplea un esquema de refuerzo sin SFT (`Zero-SFT 2D SBFL`) con credito a nivel de linea via `sys.settrace` y Ochiai, combinado con CISPO y un estudio forense de cuantizacion BF16.

Su relevancia actual es doble: por un lado, documenta una mejora de +10,08 pp en `dev-hard` frente al base (76,12% frente a 66,04%) con ganancia puramente semantica; por otro, expone una ley de supervivencia de fusiones BF16 (`13.4×` de retencion de actualizacion proyectada) que afecta a cualquier pipeline de post-entrenamiento con LoRA sobre BF16. Es un modelo de investigacion, no un asistente generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre MoE recurrente de 24 capas y 128 expertos con `P=3` (48 capas efectivas) |
| Parametros totales | no disponible (el adaptador LoRA usa `r=16/α=16`; el base no declara totales en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y evaluado en BF16; el autor audita deriva sub-ULP en BF16) |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA), libreria `peft` |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` es un MoE recurrente de 24 capas con 128 expertos y profundidad de bucle `P=3`, lo que da 48 capas efectivas. El autor documenta que el tronco recurrente esta fuertemente "phase-locked" en ambos lados: con `P=2` colapsa a 0,0000 B1 (29,6% de ejecucion) y con `P=4` colapsan tanto base como ajustado a 0,0000 B1, mientras que `P=3` es el unico punto operativo (0,6604 base y 0,7693 ajustado).

El entrenamiento es un LoRA (`r=16/α=16`, 24 pasos puros de RL, EMA) con refuerzo verificado por ejecucion (`rlvr`) y CISPO, sin fase SFT. La innovacion clave es el credito 2D Ochiai SBFL a nivel de linea mediante `sys.settrace`, que reduce `max_grad_norm` 776 veces (de 599,02 a 0,7715) y produce una ganancia de +10,89 pp en `s303` y +9,27 pp en `s101`. Frente a un control 1D-Uniform, el 2D SBFL gana en `dev-hard` (0,8988 frente a 0,8707, p=4,43e-4) y en `periodic-probe-48` (60W/0L, p<1e-18). Ademas, el autor audita la fusion BF16 y descubre que la retencion de actualizacion proyectada es solo del 6,6% (`mean_delta_proj_ratio = 0.066234`, `mean_delta_cosine = 0.220736`, 2,44% de entradas no nulas); escalar la amplitud LoRA por encima del suelo ULP de BF16 (`v9_4_r32`, `r=32/α=64`, `lr=3e-5`, 120 pasos, sin EMA) multiplica por 13,4 la retencion (0,0662 a 0,8900, `strict_bf16_check = PASSED`).

## Capacidades

- Compilacion de politicas legales verificables por ejecucion (estatutos federales, enmiendas, reglas condicionales).
- Razonamiento de varios pasos con verificacion de ejecucion (`execution-verified`).
- Generacion de texto en ingles con formato estructurado para compilacion de politicas.
- Soporte nativo de marcos de invocacion de herramientas: el parseo simetrico de marcos nativos recupera 41/48 llamadas (85,4%) frente a 0/48 con el parser generico `tool_use.py`.
- Razonamiento matematico basico (GSM8K, 143/200).
- Capacidad de seguir instrucciones de formato estricto: 883/883 casos de LegalBench sin invalidos de formato.
- No se documentan capacidades de vision, audio ni modo "thinking" explicito.

## Casos de uso

- Compilacion de politicas legales a codigo ejecutable: el modelo transforma enmiendas de estatutos federales en representaciones ejecutables y verificables, con paridad del 100% frente al base en el conjunto `real_statutes` (17 eCFR + Catala). Es adecuado porque el entrenamiento RLVR verifica la ejecucion del resultado, no solo la forma.
- CI/CD de politicas ("Compile-Once Policy CI/CD"): integrar el adaptador en un pipeline que recompila y valida politicas tras cada cambio normativo, usando la verificacion por ejecucion como test de regresion.
- Auditoria de fusiones LoRA en BF16: el estudio forense del autor sirve como referencia para detectar deriva de cuantizacion sub-ULP en pipelines de post-entrenamiento propios, con metricas concretas (`mean_delta_proj_ratio`, `mean_delta_cosine`, `mean_nonzero_delta_frac`).
- Analisis de localizacion de fallos (SBFL): el esquema de credito 2D Ochiai a nivel de linea es reutilizable para depurar y atribuir errores en tareas de generacion estructurada.
- Evaluacion de robustez de modelos recurrentes: el hallazgo de phase-lock en `P=2/P=3/P=4` permite disenar pruebas de regresion para despliegues de modelos con profundidad de bucle configurable.
- Investigacion en RL sin SFT: como punto de partida reproducible para experimentos de CISPO y RLVR con recompensas verificadas por ejecucion, con el paquete de rollouts `shreku/policyforge-inkling-egca-v2-data` disponible.
- Evaluacion de retencion de capacidades generales tras RL: el modelo mantiene GSM8K en 71,5% (+2,50 pp frente al base), util como control de olvido catastrofico en pipelines propios.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados por terceros):

| Tarea | Conjunto | Metrica | Valor | Comparacion con base |
|---|---|---|---|---|
| Zero-SFT 2D SBFL Complex Policy Compilation (Modal6 2-Seed) | PolicyForge dev-hard s303 | accuracy (Family-Macro B1) | 76,12 | +10,08 pp frente a 66,04% |
| Execution-Verified Policy Amendment Compilation (H100 NVL Check #8) | PolicyForge dev 3-seed mean (H100 NVL, vllm-0.34) | accuracy (3-Seed Mean B1) | 95,77 | -0,28 pp frente a 96,05% |
| Real Federal Statutes Compilation | Real Federal Statutes (17 eCFR + Catala) | accuracy (Family-Macro B1) | 100,0 | paridad 100% con base |
| General Capability Retention (B6 GSM8K) | B6 GSM8K (200) | accuracy | 71,5 | +2,50 pp frente a 138/200 |

Desglose adicional declarado en la model card: `s303` alcanza 76,93% (+10,89 pp, p=0,0192) y `s101` 75,31% (+9,27 pp, p=0,0074); frente al control 1D-Uniform, 2D SBFL obtiene 0,8988 frente a 0,8707 en `dev-hard` (p=4,43e-4) y 60W/0L en `periodic-probe-48` (p<1e-18); LegalBench estricto 883/883 (69,3%, 0 invalidos de formato). En Check #8 tambien se reporta `screen_v2 0.7448` y recuperacion de llamadas a herramientas de 41/48 (85,4%).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del modelo base `Inkling-2-Mini` (MoE de 128 expertos), no del adaptador LoRA, cuyo repo ocupa 0,0 GB.
- GPU recomendadas: el autor evalua en H100 NVL con `vllm-0.34.0rc1.dev1133`; no se documentan pruebas en GPUs de consumo.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (version usada por el autor, `vllm-0.34`); PEFT para carga del adaptador sobre el base; no se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para el modelo completo; el autor reporta 1.010 tok/s en la configuracion `P=2`, que colapsa a 0,0000 B1, por lo que no es una configuracion valida de produccion.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria; las unicas referencias son el propio modelo base `thinkingmachines/Inkling-2-Mini` y el control interno 1D-Uniform, ambos usados como linea base en los benchmarks.

## Limitaciones y advertencias

- Modelo de investigacion: adaptador LoRA especializado en compilacion de politicas legales, no un asistente generalista.
- Solo ingles; no se declara soporte multilingue.
- Regresion leve en `dev` (-0,28 pp frente al base en Check #8), aunque con mejora en GSM8K y paridad en `real_statutes`.
- Sensibilidad extrema a la profundidad de bucle: `P=2` y `P=4` colapsan a 0,0000 B1; cualquier despliegue debe fijar `P=3`.
- Fragilidad de fusion BF16: con `r=16/α=16` la retencion de actualizacion proyectada es del 6,6%; el autor recomienda escalar la amplitud LoRA por encima del suelo ULP (`v9_4_r32`), pero esa variante se retuvo por supresion de CoT entre familias (GSM8K 148 a 117).
- El parser generico de herramientas (`tool_use.py`) falla con el formato nativo del modelo (0/48 llamadas); es necesario parseo simetrico de marcos nativos.
- Riesgo de alucinacion en compilacion de politicas: aunque el entrenamiento es verificado por ejecucion, los resultados de benchmarks son declarados por el autor y no verificados (`verified: false`).
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento tienen sus propias condiciones que deben revisarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shreku/policyforge-inkling2-mini-egca-cispo-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de rollouts de entrenamiento: https://huggingface.co/datasets/shreku/policyforge-inkling-egca-v2-data
- Dataset de trayectorias de agente: https://huggingface.co/datasets/shreku/policyforge-agent-trajectories
- Framework White Circle Halo: https://github.com/whitecircle/halo
- Rama de submission: https://github.com/shrreku/halo/tree/sub/ft-inkling
- Writeup y laboratorio interactivo: https://policyforges.lovable.app/tracks/ft-inkling
- Publicacion en X: https://x.com/shreyashh_s/status/2132383173707489483

# shreku/policyforge-inkling2-mini-egca-cispo-v2

## Resumen

PolicyForge Inkling-2-Mini EGCA-CISPO v2 es un adaptador LoRA de tipo PEFT entrenado por el usuario shreku sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE de 24 capas con recurrencia en bucle (P=3, equivalente a 48 capas efectivas) y 128 expertos. El adaptador se ha entrenado con la libreria White Circle Halo 1.3.0 mediante RLVR (refuerzo con recompensa verificable) y una variante de optimizacion llamada CISPO, sin fase de SFT, aplicando credit assignment a nivel de linea con SBFL (Ochiai) sobre trazas de ejecucion de Python.

El modelo resuelve un problema muy concreto: la compilacion y enmienda de politicas legales o de negocio expresadas como codigo ejecutable, donde cada salida debe ser verificada por ejecucion. Su relevancia radica en que documenta tecnicas de post-entrenamiento (SBFL 2D, control de deriva de cuantizacion BF16, parsing nativo de marcos de tool calling) que mejoran la precision en tareas de compilacion de politicas sin degradar capacidades generales como GSM8K.

Al tratarse de un adaptador LoRA sobre un modelo base, no es un modelo autonomo: requiere cargar el base Inkling-2-Mini junto con los pesos del adaptador. El repo ocupa 0.0 GB y esta orientado a generacion de texto en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Inkling-2-Mini: MoE de 24 capas con recurrencia en bucle (P=3, 48 capas efectivas), 128 expertos |
| Parametros totales | No disponible para el adaptador; el modelo base es Inkling-2-Mini (parametros exactos no disponibles) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el base soporta las cuantizaciones habituales de vLLM/llama.cpp, no detalladas en la ficha) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini en su revision fijada 5703cc202c340ac1bfcaa761345d5fd4cfc1d21c. El base es un MoE de 128 expertos con 24 capas y un tronco recurrente en bucle que se ejecuta tres veces (P=3), dando 48 capas efectivas. El entrenamiento se realizo con White Circle Halo 1.3.0 sin modificaciones del framework (0 core framework diffs), en la pista ft-inkling de la White Circle Halo Competition 2026.

El metodo de entrenamiento es RLVR con CISPO y sin SFT (Zero-SFT), usando credit assignment SBFL 2D (Ochiai) a nivel de linea con sys.settrace y un flag sign_aware_sbfl que redujo max_grad_norm 776x (de 599.02 a 0.7715). El adaptador usa r=16, alpha=16, 24 pasos puros de RL con EMA. Se documenta tambien un hallazgo sobre deriva de cuantizacion BF16: el merge en BF16 con r=16/alpha=16 produjo mean_delta_retention_err=0.977637, mean_delta_proj_ratio=0.066234 (6.6% de supervivencia de la actualizacion proyectada) y mean_nonzero_delta_frac=0.02436 (2.44% de entradas no nulas); escalar la amplitud LoRA por encima del piso ULP de BF16 (r=32/alpha=64, lr=3e-5, 120 pasos, sin EMA) elevo la retencion proyectada 13.4x (proj_ratio 0.0662 a 0.8900, ret_err=0.4935, strict_bf16_check PASSED). El tronco recurrente muestra phase-lock: P=2 colapsa a 0.0000 B1 (29.6% exec), P=3 rinde 0.6604 base / 0.7693 tuneado, y P=4 colapsa ambos a 0.0000 B1.

## Capacidades

- Generacion de texto en ingles orientada a compilacion de politicas ejecutables (policy compilation) y enmienda de politicas verificadas por ejecucion.
- Razonamiento y resolucion de problemas matematicos basicos: GSM8K 143/200 (71.5%) frente a 138/200 del base, +2.50 pp.
- Tool calling / function calling con parsing nativo de marcos simetricos: recupera 41/48 (85.4%) llamadas frente a 0/48 con el parser generico tool_use.py; 67/80 (83.8%) en el brazo base y 68/80 (85.0%) en el tuneado, con FAR 5/32 base y 4/32 tuneado.
- Razonamiento multi-paso en el dominio de politicas legales y de negocio (dev-hard, dev, real statutes).
- Capacidades multilingues: solo ingles declarado.
- Capacidad especial: none documentada mas alla del dominio de policy compilation y verificacion por ejecucion.

## Casos de uso

- Compilacion de politicas de negocio a codigo ejecutable: el modelo transforma reglas en lenguaje natural en funciones Python verificables por ejecucion, un dominio donde el adaptador alcanza 76.12% Family-Macro B1 en dev-hard (Modal6 2-seed) frente a 66.04% del base.
- Enmienda de politicas existentes: dado un codigo de politica y una solicitud de cambio, el modelo produce la modificacion y se valida ejecutando la nueva version; obtiene 95.77% B1 en dev 3-seed (H100 NVL, vllm-0.34) frente a 96.05% del base.
- Cumplimiento normativo y analisis de estatutos federales: compilacion de fragmentos de eCFR y Catala a reglas ejecutables, con 100% Family-Macro B1 en real statutes (17 eCFR + Catala) y paridad con el base.
- Automatizacion de CI/CD para politicas: integrar el adaptador en un pipeline que compila, ejecuta y valida reglas en cada cambio, aprovechando la verificacion por ejecucion y el soporte de tool calling nativo (85.4% de recuperacion de llamadas).
- Agentes de razonamiento sobre reglamentos: combinacion de tool calling y razonamiento multi-paso para consultar y aplicar normativa en flujos automatizados, con FAR bajo (4/32 en el brazo tuneado).
- Evaluacion de modelos de policy compilation en investigacion: el adaptador sirve como referencia reproducible con datos de rollout publicos (shreku/policyforge-inkling-egca-v2-data, 22 grupos on-policy) y estudio forense de BF16.
- Tareas auxiliares de matematicas basicas: GSM8K 71.5% (143/200), util como capacidad general retenida tras el post-entrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index; verified: false en todos los casos):

| Benchmark | Dataset | Metrica | Valor | Notas |
|---|---|---|---|---|
| Zero-SFT 2D SBFL Complex Policy Compilation (Modal6 2-Seed) | policyforge-dev-hard-modal6 (s303, Modal6 2-seed mean) | accuracy (Family-Macro B1) | 76.12 | +10.08 pp vs Base 66.04%, 100% pure Δ_cond |
| Execution-Verified Policy Amendment Compilation (Official H100 NVL Check #8) | policyforge-dev-3seed (H100 NVL, vllm-0.34) | accuracy (3-Seed Mean B1) | 95.77 | -0.28 pp vs Base 96.05% |
| Real Federal Statutes Compilation | policyforge-real-statutes (17 eCFR + Catala) | accuracy (Family-Macro B1) | 100.0 | 100% parity with Base |
| General Capability Retention (B6 GSM8K) | policyforge-b6-gsm8k (200) | accuracy (GSM8K) | 71.5 | 143/200 vs Base 138/200, +2.50 pp |

Datos adicionales del texto de la model card: en dev-hard, s303 dio 76.93% (+10.89 pp, p=0.0192) y s101 75.31% (+9.27 pp, p=0.0074); frente a un control 1D-Uniform, el SBFL 2D gano en dev-hard (0.8988 vs 0.8707, p=4.43e-4) y en periodic-probe-48 (60W/0L, p<1e-18). Se mantiene 883/883 en LegalBench estricto (69.3%, 0/883 format invalids). En Check #8 oficial: real_statutes 1.0000, screen_v2 0.7448, dev -0.28 pp, dev303 -1.57 pp, dev-hard 3s -5.56 pp (texto cortado en la fuente).

## Requisitos de hardware

- VRAM estimada: no disponible para el adaptador; depende del modelo base Inkling-2-Mini (MoE de 128 expertos) y de la cuantizacion elegida.
- GPU recomendadas: H100 NVL (usada en el Check #8 oficial con vllm-0.34.0rc1.dev1133); no se detallan otras.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM (vllm-0.34.0rc1.dev1133 con template 7f10e01c); el adaptador es PEFT y se carga sobre el base. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible de forma directa; se menciona P=2 a 1,010 tok/s en el analisis de phase-lock, pero no es una medicion de produccion del adaptador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en policy compilation | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| policyforge-inkling2-mini-egca-cispo-v2 (este) | Adaptador LoRA sobre Inkling-2-Mini (MoE 128 expertos) | No disponible | dev-hard 76.12% B1; dev 95.77% B1; GSM8K 71.5% | Apache-2.0 | Hugging Face (46 descargas, 0 likes) |
| thinkingmachines/Inkling-2-Mini (base) | MoE 128 expertos, 24 capas (P=3) | No disponible | dev-hard 66.04% B1; dev 96.05% B1; GSM8K 69.0% | Apache-2.0 | Hugging Face |
| Control 1D-Uniform (mismo base, ablacion) | Adaptador LoRA sobre Inkling-2-Mini | No disponible | dev-hard 0.8707 (jointly-runnable) | No disponible | No disponible |

No se identifican en la informacion proporcionada otros modelos comparables de la misma categoria (policy compilation verificada por ejecucion); la comparativa se limita al base y al control de ablacion.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no cuantificado; la verificacion por ejecucion mitiga parcialmente el riesgo en el dominio de politicas, pero no en generacion libre.
- Limitaciones de contexto o idioma: solo ingles declarado; longitud de contexto no disponible.
- Restricciones de licencia: Apache-2.0, permite uso comercial; el modelo base Inkling-2-Mini tambien es Apache-2.0.
- Caveats para produccion: es un adaptador LoRA, no un modelo autonomo; requiere cargar el base en la revision fijada 5703cc202c340ac1bfcaa761345d5fd4cfc1d21c. El merge en BF16 con r=16/alpha=16 sufre deriva de cuantizacion severa (proj_ratio 6.6%, ret_err 0.9776); para despliegue en BF16 conviene usar la configuracion r=32/alpha=64 o mantener el adaptador sin merge. En Check #8 oficial se observan regresiones en dev (-0.28 pp), dev303 (-1.57 pp) y dev-hard 3s (-5.56 pp). El tronco recurrente es sensible a P: P=2 y P=4 colapsan a 0.0000 B1. El parser generico tool_use.py falla con los marcos nativos de Inkling (0/48); es necesario el parser simetrico nativo. Los resultados de benchmark estan marcados como verified: false. La variante v9_4_r32 fue retenida por supresion de CoT entre familias (GSM8K 148 a 117).

## Enlaces

- Hugging Face del modelo: https://huggingface.co/shreku/policyforge-inkling2-mini-egca-cispo-v2
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de rollouts: https://huggingface.co/datasets/shreku/policyforge-inkling-egca-v2-data
- Repositorio White Circle Halo: https://github.com/whitecircle/halo
- Rama de submission: https://github.com/shrreku/halo/tree/sub/ft-inkling
- Writeup y laboratorio interactivo: https://policyforges.lovable.app/tracks/ft-inkling
- Space unificado: https://huggingface.co/spaces/shreku/policyforge
- Post en X: https://x.com/shreyashh_s/status/2132383173707489483

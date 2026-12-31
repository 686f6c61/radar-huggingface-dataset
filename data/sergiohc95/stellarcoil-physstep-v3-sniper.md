# SergioHC95/stellarcoil-physstep-v3-sniper

## Resumen

StellarCoil-PhysStep-v3-Sniper (`fixed_shape`) es un modelo neuronal en formato ONNX orientado a la resolucion numerica de problemas de diseno de bobinas (coilsets) de estellaradores, dentro del track `fixed_shape` (`NFP=3`, `Nc=5`) del benchmark CoilStellaration. Lo desarrolla el usuario SergioHC95 y se distribuye con licencia Apache 2.0.

El modelo combina una columna vertebral de warm-start cuantizada en INT8 por canal con una estrategia de reparacion iterativa basada en SQP (programacion cuadratica secuencial) con formulacion Dual-Woodbury. El objetivo es alcanzar la frontera de Pareto en la zona de requisitos estrictos ("tight stratum") del problema de generacion de bobinas, donde los metodos puramente neuronales suelen violar restricciones fisicas.

Su relevancia practica es que permite una resolucion muy rapida (del orden de milisegundos, con 1,86 ms proyectados en Hugging Face Spaces y 2,162 ms medidos en x86_64 con 8 hilos) sobre un dominio de fisica aplicada que normalmente exige optimizacion numerica costosa. El repo ocupa 0,0 GB y el modelo tiene 5 250 193 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con backbone INT8 per-channel y reparacion por SQP multi-paso con Dual-Woodbury; incluye `S0-Exit` sin sobrecoste y dos niveles de Biot-Savart con `far_stride=2` |
| Parametros totales | 5 250 193 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de optimizacion fisica, no de lenguaje) |
| Tipos de cuantizacion | INT8 per-channel en el backbone; modelo distribuido como ONNX |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`model.onnx`, 8 072 555 bytes / 7,70 MiB, SHA-256 `f5265042895fb48b8e2f856d413076f6e6241dd49dd4073340c5b7f02f692f87`) |

## Arquitectura y entrenamiento

El modelo acopla una red neuronal de warm-start (5,25 M parametros, cuantizada en INT8 por canal) con un bucle de reparacion SQP multi-paso que emplea la identidad Dual-Woodbury para mantener costes computacionales bajos. La evaluacion de distancias geometricas se hace con un esquema Biot-Savart de dos niveles (con `far_stride=2`) y dos tipos de distancia: `d_cc` continua por segmentos de cuerda y `d_cp` en el plano tangente. Ademas, el modelo integra una salida temprana (`S0-Exit`) sin sobrecoste que acelera los casos que ya cumplen requisitos.

El entrenamiento se restringe a `train_fit` del dataset `proxima-fusion/coilstellaration` (`split="train"`), con fronteras disjuntas a nivel de boundary, complementado con fronteras no-`eval` limpias y deduplicadas de `proxima-fusion/constellaration`. El autor declara explicitamente una higiene `no_eval_training`: cero exposicion a la particion oficial `eval`. No se documentan detalles de RLHF, DPO ni datos de tokens de entrenamiento en la informacion disponible.

## Capacidades

- Resolucion de problemas de generacion de coilsets de estellaradores en el track `fixed_shape` (`NFP=3`, `Nc=5`).
- Reparacion iterativa SQP que corrige violaciones de restricciones fisicas (distancias y solapamientos) mediante Dual-Woodbury.
- Evaluacion rapida de distancias geometricas con Biot-Savart de dos niveles.
- Salida temprana (`S0-Exit`) para acelerar instancias que ya satisfacen los requisitos.
- Uso en inferencia sobre ONNX Runtime, con rendimiento medido en x86_64.
- Track especifico `fixed_shape`; no se documentan capacidades fuera de este track.
- No es un modelo de lenguaje: no soporta tool calling, agentes, vision, audio ni multilingue.

## Casos de uso

- Evaluacion rapida en el benchmark CoilStellaration: el modelo se ejecuta como solver de referencia sobre la particion `val_test` en milisegundos, permitiendo iterar sobre disenos de bobinas sin lanzar optimizaciones costosas.
- Filtrado previo en pipelines de diseno de estellaradores: dado un conjunto de fronteras de plasma, el modelo puede clasificar rapido cuales son prometedoras en el estrato estricto (strict feasibility 0,8900 sobre 1 000 casos estratificados) antes de pasar a optimizacion fina.
- Prototipado en Hugging Face Spaces: con 1,86 ms proyectados, encaja en demos interactivas del benchmark donde el usuario ajusta parametros y ve resultados al instante.
- Investigacion en metodos hibridos neuro-numericos: sirve como referencia reproducible para comparar arquitecturas de warm-start + SQP en problemas de fisica de fusion.
- Validacion de requisitos `tight`, `med` y `loose`: el modelo se puede usar para medir la tasa de factibilidad estricta en cada regimen (83,29 %, 85,76 % y 98,21 % respectivamente) y decidir que instancias requieren resolucion exacta.
- Integracion en scripts de analisis offline: al ser un unico `model.onnx` de 7,70 MiB, se puede embeber en herramientas de analisis de coilsets sin dependencias de GPU.

## Benchmarks y rendimiento

Evaluacion en `val_test` estratificado (n = 1 000), segun `metrics_utils_v2` oficial de DESC:

| Track | Strict feasibility | Mean score | Tight / Med / Loose strict | Latencia x86_64 8T -> HF proyectada |
| --- | ---: | ---: | --- | --- |
| `fixed_shape` (1 000) | 0,8900 | 0,9782 | 83,29 % / 85,76 % / 98,21 % | 2,162 ms -> 1,858 ms |

No se han publicado en la informacion disponible resultados comparativos con otros modelos para MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; el artefacto ONNX ocupa 7,70 MiB, por lo que la huella de memoria es muy reducida.
- GPU recomendadas: no se especifican; el modelo esta disenado para ejecucion en CPU (medicion x86_64 con 8 hilos) y es compatible con aceleracion por ONNX Runtime.
- Cabe en GPU consumer: si, en principio cualquier GPU con soporte ONNX Runtime, dado el tamano minimo del artefacto; no se dan cifras concretas.
- Opciones de despliegue: ONNX Runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo no linguistico).
- Latencia y throughput: 2,162 ms en x86_64 con 8 hilos; 1,858 ms proyectados en Hugging Face Spaces; throughput no disponible.

## Comparativa con modelos similares

No se han publicado en la informacion disponible modelos comparables de la misma categoria (solvers neuronales para CoilStellaration). Como referencia del dominio, el modelo se evalua contra la particion oficial `eval`/`val_test` del benchmark CoilStellaration, pero no se ofrecen cifras de otros participantes.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StellarCoil-PhysStep-v3-Sniper | 5 250 193 | no disponible | Strict feasibility 0,8900; mean score 0,9782 en `fixed_shape` | Apache 2.0 | Hugging Face (ONNX) |
| Alternativas del benchmark CoilStellaration | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta restringido al track `fixed_shape` (`NFP=3`, `Nc=5`); no se documenta soporte para otros tracks ni configuraciones.
- No es un modelo de lenguaje: no debe usarse para generacion de texto, codigo, razonamiento simbolico ni tareas de vision.
- La metrica de factibilidad estricta en el estrato `tight` es del 83,29 %, lo que implica que aproximadamente 1 de cada 6 instancias no cumple restricciones estrictas y requerira un solver exacto.
- El autor declara entrenamiento sin exposicion a `eval`, pero la evaluacion se reporta sobre `val_test`; no se documenta evaluacion independiente sobre `eval`.
- No se documentan sesgos, riesgos de alucinacion en sentido linguistico ni cobertura idiomatica por no aplicar.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende de datasets del proyecto proxima-fusion cuyos terminos no se detallan en la informacion disponible.
- La higiene de datos y las garantias de reproducibilidad se basan en afirmaciones del autor; no se proporcionan scripts de entrenamiento en la informacion disponible.
- El repo aparece con 0 descargas y 0 likes en el momento de la consulta, y el tamano reportado es 0,0 GB, lo que sugiere un artefacto muy reciente o incompletamente indexado.

## Enlaces

- Hugging Face: https://huggingface.co/SergioHC95/stellarcoil-physstep-v3-sniper
- Benchmark CoilStellaration (Space): https://huggingface.co/spaces/proxima-fusion/coilstellaration-bench
- Dataset CoilStellaration: https://huggingface.co/datasets/proxima-fusion/coilstellaration
- Dataset ConStellaration: https://huggingface.co/datasets/proxima-fusion/constellaration
- Paper CoilStellaration: arXiv:2611.12689 (Ewers et al., *CoilStellaration: A Dataset and Benchmark for Engineering-Aware Stellarator Coilset Generation*)
- Paper ConStellaration: arXiv:2506.19583 (Cadena et al., *ConStellaration: A dataset of QI-like stellarator plasma boundaries and optimization benchmarks*)

# RheinIndustries/Qwen4-35B-A3B-DepthSurgical-D2

## Resumen

Qwen4-35B-A3B-DepthSurgical-D2 es un adaptador PEFT (LoRA) desarrollado por RheinIndustries sobre el modelo base Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) de 35.000 millones de parametros totales. El adaptador se centra en dos tareas concretas: correccion gramatical multilingue (GEC) y traduccion automatica entre lenguas europeas, con cobertura declarada de 12 idiomas (checo, aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano). Su interes tecnico radica en la selectividad extrema del entrenamiento: solo 9,34 millones de parametros entrenables (un 0,027% del total del modelo base), distribuidos en dos bandas de profundidad concretas de la red.

La propuesta del autor es un estudio de "depth-surgical PEFT": en lugar de aplicar LoRA a todas las capas, se interviene unicamente en las bandas de mayor gradiente identificadas empiricamente en Qwen4-35B-A3B. Concretamente, se adaptan las capas QSA intermedias {11, 15, 19, 23} con rango 16 y learning rate 1,5e-4, mas los expertos compartidos y routers tardios {28..39} con rango 16 en los expertos compartidos y learning rate 2e-5 en los routers. El autor reporta que este adaptador supera a variantes de mayor profundidad y a un LoRA estandar de 21,7 millones de parametros en la tarea GEC, manteniendo una retencion general del 97,5%.

Es relevante ahora porque demuestra que el ajuste fino quirurgico sobre modelos MoE grandes puede lograr mejoras sustanciales en tareas linguisticas especificas con un coste de parametros minimo y sin degradar capacidades generales. No obstante, el propio autor marca este checkpoint como archivado y sustituido por sus releases de produccion (EuroPolyglot-LoRA y LangLock-LoRA), por lo que debe considerarse material de reproducibilidad de un estudio mas que un artefacto para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen4-35B-A3B, modelo base MoE transformer |
| Parametros totales | 9,34 M entrenables en el adaptador (0,027% de los 35B del modelo base) |
| Parametros activos | no disponible (dato del modelo base, no del adaptador) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en entrenamiento; compatible con NVFP4 mediante merge quirurgico sin error de cuantizacion declarado |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT), libreria peft |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE del que la informacion disponible no detalla la arquitectura interna mas alla de la existencia de capas QSA (atencion con compuertas de calidad o mecanismo equivalente segun nomenclatura del autor), expertos compartidos y routers. El adaptador en si es un LoRA de rango 16 aplicado de forma selectiva: capas QSA intermedias {11, 15, 19, 23} con learning rate 1,5e-4 y capas tardias de expertos compartidos y routers {28..39} con learning rates diferenciados (2e-5 para routers). Esta seleccion responde a un analisis previo de gradientes que identifica dos bandas de pico en la red.

El entrenamiento se realizo en BF16 puro sobre las particiones `train` publicas de los datasets RheinIndustries/EuroGEC-Real-12L y RheinIndustries/EuroMT-Clean-12L (licencia CC BY-SA 4.0), con 4.000 ejemplos emparejados, 250 pasos y batch de 16. No se menciona uso de RLHF ni DPO. La innovacion tecnica destacable es el merge quirurgico en NVFP4: los 80 tensores adaptados se almacenan en BF16 dentro de RadixArk/Qwen4-35B-A3B-NVFP4 y se fusionan con un 0% de error de cuantizacion declarado mediante el script `surgical_nvfp4_merge.py`.

## Capacidades

- Correccion gramatical multilingue (GEC) en 12 idiomas europeos, con metrica Edit F0.5 reportada.
- Traduccion automatica entre 66 pares de lenguas europeas (dataset EuroMT-Clean-12L).
- Control de sobreedicion: tasa de sobreedicion del 6,67% en texto limpio (metrica Clean Over-Edit Rate), lo que indica bajo riesgo de introducir cambios innecesarios en texto ya correcto.
- Generacion de texto general (pipeline text-generation), heredada del modelo base.
- Capacidades multilingues limitadas a los 12 idiomas declarados; no se documentan capacidades de vision, audio ni tool calling en el adaptador.
- No se documenta soporte explicito de function calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador puede integrarse en pipelines de revision de textos en cualquiera de los 12 idiomas europeos, con una tasa de sobreedicion baja (6,67%) que reduce el riesgo de alterar texto ya correcto en flujos de publicacion automatizada.
- Localizacion de software y documentacion: traduccion entre los 66 pares de lenguas europeas cubiertos, util para equipos que mantienen productos en multiples mercados de la UE y necesitan un modelo unico en lugar de varios especializados.
- Preprocesado de corpus para entrenamiento: normalizacion gramatical de textos multilingues antes de alimentar otros modelos o de construir datasets, aprovechando la retencion general del 97,5% que evita degradar el contenido semantico.
- Atencion al cliente multilingue en Europa: correccion y reformulacion de respuestas generadas por otros sistemas en checo, polaco, griego o sueco, idiomas con menor cobertura en modelos generalistas.
- Traduccion de documentacion legal o administrativa entre lenguas de la UE: el modelo cubre pares menos frecuentes (por ejemplo, el-griego a nl-neerlandes) que los modelos comerciales suelen tratar con menor calidad.
- Investigacion en PEFT eficiente: el checkpoint sirve como referencia reproducible para estudiar la colocacion de adaptadores por bandas de profundidad en modelos MoE, gracias al codigo y benchmarks publicados en el repositorio del estudio.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre la particion de test de los datasets indicados:

| Tarea / metrica | Dataset | Valor |
|---|---|---|
| Edit F0.5 (correccion gramatical, 12 idiomas) | EuroGEC-Real-12L (test) | 0,7176 |
| Clean Over-Edit Rate | EuroGEC-Real-12L (test) | 0,0667 |
| chrF++ (traduccion, 66 pares) | EuroMT-Clean-12L (test) | 61,81 |

Comparativa interna del estudio (split publico emparejado de 4.000 filas, BF16 puro), segun la model card:

| Variante | Capas entrenadas | Parametros | EuroGEC F0.5 | Tasa sobreedicion | MT global | Retencion (matematicas) |
|---|---|---:|---:|---:|---:|---:|
| A0 (base) | ninguna | 0,00 M | 0,3757 | 36,0% | 61,91 | 75,0% (70%) |
| D1 | QSA intermedias {11,15,19,23} | 1,55 M | 0,5506 | 6,0% | 61,62 | 92,5% (100%) |
| D2 (este adaptador) | QSA intermedias + expertos/routers tardios | 9,34 M | 0,5735 | 8,0% | 61,82 | 97,5% (100%) |
| D3 (anti-pico) | QSA tempranas + expertos tempranos | 8,56 M | 0,5478 | 10,0% | 59,96 | 92,5% (70%) |

## Requisitos de hardware

- El adaptador pesa 18 MB (9,34 M parametros en safetensors), por lo que su almacenamiento es trivial; el coste real de inferencia lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada: no disponible en la informacion proporcionada para el modelo base; depende de la cuantizacion (BF16, NVFP4) y del numero de parametros activos del MoE.
- GPU recomendadas: no disponible. El autor menciona un script especifico para RTX 5090 (`scripts/fast_rtx5090/surgical_nvfp4_merge.py`), lo que sugiere soporte para GPUs consumer de gama alta con NVFP4.
- Cabe en GPU consumer: no disponible como dato confirmado; el merge NVFP4 en RTX 5090 es el unico indicio.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base Qwen4-35B-A3B y aplicar el adaptador; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DepthSurgical-D2 | 9,34 M adaptador sobre 35B MoE | no disponible | GEC + traduccion europea, PEFT quirurgico | Apache 2.0 | Hugging Face (archivado) |
| Qwen4-35B-A3B-EuroPolyglot-LoRA | no disponible | no disponible | Release de produccion del mismo autor | no disponible | Hugging Face |
| Qwen4-35B-A3B-LangLock-LoRA | no disponible | no disponible | Release de produccion del mismo autor | no disponible | Hugging Face |
| Qwen4-35B-A3B-MidQSA-D1 | 1,55 M adaptador | no disponible | Variante D1 del mismo estudio | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada; la comparativa se limita a las variantes del propio estudio.

## Limitaciones y advertencias

- Checkpoint archivado y sustituido: el autor recomienda usar EuroPolyglot-LoRA o LangLock-LoRA para produccion; este adaptador se mantiene solo por reproducibilidad del estudio.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tratarse con cautela.
- Cobertura linguistica limitada a 12 idiomas europeos; no se documenta comportamiento en otras lenguas.
- La licencia Apache 2.0 del adaptador no cubre necesariamente el modelo base Qwen4-35B-A3B, cuyos terminos deben consultarse por separado.
- Los datasets de entrenamiento tienen licencia CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion o comparticion derivada en determinados usos.
- No se documentan sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Al ser un adaptador de 9,34 M de parametros, cualquier capacidad fuera de GEC y traduccion depende integramente del modelo base; el adaptador puede degradar ligeramente otras tareas si no se aplica con cuidado.
- No se documenta longitud de contexto, por lo que no puede garantizarse el rendimiento en documentos largos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-DepthSurgical-D2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release de produccion EuroPolyglot-LoRA: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Release de produccion LangLock-LoRA: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-LangLock-LoRA
- Variante EuroPolyglot-QSA-Shared-PLE: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE
- Variante D1: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-MidQSA-D1
- Modelo NVFP4 para merge: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Informe visual interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Codigo y benchmarks: https://github.com/Rhein-Industries/qwen4-ngram-placement-study

# RheinIndustries/Qwen4-35B-A3B-AsymPeak-rsLoRA

## Resumen

Qwen4-35B-A3B-AsymPeak-rsLoRA es un adaptador LoRA (PEFT) desarrollado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo MoE con 35.000 millones de parametros totales y 3.000 millones activos. El adaptador esta especializado en dos tareas concretas para 12 lenguas europeas: correccion gramatical (GEC) y traduccion automatica multilingue, incluyendo pares directos entre lenguas no inglesas. Se distribuye como checkpoint de investigacion reproducible, no como modelo de produccion.

El adaptador introduce una asignacion asimetrica de rangos LoRA denominada Asymmetric Gradient-Peak Rank Allocation, combinada con rsLoRA (rank-stabilized LoRA, escalado alpha/sqrt(r)). Con solo 45,43 millones de parametros entrenables (86,65 MB), supera a una configuracion uniforme de 50,87 millones en +2,13 puntos de F0.5 en GEC y +1,85 en F0.5 de JSON explicado, siendo un 11% mas pequeno y un 11% mas rapido en entrenamiento. Es relevante como estudio de colocacion de adaptadores en arquitecturas MoE con tablas de n-gramas congeladas.

El autor marca explicitamente este checkpoint como archivado y superado: para uso en produccion recomienda migrar a Qwen4-35B-A3B-EuroGEC-v2 y Qwen4-35B-A3B-EuroMT-v2. Su interes actual es la reproducibilidad del estudio de asignacion de rangos y la comparacion de estrategias de adaptacion sobre un MoE grande con contexto multilingue europeo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE Qwen4-35B-A3B; asignacion asimetrica de rangos + rsLoRA |
| Parametros totales | 35B en el modelo base; 45.430.784 parametros entrenables en el adaptador (86,65 MB) |
| Parametros activos | 3B en el modelo base (MoE A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona un script de merge `surgical_nvfp4_merge.py` para NVFP4) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 lenguas europeas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo Mixture-of-Experts con 35B parametros totales y 3B activos por token. La innovacion del checkpoint es la distribucion asimetrica de rangos LoRA: `Mid-QSA L{11,15,19,23} r=32`, `Late-Shared L{24..39} r=32` y `Early-Shared L{0..11} congeladas`. Se usa rsLoRA con escalado alpha/sqrt(r) para estabilizar el entrenamiento con rangos variables, y se guardan modulos adicionales (`modules_to_save`) para los routers MoE tardios y para el gate/conv PLE de la capa 1. La tabla de n-gramas de 20,5B permanece 100% congelada.

El entrenamiento se realizo durante 400 pasos coincidentes (12.800 filas publicas) sobre los datasets propios RheinIndustries/EuroGEC-Real-12L y RheinIndustries/EuroMT-Clean-12L. No se detalla en la informacion disponible la composicion exacta de los datos, el uso de RLHF/DPO ni el numero total de tokens de entrenamiento. El resultado principal del estudio es que la asignacion asimetrica de rangos supera a la uniforme con menos parametros y menos tiempo de computo.

## Capacidades

- Correccion gramatical multilingue en 12 lenguas europeas con metrica de edicion (F0.5) y control de sobrecorreccion.
- Generacion de correcciones en formato JSON explicado, con salida valida en el 95,8% de los casos.
- Traduccion automatica en 66 pares (132 direcciones) entre lenguas europeas, incluyendo pares directos no ingleses (X<->Y).
- Generacion de texto general heredada del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad de thinking mode, vision o audio: no disponible en la informacion proporcionada.
- Compatibilidad con `PeftModel.from_pretrained`, `merge_and_unload()` y merge a NVFP4.

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador puede integrarse en pipelines de revision de textos en aleman, frances, polaco o checo, devolviendo correcciones con metrica F0.5 de 0,7234 y tasa de sobrecorreccion del 7,8%, lo que reduce el ruido de ediciones innecesarias.
- Traduccion intraeuropea directa: para pares como es-de o pl-it sin pasar por el ingles, el modelo alcanza chrF++ de 60,71 en pares directos no ingleses, adecuado para localizacion de documentacion tecnica y legal.
- Generacion de feedback estructurado para estudiantes de idiomas: la salida JSON explicada (F0.5 de 0,7441 con 95,8% de JSON valido) permite construir interfaces que muestran la correccion y su justificacion.
- Preprocesado de corpus multilingues: normalizacion gramatical de grandes volumenes de texto en 12 lenguas antes de indexacion o entrenamiento de otros modelos.
- Traduccion de soporte al cliente: respuestas automatizadas entre lenguas europeas con contexto del modelo base, util en centros de atencion multilingues.
- Estudio de adaptacion eficiente de MoE: como referencia reproducible de asignacion de rangos LoRA para investigadores que trabajen con adaptadores sobre modelos Mixture-of-Experts grandes.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Metrica | Resultado |
|---|---|
| 12L EuroGEC F0.5 (precision / recall) | 0,7234 (75,9% / 60,9%) |
| 12L Clean Over-Edit Rate | 7,8% |
| Explained JSON Corrected F0.5 (JSON valido) | 0,7441 (95,8%) |
| 66-Pair EuroMT chrF++ (directo X<->Y) | 61,87 (60,71) |
| Retencion general (40 preguntas) | 97,5% |
| Parametros entrenables / tamano | 45.430.784 (86,65 MB) |

Comparacion interna del estudio: frente a la configuracion uniforme P1 (50,87M parametros), mejora +2,13 en GEC F0.5 (0,7021 -> 0,7234) y +1,85 en JSON F0.5 (0,7256 -> 0,7441) en 400 pasos, con un 11% menos de parametros y un 11% mas de velocidad.

## Requisitos de hardware

- El adaptador pesa 86,65 MB; el coste real lo determina el modelo base Qwen4-35B-A3B.
- VRAM estimada para el modelo base en BF16: en torno a 70 GB para 35B parametros; con cuantizacion de 4 bits, aproximadamente 18-20 GB (estimacion orientativa, no confirmada en la informacion disponible).
- GPU recomendadas: A100 80 GB o H100 para BF16; RTX 4090 (24 GB) viable solo con cuantizacion agresiva del modelo base.
- Opciones de despliegue: transformers >= 5.26.0 y peft >= 0.15.0; merge a NVFP4 mediante `surgical_nvfp4_merge.py`. Soporte de vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-AsymPeak-rsLoRA | 35B (3B activos) + 45,43M adaptador | no disponible | GEC + MT europea, LoRA asimetrico | apache-2.0 | Archivado, superado |
| Qwen4-35B-A3B-EuroGEC-v2 | 35B (3B activos) | no disponible | GEC europea | no disponible | SOTA recomendado por el autor |
| Qwen4-35B-A3B-EuroMT-v2 | 35B (3B activos) | no disponible | MT europea | no disponible | SOTA recomendado por el autor |
| Qwen4-35B-A3B (base) | 35B (3B activos) | no disponible | Generacion general | no disponible | Modelo base |

No se dispone de datos de benchmarks de los modelos v2 ni del base en la informacion proporcionada, por lo que la comparacion cuantitativa entre ellos no esta disponible.

## Limitaciones y advertencias

- Checkpoint archivado y marcado como superado por el propio autor; no recomendado para produccion.
- Resultados de benchmarks declarados por el autor y no verificados de forma independiente (`verified: false`).
- Especializado en 12 lenguas europeas; el rendimiento fuera de ese conjunto no esta documentado.
- Tasa de sobrecorreccion del 7,8% en texto ya correcto: puede introducir ediciones innecesarias.
- No hay informacion sobre sesgos, riesgo de alucinacion en generacion libre ni comportamiento fuera de las tareas de GEC y MT.
- Requiere versiones minimas concretas (transformers >= 5.26.0, peft >= 0.15.0); versiones anteriores pueden fallar al cargar `rank_pattern` y `alpha_pattern`.
- La licencia apache-2.0 del adaptador no exime de verificar la licencia del modelo base Qwen4-35B-A3B para uso comercial.
- Longitud de contexto no documentada; no se debe asumir la del modelo base sin verificacion.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-AsymPeak-rsLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version SOTA GEC: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-v2
- Version SOTA MT: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroMT-v2
- Repositorio del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Space interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Dataset GEC: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset MT: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L

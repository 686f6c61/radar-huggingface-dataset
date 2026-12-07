# RheinIndustries/Qwen4-35B-A3B-AsymPeak-rsLoRA

## Resumen

Qwen4-35B-A3B-AsymPeak-rsLoRA es un adaptador LoRA (PEFT) publicado por RheinIndustries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de la familia Qwen4. El adaptador no es un modelo independiente: se carga encima del modelo base y aporta 45.430.784 parametros entrenables (86,65 MB) especializados en dos tareas concretas: correccion gramatical multilingue (GEC) y traduccion automatica entre lenguas europeas.

El objetivo declarado es el ajuste fino eficiente en parametros para 12 idiomas europeos (cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk), con un enfoque de asignacion de rango asimetrica denominado Asymmetric Gradient-Peak Rank Allocation combinado con rsLoRA (rank-stabilized LoRA). Segun el autor, esta configuracion supera a una asignacion uniforme de rango con un 11 % menos de parametros y un 11 % mas de velocidad de entrenamiento.

Es relevante porque demuestra una estrategia de colocacion de adaptadores en un MoE de gran tamano (35B totales, 3B activos) con un coste de entrenamiento muy reducido (400 pasos) y manteniendo el 97,5 % del rendimiento general del modelo base, lo que resulta util para equipos que quieran especializar un modelo grande sin reentrenarlo por completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE (Qwen4-35B-A3B); rango asimetrico + rsLoRA |
| Parametros totales | 45.430.784 parametros entrenables del adaptador (86,65 MB); el modelo base Qwen4-35B-A3B no se detalla en la informacion disponible |
| Parametros activos | no disponible (el modelo base es MoE; el adaptador no especifica activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona merge quirurgico a NVFP4 mediante `surgical_nvfp4_merge.py`) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 idiomas europeos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con una politica de rangos no uniforme: `Mid-QSA` en las capas 11, 15, 19 y 23 con r=32; `Late-Shared` en las capas 24 a 39 con r=32; y `Early-Shared` en las capas 0 a 11 congeladas. Usa rsLoRA con escalado `alpha / sqrt(r)` y guarda modulos adicionales (`modules_to_save`) para los routers MoE tardios y para el gate/conv PLE de la capa 1. La tabla N-gram de 20,5B se mantiene 100 % congelada.

El entrenamiento se realizo sobre dos datasets propios: RheinIndustries/EuroGEC-Real-12L (correccion gramatical) y RheinIndustries/EuroMT-Clean-12L (traduccion). El autor reporta 400 pasos coincidentes (12.800 filas publicas) y una retencion general del 97,5 % en una evaluacion de 40 preguntas. No se especifica el numero total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Correccion gramatical multilingue (GEC) en 12 idiomas europeos, con modo de salida JSON explicado.
- Traduccion automatica en 66 pares (132 direcciones) entre lenguas europeas, incluida traduccion directa X↔Y sin pivotar por ingles.
- Generacion de texto (pipeline text-generation) heredada del modelo base.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Modo thinking: no disponible.
- Capacidades multilingues limitadas a los 12 idiomas listados.

## Casos de uso

- Correccion de textos corporativos: el adaptador puede revisar documentacion interna en aleman, frances o polaco y devolver correcciones en JSON estructurado, gracias a su F0.5 de 0,7441 en salida JSON valida (95,8 %).
- Traduccion directa entre lenguas minoritarias europeas: permite pares como checo↔sueco o griego↔neerlandes sin pasar por el ingles, con chrF++ de 60,71 en pares directos no ingleses.
- Localizacion de productos: traduccion de cadenas de interfaz y textos de marketing a 12 idiomas con un unico adaptador, reduciendo la necesidad de modelos por idioma.
- Reescritura y pulido de textos academicos: correccion gramatical con bajo exceso de edicion (7,8 % en texto limpio), adecuada para no alterar contenido correcto.
- Preprocesado en pipelines de datos: normalizacion y correccion de corpus multilingues antes de entrenar otros modelos, usando el formato JSON explicado para auditar cada cambio.
- Asistencia editorial en redacciones multilingues: integracion del adaptador sobre Qwen4-35B-A3B en herramientas de revision para periodistas que trabajan en varias lenguas europeas.
- Traduccion de soporte al cliente: atencion en 12 idiomas con traduccion directa y correccion de respuestas generadas, apoyandose en la retencion general del 97,5 % del modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados):

| Metrica | Resultado |
|---|---|
| 12L EuroGEC F0.5 (precision / recall) | 0,7234 (75,9 % / 60,9 %) |
| 12L Clean Over-Edit Rate | 7,8 % |
| Explained JSON Corrected F0.5 (JSON valido) | 0,7441 (95,8 %) |
| 66-Pair EuroMT chrF++ (directo X↔Y) | 61,87 (60,71) |
| Retencion general (40 preguntas) | 97,5 % |
| Parametros entrenables / tamano | 45.430.784 (86,65 MB) |

Comparacion interna del autor frente a LoRA uniforme (P1, 50,87M): +2,13 en F0.5 GEC (0,7021 → 0,7234) y +1,85 en F0.5 JSON explicado (0,7256 → 0,7441), con un 11 % menos de parametros y un 11 % mas de velocidad.

## Requisitos de hardware

- El adaptador pesa 86,65 MB; el requisito real lo marca el modelo base Qwen4-35B-A3B (35B totales, 3B activos), cuyo peso en VRAM depende de la cuantizacion y no se detalla en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita; por el tamano del modelo base se requeririan aceleradores de gama alta (A100/H100) o cuantizacion agresiva en consumer GPU.
- Compatibilidad en consumer GPU: no confirmada; depende de la cuantizacion del modelo base.
- Despliegue: PEFT (`PeftModel.from_pretrained`, `merge_and_unload()`), con `transformers >= 5.26.0` y `peft >= 0.15.0`; se menciona un script `surgical_nvfp4_merge.py` para fusion en NVFP4.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Qwen4-35B-A3B-AsymPeak-rsLoRA | 45,4M adaptador sobre 35B MoE | no disponible | GEC + traduccion 12 idiomas | apache-2.0 |
| Qwen4-35B-A3B (base) | 35B MoE (3B activos) | no disponible | Modelo general | no disponible |
| LoRA uniforme P1 (referencia del autor) | 50,87M adaptador | no disponible | GEC + traduccion | no disponible |

No se dispone de comparaciones con otros modelos GEC o de traduccion de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`).
- El adaptador solo cubre 12 idiomas europeos; fuera de ellos el rendimiento no esta garantizado.
- Requiere versiones minimas especificas (`transformers >= 5.26.0`, `peft >= 0.15.0`); versiones anteriores pueden fallar al cargar `rank_pattern` y `modules_to_save`.
- Depende totalmente del modelo base Qwen4-35B-A3B; no funciona de forma autonoma.
- Riesgo de alucinacion y sesgos: no documentado en la informacion disponible.
- El over-edit rate del 7,8 % implica que en texto ya correcto puede introducir cambios no deseados.
- Uso comercial permitido por licencia apache-2.0, pero conviene revisar la licencia del modelo base.
- No hay datos sobre contexto maximo, cuantizaciones soportadas ni rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-AsymPeak-rsLoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Space interactivo: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Dataset GEC: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset MT: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L

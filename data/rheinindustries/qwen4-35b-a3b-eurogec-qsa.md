# RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA

## Resumen

Qwen4-35B-A3B-EuroGEC-QSA es un adaptador LoRA de correccion gramatical (GEC, por sus siglas en ingles) multilingue construido por RheinIndustries sobre el modelo base Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts con 35.000 millones de parametros totales y 3.000 millones activos por token. El adaptador anade capacidades especializadas de correccion gramatical de edicion minima en 12 idiomas europeos (checo, aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano), ademas de generar explicaciones gramaticales estructuradas en JSON en el idioma nativo del texto corregido.

La relevancia de este adaptador reside en su eficiencia extrema: con solo 3,87 millones de parametros entrenables (el 0,011% del modelo base) y un peso de 7,38 MB, logra mejorar el F0.5 de correccion gramatical de 0,4276 a 0,6975 en el benchmark EuroGEC-Real-12L, al tiempo que reduce la tasa de sobreedicion (over-edit) del 37,2% al 8,9%. El entrenamiento se realizo integramente en BF16 sobre 32.000 ejemplos balanceados de 12 idiomas, y el adaptador se puede servir dinamicamente en vLLM o SGLang sin duplicar los pesos del modelo base.

La propuesta encaja en escenarios de produccion multi-inquilino donde se necesita un corrector gramatical ligero, preciso y con explicaciones pedagogicas, manteniendo intactas las capacidades generales del modelo base (la retencion en tareas de matematicas, logica y codigo sube del 72,5% al 97,5% tras el ajuste).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen4-35B-A3B (transformer MoE hibrido con capas de atencion QSA y capas Linear Gated DeltaNet) |
| Parametros totales | 3.870.720 parametros entrenables en el adaptador (0,011% del modelo base); el modelo base Qwen4-35B-A3B tiene 35.000 millones |
| Parametros activos | 3.000 millones en el modelo base (MoE); el adaptador activa 3,87 millones |
| Longitud de contexto | no disponible (heredada del modelo base Qwen4-35B-A3B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors BF16; el modelo base admite las cuantizaciones habituales de Qwen4-35B-A3B) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA, 7,38 MB) |

## Arquitectura y entrenamiento

El adaptador se aplica exclusivamente sobre las 10 capas de atencion QSA completas del modelo base (capas L3, 7, 11, 15, 19, 23, 27, 31, 35 y 39), modificando las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj` e `index_qk_proj` con LoRA de rango 16 y alpha 32. Las 30 capas Linear Gated DeltaNet, las 40 MLP del componente MoE y toda la tabla N-gram PLE de 20.500 millones de parametros en la capa 1 permanecen congeladas al 100%. Esta colocacion quirurgica se deriva de un estudio empirico propio de RheinIndustries sobre reactividad N-gram PLE y ubicacion de componentes en Qwen4-35B-A3B.

El entrenamiento se realizo en BF16 puro durante 1.000 pasos con batch de 32, sobre 32.000 ejemplos balanceados de 12 idiomas procedentes exclusivamente del split `train` publico de RheinIndustries/EuroGEC-Real-12L v4.5. La composicion del dataset es 70% GEC plano de edicion minima y 30% JSON explicado en idioma nativo. El adaptador no incluye `modules_to_save`, por lo que se carga directamente con `PeftModel.from_pretrained` o se sirve dinamicamente en vLLM/SGLang con `--lora-modules` sin duplicar pesos base. La verificacion de ida y vuelta bit-equivalente se realizo con `peft>=0.15`.

## Capacidades

- Correccion gramatical de edicion minima (minimal-edit GEC) en 12 idiomas europeos, con especial enfasis en evitar sobreediciones en texto ya correcto.
- Generacion de explicaciones gramaticales estructuradas en JSON y en el idioma nativo del texto corregido, con validacion de esquema.
- Traduccion multilingue entre los 12 idiomas soportados (evaluada en 66 pares directos e ingles como pivote).
- Razonamiento general, matematicas, logica y generacion de codigo Python/SQL preservados del modelo base (retencion del 97,5% en el conjunto de evaluacion del autor).
- Soporte de tool calling y function calling heredado del modelo base Qwen4-35B-A3B (no documentado especificamente en la model card del adaptador).
- Capacidades de agente y razonamiento multi-paso heredadas del modelo base.
- Modo de pensamiento desactivable (`enable_thinking=False`) para inferencia greedy en produccion.
- Capacidad multilingue limitada a los 12 idiomas europeos listados; no se documentan otros idiomas.

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador aplica ediciones minimas sobre textos en checo, aleman, griego, ingles, espanol, frances, italiano, neerlandes, polaco, portugues, sueco y ucraniano, con una tasa de sobreedicion del 8,9% que lo hace apto para revision automatica de articulos y documentacion sin reescrituras no deseadas.
- Asistente pedagogico de idiomas: genera explicaciones gramaticales en JSON valido (91,7% de validez) en el idioma nativo del estudiante, lo que permite integrarlo en plataformas de aprendizaje que renderizan la explicacion y la correccion por separado.
- Servicio multi-inquilino de GEC con LoRA dinamica: al pesar solo 7,38 MB y no duplicar pesos base, se puede cargar en vLLM o SGLang con `--lora-modules` para atender a multiples clientes o idiomas con un unico despliegue del modelo base.
- Preprocesado de corpus para pipelines de NLP: limpieza y normalizacion gramatical de textos europeos antes de tareas de traduccion automatica, indexacion o analisis, aprovechando la mejora de chrF++ en traduccion (61,14 frente a 60,76 del base).
- Traduccion asistida entre lenguas europeas: el adaptador mantiene y en algunos pares mejora la calidad de traduccion del modelo base (por ejemplo, +2,13 chrF++ en griego y +1,70 en sueco como destino), util para herramientas de traduccion interna en organizaciones multilingues.
- Moderacion y control de calidad de contenido generado: la baja tasa de sobreedicion y la retencion del 97,5% en tareas generales permiten usar el adaptador como capa de revision final sobre textos generados por otros sistemas, sin degradar el contenido factual.
- Localizacion de software y documentacion tecnica: aplicacion de correcciones minimas y explicaciones nativas sobre cadenas de interfaz y manuales en los 12 idiomas, con integracion en pipelines de CI/CD mediante la API de transformers o servidores de inferencia compatibles con PEFT.

## Benchmarks y rendimiento

Resultados publicados por el autor, evaluados con decodificacion greedy (`enable_thinking=False`):

| Modelo | Tamano adaptador | EuroGEC 12L F0.5 (OE) | JSON explicado valido · F0.5 (OE) | EuroMT 66 pares chrF++ (X↔Y / EN↔X) | Retencion |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base congelado) | — | 0,4276 (37,2%) | 73,3% · 0,4910 (22,2%) | 60,76 (59,85 / 65,49) | 72,5% |
| Qwen4-35B-A3B-EuroGEC-QSA (P0) | 7,38 MB | 0,6975 (8,9%) | 91,7% · 0,7382 (2,8%) | 61,14 (60,04 / 66,88) | 97,5% |
| Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE (P1) | 97,02 MB | 0,7201 (7,2%) | 93,3% · 0,6977 (5,6%) | 62,50 (61,22 / 69,21) | 95,0% |
| Qwen4-35B-A3B-EuroPolyglot-LoRA (P2) | 41,19 MB | 0,7224 (6,7%) | 95,0% · 0,7106 (5,6%) | 62,27 (61,21 / 67,85) | 95,0% |

Desglose por idioma (GEC F0.5 y traduccion hacia el idioma, modelo ajustado frente a base):

| Idioma | GEC base F0.5 (OE) | GEC ajustado F0.5 (OE) | Delta GEC F0.5 | MT base chrF++ | MT ajustado chrF++ |
|---|---:|---:|---:|---:|---:|
| cs | 0,6144 (26,7%) | 0,8056 (13,3%) | +0,1912 | 58,47 | 56,28 (-2,19) |
| de | 0,4234 (13,3%) | 0,6122 (6,7%) | +0,1888 | 61,87 | 61,81 (-0,06) |
| el | 0,3307 (60,0%) | 0,6202 (13,3%) | +0,2895 | 52,08 | 54,21 (+2,13) |
| en | 0,5381 (20,0%) | 0,6757 (6,7%) | +0,1376 | 64,74 | 66,17 (+1,43) |
| es | 0,4375 (60,0%) | 0,7812 (6,7%) | +0,3437 | 66,64 | 68,14 (+1,50) |
| fr | 0,3975 (26,7%) | 0,8015 (6,7%) | +0,4040 | 67,55 | 66,05 (-1,50) |
| it | 0,5000 (26,7%) | 0,8735 (0,0%) | +0,3735 | 65,40 | 65,77 (+0,37) |
| nl | 0,3716 (40,0%) | 0,5952 (0,0%) | +0,2236 | 53,87 | 54,51 (+0,64) |
| pl | 0,4502 (40,0%) | 0,6504 (6,7%) | +0,2002 | 55,40 | 56,01 (+0,61) |
| pt | 0,3795 (46,7%) | 0,7328 (6,7%) | +0,3533 | 62,48 | 62,14 (-0,34) |
| sv | 0,4381 (26,7%) | 0,6818 (13,3%) | +0,2437 | 59,11 | 60,81 (+1,70) |
| uk | 0,2381 (60,0%) | 0,3883 (26,7%) | +0,1502 | 60,74 | 61,40 (+0,66) |

## Requisitos de hardware

- El adaptador en si ocupa 7,38 MB, pero requiere cargar el modelo base Qwen4-35B-A3B completo en memoria.
- El modelo base se entrena y evalua en BF16 puro; el autor menciona un backbone de texto en GPU de 70,08 GB mas una tabla N-gram PLE de 20.500 millones de parametros residente en CPU.
- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del backbone en BF16 (70,08 GB) se requiere al menos una GPU de 80 GB (A100 80GB, H100 80GB) o varias GPU para el modelo completo.
- GPU recomendadas: A100 80GB, H100 80GB u otras GPU de datacenter con memoria suficiente; no se documenta despliegue en GPU de consumo.
- No hay datos publicados sobre si cabe en GPU de consumo (RTX 4090, 24 GB) con cuantizacion; el modelo base de 35.000 millones de parametros no cabe en BF16 en 24 GB.
- Opciones de despliegue: `transformers` con `Qwen4MoeForConditionalGeneration` y `peft>=0.15`, vLLM y SGLang con `--lora-modules` para servir el adaptador dinamicamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

Comparativa con los otros adaptadores de la misma familia publicados por el autor:

| Modelo | Tamano adaptador | EuroGEC 12L F0.5 (OE) | JSON valido · F0.5 (OE) | EuroMT chrF++ | Retencion | Licencia |
|---|---:|---:|---:|---:|---:|---|
| Qwen4-35B-A3B-EuroGEC-QSA | 7,38 MB | 0,6975 (8,9%) | 91,7% · 0,7382 (2,8%) | 61,14 | 97,5% | apache-2.0 |
| Qwen4-35B-A3B-EuroPolyglot-QSA-Shared-PLE | 97,02 MB | 0,7201 (7,2%) | 93,3% · 0,6977 (5,6%) | 62,50 | 95,0% | no disponible |
| Qwen4-35B-A3B-EuroPolyglot-LoRA | 41,19 MB | 0,7224 (6,7%) | 95,0% · 0,7106 (5,6%) | 62,27 | 95,0% | no disponible |

No se dispone de comparacion con adaptadores GEC de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador solo cubre 12 idiomas europeos; no se documenta soporte para otras lenguas.
- El rendimiento en ucraniano es notablemente inferior al resto (F0.5 de 0,3883 y sobreedicion del 26,7%), por lo que no es recomendable como corrector principal en ese idioma sin revision humana.
- La traduccion hacia checo y frances empeora ligeramente respecto al modelo base (-2,19 y -1,50 chrF++ respectivamente), por lo que el adaptador no es neutro para todas las direcciones de traduccion.
- Aunque la tasa de sobreedicion es baja (8,9% global, 2,8% en JSON explicado), sigue existiendo riesgo de modificar texto ya correcto; en produccion conviene validar con un umbral o revision humana en dominios sensibles.
- Riesgo de alucinacion inherente al modelo base Qwen4-35B-A3B, no eliminado por el adaptador; las explicaciones gramaticales generadas deben validarse contra el esquema JSON.
- La licencia del adaptador es apache-2.0, pero el uso comercial queda condicionado por la licencia del modelo base Qwen4-35B-A3B, que debe verificarse por separado.
- El adaptador requiere versiones recientes de `transformers` con soporte para `Qwen4MoeForConditionalGeneration` y `peft>=0.15`; versiones anteriores pueden no cargar los pesos correctamente.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion independiente de los resultados publicados por el autor.
- El modelo se entreno exclusivamente sobre el dataset EuroGEC-Real-12L v4.5; el rendimiento fuera de esa distribucion (dominios muy tecnicos, jerga, texto informal) no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de entrenamiento: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Perfil del autor (estudio N-gram PLE y otros adaptadores): https://huggingface.co/RheinIndustries
- Repositorio de transformers: https://github.com/huggingface/transformers
- Libreria PEFT: https://github.com/huggingface/peft

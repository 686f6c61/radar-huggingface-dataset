# RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA

## Resumen

Qwen4-35B-A3B-EuroGEC-QSA es un adaptador LoRA publicado por Rhein Industries sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de 35.000 millones de parametros con 3.000 millones activos por token. El adaptador esta especializado en correccion gramatical (GEC) y traduccion entre las doce lenguas europeas mas habladas, con un enfoque quirurgico de edicion minima: en lugar de reescribir el texto, aplica el menor numero de cambios posible para corregirlo.

La innovacion principal reside en su estrategia de colocacion de parametros. El adaptador entrena exclusivamente las diez capas de atencion QSA (Qwen Sparse Attention) del modelo base, concretamente las proyecciones q_proj, k_proj, v_proj, o_proj e index_qk_proj, con un rango LoRA de 16 y alpha de 32. Esto supone solo 3,87 millones de parametros entrenables, un 0,011% del total del modelo base. Las treinta capas Linear Gated DeltaNet, las cuarenta MLPs del MoE y la tabla N-gram PLE de 20.500 millones de parametros permanecen completamente congeladas.

El resultado es un adaptador de 7,38 MB que mejora drasticamente la correccion gramatical respecto al modelo base (F0.5 de 0,6975 frente a 0,4276) manteniendo una tasa de sobre-edicion muy baja (8,9% frente a 37,2% del base) y preservando el 97,5% de las capacidades generales del modelo. Es relevante ahora porque demuestra que es posible obtener ganancias sustanciales en tareas especializadas con adaptadores minusculos, lo que abarata enormemente el despliegue multi-tenant y el serving dinamico en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer MoE hibrido con atencion QSA y capas Linear Gated DeltaNet |
| Parametros totales | 4.198.400 (adaptador); modelo base Qwen4-35B-A3B: 35.000 millones |
| Parametros activos | 3.000 millones en el modelo base (MoE); 3.870.720 entrenables en el adaptador |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (entrenamiento); GGUF; NVFP4 (version twin publicada) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk (12 lenguas europeas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF; MLX |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen4-35B-A3B, un modelo MoE que combina capas de atencion QSA con capas Linear Gated DeltaNet y una tabla N-gram PLE (Parametric Language Embedding) de 20.500 millones de parametros residente en CPU. El LoRA se inserta unicamente en las diez capas de atencion completa (L3, L7, L11, L15, L19, L23, L27, L31, L35, L39), con rango r=16 y alpha=32, sobre las proyecciones q_proj, k_proj, v_proj, o_proj e index_qk_proj. No se modifican ni las capas DeltaNet, ni las MLPs del MoE, ni la tabla N-gram.

El entrenamiento se realizo en BF16 puro sobre 32.000 ejemplos balanceados de doce lenguas (1.000 pasos con batch de 32), extraidos exclusivamente del split publico de entrenamiento del dataset RheinIndustries/EuroGEC-Real-12L v4.5. La composicion del dataset es un 70% de GEC plano con edicion minima y un 30% de JSON explicado en lengua nativa. No se menciona el uso de RLHF ni DPO. El adaptador resultante pesa 7,38 MB y se verifico una ida y vuelta bit-equivalente con peft>=0.15. Al ser un LoRA puro (modules_to_save: null), puede cargarse con PeftModel.from_pretrained o servirse dinamicamente con vLLM o SGLang mediante --lora-modules sin duplicar los pesos base.

## Capacidades

- Correccion gramatical multilingue (GEC) en doce lenguas europeas con estrategia de edicion minima.
- Generacion de explicaciones gramaticales estructuradas en JSON en la lengua nativa del texto corregido.
- Traduccion directa entre 66 pares de lenguas (132 direcciones), incluyendo pares sin ingles como intermediario.
- Modo de correccion explicada: devuelve el texto corregido junto con justificacion en JSON valido.
- Serving dinamico multi-tenant como adaptador LoRA en vLLM y SGLang.
- Compatibilidad con llama.cpp, MLX y Apple Silicon para despliegue en local.
- Capacidades generales heredadas del modelo base (razonamiento, matematicas, codigo), con una retencion medida del 97,5% en tareas de retencion general.
- Soporte de decodificacion greedy con enable_thinking=False para evaluacion determinista.

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador aplica ediciones minimas sobre textos en cualquiera de las doce lenguas, lo que reduce la friccion de revision y evita reescrituras innecesarias gracias a su tasa de sobre-edicion del 8,9%.
- Herramienta de aprendizaje de idiomas: el modo de JSON explicado devuelve la correccion junto con una justificacion en la lengua nativa del estudiante, adecuado para integrarse en apps de aprendizaje con feedback pedagogico.
- Traduccion directa entre lenguas europeas sin pivotar por ingles: los 66 pares cubiertos permiten traducir directamente entre, por ejemplo, checo y griego, con un chrF++ de 60,53 en pares no ingleses.
- Serving multi-tenant en vLLM o SGLang: al ser un LoRA de 7,38 MB, se pueden cargar decenas de adaptadores especializados sobre el mismo modelo base sin duplicar pesos, lo que abarata el despliegue de variantes por cliente o por dominio.
- Preprocesado en pipelines de datos multilingues: normalizacion gramatical de corpus europeos antes de indexacion o entrenamiento, con bajo riesgo de alterar el contenido original.
- Despliegue en Apple Silicon: los formatos MLX y GGUF permiten ejecutar el modelo base cuantizado en equipos con memoria unificada, con el adaptador cargado encima para tareas de GEC y traduccion en local.
- Moderacion y limpieza de contenido generado por usuarios: correccion automatica de textos enviados en foros o formularios en doce lenguas, manteniendo el estilo original del autor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre los splits publicos de test. Evaluacion con decodificacion greedy y enable_thinking=False.

| Modelo | Tamano adaptador | EuroGEC 12L F0.5 (OE) | JSON explicado valido · F0.5 (OE) | EuroMT 66 pares chrF++ (X↔Y / EN↔X) | Retencion |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base congelado) | — | 0,4276 (37,2%) | 73,3% · 0,4910 (22,2%) | 60,76 (59,85 / 65,49) | 72,5% |
| Qwen4-35B-A3B-EuroGEC-QSA (P0) | 7,38 MB | 0,6975 (8,9%) | 91,7% · 0,7382 (2,8%) | 61,14 (60,04 / 66,88) | 97,5% |
| EuroPolyglot-QSA-Shared-PLE (P1) | 97,02 MB | 0,7201 (7,2%) | 93,3% · 0,6977 (5,6%) | 62,50 (61,22 / 69,21) | 95,0% |
| EuroPolyglot-LoRA (P2) | 41,19 MB | 0,7224 (6,7%) | 95,0% · 0,7106 (5,6%) | 62,27 (61,21 / 67,85) | 95,0% |

Desglose por lengua del adaptador frente al base (GEC F0.5 y MT hacia la lengua):

| Lengua | GEC F0.5 base (OE) | GEC F0.5 ajustado (OE) | Delta GEC | MT base chrF++ | MT ajustado chrF++ |
|---|---:|---:|---:|---:|---:|
| cs | 0,6144 (26,7%) | 0,8056 (13,3%) | +0,1912 | 58,47 | 56,28 (-2,19) |
| de | 0,4234 (13,3%) | 0,6122 (6,7%) | +0,1888 | 61,87 | 61,81 (-0,06) |
| el | 0,3307 (60,0%) | 0,6202 (13,3%) | +0,2895 | 52,08 | 54,21 (+2,13) |
| en | 0,5381 (20,0%) | 0,6757 (6,7%) | +0,1376 | 64,74 | 66,17 (+1,43) |
| es | 0,4375 (60,0%) | 0,7812 (6,7%) | +0,3437 | 66,64 | 68,14 (+1,50) |
| fr | 0,3975 (26,7%) | 0,8015 (6,7%) | +0,4040 | 67,55 | 66,05 (-1,50) |
| it | 0,5000 (26,7%) | 0,8735 (0,0%) | +0,3735 | 65,40 | no disponible |

Los datos de la model card para it y las lenguas restantes (nl, pl, pt, sv, uk) estan truncados en la informacion disponible. Los resultados de la tabla de benchmarks oficiales (model-index) difieren ligeramente de los de la model card: Edit F0.5 de 0,7192, tasa de sobre-edicion en limpio de 0,0556 y F0.5 de JSON corregido de 0,7429; y en traduccion, chrF++ de 61,69 en 66 pares y 60,53 en pares directos no ingleses.

## Requisitos de hardware

- El adaptador en si ocupa 7,38 MB, pero requiere cargar el modelo base Qwen4-35B-A3B completo (35.000 millones de parametros, 3.000 millones activos).
- Para el modelo base en BF16 se necesita aproximadamente 70 GB de VRAM solo para el backbone de texto, mas 20,5 GB de tabla N-gram PLE residente en CPU.
- GPU recomendadas para BF16: A100 80 GB, H100 80 GB, o configuraciones multi-GPU.
- Existe una version NVFP4 pre-servida (Qwen4-35B-A3B-EuroGEC-QSA-NVFP4) pensada para RTX 5090 en configuracion twin, con 303-309 tok/s con MTP3 y cero error de cuantizacion declarado.
- En consumer GPU, la viabilidad depende de la cuantizacion GGUF del modelo base; el adaptador en si no anade requisitos significativos.
- Opciones de despliegue: vLLM y SGLang con --lora-modules para serving dinamico multi-tenant; llama.cpp y MLX para Apple Silicon; PeftModel.from_pretrained para carga directa.
- Throughput declarado para la version NVFP4: 303-309 tok/s en RTX 5090 twin. No se dispone de datos de latencia para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros adaptador | Enfoque | GEC F0.5 | MT chrF++ | Licencia |
|---|---:|---|---:|---:|---|
| EuroGEC-QSA (este) | 7,38 MB | LoRA solo en capas QSA | 0,6975 | 61,14 | Apache 2.0 |
| EuroPolyglot-QSA-Shared-PLE | 97,02 MB | LoRA QSA + PLE compartida | 0,7201 | 62,50 | Apache 2.0 |
| EuroPolyglot-LoRA | 41,19 MB | LoRA completo | 0,7224 | 62,27 | Apache 2.0 |

Los tres adaptadores pertenecen al mismo autor y comparten modelo base, por lo que la comparativa es directa. EuroGEC-QSA sacrifica entre 2 y 3 puntos de F0.5 en GEC y aproximadamente 1,4 puntos de chrF++ en traduccion frente a las variantes mas grandes, a cambio de un adaptador 5 a 13 veces mas pequeno y una retencion general superior (97,5% frente a 95,0%). No se dispone de comparativas con adaptadores GEC de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados de forma independiente.
- El adaptador solo cubre doce lenguas europeas; no soporta otras lenguas fuera de ese conjunto.
- La traduccion hacia checo y frances empeora ligeramente respecto al modelo base (-2,19 y -1,50 chrF++ respectivamente), lo que sugiere un cierto olvido catastrofico en esas direcciones.
- La especializacion en edicion minima puede ser una limitacion en textos que requieran reescritura profunda o reestructuracion, no solo correccion superficial.
- Al ser un LoRA sobre un MoE de 35.000 millones, el coste real de despliegue lo determina el modelo base, no el adaptador.
- No se han publicado datos sobre sesgos, alucinacion ni comportamiento en dominios especializados (legal, medico, tecnico).
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen4-35B-A3B debe verificarse por separado en cuanto a sus propios terminos.
- La informacion de la model card esta truncada en el desglose por lengua para varias lenguas (it, nl, pl, pt, sv, uk), por lo que no se puede evaluar el rendimiento completo por idioma.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA
- Version NVFP4 para RTX 5090: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroGEC-QSA-NVFP4
- Repositorio del estudio: https://github.com/Rhein-Industries/qwen4-ngram-placement-study
- Space del estudio: https://huggingface.co/spaces/RheinIndustries/qwen4-ngram-placement-study
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset de GEC: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset de traduccion: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Perfil del autor: https://huggingface.co/RheinIndustries

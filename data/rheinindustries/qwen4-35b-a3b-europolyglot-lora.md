# RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA

## Resumen

RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer MoE de la familia Qwen4. Lo desarrolla Rhein Industries y esta especializado en dos tareas concretas para 12 idiomas europeos: correccion gramatical (GEC, grammar error correction) con salida JSON explicada y traduccion directa en 66 pares de idiomas (132 direcciones). El adaptador ocupa 41,19 MB con 21,60 millones de parametros entrenables y se distribuye bajo licencia Apache 2.0.

La relevancia del modelo radica en su enfoque de "drop-in": al ser un LoRA puro sin `modules_to_save`, puede cargarse con `PeftModel.from_pretrained` o servirse dinamicamente en vLLM o SGLang mediante `--lora-modules` sin duplicar los pesos del modelo base. Esto permite desplegar correccion gramatical y traduccion multilingue sobre una infraestructura ya existente de Qwen4-35B-A3B sin coste adicional de memoria mas alla del propio adaptador.

El entrenamiento se realizo en BF16 puro sobre 38.400 ejemplos balanceados de dos datasets publicos del propio autor (EuroGEC-Real-12L v4.5 y EuroMT-Clean-12L v3.0), con una estrategia de learning rates diferenciados calibrada a partir de un estudio empirico de reactividad de componentes del modelo base. Los resultados reportados muestran mejoras sustanciales en F0.5 de GEC (de 0,4276 a 0,7224) y una retencion general del 95% respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen4-35B-A3B, transformer MoE con atencion QSA y capas Linear Gated DeltaNet |
| Parametros totales | 21.596.160 parametros entrenables (adaptador); modelo base Qwen4-35B-A3B con 35B totales segun nomenclatura |
| Parametros activos | No disponible de forma explicita para el adaptador; el modelo base es MoE con 32,2B de expertos enrutados y 20,5B de tabla N-gram PLE |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrena y distribuye en BF16; la cuantizacion depende del modelo base) |
| Idiomas soportados | cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA, compatible con `peft>=0.15`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estandar con rango `r=16` y `alpha=32`, sin `modules_to_save`, aplicado sobre el modelo base Qwen4-35B-A3B. El modelo base combina atencion QSA (10 capas), un experto compartido always-on (40 capas) y capas Linear Gated DeltaNet (30 capas), ademas de una tabla N-gram PLE de 20,5B parametros residente en CPU y 32,2B parametros de expertos enrutados. Durante el entrenamiento del adaptador, tanto la tabla N-gram PLE como los expertos enrutados permanecen completamente congelados.

El entrenamiento se realizo en BF16 puro durante 1.200 pasos con batch de 32, totalizando 38.400 ejemplos balanceados. Se emplearon learning rates diferenciados calibrados a partir de un estudio de reactividad de componentes: `lr=1.5e-4` para la atencion QSA completa y el experto compartido always-on, y `lr=5e-5` (3 veces menor) para las capas Linear Gated DeltaNet, con el objetivo de evitar el sobre-suavizado del estado recurrente y preservar la precision de copia. Los datos provienen exclusivamente de los splits `train` publicos de EuroGEC-Real-12L v4.5 (13.600 ejemplos planos + 4.800 JSON explicados) y EuroMT-Clean-12L v3.0 (20.000 ejemplos cubriendo los 66 pares y 132 direcciones).

## Capacidades

- Correccion gramatical (GEC) en 12 idiomas europeos con salida de texto corregido.
- Correccion gramatical con salida JSON explicada (formato estructurado con justificacion de errores).
- Traduccion directa en 66 pares de idiomas (132 direcciones), incluyendo pares no ingleses `X↔Y` y pares `en↔X`.
- Generacion de texto general heredada del modelo base Qwen4-35B-A3B.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues limitadas a los 12 idiomas declarados (cs, de, el, en, es, fr, it, nl, pl, pt, sv, uk).
- Modo thinking: la evaluacion se realiza con `enable_thinking=False`; no se detalla el comportamiento con thinking activado.
- Capacidad de vision o audio: no disponible.

## Casos de uso

- Correccion gramatical en produccion editorial: el adaptador corrige texto en 12 idiomas europeos con un F0.5 de 0,7224 y una tasa de sobre-edicion del 6,7%, adecuado para pipelines de revision automatizada de contenidos antes de publicacion.
- Traduccion directa entre lenguas europeas sin pivotar por ingles: cubre los 66 pares (132 direcciones) con un chrF++ medio de 62,27, util para localizacion de productos en mercados de la UE donde el par origen-destino no incluye el ingles.
- Generacion de datos de entrenamiento corregidos: la salida JSON explicada (95,0% de validez) permite producir pares (texto erroneo, texto corregido, justificacion) para aumentar datasets de GEC en idiomas con pocos recursos como el griego o el ucraniano.
- Servicio multi-tenant con vLLM o SGLang: al ser un LoRA puro, se puede cargar dinamicamente con `--lora-modules` junto al modelo base y enrutar peticiones de GEC o traduccion sin duplicar los 35B parametros del backbone.
- Asistente de escritura para hablantes no nativos: integrado en editores de texto o correctores, ofrece correccion con explicacion en checo, polaco, sueco o neerlandes, idiomas donde el modelo base rinde peor (F0.5 base entre 0,37 y 0,45).
- Preprocesado de corpus multilingues: normalizacion gramatical y traduccion de documentos en 12 idiomas antes de indexarlos en sistemas RAG o motores de busqueda, aprovechando la retencion del 95% de capacidades generales del modelo base.
- Moderacion y limpieza de contenido generado por usuarios: correccion automatica de textos enviados en foros o formularios en varios idiomas europeos con una sola instancia del modelo base y el adaptador.

## Benchmarks y rendimiento

Resultados publicos reportados por el autor, con decodificacion greedy (`enable_thinking=False`):

| Modelo | Tamano adaptador | EuroGEC 12L F0.5 (OE) | JSON valido · F0.5 (OE) | EuroMT 66 pares chrF++ (X↔Y / EN↔X) | Retencion |
|---|---:|---:|---:|---:|---:|
| Qwen/Qwen4-35B-A3B (base congelado) | — | 0,4276 (37,2%) | 73,3% · 0,4910 (22,2%) | 60,76 (59,85 / 65,49) | 72,5% |
| EuroGEC-QSA (P0) | 7,38 MB | 0,6975 (8,9%) | 91,7% · 0,7382 (2,8%) | 61,14 (60,04 / 66,88) | 97,5% |
| EuroPolyglot-QSA-Shared-PLE (P1) | 97,02 MB | 0,7201 (7,2%) | 93,3% · 0,6977 (5,6%) | 62,50 (61,22 / 69,21) | 95,0% |
| **EuroPolyglot-LoRA (P2)** | 41,19 MB | **0,7224** (6,7%) | **95,0%** · 0,7106 (5,6%) | 62,27 (61,21 / 67,85) | 95,0% |

Desglose por idioma (GEC F0.5 base vs ajustado, y MT `→Lang` chrF++):

| Idioma | GEC F0.5 base (OE) | GEC F0.5 ajustado (OE) | Delta GEC | MT base chrF++ | MT ajustado chrF++ |
|---|---:|---:|---:|---:|---:|
| cs | 0,6144 (26,7%) | 0,8152 (6,7%) | +0,2008 | 58,47 | 56,57 |
| de | 0,4234 (13,3%) | 0,6250 (6,7%) | +0,2016 | 61,87 | 62,41 |
| el | 0,3307 (60,0%) | 0,6015 (13,3%) | +0,2708 | 52,08 | 55,10 |
| en | 0,5381 (20,0%) | 0,7391 (0,0%) | +0,2010 | 64,74 | 66,00 |
| es | 0,4375 (60,0%) | 0,6944 (26,7%) | +0,2569 | 66,64 | 68,22 |
| fr | 0,3975 (26,7%) | 0,8537 (0,0%) | +0,4562 | 67,55 | 66,83 |
| it | 0,5000 (26,7%) | 0,8824 (0,0%) | +0,3824 | 65,40 | 67,69 |
| nl | 0,3716 (40,0%) | 0,5729 (0,0%) | +0,2013 | 53,87 | 53,93 |
| pl | 0,4502 (40,0%) | 0,7143 (6,7%) | +0,2641 | 55,40 | 56,29 |
| pt | 0,3795 (46,7%) | 0,8654 (0,0%) | +0,4859 | 62,48 | 64,54 |
| sv | 0,4381 (26,7%) | 0,7273 (6,7%) | +0,2892 | 59,11 | 64,35 |
| uk | 0,2381 (60,0%) | 0,4598 (13,3%) | +0,2217 | 60,74 | 65,31 |

No se han publicado resultados de MMLU, HumanEval ni GSM8K en la informacion disponible; la retencion general se midio con 40 items de matematicas, logica, codigo Python/SQL y recall factual.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador anade solo 41,19 MB, pero requiere cargar el modelo base Qwen4-35B-A3B completo en BF16 (70,08 GB de backbone de texto segun el autor) mas la tabla N-gram PLE de 20,5B parametros residente en CPU.
- GPU recomendadas: no disponible de forma explicita; por el tamano del backbone en BF16 se necesita un nodo multi-GPU (A100 80GB, H100 80GB) o configuracion equivalente.
- Cabe en GPU consumer: no disponible; el backbone en BF16 (70 GB) excede la VRAM de cualquier GPU consumer actual.
- Opciones de despliegue: `transformers` + `peft` (`PeftModel.from_pretrained`), vLLM y SGLang con `--lora-modules` para carga dinamica sin duplicar pesos. Requiere `transformers` con soporte de `Qwen4MoeForConditionalGeneration` (`pip install git+https://github.com/huggingface/transformers.git peft tiktoken xgrammar`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros adaptador | Contexto | GEC 12L F0.5 | JSON valido | MT 66 pares chrF++ | Licencia |
|---|---:|---|---:|---:|---:|---|
| EuroPolyglot-LoRA (este) | 41,19 MB | no disponible | 0,7224 | 95,0% | 62,27 | Apache 2.0 |
| EuroPolyglot-QSA-Shared-PLE (P1) | 97,02 MB | no disponible | 0,7201 | 93,3% | 62,50 | Apache 2.0 |
| EuroGEC-QSA (P0) | 7,38 MB | no disponible | 0,6975 | 91,7% | 61,14 | Apache 2.0 |
| Qwen4-35B-A3B (base) | — | no disponible | 0,4276 | 73,3% | 60,76 | Apache 2.0 |

No se dispone de datos en la informacion proporcionada para comparar con adaptadores LoRA de GEC o traduccion de otros autores.

## Limitaciones y advertencias

- El adaptador esta especializado en GEC y traduccion para 12 idiomas europeos; fuera de ese ambito, su comportamiento depende del modelo base y puede degradarse.
- La tasa de sobre-edicion en GEC varia por idioma: 26,7% en espanol y 13,3% en griego y ucraniano, frente a 0% en frances, ingles, italiano, neerlandes y portugues. En produccion conviene umbralizar por idioma.
- El rendimiento en ucraniano (F0.5 0,4598) y neerlandes (0,5729) es notablemente inferior al de frances (0,8537) o italiano (0,8824).
- La traduccion hacia checo empeora ligeramente respecto al base (-1,90 chrF++) y hacia frances (-0,72); no todas las direcciones mejoran.
- La retencion general es del 95%, no del 100%: puede haber regresion en tareas de matematicas, logica o codigo respecto al modelo base.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como adaptador sobre un modelo generativo, persiste el riesgo inherente.
- La tabla N-gram PLE de 20,5B parametros reside en CPU, lo que condiciona el despliegue y puede afectar la latencia.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B y de los datasets de entrenamiento (EuroGEC-Real-12L, EuroMT-Clean-12L) antes de desplegar en produccion.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/RheinIndustries/Qwen4-35B-A3B-EuroPolyglot-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset EuroGEC-Real-12L: https://huggingface.co/datasets/RheinIndustries/EuroGEC-Real-12L
- Dataset EuroMT-Clean-12L: https://huggingface.co/datasets/RheinIndustries/EuroMT-Clean-12L
- Perfil del autor (estudio N-gram PLE & Component-Placement Reactivity): https://huggingface.co/RheinIndustries
- Repositorio de transformers con soporte Qwen4 MoE: https://github.com/huggingface/transformers
- Libreria PEFT: https://github.com/huggingface/peft

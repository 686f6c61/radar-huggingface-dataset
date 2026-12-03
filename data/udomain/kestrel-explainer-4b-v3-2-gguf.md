# udomain/kestrel-explainer-4b-v3.2-gguf

## Resumen

Kestrel-Explainer-4B v3.2 es un modelo especializado en analisis de cumplimiento normativo de la legislacion de proteccion de datos de Hong Kong (PDPO, Personal Data Privacy Ordinance, Cap. 486). Lo desarrolla el colectivo udomain y se construye como un ajuste fino del modelo base Qwen/Qwen3-4B, cuantizado a 8 bits en formato GGUF. Su funcion es actuar como analista automatico de privacidad: recibe un texto libre (memorandos, politicas, descripciones de incidentes) y devuelve un JSON estructurado que identifica categorias de datos personales, posibles violaciones de la PDPO y citas normativas validas.

La version v3.2 en Q8_0 es una revision de la familia anterior (v3.1 en Q5_K_M) que corrige problemas de fuga de entidades y de errores de consentimiento detectados en la evaluacion interna. Segun la model card, restaura los tres "hard blockers" (fuga de spans dorados, tasa de mitos y validez de esquema) y alcanza una paridad EN/ZH del 98,69% sobre 229 tripletas. El modelo esta pensado para entornos de cumplimiento reales, con despliegue en Ollama o llama.cpp y un consumo de VRAM en torno a 5,8 GiB, lo que lo hace viable en GPU de consumo como la RTX 3070.

Con 4.022 millones de parametros, contexto declarado de 8192 tokens en la configuracion de despliegue recomendada y licencia Apache 2.0, el modelo se posiciona como una herramienta vertical y ligera para equipos legales, de privacidad o de ingenieria que necesiten automatizar la clasificacion de datos personales y la deteccion de incumplimientos bajo la normativa hongkonesa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-4B), cuantizado GGUF Q8_0 |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (parametro `num_ctx` recomendado en el Modelfile) |
| Tipos de cuantizacion | Q8_0 (8,5011 BPW); el modelo base tambien se distribuye en BF16 |
| Idiomas soportados | en, zh (incluye zh-Hant y zh-Hans) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`kestrel-explainer-4b-v3.2-Q8_0.gguf`); el repo BF16 usa safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3-4B, un transformer decoder-only de la familia Qwen3. La model card no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron fases de RLHF o DPO. La informacion disponible se centra en el proceso de cuantizacion y en los ajustes de inferencia mas que en el pipeline de entrenamiento. Se sabe que la version v3.2 se distribuye tanto en BF16 (repo `udomain/kestrel-explainer-4b-v3.2`, 7,5 GB) como en GGUF Q8_0 (este repo, 4,0 GB), y que la decision de pasar de Q5_K_M a Q8_0 respondio a la necesidad de eliminar una fuga de entidad (`gold_span_leak=1`) y reducir los errores de consentimiento (`consent_errors=8`) observados en la evaluacion bloqueada `eval_v2.1/locked` con N=944.

La innovacion tecnica principal no esta en la arquitectura sino en el envoltorio de inferencia: el Modelfile incluido aplica cinco correcciones de runtime sobre v3.1, entre ellas una plantilla ChatML no-thinking con prefill `\n\n` para evitar que el modelo derive a modo razonamiento, temperatura 0, `repeat_penalty 1.05` con `repeat_last_n 256`, `num_predict 768` para limitar bucles de repeticion y stops explicitos (`<|im_end|>`, `<|endoftext|>`) que evitan llaves de cierre sobrantes tras el JSON. En llama.cpp se recomienda `--jinja --reasoning off --reasoning-budget 0`.

## Capacidades

- Generacion de texto estructurado en JSON para clasificacion de datos personales y deteccion de violaciones de la PDPO (Cap. 486).
- Identificacion de categorias de datos personales (DPP) y de multiples DPP en un mismo texto, con macro-F1 de 0,9789 en el conjunto interno.
- Emision de veredictos de violacion (`if_violate`) con precision del 91,84% y 92,37% en los dos arneses de evaluacion.
- Citas normativas validas con secciones concretas (por ejemplo, `s.64(3A)`, `DPP3(1)`), con una tasa de citas invalidas del 1,1% (11/1000) en el benchmark externo.
- Soporte bilingue ingles y chino, incluyendo chino tradicional de Hong Kong (zh-Hant-HK) y chino simplificado, con paridad de tripletas del 98,69%.
- Manejo de contexto largo (pruebas L4 a 2k, 4k y 6k tokens en posiciones inicio, medio y fin) con paridad del 100%.
- Robustez ante parafrasis (parity 100% en el conjunto de prueba).
- Modo no-thinking forzado mediante plantilla y parametros de runtime; no se documenta soporte de tool calling ni de function calling.
- No se documentan capacidades de vision, audio ni agentes multi-paso.

## Casos de uso

- Revision de memorandos de incidentes: el modelo recibe un texto que describe una brecha de datos (por ejemplo, exposicion de un HKID y una contrasena) y devuelve un JSON con las categorias de datos afectadas, las secciones de la PDPO potencialmente infringidas y el veredicto de violacion. Es adecuado por su entrenamiento especifico en el dominio y su formato de salida estricto.
- Clasificacion de politicas de privacidad: permite procesar documentos de politica interna y etiquetar que DPP cubre cada clausula, con una precision primaria del 98,09% en el conjunto bloqueado.
- Triaje automatizado en flujos de cumplimiento: integrado en un pipeline que recibe tickets o correos de empleados y los clasifica segun riesgo de privacidad antes de la revision humana, reduciendo el volumen de casos que llegan al equipo legal.
- Auditoria de contratos y acuerdos de tratamiento de datos: el modelo puede extraer las categorias de datos personales mencionadas y verificar si las clausulas citan correctamente las secciones aplicables de la PDPO.
- Soporte a la gestion de consentimiento: aunque la version v3.2 corrige errores de consentimiento respecto a v3.1, el modelo puede usarse para detectar menciones de consentimiento en textos y senalar posibles inconsistencias, siempre con revision humana.
- Despliegue en entornos con GPU de consumo: al caber en 8 GB de VRAM (RTX 3070 o superior) con Ollama o llama.cpp y sin offload a CPU, es viable en estaciones de trabajo de equipos legales o de desarrollo sin infraestructura dedicada.
- Generacion de explicaciones multi-DPP: el modelo produce explicaciones que cubren varias DPP en un mismo JSON, util para informes internos de cumplimiento que requieran justificar cada hallazgo con la seccion normativa correspondiente.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `eval_v2.1/locked` (N=944, arneses `kestrel` y `v4_legacy`):

| Metrica | kestrel | v4_legacy |
|---|---|---|
| Hard blockers (fuga de span dorado, tasa de mitos, esquema) | 3/3 PASSED | 3/3 PASSED |
| Precision primaria DPP (`label`) | 98,09% (926/944) | 95,87% (905/944) |
| Precision de veredicto (`if_violate`) | 91,84% (867/944) | 92,37% (872/944) |
| Macro-F1 multi-DPP explicito (P7) | 0,9789 | no disponible |
| Paridad de tripletas EN/ZH-Hant/ZH-Hans | 98,69% (226/229) | no disponible |
| Contexto largo L4 (2k/4k/6k) | 100,0% | no disponible |
| Paridad ante parafrasis | 100,0% | no disponible |
| Smoke test CPU `llama-server` (JSON estricto EN/ZH-Hant/ZH-Hans) | 3/3 | no disponible |

Benchmark externo de 1.000 casos (500 EN + 500 ZH-Hant-HK, fp=0.0), comparado con v3.1 en Ollama Q5_K_M:

| Metrica | v3.2 Q8_0 | v3.1 Q5_K_M |
|---|---|---|
| Prosa DPP4 + credencial en `Confirmed` | 986/1000 | 949/1000 |
| Solo DPP4 en `Confirmed` | 846/1000 | 545/1000 |
| Cobertura completa de 6 DPP | 928/1000 | 860/1000 |
| Solapamiento entre niveles | 98/1000 | 283/1000 |
| `s.64(3A)` injertado en `DPP3(1)` | 17/1000 | 52/1000 |
| Citas invalidas | 11/1000 | 32/1000 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,8 GiB en total (4,0 GiB de pesos Q8_0 + 1,13 GiB de cache KV FP16 a 8k + 0,65 GiB de runtime CUDA), sin offload a CPU.
- GPU recomendadas: RTX 3070 (8 GB) como minimo practico segun la model card; GPUs con 8 GB o mas de VRAM en general.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con la configuracion indicada.
- Opciones de despliegue: Ollama (recomendado, con Modelfile incluido) y llama.cpp (`llama-server` con `-ngl 99 -c 8192 --jinja --reasoning off --reasoning-budget 0`). No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Kestrel-Explainer-4B v3.2 (Q8_0) | 4,02B | 8192 | Cumplimiento PDPO Hong Kong | Apache 2.0 | GGUF, safetensors |
| Kestrel-Explainer-4B v3.1 (Q5_K_M) | 4,02B (base) | no disponible | Cumplimiento PDPO Hong Kong | Apache 2.0 | GGUF |
| Qwen3-4B (base) | 4,02B | no disponible en la informacion | Modelo generalista | Apache 2.0 | safetensors, GGUF |

La comparativa con modelos genericos de proposito general no es directa: Kestrel esta especializado en un dominio normativo concreto y sus benchmarks miden tareas de clasificacion de DPP y deteccion de violaciones, no capacidades generales. Frente a su predecesor v3.1, la version v3.2 en Q8_0 mejora en cobertura de DPP4 (846 vs 545 casos), reduce citas invalidas (11 vs 32) y elimina la fuga de entidades. No se dispone de datos de benchmarks frente a otros modelos especializados en cumplimiento.

## Limitaciones y advertencias

- Dominio muy restringido: el modelo esta entrenado para la PDPO de Hong Kong (Cap. 486) y no es adecuado para otras jurisdicciones sin un ajuste adicional.
- Idiomas limitados a ingles y chino (incluyendo zh-Hant y zh-Hans); no se documenta soporte de castellano ni de otras lenguas.
- Riesgo de alucinacion normativa: aunque la tasa de citas invalidas es baja (1,1% en el benchmark externo), el modelo puede generar referencias a secciones inexistentes o mal aplicadas; requiere validacion humana en produccion.
- Precision de veredicto del 91,84%–92,37%: aproximadamente 1 de cada 12 veredictos puede ser incorrecto, lo que desaconseja su uso como unica fuente de decision en materia legal.
- El modelo base Qwen3 puede arrastrar sesgos de su corpus de entrenamiento; no se documenta una evaluacion de sesgos especifica para esta version.
- Requiere forzar el modo no-thinking mediante plantilla y parametros de runtime; un uso incorrecto puede degradar la calidad del JSON o provocar derivas a razonamiento.
- El contexto practico esta limitado a 8192 tokens en la configuracion recomendada; textos mas largos requieren troceado.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad legal del uso en cumplimiento normativo recae en el integrador.

## Enlaces

- Repositorio Hugging Face (GGUF Q8_0): https://huggingface.co/udomain/kestrel-explainer-4b-v3.2-gguf
- Repositorio Hugging Face (BF16): https://huggingface.co/udomain/kestrel-explainer-4b-v3.2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Modelfile incluido en el repo: https://huggingface.co/udomain/kestrel-explainer-4b-v3.2-gguf/blob/main/Modelfile

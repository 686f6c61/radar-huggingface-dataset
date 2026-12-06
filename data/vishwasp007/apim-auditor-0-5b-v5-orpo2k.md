# vishwasp007/apim-auditor-0.5b-v5-orpo2k

## Resumen

`apim-auditor-0.5b-v5-orpo2k` es un modelo de lenguaje pequeno (SLM) de 0,5 mil millones de parametros, desarrollado por el usuario vishwasp007, especializado en la auditoria de seguridad de especificaciones OpenAPI 3.x y politicas XML de Azure API Management (APIM). El modelo detecta vulnerabilidades semanticas segun el OWASP API Security Top 10 y emite acciones de remediacion estructuradas. Se construye como un fine-tuning de `Qwen/Qwen2.5-Coder-0.5B-Instruct` mediante LoRA y ORPO, y se distribuye tanto en formato GGUF cuantizado como en adaptador LoRA sin fusionar.

El modelo esta disenado para inferencia en CPU, sin GPU, y su artefacto principal es un GGUF `Q5_K_M` de aproximadamente 395 MiB calibrado con `llama-imatrix` sobre el dominio de la tarea. Esto lo hace relevante para pipelines de CI/CD donde se necesita validar politicas de API de forma automatizada, con bajo coste computacional y sin dependencia de infraestructura de aceleracion. Su tamano reducido y su especializacion lo diferencian de los modelos generalistas de mayor tamano, que segun la model card obtienen peores resultados en esta tarea concreta.

La relevancia actual del modelo radica en su enfoque neuro-simbolico: se integra en el harness `apim-slm-auditor` con decodificacion restringida por esquema JSON (GBNF), lo que garantiza salidas estructuradas y validas. El modelo declara resultados de benchmark sobre un suite empresarial retenido de 30 operaciones y una arena de evaluacion ciega con juez LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder), fine-tuning LoRA en capas 12..23 |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de despliegue con `llama-server`; entrenamiento con `MAX_SEQ_LEN=1024` |
| Tipos de cuantizacion | GGUF `Q5_K_M` con `llama-imatrix`; adaptador LoRA en safetensors (sin fusionar) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador LoRA), GGUF (`Q5_K_M`, ~395 MiB) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-Coder-0.5B-Instruct`, un transformer decoder-only de 0,5 mil millones de parametros. El fine-tuning se realiza con LoRA "quirurgico" aplicado solo a las capas superiores `12..23`, con `r=12` y `lora_alpha=24`. El entrenamiento usa ORPO (Odds Ratio Preference Optimization) con `MAX_SEQ_LEN=1024` y sin truncacion, sobre un corpus sintetico sin fuga de datos: se verifica programaticamente que no hay rutas ni operationIds solapados con las 46 operaciones del benchmark retenido.

Entre las innovaciones tecnicas destacan el uso de codigos de enumeracion OWASP GBNF de 9 caracteres y longitud uniforme, la fusion WiSE-FT con `alpha=0.95` y una cuantizacion `Q5_K_M` calibrada con `llama-imatrix` sobre el dominio de la tarea. El adaptador LoRA se distribuye sin fusionar, lo que permite reutilizarlo o combinarlo con el modelo base.

## Capacidades

- Auditoria de especificaciones OpenAPI 3.x y politicas XML de Azure API Management.
- Deteccion de vulnerabilidades semanticas segun OWASP API Security Top 10.
- Emision de acciones de remediacion estructuradas en JSON y XML validos.
- Decodificacion restringida por esquema JSON (GBNF) para salidas deterministas.
- Inferencia en CPU sin GPU.
- Generacion de texto conversacional (pipeline `text-generation`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Validacion en CI/CD de politicas APIM: el modelo se ejecuta sobre el XML de politicas en cada pull request y emite un JSON con hallazgos y remediaciones, gracias a su tamano de 395 MiB y su inferencia en CPU.
- Revision de especificaciones OpenAPI antes de publicar una API: se analiza el documento y se detectan patrones como falta de autenticacion, exposicion excesiva de datos o rate limiting ausente.
- Auditoria de seguridad de bajo coste en entornos sin GPU: al ejecutarse en un Intel x64 con 8 GB de RAM, encaja en runners de CI estandar.
- Clasificacion de hallazgos OWASP: el modelo asigna codigos de enumeracion de 9 caracteres que facilitan el post-procesado y la integracion con sistemas de ticketing.
- Pre-filtrado antes de revision humana: reduce el volumen de politicas que un auditor humano debe revisar, priorizando las operaciones con hallazgos.
- Integracion en el harness `apim-slm-auditor`: el modelo se usa como componente de generacion dentro de un pipeline neuro-simbolico con decodificacion GBNF.
- Generacion de informes de remediacion estructurados: las salidas JSON/XML validas se pueden insertar directamente en herramientas de gestion.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el suite empresarial retenido de 30 operaciones (6 dominios), en CPU Intel x64 con 8 GB de RAM:

| Modelo | Tamano | OWASP recall (42) | SLM semantic recall (17) | FP en 10 ops endurecidas | JSON / XML validos | Latencia media/op |
|---|---:|---:|---:|---:|---:|---:|
| `0.5B-v5-orpo2k` (`imatrix Q5_K_M`) | 395 MiB | 92,9% (39/42) | 94,1% (16/17) | 0,0% (0/10) | 100% / 100% | 8,86 s |
| `Qwen2.5-Coder-1.5B-Instruct` (zero-shot) | 1.065 MiB | 88,1% (37/42) | 76,5% (13/17) | 0,0% (0/10) | 100% / 100% | 23,4 s |
| `Qwen2.5-Coder-0.5B-Instruct` (zero-shot) | 469 MiB | 78,6% (33/42) | 35,3% (6/17) | 0,0% (0/10) | 100% / 100% | 8,2 s |

Arena ciega con juez LLM (Google `Gemma-2-2B-it`) sobre 20 operaciones vulnerables, comparando `0.5B-v5-orpo2k` frente a `Qwen1.5B` zero-shot: el modelo gana 14/20 (70,0%, media 7,20/10) frente a 5/20 (25,0%, media 5,85/10) y 1 empate (5,0%), sin sesgo de posicion (8 victorias como ALPHA, 6 como BETA).

## Requisitos de hardware

- VRAM estimada: 0 GB (inferencia en CPU); el GGUF `Q5_K_M` ocupa ~395 MiB en disco y en RAM.
- GPU recomendadas: no requeridas; el modelo esta disenado para CPU.
- Cabe en cualquier equipo consumer: probado en Intel x64 con 8 GB de RAM.
- Opciones de despliegue: `llama.cpp`/`llama-server` (ejemplo con `-c 4096`), y el adaptador LoRA con PEFT sobre el modelo base.
- Latencia: 8,86 s por operacion en el benchmark CPU indicado; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OWASP recall | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `apim-auditor-0.5b-v5-orpo2k` | 494 M | 4096 (despliegue) | 92,9% (39/42) | apache-2.0 | Hugging Face (GGUF + LoRA) |
| `Qwen2.5-Coder-0.5B-Instruct` | 0,5 B | no disponible | 78,6% (33/42) | apache-2.0 | Hugging Face |
| `Qwen2.5-Coder-1.5B-Instruct` | 1,5 B | no disponible | 88,1% (37/42) | apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Modelo especializado: fuera del dominio de auditoria APIM/OpenAPI su rendimiento no esta evaluado y probablemente sea limitado.
- Solo soporta ingles; no se documenta soporte multilingue.
- Contexto de entrenamiento de 1024 tokens; documentos OpenAPI o XML mas largos pueden requerir troceado.
- Riesgo de alucinacion en la descripcion de vulnerabilidades; la model card mitiga esto con decodificacion GBNF y `temperature=0.0`, pero no elimina el riesgo.
- Los resultados de benchmark son declarados por el autor y no han sido replicados de forma independiente.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validacion por la comunidad.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Qwen2.5-Coder-0.5B-Instruct`.
- No se documentan sesgos especificos; al entrenarse sobre corpus sintetico, puede no cubrir patrones reales no representados.

## Enlaces

- Hugging Face: https://huggingface.co/vishwasp007/apim-auditor-0.5b-v5-orpo2k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.

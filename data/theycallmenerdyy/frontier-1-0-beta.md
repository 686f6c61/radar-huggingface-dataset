# theycallmenerdyy/Frontier-1.0-Beta

## Resumen

TopLeft-1.0-Preview (publicado en el Hub bajo el identificador `theycallmenerdyy/Frontier-1.0-Beta`) es un sistema de tipo Mixture of Models (MoM) empaquetado en un unico checkpoint de safetensors de 585,3 GB. Lo desarrolla el usuario `theycallmenerdyy` y propone una arquitectura de orquestacion en cinco componentes: un router INT8 de 150 millones de parametros, dos modelos pequenos en BF16 (LiquidAI d1-2B y LFM3-1.7B), un modelo de trabajo en FP8 (Qwen4-35B-A3B-FP8) y un modelo de fondo en FP8/MXFP4 (DeepSeek-V4.1-Flash-1214) que se sirve por streaming desde SSD.

El problema que aborda es el enrutado por coste y complejidad: en lugar de ejecutar siempre el modelo mayor, un router decide el tier adecuado, si hace falta invocar una herramienta y si conviene lanzar verificacion asincrona en segundo plano. La relevancia actual es experimental: se trata de un preview con codigo remoto personalizado, muy pocas descargas (277) y sin benchmarks publicados, pero ilustra un patron de diseno creciente (orquestacion de modelos heterogeneos con presupuestos de razonamiento dinamicos) que interesa a quien disena stacks de inferencia con restricciones de coste y latencia.

El checkpoint completo declara 545.547.368.699 parametros segun los metadatos del Hub y se distribuye bajo licencia Apache 2.0. La longitud de contexto y los idiomas soportados no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Models (MoM) con router INT8 ONNX y cuatro tiers de generacion (BF16, FP8, FP8/MXFP4) |
| Parametros totales | 545.547.368.699 (metadatos del Hub) |
| Parametros activos | no disponible (no es un MoE clasico; el enrutado es por tier completo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (router), BF16 (sys0, sys1), FP8 (sys2), FP8/MXFP4 nativo (sys3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors fragmentado (`model-00001-of-000NN.safetensors` + `model.safetensors.index.json`); tokenizers empaquetados como blobs uint8; encoder ONNX en blob uint8 |

Componentes declarados en la model card:

| Componente | Modelo | Precision | Rol |
|---|---|---|---|
| `router` | `vllm-sr/vela3.1-pico-150m` | INT8 ONNX | Tier, necesidad de herramienta, necesidad de verificacion en segundo plano |
| `sys0` | `LiquidAI/d1-2B` | BF16 | Seleccion de herramienta, extraccion estructurada de parametros, precognicion multimodal/stream |
| `sys1` | `LiquidAI/LFM3-1.7B` | BF16 | Chat rapido, formateo, respuestas simples |
| `sys2` | `Qwen/Qwen4-35B-A3B-FP8` | FP8 | Trabajo en primer plano: codigo, razonamiento, ejecucion multi-paso |
| `sys3` | `deepseek-ai/DeepSeek-V4.1-Flash-1214` | FP8/MXFP4 nativo | Reflexion, planificacion y critica asincronas (streaming desde SSD) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer unico sino un orquestador que envuelve varios modelos preentrenados de terceros. El router (`vela3.1-pico-150m`, 150 M de parametros, INT8 ONNX) procesa cada peticion una sola vez y emite tres decisiones: tier de destino (`p_sys2`, `p_async`), necesidad de herramienta (`p_tool`) y necesidad de verificacion en segundo plano. La politica de enrutado combina `p_complex = max(p_sys2, p_async)`; las peticiones con `0,25 <= p_complex <= 0,65` se escalan a `sys0` para una segunda opinion, igual que las peticiones con `p_complex >= 0,15` que mencionan preocupaciones de arquitectura o auditoria, y los prompts que encajan con un esquema de herramienta cuando `p_tool <= 0,12`. Cuando `sys0` selecciona una herramienta, tambien decide si el resultado se formatea con `sys1` o se razona con `sys2`.

El sistema usa presupuestos de razonamiento diferenciados: `sys3` se ejecuta en un hilo de fondo con el presupuesto maximo y su reflexion se inyecta en el turno siguiente, mientras que `sys2` emplea razonamiento dinamico y elige el presupuesto por peticion. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO: el autor no publica esos detalles y el modelo se apoya en los pesos preentrenados de los componentes de terceros. La innovacion tecnica destacable es el empaquetado: los tensores se nombran `<tier>.model.<weight>`, los shards se ordenan `router`, `sys0`, `sys1`, `sys2` y `sys3` al final para permitir `mmap` en streaming desde NVMe, y `sys3` queda aislado con prefijo `sys3.` para poder sustituirlo por otra cuantizacion sin tocar el resto del stack. La carga es perezosa: cada tier se instancia en el primer uso, y si un tier no puede instanciarse (por ejemplo, `sys2` requiere una version de `transformers` mas nueva que `d1`), el wrapper avisa y cae a `sys1`.

## Capacidades

- Generacion de texto con enrutado por complejidad entre cuatro tiers de distinta capacidad y coste.
- Razonamiento dinamico en `sys2` (presupuesto de pensamiento elegido por peticion) y reflexion asincrona con presupuesto maximo en `sys3`.
- Tool calling y function calling: el router decide si hace falta herramienta y `sys0` selecciona la herramienta y extrae parametros estructurados.
- Soporte de agentes y razonamiento multi-paso mediante `sys2` y la inyeccion de reflexiones de `sys3` en el turno siguiente.
- Capacidades multimodales y de precognicion de stream atribuidas a `sys0` (LiquidAI d1-2B) en la model card.
- Formateo y respuestas rapidas de baja latencia con `sys1`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de verificacion en segundo plano solicitado por el router.

## Casos de uso

- Atencion al cliente automatizada: el router envia consultas simples a `sys1` (1,7 B, BF16) para respuestas de baja latencia y escala a `sys2` solo las conversaciones complejas, reduciendo el coste medio por turno en un stack multi-turno.
- Enrutado de peticiones con herramientas: en un asistente con API de calendario o base de datos, el router decide si hace falta invocar herramienta y `sys0` selecciona cual y extrae los parametros estructurados, con `sys1` formateando el resultado cuando es simple.
- Revision de codigo y auditoria de politicas: las peticiones que mencionan arquitectura o auditoria se escalan a `sys0` y `sys2`, y `sys3` aporta una critica asincrona que se inyecta en el turno siguiente, util para pipelines de revision de pull requests.
- Agentes de ejecucion multi-paso: `sys2` (Qwen4-35B-A3B-FP8) actua como caballo de batalla en primer plano para codigo y razonamiento, con presupuesto de pensamiento dinamico segun la tarea.
- Planificacion y reflexion en segundo plano: `sys3` (DeepSeek-V4.1-Flash-1214) se usa para generar planes y criticas con presupuesto maximo mientras el usuario sigue interactuando, gracias al streaming desde SSD.
- Despliegue con restricciones de disco: en maquinas sin espacio NVMe para `sys3`, se carga el resto con `load_sys3=False` y los shards exclusivos de `sys3` no se descargan, manteniendo el stack operativo con `router`, `sys0`, `sys1` y `sys2`.
- Personalizacion de cuantizacion: un equipo puede sustituir solo `sys3` por otra cuantizacion de DeepSeek-V4.1-Flash-1214 usando `pack_mom.py --tiers sys3 --merge-index`, sin tocar el resto del stack.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo incluye una tabla de estado de verificacion en una H100, un proceso y un prompt, con las filas de indice fragmentado y tokenizers, router vela INT8 y politica de enrutado marcadas como funcionales; no hay cifras de MMLU, HumanEval, GSM8K ni de latencia o throughput.

## Requisitos de hardware

- El checkpoint completo ocupa 585,3 GB en disco, por lo que `sys3` requiere espacio NVMe para streaming con `mmap`; sin ese espacio, usar `load_sys3=False`.
- `sys3` (DeepSeek-V4.1-Flash-1214 en FP8/MXFP4) es el componente dominante en memoria y se sirve por streaming desde SSD, no residente en VRAM.
- `sys2` (Qwen4-35B-A3B-FP8, 35 B totales con 3 B activos) es el tier de primer plano mas exigente; en FP8 requiere del orden de decenas de GB de VRAM, aunque no se publican cifras exactas.
- `sys0` (2 B, BF16) y `sys1` (1,7 B, BF16) caben en GPU de consumo; el router (150 M, INT8 ONNX) es despreciable en memoria.
- La unica verificacion publicada se hizo en una H100, un proceso y un prompt.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama o TGI; la carga se hace con `transformers` y `trust_remote_code=True`, y la generacion con `generate()` o `route_and_generate()`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay modelos comparables documentados en la informacion proporcionada. El sistema no es un modelo unico sino un orquestador de modelos de terceros, por lo que la comparacion natural seria contra cada componente por separado (LiquidAI d1-2B, LFM3-1.7B, Qwen4-35B-A3B-FP8, DeepSeek-V4.1-Flash-1214) o contra otros sistemas de enrutado, y no se dispone de datos de rendimiento para ninguno de esos ejes.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TopLeft-1.0-Preview | 545,5 B totales (5 componentes) | no disponible | Apache 2.0 | Hub, 277 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un preview experimental: la model card solo verifica el funcionamiento en una H100, un proceso y un prompt, y la tabla de estado queda truncada en la seccion de politica de enrutado.
- Requiere `trust_remote_code=True` y codigo remoto alojado en el propio repositorio (`auto_map` en `config.json`), lo que implica ejecutar codigo de terceros no auditado.
- El checkpoint completo son 585,3 GB, lo que descarta su uso en entornos sin almacenamiento NVMe amplio salvo que se use `load_sys3=False`.
- `forward()` no tiene ruta fusionada de logits: el modelo es un orquestador y debe usarse `generate()` o `route_and_generate()`.
- Dependencias fragiles entre tiers: si `sys2` necesita una version de `transformers` mas nueva que `d1`, el wrapper avisa y cae a `sys1`, degradando la calidad sin error explicito.
- No hay datos de sesgos, alucinacion, idiomas soportados ni longitud de contexto; no se puede evaluar su comportamiento en produccion.
- La licencia Apache 2.0 permite uso comercial, pero los componentes de terceros pueden tener sus propias condiciones que no se detallan.
- El nombre del repositorio (`Frontier-1.0-Beta`) no coincide con el nombre del modelo en la model card (`TopLeft-1.0-Preview`), lo que puede generar confusion en la trazabilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/theycallmenerdyy/Frontier-1.0-Beta
- Repositorio citado en la model card: `theycallmenerdyy/TopLeft-1.0-Preview` (no se proporciona URL directa en la informacion disponible)
- Componentes referenciados: `vllm-sr/vela3.1-pico-150m`, `LiquidAI/d1-2B`, `LiquidAI/LFM3-1.7B`, `Qwen/Qwen4-35B-A3B-FP8`, `deepseek-ai/DeepSeek-V4.1-Flash-1214` (sin URLs proporcionadas)
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada

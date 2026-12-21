# theycallmenerdyy/TopLeft-1.0-Preview

## Resumen

TopLeft-1.0-Preview es un sistema de tipo Mixture of Models (MoM) que combina cinco componentes heterogeneos en un unico checkpoint empaquetado y distribuido en shards de safetensors. Lo desarrolla el usuario de Hugging Face `theycallmenerdyy` y se publica bajo licencia Apache 2.0. El sistema no es un modelo unico entrenado de cero, sino un orquestador que enruta cada peticion hacia una de cuatro "tiers" (sys0 a sys3) segun su complejidad, necesidad de herramientas y necesidad de verificacion en segundo plano.

El componente frontal es un router INT8 de 150 millones de parametros (`vllm-sr/vela3.1-pico-150m`) que decide el tier, si hace falta invocar una herramienta y si conviene lanzar verificacion asincrona. Detras se situan `sys0` (LiquidAI d1-2B, BF16) para seleccion de herramientas y extraccion estructurada, `sys1` (LiquidAI LFM3-1.7B, BF16) para chat rapido, `sys2` (Qwen4-35B-A3B-FP8) como caballo de batalla en primer plano y `sys3` (DeepSeek-V4.1-Flash-1214, FP8/MXFP4 nativo) para reflexion y planificacion en segundo plano con streaming desde NVMe.

El checkpoint completo suma 545.547.368.699 parametros y ocupa 585,3 GB en el repositorio. Es relevante porque propone un patron de despliegue poco comun: un solo artefacto con enrutado interno, tiers cargados de forma perezosa y un tier de fondo aislado e intercambiable por cuantizaciones de la comunidad. El proyecto esta en estado Preview y su verificacion se limita a una H100, un proceso y un prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Models (MoM) con router INT8 y cuatro tiers de generacion (transformer/MoE en los tiers subyacentes) |
| Parametros totales | 545.547.368.699 |
| Parametros activos | no disponible (depende del tier enrutado; sys2 es MoE 35B-A3B segun su nombre) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (router ONNX), BF16 (sys0, sys1), FP8 (sys2), FP8/MXFP4 nativo (sys3); tag del Hub: 8-bit |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors sharded (`model-00001-of-000NN.safetensors` + `model.safetensors.index.json`), con blobs uint8 para tokenizers y encoder ONNX |

## Arquitectura y entrenamiento

TopLeft-1.0-Preview es un orquestador de cinco componentes empaquetados en un unico checkpoint. El router (`vllm-sr/vela3.1-pico-150m`, INT8 ONNX) actua como puerta de entrada y produce tres senales: tier recomendado, probabilidad de necesitar herramienta (`p_tool`) y probabilidad de requerir verificacion en segundo plano. La politica de enrutado define `p_complex = max(p_sys2, p_async)`; las peticiones con `0.25 <= p_complex <= 0.65` se escalan a `sys0` para una segunda opinion, igual que las peticiones con `p_complex >= 0.15` que mencionan preocupaciones de arquitectura o auditoria, y los prompts que encajan con un esquema de herramienta cuando `p_tool <= 0.12`.

Los tiers se cargan de forma perezosa desde los shards empaquetados: `sys0` (d1-2B) solo cuando la politica escala, `sys1` y `sys2` para la respuesta en primer plano y `sys3` solo si `load_sys3=True`. `sys3` ejecuta en un hilo de fondo con presupuesto de razonamiento maximo y su reflexion se inyecta en el turno siguiente; `sys2` usa razonamiento dinamico y elige presupuesto por peticion. El orden de los shards es `router`, `sys0`, `sys1`, `sys2` y `sys3` al final, pensado para streaming por `mmap` desde NVMe. Los nombres de tensor siguen el patron `<tier>.model.<weight>`, con `router.encoder_blob` y `<tier>.tokenizer_blob` como blobs uint8. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO; el sistema se construye por composicion de modelos preentrenados de terceros, no por entrenamiento conjunto.

## Capacidades

- Generacion de texto enrutada por complejidad: respuestas rapidas via `sys1`, trabajo de codigo y razonamiento multi-paso via `sys2`.
- Enrutado de modelo (model routing) con probabilidades expuestas al llamador (`probs`, `tier`).
- Soporte de tool calling y function calling: el router decide si hace falta herramienta y `sys0` selecciona la herramienta y extrae parametros estructurados.
- Formateo de resultados de herramienta: `sys0` decide si el resultado lo formatea `sys1` (salida simple) o lo razona `sys2`.
- Razonamiento en segundo plano asincrono: `sys3` con presupuesto de razonamiento maximo y reflexion inyectada en el turno siguiente.
- Razonamiento dinamico en `sys2`, con presupuesto de "thinking" elegido por peticion.
- Capacidades multimodales y de precognicion de stream atribuidas a `sys0` (`LiquidAI/d1-2B`).
- Capacidades multilingues: no disponible.
- `forward()` no tiene ruta fusionada de logits; la interfaz prevista es `generate()` o `route_and_generate()`.

## Casos de uso

- Auditoria de codigo en produccion: el prompt "Audit this retry policy for a payment worker" ejemplifica el caso; el router detecta preocupaciones de arquitectura o auditoria y escala a `sys0`, que a su vez puede derivar a `sys2` para razonamiento multi-paso sobre el codigo.
- Asistentes de chat con coste controlado: las consultas simples se responden con `sys1` (LFM3-1.7B en BF16), evitando cargar el tier grande y reduciendo latencia y VRAM.
- Pipelines con herramientas y esquemas JSON: cuando el prompt encaja con un esquema de herramienta y el router da `p_tool <= 0.12`, se escala a `sys0` para seleccionar la herramienta y extraer parametros; util en integraciones con APIs internas.
- Agentes multi-paso con verificacion diferida: `sys3` ejecuta en hilo de fondo y su reflexion se inyecta en el turno siguiente, lo que encaja en flujos donde la respuesta inicial no necesita ser perfecta pero la siguiente iteracion si.
- Despliegue en maquinas con NVMe limitado: con `load_sys3=False` se omiten los shards exclusivos de `sys3`, reduciendo el espacio en disco necesario para el resto del stack.
- Sustitucion de cuantizacion por la comunidad: `sys3` esta aislado con prefijo `sys3.` y shards al final, de modo que se puede reempaquetar con `pack_mom.py --tiers sys3 --merge-index` sin tocar router, sys0, sys1 ni sys2.
- Evaluacion comparativa de politicas de enrutado: `route_and_generate()` devuelve metadatos de enrutado (`tier`, `tool_call`, `probs`), utiles para estudiar el comportamiento del router frente a distintos umbrales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada en la model card es funcional: un H100, un proceso y un prompt con `generate()`, con estado "works" para el indice sharded y los blobs de tokenizer, para el router vela INT8 y para la politica de enrutado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma agregada; el checkpoint completo pesa 585,3 GB en disco. Los tiers se cargan de forma perezosa, por lo que el pico de VRAM depende del tier activo (`sys1` BF16 de 1,7B es el mas ligero; `sys2` FP8 de 35B-A3B y `sys3` FP8/MXFP4 son los dominantes).
- GPU recomendadas: la unica verificacion publicada se hizo en una H100. No hay datos para A100, RTX 4090 u otras.
- Cabe en GPU de consumo: no disponible; el diseno con `sys3` en streaming desde NVMe sugiere que el stack completo no esta pensado para una sola GPU de consumo.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y `AutoModelForCausalLM.from_pretrained`; el router es un ONNX INT8, aunque la model card no detalla el runtime de inferencia del router. No se mencionan vLLM, llama.cpp, Ollama ni TGI para el conjunto.
- Latencia y throughput estimados: no disponible.
- Almacenamiento: se requiere espacio NVMe para los shards de `sys3` si se usa `load_sys3=True`; en caso contrario se pueden omitir los shards exclusivos de ese tier.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TopLeft-1.0-Preview | 545.547.368.699 (agregado, cinco componentes) | no disponible | Mixture of Models con router INT8 y tiers perezosos | Apache 2.0 | Hugging Face, 277 descargas, 1 like |
| Qwen4-35B-A3B-FP8 (componente sys2) | 35B totales, A3B activos | no disponible | MoE denso en FP8 | no disponible en esta ficha | Usado como tier de primer plano |
| DeepSeek-V4.1-Flash-1214 (componente sys3) | no disponible | no disponible | FP8/MXFP4 nativo, streaming desde NVMe | no disponible en esta ficha | Usado como tier de fondo |
| LiquidAI d1-2B / LFM3-1.7B (componentes sys0/sys1) | 2B y 1,7B | no disponible | Modelos pequenos en BF16 | no disponible en esta ficha | Usados como tiers ligeros |

No se dispone de datos de benchmarks ni de contexto para establecer una comparativa de rendimiento con alternativas de la misma categoria; la comparativa anterior es estructural.

## Limitaciones y advertencias

- Estado Preview: la verificacion publicada cubre un unico entorno (una H100, un proceso, un prompt); no hay evidencia de robustez en produccion.
- Requiere `trust_remote_code=True`: el codigo remoto vive en el propio repositorio (`auto_map` en `config.json`), lo que implica ejecutar codigo del autor del modelo.
- Tamano del repositorio: 585,3 GB, con necesidad de NVMe para el streaming de `sys3`; sin ese espacio hay que usar `load_sys3=False` y se pierde la reflexion en segundo plano.
- Dependencias cruzadas entre tiers: la model card advierte de que un tier puede no instanciarse si necesita una version de `transformers` distinta (por ejemplo `sys2` frente a d1); en ese caso el wrapper avisa y cae a `sys1`, degradando la calidad sin fallo explicito.
- `forward()` no tiene ruta fusionada de logits: el modelo es un orquestador y debe usarse via `generate()` o `route_and_generate()`.
- Idiomas soportados no disponibles: no se puede asumir cobertura multilingue.
- Sesgos y riesgo de alucinacion: no documentados en la informacion proporcionada; al componer modelos de terceros, los sesgos de cada tier se heredan sin analisis publicado.
- Licencia Apache 2.0 declarada en el Hub, pero las licencias de los modelos subyacentes (`Qwen4-35B-A3B-FP8`, `DeepSeek-V4.1-Flash-1214`, `LiquidAI/d1-2B`, `LiquidAI/LFM3-1.7B`, `vllm-sr/vela3.1-pico-150m`) no se detallan en la model card y deben verificarse antes de uso comercial.
- Politica de enrutado con umbrales fijos (`0.25 <= p_complex <= 0.65`, `p_complex >= 0.15`, `p_tool <= 0.12`): no hay evaluacion publicada de sensibilidad a estos umbrales.

## Enlaces

- Hugging Face: https://huggingface.co/theycallmenerdyy/TopLeft-1.0-Preview
- Componente router: `vllm-sr/vela3.1-pico-150m` (referenciado en la model card, sin URL directa)
- Componente sys0: `LiquidAI/d1-2B` (referenciado en la model card, sin URL directa)
- Componente sys1: `LiquidAI/LFM3-1.7B` (referenciado en la model card, sin URL directa)
- Componente sys2: `Qwen/Qwen4-35B-A3B-FP8` (referenciado en la model card, sin URL directa)
- Componente sys3: `deepseek-ai/DeepSeek-V4.1-Flash-1214` (referenciado en la model card, sin URL directa)
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.

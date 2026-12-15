# rui232/openskydive-omni-3b-compact-lora

## Resumen
OpenSkydive Omni-3B Compact L2 LoRA es un adaptador LoRA entrenado sobre Qwen/Qwen2.5-Omni-3B para actuar como capa de accion local de baja latencia (L2) dentro de una arquitectura de tres niveles orientada a agentes de uso de ordenador (computer-use / GUI agents). El proyecto OpenSkydive separa un gate de streaming L1, una capa L2 de accion rapida con objetivo de 500 ms y una capa L3 delegada a un modelo externo mayor.

El adaptador modifica unicamente las proyecciones de atencion y MLP del "thinker LM" del modelo base mediante LoRA (r=16, alpha=32, dropout 0.05), manteniendo congeladas las torres de audio y vision. Incorpora 29,93 millones de parametros entrenables, un 0,631% de los 4,74B parametros del thinker. Su aportacion principal es un formato de salida DSL compacto (`click 76 124 Notes app icon`, `type hello world`, `key ctrl+s`) que reduce los tokens generados aproximadamente 3x frente a JSON verboso.

Es relevante porque ejemplifica el patron de especializacion ligera mediante LoRA para agentes GUI con presupuesto de latencia estricto, aunque se trata de un artefacto de investigacion pequeno (256 registros de entrenamiento) y no de un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen2.5-Omni-3B (thinker LM transformer multimodal con torres de audio y vision) |
| Parametros totales | 4,74B en el thinker del modelo base; adaptador LoRA de 29,93M parametros entrenables (0,631%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, zh |
| Licencia | qwen-research (Qwen Research License Agreement; solo investigacion/evaluacion no comercial) |
| Formato de pesos | PEFT LoRA sobre safetensors (requiere el modelo base Qwen/Qwen2.5-Omni-3B) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre el thinker LM de Qwen2.5-Omni-3B con LoRA r=16, alpha=32 y dropout 0.05 en las proyecciones de atencion y MLP; las torres de audio y vision permanecen congeladas. El entrenamiento uso un conjunto mixto balanceado de 256 registros: 128 de escritorio virtual v2 y 128 de VideoCUA (CUA-Suite, arXiv:2603.24440), con 104 chunks de dos acciones y 165 registros temporales con `prev_image`.

Hiperparametros: 1 epoca, acumulacion de gradiente 8, learning rate 1e-4 con schedule coseno, 32 pasos de optimizador, bf16, enmascarado de perdida solo en respuesta, `--image-max-pixels 262144` y `--compact --include-chunks`. La perdida paso de 1,8541 a 0,7030 (media 0,9996) en 465,1 s sobre una NVIDIA RTX 5060 Ti de 16 GB, con pico de VRAM de 12,96 GB.

La innovacion tecnica destacable es el codec de acciones compacto (`openskydive/compact.py`), que sustituye JSON verboso por lineas de comandos DSL con linea opcional `think:`, reduciendo la longitud media de salida de 35,4 a 11,7 tokens en virtual_v2 y de 26,7 a 8,3 en VideoCUA.

## Capacidades
- Generacion de comandos de accion GUI en formato DSL compacto (click, type, key, done) con una accion por linea.
- Razonamiento de un paso con linea opcional `think:` para trazas breves.
- Procesamiento multimodal heredado del base: entrada de imagen (capturas de pantalla) y audio (rollout con audio en evaluacion), con torres congeladas.
- Soporte de contexto temporal mediante `prev_image` (registros con frame anterior).
- Chunks de dos acciones para reducir el numero de llamadas de decodificacion.
- Capacidad conversacional y de generacion de texto en ingles y chino.
- Integracion con endpoints compatibles con OpenAI mediante `CompactAdapterProvider`, con fallback automatico a L3 en timeout o error de parseo.
- No dispone de tool calling generico ni de modo de razonamiento extendido documentado.

## Casos de uso
- Agentes de escritorio virtual en bucle cerrado: el adaptador emite acciones compactas de un paso que el motor OpenSkydive parsea a JSON de accion; encaja en pipelines donde cada paso debe consumir pocos tokens de decodificacion.
- Automatizacion de flujos GUI en ServiceNow y aplicaciones de escritorio similares: entrenado con demostraciones reales de VideoCUA (cuatro aplicaciones), es adecuado para tareas repetitivas de esas apps dentro de un entorno controlado.
- Capa L2 de baja latencia en arquitecturas de tres niveles: actua como primer respondedor rapido para acciones simples y delega a L3 cuando el parser falla o se supera el presupuesto de 500 ms.
- Evaluacion de agentes computer-use en entornos simulados: sirve como baseline ligero para comparar formatos de accion (DSL compacto frente a JSON) en virtual_v2 y VideoCUA.
- Prototipado de control por voz o audio: al conservar la torre de audio del base, permite experimentar con instrucciones habladas combinadas con capturas de pantalla.
- Investigacion sobre especializacion LoRA de bajo coste: reproducible en una sola GPU consumer (RTX 5060 Ti de 16 GB) en menos de 8 minutos, util para estudiar tecnicas de compresion de salida.
- Integracion en servidores OpenAI-compatibles (vLLM, TGI) para servir el par base+adaptador con presupuesto de tokens reducido.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos reportados son internos del proyecto:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento (inicial a final) | 1,8541 a 0,7030 (media 0,9996) |
| Tokens de salida virtual_v2 (media) | 35,4 a 11,7 (reduccion ~3x) |
| Tokens de salida VideoCUA (media) | 26,7 a 8,3 (reduccion ~3x) |
| Tiempo de entrenamiento | 465,1 s en RTX 5060 Ti 16 GB |
| Pico de VRAM en entrenamiento | 12,96 GB |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el entrenamiento del adaptador consumio 12,96 GB en bf16 sobre el base de 3B, por lo que la inferencia en bf16 con imagenes de hasta 262144 pixeles requiere del orden de 10-14 GB.
- GPU recomendadas: RTX 5060 Ti 16 GB (verificada para entrenamiento); para produccion con baja latencia se mencionan vLLM, TensorRT-LLM o llama.cpp con paged attention.
- Cabe en GPU consumer de 16 GB en bf16; en cuantizacion 4/8 bits no hay datos publicados.
- Opciones de despliegue: servidor compatible con OpenAI (vLLM, TGI) cargando Qwen2.5-Omni-3B mas el adaptador PEFT; `transformers.generate` para evaluacion.
- Latencia: con `transformers.generate` sin batching, una accion compacta tarda varios segundos, dominada por prefill de tokens de vision y decodificacion; no alcanza el objetivo de 500 ms sin optimizaciones (presupuesto de imagen reducido, KV cache entre frames, paged attention, backbone hybrid-SWA/MTP).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSkydive Omni-3B Compact L2 LoRA | 29,93M adaptador sobre 4,74B thinker | no disponible | Agente GUI, salida DSL compacta | qwen-research (no comercial) | Hugging Face (0 descargas) |
| Qwen/Qwen2.5-Omni-3B (base) | 4,74B thinker + torres audio/vision | no disponible | Multimodal texto/audio/vision general | Qwen Research | Hugging Face |
| VideoCUA (CUA-Suite) | no disponible | no disponible | Demostraciones computer-use | MIT | arXiv:2603.24440 |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias
- Artefacto de investigacion pequeno: solo 256 registros de entrenamiento y el subconjunto VideoCUA cubre cuatro aplicaciones; no es un modelo de computer-use de proposito general.
- El parser compacto solo admite comandos de un paso; el razonamiento multiobjeto complejo debe delegarse a L3.
- Sin entrenamiento de seguridad: OpenSkydive aplica salvaguardas de nivel 1 y 2 fuera del modelo; no desplegar politicas crudas sin guardrails equivalentes.
- Licencia qwen-research: uso no comercial solo para investigacion y evaluacion; el uso comercial requiere licencia separada de Alibaba Cloud.
- Idiomas limitados a ingles y chino; no hay soporte documentado de castellano.
- Riesgo de alucinacion en coordenadas y comandos GUI no verificado en la informacion; el fallback a L3 mitiga parcialmente los errores de parseo.
- Latencia real muy superior al objetivo de 500 ms con `transformers.generate` sin optimizaciones de serving.
- Proyecto independiente no afiliado ni respaldado por OpenAI ni Alibaba Cloud.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario minimos.

## Enlaces
- Hugging Face: https://huggingface.co/rui232/openskydive-omni-3b-compact-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Omni-3B
- Repositorio OpenSkydive: https://github.com/wr-web/openskydive
- Documentacion de latencia y niveles: https://github.com/wr-web/openskydive/blob/main/docs/LATENCY_AND_TIERS.md
- Paper VideoCUA (CUA-Suite): arXiv:2603.24440

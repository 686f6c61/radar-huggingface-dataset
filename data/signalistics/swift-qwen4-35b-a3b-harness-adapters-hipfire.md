# Signalistics/Swift-Qwen4-35B-A3B-harness-adapters-hipfire

## Resumen

Swift-Qwen4-35B-A3B-harness-adapters-hipfire es un paquete de siete variantes cuantizadas del modelo Qwen4-35B-A3B, publicado por Signalistics para el runtime Hipfire sobre GPUs AMD RDNA (gfx1201). Cada variante fusiona el modelo base comunitario ukisai/Swift-Qwen4-35B-A3B con uno de los siete LoRA de adaptación a harness de agentes publicados por harness-hub (Oh My Pi, pi, Codex CLI, DeepSeek Harness, Hermes Agent, OpenCode y fast-agent-ptc), y posteriormente se cuantiza con el esquema MQ4-XTS-RTN-SYM de Hipfire.

El interés de esta ficha es doble. Por un lado, ofrece una via de despliegue de un modelo MoE de gran tamano (35B totales, 3B activos) en hardware AMD consumer y profesional mediante el stack Hipfire, con decodificacion especulativa DFlash2 y sidecar de vision en F16. Por otro, ejemplifica un patron de publicacion de "adaptadores de harness": en lugar de un unico modelo afinado, se distribuyen siete troncales que comparten el 99,8 % de los pesos y solo difieren en las proyecciones de atencion completa, lo que abarata la descarga gracias a la deduplicacion de Xet.

La relevancia practica esta en que cada troncal esta optimizado para el protocolo de un agente concreto (formato de tool calling, convenciones de razonamiento, esquemas de turnos), de modo que el integrador puede elegir el binario que mejor encaje con su orquestador sin reentrenar. La licencia es Apache 2.0 y el repositorio ocupa 297,9 GB, aunque la descarga efectiva de una sola variante es mucho menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion completa y atencion lineal GDN; cabezas MTP y PLE integradas; sidecar de vision |
| Parametros totales | 35B (aproximado por el nombre; no confirmado en la model card) |
| Parametros activos | 3B (aproximado por el nombre; no confirmado en la model card) |
| Longitud de contexto | 196.608 tokens (`max_seq` configurado en `config/models.toml`) |
| Tipos de cuantizacion | MQ4-XTS-RTN-SYM (expertos enrutados simetricos RTN), Q8F16 en atencion/GDN/embeddings, MQ6G256V2 en `lm_head`, Q8 en los 128 shards PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Hipfire `.hfq` (troncal, DFlash2 draft y sidecar de vision) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con dos mecanismos de atencion combinados: atencion completa en 40 proyecciones `self_attn.{q,k,v,o}_proj` y atencion lineal GDN (probablemente una variante de attention lineal con compuertas) en el resto de la red. Incorpora ademas un cabezal MTP (multi-token prediction) nativo y shards PLE (probablemente positional/language embeddings o un mecanismo equivalente) embebidos. La model card no detalla el numero de tokens de entrenamiento ni la composicion del dataset del modelo base original.

Sobre esa base, ukisai/Swift-Qwen4-35B-A3B aplica un ajuste fino que modifica el delta de atencion (el "Swift attention delta"). Los siete LoRA de harness-hub (r=32, alpha=64, escala 2.0) se entrenaron por separado para cada harness de agentes y modifican exclusivamente las mismas 40 proyecciones de atencion completa. La model card reporta que el coseno entre el delta de Swift y cada LoRA es practicamente nulo (|cos| ≤ 0,0007 de media), lo que permite fusionarlos sin interferencia apreciable: los expertos enrutados, expertos compartidos, tensores de vision, tensores MTP y shards PLE permanecen intactos. El cambio medio de pesos por adaptador oscila entre el 0,066 % (pi) y el 0,138 % (Codex).

La cuantizacion se realizo con warpfront/hipfire (rama `beta` en el commit `2e6d171c`). Cada troncal pesa exactamente 42.370.588.696 B (39,46 GiB) y contiene 1.133 entradas. Se incluye un draft especulativo DFlash2 de 396.882.944 B y un sidecar de vision F16 de 899.288.000 B con 333 tensores `model.visual.*`. La model card no documenta si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento: la configuracion de Hipfire incluye overrides de reasoning y las etiquetas think del modelo base.
- Codigo y agentes de programacion: cada troncal esta adaptado al protocolo de un harness concreto (Oh My Pi, pi, Codex CLI, DeepSeek Harness, Hermes Agent, OpenCode, fast-agent-ptc).
- Tool calling y function calling: los adaptadores de harness estan disenados para los esquemas de herramientas de cada orquestador.
- Razonamiento multi-paso y agentes: soportado por el bucle de harness y por el cabezal MTP para decodificacion especulativa.
- Vision: sidecar F16 con 333 tensores visuales, con parches opcionales para vision multi-imagen combinada con herramientas OpenAI.
- Multilingue: no disponible en la informacion proporcionada.
- Decodificacion especulativa DFlash2: draft compartido entre las siete troncales.

## Casos de uso

- Agente de codificacion en Codex CLI: descargar `swift-qwen4-35b-a3b-codex.mq4-xts-rtn-sym` y apuntar Codex CLI al endpoint local servido por Hipfire; el LoRA de Codex ajusta el formato de tool calling y el estilo de razonamiento al esperado por el harness, reduciendo errores de parseo.
- Agente autonomo en OpenCode: usar el troncal `opencode` para tareas de edicion multi-archivo con contexto de hasta 196.608 tokens, suficiente para incluir arboles de proyecto grandes sin truncar.
- Orquestacion en Hermes Agent: el troncal `hermes` encaja con el esquema de herramientas y el estilo de turnos de Hermes, util para pipelines de investigacion y navegacion web asistida.
- Desarrollo con Oh My Pi: el troncal `omp` esta pensado para el harness homonimo, adecuado para flujos de refactorizacion y generacion de tests en un unico bucle de agente.
- Evaluacion de agentes con fast-agent-ptc: el troncal `fast-agent-ptc` permite reproducir el protocolo de prompt-to-code de fast-agent en local, util para benchmarking interno de harnesses.
- Atencion al cliente con contexto largo: el modelo base y el troncal `pi` pueden gestionar conversaciones multi-turno con historiales extensos y llamadas a herramientas de consulta de pedidos, gracias a la ventana de 196.608 tokens.
- Vision asistida en pipelines de documentos: el sidecar F16 permite procesar imagenes (capturas, diagramas) junto con herramientas OpenAI, util para extraccion de datos de formularios o revision de UI.
- Despliegue en hardware AMD RDNA: el runtime Hipfire y el esquema MQ4 permiten ejecutar un MoE de 35B en GPUs gfx1201, escenario poco cubierto por vLLM o llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de similitud entre deltas de pesos (coseno y cambio medio porcentual), no evaluaciones de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el troncal pesa 39,46 GiB en disco; en VRAM se necesita al menos esa cifra mas overhead de runtime, activaciones y cache KV. El draft DFlash2 anade 378,5 MiB y el sidecar de vision 857,6 MiB.
- GPU recomendadas: GPUs AMD RDNA con gfx1201 (por ejemplo, Radeon RX 9000 series o equivalentes profesionales); el runtime Hipfire esta orientado a este target. No se documenta soporte para NVIDIA en esta publicacion.
- Cabe en GPU consumer: si, en GPUs AMD con 48 GB o mas de VRAM; en tarjetas de 24 GB no cabe el troncal completo en MQ4 y requeriria offload o una cuantizacion mas agresiva no publicada.
- Opciones de despliegue: Hipfire (`beta` @ `2e6d171c`) con los ficheros `config/models.toml` y `config/dflash-drafts.conf` incluidos; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato `.hfq`.
- Latencia y throughput: no disponibles. La decodificacion especulativa DFlash2 y el esquema MQ4 estan pensados para mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swift-Qwen4-35B-A3B-harness-adapters-hipfire (este) | 35B / 3B (aprox.) | 196.608 | Apache 2.0 | Hugging Face, formato `.hfq` |
| Signalistics/Swift-Qwen4-35B-A3B-hipfire | 35B / 3B (aprox.) | no disponible | Apache 2.0 (presumible) | Hugging Face, formato `.hfq` |
| ukisai/Swift-Qwen4-35B-A3B | 35B / 3B (aprox.) | no disponible | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B (aprox.) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada. La diferencia principal frente al build sin adaptadores es la presencia de los siete LoRA de harness y la configuracion de herramientas asociada.

## Limitaciones y advertencias

- Modelo comunitario con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de calidad ni de estabilidad.
- No se publican benchmarks; no es posible afirmar mejoras de rendimiento frente al modelo base.
- La cuantizacion MQ4-XTS-RTN-SYM es agresiva en los expertos enrutados; puede degradar tareas sensibles a precision numerica (matematicas, codigo con aritmetica exacta).
- El formato `.hfq` y el runtime Hipfire son especificos de AMD RDNA; no hay portabilidad directa a CUDA ni a herramientas estandar como vLLM o llama.cpp.
- El repositorio completo ocupa 297,9 GB; aunque Xet deduplica, la gestion de descarga de multiples troncales requiere cuidado.
- Los parches de vision multi-imagen son opcionales y dependen de la rama `beta` de Hipfire en un commit concreto, lo que introduce riesgo de deriva con futuras versiones.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingue uniforme.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion disponible; debe asumirse el comportamiento del modelo base Qwen4-35B-A3B, no caracterizado aqui.
- Licencia Apache 2.0 permite uso comercial, pero las licencias de los modelos base (ukisai y Qwen) no se detallan en la model card y conviene verificarlas por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Signalistics/Swift-Qwen4-35B-A3B-harness-adapters-hipfire
- Modelo base comunitario: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build Hipfire sin adaptadores: https://huggingface.co/Signalistics/Swift-Qwen4-35B-A3B-hipfire
- Runtime Hipfire: https://github.com/warpfront/hipfire
- Draft DFlash2: https://huggingface.co/hipfire-models/qwen4-35b-a3b
- Organizacion de adaptadores: https://huggingface.co/harness-hub
- LoRA Oh My Pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-omp-adapted-xhigh-preview
- LoRA pi: https://huggingface.co/harness-hub/Qwen4-35B-A3B-pi-adapted
- LoRA Codex: https://huggingface.co/harness-hub/Qwen4-35B-A3B-codex-adapted-xhigh-preview
- LoRA DeepSeek Harness: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted-xhigh-preview
- LoRA Hermes Agent: https://huggingface.co/harness-hub/Qwen4-35B-A3B-hermes-adapted-xhigh-preview
- LoRA OpenCode: https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- LoRA fast-agent-ptc: https://huggingface.co/harness-hub/Qwen4-35B-A3B-fast-agent-ptc-adapted
- Repositorio Oh My Pi: https://github.com/can1357/oh-my-pi
- Repositorio pi: https://github.com/earendil-works/pi
- Repositorio Codex CLI: https://github.com/openai/codex
- Paquete DeepSeek Harness: https://www.npmjs.com/package/@deepseek-ai/dsh
- Repositorio Hermes Agent: https://github.com/NousResearch/hermes-agent
- OpenCode: https://opencode.ai
- fast-agent: https://github.com/evalstate/fast-agent

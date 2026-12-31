# Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix

## Resumen

Cosmos3-Nano-Tenstorrent-Tensix es una cuantizacion del backbone de texto del modelo nvidia/Cosmos3-Nano realizado por Xylolabs, empaquetado en tiles Tensix para su ejecucion en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole). No es un modelo nuevo: es una version especializada del modelo base de NVIDIA adaptada al stack de software de Tenstorrent (tt-metal, TT-NN, tt-forge y tensix-runner), que permite desplegar inferencia de texto sobre hardware no-GPU con formatos numericos de bloque propios.

La aportacion tecnica principal reside en la cuantizacion con block floating point en dos variantes: BFP4 (`bfloat4_b` en capas de atencion y MLP, resto en `bf16`) y BFP8 (`bfloat8_b` en atencion y MLP, resto en `bf16`). El formato packed facilita la carga directa en la NPU. El repo ocupa 13,8 GB e incluye dos carpetas empaquetadas de 6,409 GB (BFP4) y 9,881 GB (BFP8).

Es relevante ahora porque propone una alternativa de despliegue en hardware especifico de Tenstorrent frente a las GPU convencionales, con metricas de rendimiento y eficiencia energetica publicadas para Blackhole (TT-QuietBox 2) en configuraciones de 1, 2 y 4 chips.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone de texto de nvidia/Cosmos3-Nano cuantizado en tiles Tensix; no se detalla la arquitectura interna del modelo base en la informacion disponible |
| Parametros totales | No disponible (el modelo base se inicializa desde Qwen3-VL-8B, segun NVIDIA) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | `bfloat4_b` (BFP4), `bfloat8_b` (BFP8), `bf16` para el resto de capas; formato block floating point empaquetado en tiles Tensix |
| Idiomas soportados | No disponible |
| Licencia | OpenMDW-1.1 (con terminos Apache 2.0 heredados de Qwen3-VL-8B) |
| Formato de pesos | safetensors empaquetados (`text-bfp4-packed/`, `text-bfp8-packed/`); tambien se puede desempaquetar a `text-bfp4-bf16` |

## Arquitectura y entrenamiento

El modelo es el backbone de texto de Cosmos3-Nano convertido a block floating point con un proceso de cuantizacion post-entrenamiento (las tags incluyen `gptq` en el repositorio de referencia tensix-bfp-gptq). En la carpeta BFP4 las capas de atencion y MLP usan `bfloat4_b` mientras el resto permanece en `bf16`; en BFP8 esas mismas capas usan `bfloat8_b` y el resto `bf16`. Los pesos se empaquetan en tiles Tensix optimizados para las unidades de computo de Wormhole y Blackhole, de modo que el runtime no necesita reformatear tensores al cargar.

No se proporcionan en la información disponible datos sobre el entrenamiento original (token count, composicion del corpus, RLHF/DPO ni proceso de cuantizacion). Si se documenta la inicializacion: NVIDIA identifica Qwen3-VL-8B (Apache 2.0, Qwen Team en Alibaba Cloud) como fuente de inicializacion en Cosmos 3, Tabla 2. El proceso de cuantizacion muestra un error de fidelidad medido con divergencia KL: 0,03028 para BFP4 y 0,00078 para BFP8 sobre 16.272 posiciones.

## Capacidades

- Generacion de texto autoregresiva.
- Inferencia en la NPU Tensix con kernel compilado la primera vez (luego trazada).
- Soporte de chat template en la evaluacion de fidelidad (KL medida también en modo chat-templated).
- Capacidades multimodales o de visión del modelo base: no se documenta el backbone visual en este paquete, solo el de texto.
- Tool calling, uso de agentes, razonamiento multi-paso: no disponible en la informacion proporcionada.
- Idiomas: no disponibles en este paquete.
- Modos especiales (thinking, audio): no disponibles.

## Casos de uso

- Despliegue de un LLM de texto en Tenstorrent Wormhole o Blackhole sin GPU: los pesos packed se cargan directamente en tiles Tensix y se ejecutan con `tensix-runner`, lo que resulta adecuado para entornos con hardware de Tenstorrent ya disponible.
- Inferencia en produccion con limite de energia: la variante BFP4 ofrece 83 J/tok en un chip Blackhole (medido con `pp512` y `tg128`), util en servidores con restricciones termicas.
- Prototipado de agentes de codigo sobre tensix-runner: el quickstart con prompt para el agente descarga el repo y ejecuta la primera inferencia con trazado, simplificando la integracion.
- Evaluacion de fidelidad de cuantizacion: con KL medido sobre 16.272 posiciones se puede comparar el impacto de BFP4 frente a BFP8 antes de elegir variante.
- Servicio de chat con la plantilla del modelo: la medicion de KL cubre posiciones llanas y con chat template, lo que indica que el pipeline soporta el formato conversacional del modelo base.
- Experimentacion con block floating point: util para investigadores que comparan `bfloat4_b` y `bfloat8_b` en tareas de generacion de texto.
- Escalado multichip (TP2/TP4): con `FABRIC_1D_RING` se ejecuta sobre 4 chips y se obtiene throughput de hasta 7.570 tok/s de prefill (`pp512`), adecuado para cargas de prefill intensivas.

## Benchmarks y rendimiento

Los datos publicados corresponden a Blackhole p300c (180 W TDP), batch 1, decodificacion trazada plana (MTP off), TT-NN 0.83.0 (tensix-runner del 15 al 18 de diciembre de 2026).

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| text-bfp4-packed | 1 | 4.247,49 | 80,96 | 69,32 | 84,71 | 83,1 | 0,981 |
| text-bfp4-packed | 2 | 5.872,43 | 118,33 | 100,89 | 126,35 | 149,7 | 1,185 |
| text-bfp4-packed | 4 | 7.570,38 | 114,91 | 101,43 | 123,76 | 228,8 | 1,848 |
| text-bfp8-packed | 1 | 3.492,79 | 51,16 | 44,94 | 53,98 | 80,1 | 1,483 |
| text-bfp8-packed | 2 | 4.918,79 | 83,99 | 74,93 | 89,48 | 154,5 | 1,727 |
| text-bfp8-packed | 4 | 7.020,36 | 97,80 | 87,86 | 102,54 | 249,6 | 2,435 |

Fidelidad: la decodificacion greedy de 32 tokens coincide con transformers en 32/32 para todos los BFP4 y BFP8 en TP4, y 31+1/32 para BFP8 en 1 chip y TP2; PCC minimo >= 0,999987.

No hay resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Requisitos de hardware

- Hardware de destino: NPU Tensix de Tenstorrent (Wormhole, Blackhole); no se indica soporte en GPU convencionales.
- Capacidad: BFP4 packed 6,409 GB; BFP8 packed 9,881 GB; repo completo 13,8 GB.
- Configuraciones evaluadas: Blackhole p300c, 1 chip; TT-QuietBox 2 con 2 y 4 chips.
- Despliegue: `tensix-runner` (v0.4.0 con `tensix-kernels`), oTensix (`otensix run cosmos3:nano`).
- Rendimiento: ver tabla de benchmarks; BFP4 rinde aproximadamente 1,2-1,6 veces mas que BFP8 en `tg128` segun configuracion.
- Eficiencia energetica: 0,981 J/tok en BFP4 con 1 chip; 1,483 J/tok en BFP8 con 1 chip.
- First run: compila kernels; las ejecuciones posteriores usan trazado.
- No se ha publicado informacion sobre latencia en ms ni throughput en otras plataformas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparativas con otros modelos cuantizados para Tensix ni con el modelo base en GPU.

## Limitaciones y advertencias

- Es una cuantizacion del backbone de texto: el rendimiento multimodal del modelo base (si lo hubiera) no se conserva en este paquete.
- No se publica el tamano de contexto; no se puede asumir la ventana del modelo base.
- No se detallan idiomas soportados ni sesgos conocidos.
- La cuantizacion BFP4 introduce perdida de fidelidad medible (KL 0,03028 frente a 0,00078 de BFP8); para produccion con requisitos estrictos de exactitud, BFP8 es la opcion conservadora.
- Licencia: OpenMDW-1.1 con terminos Apache 2.0 heredados de Qwen3-VL-8B; hay que revisar NOTICE y UPSTREAM_QWEN_LICENSE antes de uso comercial.
- El proyecto es independiente y no esta afiliado, respaldado ni esponsorizado por Tenstorrent Inc.; Wormhole, Blackhole y Tensix son marcas de Tenstorrent Inc.
- El despliegue requiere hardware específico de Tenstorrent: no es portable con vLLM, llama.cpp ni TGI.
- El rendimiento publicado es especifico de una configuracion (batch 1, MTP off, TT-NN 0.83.0); los resultados pueden variar con otras versiones del stack.
- No se publica informacion sobre riesgo de alucinacion del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/cosmos3-nano-tenstorrent-tensix/
- Repo tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Repo tensix-kernels (v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Paper Cosmos 3: https://arxiv.org/html/2606.02800v2
- Qwen3-VL-8B (fuente de inicializacion): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Upstream Qwen license: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/UPSTREAM_QWEN_LICENSE
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Cosmos3-Nano-Tenstorrent-Tensix/blob/main/BENCHMARKS.md

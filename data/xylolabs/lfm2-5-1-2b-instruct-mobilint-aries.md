# Xylolabs/LFM2.5-1.2B-Instruct-Mobilint-ARIES

## Resumen

LFM2.5-1.2B-Instruct-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo LFM2.5-1.2B-Instruct de Liquid AI, preparado por Xylolabs para ejecutarse sobre la unidad de procesamiento neuronal (NPU) Mobilint ARIES (MLA100). El modelo base es un transformer híbrido de 1.200 millones de parámetros disenado para despliegue en dispositivos, con capas de convolucion corta (ShortConv) combinadas con atención y entrenado con 28 billones de tokens y refuerzo a gran escala.

El paquete aplica cuantizacion W8A16 (pesos de 8 bits, activaciones de 16 bits, salidas de 16 bits) con estrategia Global8, y ocupa 1,46 GB en disco, con 1,10 GiB de DRAM en la NPU. La precision respecto al checkpoint BF16 original es alta: KL de 0,0026 en WikiText-2 (97,27 % top-1) y KL de 0,0035 en prompts de chat en inglés y coreano (98,44 % top-1).

Su relevancia practica radica en que ofrece una alternativa para inferir un modelo de 1,2B en hardware NPU dedicado, con 45,22 tok/s de decodificacion y 105,3 ms de tiempo hasta el primer token con un prompt de 128 tokens. La licencia es propietaria de Xylolabs y el uso comercial por entidades con ingresos anuales de 10 millones de dólares o más requiere una licencia separada de Liquid AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (LFM2: atención + ShortConv) |
| Parametros totales | 1,2B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W8A16/O16 (Global8) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | xylolabs-proprietary-1.0 (modelo base bajo LFM Open License v1.0) |
| Formato de pesos | `.mxqpack` (Mobilint ARIES); base original en BF16 |

## Arquitectura y entrenamiento

El modelo base LFM2.5-1.2B-Instruct pertenece a la familia LFM2.5 de Liquid AI, construida sobre la arquitectura LFM2: un modelo híbrido que combina bloques de atención con capas ShortConv de convolucion corta para reducir coste computacional en inferencia. El entrenamiento incluye una fase ampliada de preentrenamiento desde 10 billones hasta 28 billones de tokens y una fase de aprendizaje por refuerzo multi-etapa a gran escala, según la model card del modelo upstream.

El paquete de Xylolabs no modifica la arquitectura ni los pesos en precision original: toma el checkpoint BF16 de LiquidAI/LFM2.5-1.2B-Instruct (revision `b9d816ab51`), lo cuantiza a W8A16/O16 y lo empaqueta con `mblt-open-compiler` (build de desarrollo previo a v0.1.1) en formato `.mxqpack` compatible con `mblt-open-runtime` v0.2.1 o posterior y `aries-open-driver` 1.15.0. La cuantizacion emplea una estrategia denominada Global8 con prefijo batcheado de 8 nucleos y M=64.

## Capacidades

- Generacion de texto y modelos de chat instruidos, con plantilla de chat propia aplicada por `aries-rt` v0.2.1 o posterior.
- Razonamiento general y conversacion multi-turno en los ocho idiomas declarados: inglés, arabe, chino, frances, aleman, japones, coreano y espanol.
- Capacidades de codigo y matematicas heredadas del modelo base LFM2.5-1.2B-Instruct (no se detallan benchmarks especificos en la informacion disponible).
- No consta soporte documentado de tool calling, function calling ni agentes en la informacion proporcionada (la model card menciona un prompt para agentes de programacion, pero se refiere al uso del paquete, no a capacidades del modelo).
- No consta soporte de vision ni de audio.
- No consta un modo de razonamiento explicito (thinking mode) en esta variante; Liquid AI publica una variante Thinking dentro de la familia, pero este paquete no la incluye.

## Casos de uso

- Inferencia de chat en hardware NPU dedicado: el paquete esta disenado para ejecutarse sobre el dispositivo Mobilint ARIES con `aries-rt`, aplicando la plantilla de chat y gestionando peticiones con `--chat` y `--prompt`.
- Generacion de codigo asistida en el borde: la propia model card propone como ejemplo una funcion Python `is_prime(n)`; el modelo sirve para autocompletado y generacion de fragmentos cortos en entornos sin GPU.
- Asistente multilingue en dispositivo: con soporte para ocho idiomas, incluido espanol, puede atender tareas de traduccion, resumen y respuesta en aplicaciones locales.
- Prototipado de pipelines sobre NPU: el benchmark de chat con prompts en inglés y coreano permite usar el modelo para validar la correccion de la cadena de cuantizacion antes de desplegar modelos mayores en el mismo hardware.
- Evaluacion de cuantizacion: la comparativa frente a FP32 con metricas KL y top-1 lo hace util como referencia para medir el impacto de W8A16/O16 en otros modelos de la misma talla.
- Despliegue con memoria restringida: con 1,10 GiB de DRAM en la NPU y un archivo de 1,46 GB, encaja en sistemas embebidos o entornos industriales con presupuesto de memoria muy bajo.
- Integracion en CI o validacion de drivers: los scripts de `npu-benchmarks` permiten ejecutar pruebas repetibles de latencia y throughput con `tg128` y medir TTFT.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de paquete (WikiText-2, 256 tokens) | KL 0,0026; 97,27 % top-1 frente a FP32 |
| Precision de paquete (chat EN+KO) | KL 0,0035; 98,44 % top-1 frente a FP32 |
| Velocidad de decodificacion en MLA100 | 45,22 tok/s (`tg128`) |
| Tiempo hasta primer token (prompt de 128 tokens) | 105,3 ms |
| Tamano del paquete | 1,46 GB |
| DRAM de NPU | 1,10 GiB |

Condiciones de medida segun la model card: Mobilint MLA100 con PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, Global8 con prefijo batcheado de 8 nucleos y M=64.

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card del modelo upstream cita 239 tok/s en CPU AMD y 82 tok/s en NPU movil para LFM2.5-1.2B-Instruct, sin tabla de benchmarks de calidad.

## Requisitos de hardware

- VRAM o memoria: el paquete ocupa 1,46 GB en disco y requiere 1,10 GiB de DRAM en la NPU MLA100.
- GPU recomendadas: no aplica; el paquete esta pensado para la NPU Mobilint ARIES (MLA100). No hay informacion de ejecucion en GPU NVIDIA o AMD para el formato `.mxqpack`.
- GPU de consumo: no disponible; el modelo no se distribuye en este repositorio en formatos GGUF o safetensors para ejecucion en GPU de consumo. La model card upstream menciona soporte dia uno en llama.cpp, MLX y vLLM para el modelo base, no para este paquete.
- Opciones de despliegue: `aries-rt` (v0.2.1 o posterior) con `aries-open-driver` 1.15.0 o posterior sobre `/dev/aries0`; compilacion con `mblt-open-compiler`.
- Latencia y throughput: 45,22 tok/s de decodificacion y 105,3 ms de TTFT con prompt de 128 tokens en MLA100 (condiciones indicadas arriba).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware | Rendimiento publicado |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-Mobilint-ARIES (este) | 1,2B | no disponible | Xylolabs Proprietary 1.0 (+ LFM Open License v1.0) | `.mxqpack` / NPU MLA100 | 45,22 tok/s en MLA100 |
| LFM2.5-1.2B-Instruct (upstream) | 1,2B | no disponible | LFM Open License v1.0 | BF16 / llama.cpp, MLX, vLLM | 239 tok/s en CPU AMD; 82 tok/s en NPU movil |
| LFM2.5-1.2B-Base (upstream) | 1,2B | no disponible | LFM Open License v1.0 | BF16 | no disponible |
| LFM2.5-1.2B-Thinking (upstream) | 1,2B | no disponible | LFM Open License v1.0 | no disponible | no disponible |

No se han encontrado en la informacion disponible otros modelos cuantizados para la NPU Mobilint ARIES que sirvan de comparacion directa.

## Limitaciones y advertencias

- Licencia propietaria: los archivos compilados estan bajo Xylolabs Proprietary License 1.0; el modelo original sigue bajo LFM Open License v1.0. El uso comercial por entidades con ingresos anuales de 10 millones de dolares o mas exige una licencia separada de Liquid AI, Inc.
- Dependencia de versiones: requiere `aries-rt` v0.2.1 o posterior; con versiones anteriores `--chat` no aplica la plantilla de chat del modelo. Tambien exige `aries-open-driver` 1.15.0 y un compilador en build de desarrollo previo a v0.1.1.
- Proyecto comunitario: es un proyecto independiente, sin afiliacion, respaldo ni patrocinio de Mobilint, Inc.
- Riesgo de alucinacion: al tratarse de un modelo de 1,2B, la model card no aporta evaluaciones de fiabilidad factual; es esperable una tasa de alucinacion superior a la de modelos de mayor tamano.
- Idiomas: aunque se declaran ocho idiomas, no se publican metricas por idioma; el benchmark de chat solo cubre inglés y coreano.
- Sesgos: no se documentan analisis de sesgo en la informacion disponible.
- Contexto: la longitud de contexto no figure en la informacion proporcionada; debe consultarse en la model card de LiquidAI/LFM2.5-1.2B-Instruct antes de usarlo en produccion.
- Uso de agentes: no consta soporte de tool calling ni function calling; no debe asumirse en integraciones de agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct (revision `b9d816ab510f9a28dca37cb182e9da8b0226e13c`)
- Modelo base (variante Base): https://huggingface.co/LiquidAI/LFM2.5-1.2B-Base
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-instruct-mobilint-aries/
- Suite abierta: https://github.com/XylolabsInc/mblt-open-suite
- Compilador: https://github.com/XylolabsInc/mblt-open-compiler
- Runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks del proyecto: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de cuantizacion BFP/GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Liquid AI sobre LFM2.5: https://www.liquid.ai/blog/introducing-lfm2-5-the-next-generation-of-on-device-ai
- Documentacion de Liquid AI: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- LEAP: https://leap.liquid.ai/
- Discord: https://discord.com/invite/liquid-ai
- Paper citado en tags: arxiv:2511.23404

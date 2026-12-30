# Xylolabs/LFM2.5-1.2B-Thinking-Mobilint-ARIES

## Resumen

LFM2.5-1.2B-Thinking-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo LiquidAI/LFM2.5-1.2B-Thinking (commit `fa4681e33c`), preparado por Xylolabs Inc. para ejecutarse en la NPU Mobilint ARIES (MLA100). No es un modelo entrenado desde cero: es una conversión del checkpoint BF16 original a W8A16/O16, empaquetada con `mblt-open-compiler` (build de desarrollo previo a `v0.1.1`) para el runtime `mblt-open-runtime` (`v0.2.1` o superior) y el driver `aries-open-driver` `1.15.0`.

El modelo base es un transformer híbrido de 1.200 millones de parámetros con capas ShortConv (convolución corta) de la familia LFM2.5 de Liquid AI, orientado a despliegue en dispositivo. Su variante Thinking incorpora razonamiento explícito y está entrenada con preentrenamiento extendido de 10T a 28T de tokens más RL multietapa a gran escala. El paquete ocupa 1,46 GB y utiliza 1,10 GiB de DRAM de la NPU.

La relevancia de este artefacto es que permite ejecutar un modelo de razonamiento de 1,2B en hardware acelerador específico (NPU MLA100) con rendimiento medido de 45,34 tok/s en generación y 98,5 ms de TTFT a 128 tokens, manteniendo una fidelidad alta frente al FP32 de referencia (KL 0,0073 en WikiText-2 y 97,27 % de top-1 en chat EN+KO). Es un proyecto comunitario independiente, no afiliado ni respaldado por Mobilint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido LFM2.5 con capas ShortConv; cuantizado a W8A16/O16 (Global8) |
| Parametros totales | 1.200 millones (1,2B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16/O16 empaquetado en `.mxqpack` (esquema Global8) |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | xylolabs-proprietary-1.0 (archivos compilados); LFM Open License v1.0 (modelo original) |
| Formato de pesos | `.mxqpack` (Mobilint ARIES); el modelo base upstream en safetensors/GGUF/MLX según se documenta en LiquidAI |

## Arquitectura y entrenamiento

El paquete deriva del checkpoint `LiquidAI/LFM2.5-1.2B-Thinking` (`fa4681e33c`), un modelo híbrido LFM2.5 de 1,2B parámetros con capas ShortConv, diseñado por Liquid AI para despliegue en dispositivo. El proceso de conversión de Xylolabs cuantiza el BF16 original a W8A16/O16 con esquema de agrupación Global8 y lo compila a formato `.mxqpack` para la NPU MLA100 mediante `mblt-open-compiler`, en una build de desarrollo previa a la versión `v0.1.1`.

El entrenamiento del modelo base, según la model card upstream, combina preentrenamiento extendido de 10T a 28T tokens con RL multietapa a gran escala. El paquete resultante se ejecuta con `mblt-open-runtime` `v0.2.1` o superior sobre `/dev/aries0`; las versiones anteriores no aplican la plantilla de chat con `--chat`. La fidelidad de la cuantización se documenta como KL 0,0073 (96,48 % top-1) en WikiText-2 de 256 tokens y KL 0,0026 (97,27 % top-1) en prompts de chat EN+KO, frente al FP32 de Hugging Face.

## Capacidades

- Generación de texto con modo de razonamiento Thinking (etiquetas think en la plantilla de chat).
- Razonamiento paso a paso y matemáticas, ejemplificado en la model card con "Compute 37 * 24 + 19 step by step".
- Soporte multilingüe en 8 idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Ejecución en NPU Mobilint MLA100 con runtime `aries-rt` (v0.2.1 o superior) y plantilla de chat vía `--chat`.
- Prefill por lotes con 8 núcleos (Global8, `M=64`).
- No se documentan en la information disponible capacidades de visión, audio, tool calling ni agentes para esta variante.

## Casos de uso

- Razonamiento matemático en dispositivo: ejecutar cálculos paso a paso (por ejemplo, `37 * 24 + 19`) localmente sin depender de la nube, aprovechando el modo Thinking y la ventana de 1.024 tokens sugerida en el quickstart.
- Asistentes de chat multilingües embebidos: servir conversaciones en inglés, árabe, chino, francés, alemán, japonés, coreano y español sobre una NPU MLA100 con 1,10 GiB de DRAM, apto para equipos con restricciones de memoria.
- Evaluación y prototipado de pipelines en NPU: usar `aries-rt pack-llm` con `--chat` y `--max-tokens` para medir TTFT y throughput en hardware concreto (Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04) antes de integrar en producción.
- Despliegue edge en kioscos o estaciones locales que requieran baja latencia (98,5 ms TTFT a 128 tokens) y no puedan enviar datos a servicios externos.
- Investigación de cuantización: comparar el comportamiento W8A16/O16 del `.mxqpack` frente al FP32 de Hugging Face usando las métricas KL y top-1 publicadas en `BENCHMARKS.md`.
- Automatización de agentes de código mediante el prompt de quickstart que lanza el modelo en `aries-rt`, aunque sin tool calling documentado en esta variante.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| WikiText-2 (256 tokens) KL | 0,0073 (96,48 % top-1) |
| Chat EN+KO KL | 0,0026 (97,27 % top-1) |
| Throughput `tg128` en MLA100 | 45,34 tok/s |
| TTFT a 128 tokens | 98,5 ms |
| Tamano del paquete | 1,46 GB |
| DRAM de la NPU | 1,10 GiB |
| Precision | W8A16 (Global8) |

Condiciones de medida: Mobilint MLA100 (PCIe 4.0 x8, firmware `1.2.8`), Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill por lotes Global8 de 8 núcleos con `M=64`. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU objetivo: Mobilint MLA100 (ARIES), con firmware `1.2.8` en las medidas publicadas.
- DRAM de NPU: 1,10 GiB para el paquete `lfm25_1p2b_think_w8a16o16_global8.mxqpack` de 1,46 GB.
- Host de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, PCIe 4.0 x8.
- Software obligatorio: `aries-open-driver` `1.15.0`, `mblt-open-runtime` `v0.2.1` o superior (para plantilla de chat con `--chat`), dispositivo `/dev/aries0`.
- No es compatible con GPU convencionales (A100, H100, RTX 4090) ni con consumer GPU: el formato `.mxqpack` está compilado para la NPU MLA100.
- No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en este paquete; el modelo base upstream sí lo declara.
- Latencia y throughput medidos: 45,34 tok/s (`tg128`) y 98,5 ms TTFT a 128 tokens; el modelo base upstream documenta 239 tok/s en CPU AMD y 82 tok/s en NPU móvil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo | Rendimiento |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Thinking-Mobilint-ARIES | 1,2B | no disponible | xylolabs-proprietary-1.0 | NPU Mobilint MLA100 | 45,34 tok/s; TTFT 128 = 98,5 ms |
| LiquidAI/LFM2.5-1.2B-Thinking (base upstream) | 1,2B | no disponible | LFM Open License v1.0 | CPU móvil, NPU, GPU (llama.cpp, MLX, vLLM) | 239 tok/s en CPU AMD; 82 tok/s en NPU móvil |
| LFM2.5-1.2B-Instruct | 1,2B | no disponible | LFM Open License v1.0 | Igual que la familia LFM2.5 | no disponible |
| LFM2.5-1.2B-Base | 1,2B | no disponible | LFM Open License v1.0 | Igual que la familia LFM2.5 | no disponible |

La comparativa relevante es con el base upstream: mismo peso de 1,2B y misma familia, pero empaquetado para un acelerador específico con licencia propietaria adicional. No se dispone de resultados de benchmark estándar en la información proporcionada para comparar con modelos de terceros.

## Limitaciones y advertencias

- El paquete está compilado para la NPU Mobilint MLA100; no se puede ejecutar en GPU ni CPU genéricas mediante `aries-rt`, y no se documenta exportación a GGUF u otros formatos.
- La licencia de los archivos compilados es Xylolabs Proprietary License 1.0; el modelo base sigue bajo LFM Open License v1.0.
- El uso comercial por entidades con ingresos anuales de 10 millones de dólares o más requiere una licencia separada de Liquid AI, Inc.
- Requiere `mblt-open-runtime` `v0.2.1` o superior: versiones anteriores no aplican la plantilla de chat con `--chat`, lo que puede degradar resultados en modo conversacional.
- El paquete se compiló con una build de desarrollo de `mblt-open-compiler` previa a `v0.1.1`, lo que implica riesgo de incompatibilidad futura.
- No hay datos publicados sobre longitud de contexto, sesgos, tasas de alucinación ni benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.
- Riesgo de alucinación inherente a modelos de 1,2B con modo de razonamiento: las métricas publicadas (96,48 % y 97,27 % de top-1) miden fidelidad de cuantización frente al FP32, no calidad de la salida.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.
- Descargas y likes en Hugging Face: 0 en el momento de la ficha, lo que indica baja tracción y poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking/tree/fa4681e33c27d2861d1eacc9d29ccb68840344a0
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-thinking-mobilint-aries/
- Suite de open runtime: https://github.com/XylolabsInc/mblt-open-suite
- Compilador: https://github.com/XylolabsInc/mblt-open-compiler
- Runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-1-2b-thinking-on-device-reasoning-under-1gb
- Documentación LFM: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- LEAP: https://leap.liquid.ai/
- Discord de Liquid AI: https://discord.com/invite/liquid-ai
- Paper referenciado (arXiv): https://arxiv.org/abs/2511.23404

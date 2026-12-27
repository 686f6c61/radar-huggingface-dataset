# Xylolabs/LFM2.5-2.6B-Mobilint-ARIES

## Resumen

LFM2.5-2.6B-Mobilint-ARIES es un paquete cuantizado y empaquetado del modelo LiquidAI/LFM2.5-2.6B (commit `3048f2902e`) en el formato propietario `.mxqpack` para la NPU Mobilint ARIES (MLA100). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Mobilint, Inc., y permite ejecutar el modelo sobre la NPU MLA100 mediante el stack `aries-open-compiler`, `aries-open-runtime` y `aries-open-driver` en lugar de una GPU.

El modelo subyacente es un transformer híbrido de 2,69B de parámetros y 30 capas (22 bloques de short convolution con doble compuerta y 8 bloques de atención GQA), con una ventana de contexto de 128K y post-entrenamiento orientado a cargas agénticas. Es un modelo únicamente de texto, destilado de un presupuesto de entrenamiento de 34 billones de tokens, y disponible en ocho idiomas.

La relevancia de esta ficha concreta es la cuantización W8A16/O16 empaquetada: el bundle ocupa 3,28 GB en disco y 2,54 GiB de DRAM de la NPU, y según el autor mantiene una fidelidad de Wiki KL 0,0067 (95,31 % top-1) y Chat KL 0,0033 (98,05 % top-1) frente al modelo FP32 de Hugging Face, con 20,20 tok/s en `tg128` y un TTFT@128 de 207,3 ms sobre MLA100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 22 bloques de short convolution con doble compuerta + 8 bloques de atención GQA (familia LFM2) |
| Parametros totales | 2,69B (LFM2.5-2.6B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128K |
| Tipos de cuantizacion | W8A16/O16 (Global8) empaquetado en `.mxqpack` |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 (`license: other`, `lfm1.0`) |
| Formato de pesos | `.mxqpack` (bundle Mobilint ARIES; checkpoint BF16 original convertido) |

Datos adicionales del bundle: tamano 3,28 GB, DRAM de NPU 2,54 GiB, fichero `lfm25_2p6b_w8a16o16_global8.mxqpack`, tamano del repositorio 3,3 GB. Capas: 30. Presupuesto de entrenamiento declarado: 34 billones de tokens.

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura LFM2, un híbrido de estado espacial (SSM/convolución) y atención: de las 30 capas, 22 son bloques de short convolution con doble compuerta y 8 son capas de atención con GQA. Esta combinación reduce el coste de atención en contextos largos frente a un transformer denso convencional, lo que explica las cifras de velocidad que reporta Liquid AI para el modelo original (220 tok/s en Apple M5 Max y 113 tok/s en CPU AMD Ryzen, en menos de 2,5 GB de memoria).

Según la model card del modelo base, el entrenamiento cubre 34 billones de tokens y el post-entrenamiento incluye reinforcement learning en entornos agénticos (los "harnesses" habituales), orientado a uso de herramientas, seguimiento de instrucciones y tareas de varios pasos. La model card no detalla la composición del dataset ni si existe una fase separada de RLHF frente a DPO.

La variante ARIES no reentrena: parte del checkpoint BF16 de LFM2.5-2.6B y lo cuantiza a W8A16 con salida O16, empaquetándolo con `aries-open-compiler` (commit `aa00f0a`) para `aries-open-runtime` (`>= ac6bfd3`) y `aries-open-driver` (`13c3856`). La cuantización fue realizada por Jiyong Youn (hletrd) en Xylolabs Inc.

## Capacidades

- Generación de texto en ocho idiomas (inglés, árabe, chino, francés, alemán, japonés, coreano y español).
- Uso de herramientas y function calling, con post-entrenamiento específico en entornos agénticos.
- Razonamiento multi-paso y ejecución de tareas agénticas encadenadas.
- Seguimiento de instrucciones: el bundle `.mxqpack` se acompan de plantilla de chat que `aries-rt` (v0.2.1 o superior) aplica con `--chat`.
- Generación de código y explicaciones técnicas (el quickstart de la model card pide una función `is_prime(n)` en Python).
- Soporte de decodificación greedy y decodificación en profundidad (`--max-tokens 1024` en el ejemplo del autor).
- Ventana de contexto de 128K para entradas largas.
- Modelo únicamente de texto: sin visión, audio ni modalidades adicionales.

## Casos de uso

- Atención al cliente automatizada en italiano/europeo: un modelo de 2,69B con 128K de contexto puede sostener conversaciones multi-turno extensas sobre catálogo y pedidos, y desplegarse sobre hardware NPU de bajo consumo (24,54 W medidos en MLA100) para flujos de voz o terminal.
- Agente de investigación en navegador: la model card del modelo base apunta explícitamente a este uso (demo WebGPU "Research Agent"), donde el modelo planifica búsquedas y sintetiza resultados; en ARIES, las llamadas a herramientas se integran con `aries-rt` desde un host que orqueste la ejución.
- Generación de código en pipelines locales: el modelo cabe en un bundle de 3,28 GB y puede llamarse desde un perfil de CI/CD en máquina con NPU para sugerencias de funciones, pruebas y explicaciones de diffs, sin depender de una API externa.
- Ejecución en dispositivo (edge) con restricción térmica: el despliegue MLA100 reporta 24,54 W y 1,215 J/tok, válido para equipos de sobremesa, kioscos o sistemas embebidos con presupuesto de energía bajo.
- Clasificación y extracción estructurada con instrucciones: gracias a la ventana de 128K y a su soporte multilingüe (incluido espanol), encaja en extracción de campos de documentos largos o contratos en inglés, alemán, francés o espanol.
- Asistente de documentación técnica multilingüe: el modelo genera resúmenes y respuestas coherentes en ocho idiomas; su W8A16 mantiene un 98,05 % de coincidencia top-1 en prompts de chat EN+KO frente al FP32, así que es apropiado para guías de producto en varios idiomas.
- Prototipado offline y entornos sin GPU: `aries-rt` permite desplegar un LLM en hosts que disponen de NPU MLA100 y no de CUDA, útil en entornos industriales o de I+D con hardware certificado.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización y rendimiento sobre MLA100 (PCIe 4.0 x8, firmware `1.2.8`, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill `Global8` con `M=64`):

| Metrica | Valor |
|---|---|
| Bundle | `lfm25_2p6b_w8a16o16_global8.mxqpack` |
| Precision | W8A16 (Global8) |
| Tamano en disco | 3,28 GB |
| DRAM de NPU | 2,54 GiB |
| WikiText-2 (256 tokens) | KL 0,0067 / 95,31 % top-1 vs FP32 |
| Chat EN+KO | KL 0,0033 / 98,05 % top-1 vs FP32 |
| Throughput | 20,20 tok/s (`tg128`) |
| TTFT@128 | 207,3 ms |
| Consumo | 24,54 W |
| Energia por token | 1,215 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible ni para esta variante ni para el modelo base en la model card suministrada.

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES (MLA100), con 2,54 GiB de DRAM del acelerador para el bundle W8A16.
- Software: `aries-rt` v0.2.1 o superior, `aries-open-runtime` (`>= ac6bfd3`) y `aries-open-driver` (`13c3856`) con el dispositivo en `/dev/aries0`.
- Host de referencia del autor: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, PCIe 4.0 x8, firmware `1.2.8`.
- GPU convencionales: no aplica; este bundle está empaquetado para NPU MLA100 y no se distribuye en GGUF ni safetensors. Para GPU o CPU se debe usar el modelo base LiquidAI/LFM2.5-2.6B.
- Cabe en hardware de consumo en el sentido de que es una NPU de perfil de potencia contenido (24,54 W medidos), pero requiere una tarjeta MLA100; no está verificado su funcionamiento en consumer GPU.
- Opciones de despliegue: `aries-rt` (comando `pack-llm`) es la única vía documentada. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Rendimiento medido: 20,20 tok/s en `tg128`, TTFT@128 de 207,3 ms. El modelo base reporta 220 tok/s en Apple M5 Max y 113 tok/s en CPU AMD Ryzen, cifras no extrapolables a MLA100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-2.6B-Mobilint-ARIES (este) | 2,69B (W8A16) | 128K | NPU Mobilint MLA100 (`.mxqpack`) | LFM Open License v1.0 | HF, repo de 3,3 GB, 0 descargas |
| LiquidAI/LFM2.5-2.6B | 2,69B (BF16) | 128K | GPU/CPU/Mac via Hugging Face | LFM Open License v1.0 | HF, oficial de Liquid AI |
| LiquidAI/LFM2.5-2.6B-Base | 2,69B | no disponible en la informacion | GPU/CPU | LFM Open License v1.0 | HF, base para fine-tuning |
| Otras familias de ~3B (p. ej. Gemma, Qwen) | ~3B | no disponible en la informacion | GPU/CPU | variable | no disponible en la informacion |

La única comparativa directamente soportada por la información es frente al checkpoint original: misma arquitectura, mismos parámetros y mismo contexto, con la diferencia de que ARIES es una versión cuantizada para NPU y el original se distribuye en BF16. No hay datos de benchmarks estándar para comparar de forma cuantitativa con modelos de otros fabricantes.

## Limitaciones y advertencias

- Licencia: LFM Open License v1.0. El uso comercial por entidades con 10 millones de dólares o más de ingresos anuales exige una licencia separada de Liquid AI, Inc.
- La variante ARIES es un proyecto comunitario independiente de Xylolabs, no afiliado, avalado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint.
- Solo funciona con el stack propietario de ejecución (`aries-rt`, `aries-open-runtime`, `aries-open-driver`) sobre hardware MLA100; no es portable a GPU sin usar el modelo base.
- Con `aries-rt` anterior a v0.2.1, `--chat` no aplica la plantilla de chat del modelo, lo que degrada la calidad de las respuestas.
- Riesgo de alucinación propio de un modelo de 2,69B: la ventana de 128K no elimina errores factuales ni de seguimiento de instrucciones en prompts muy largos.
- La calidad de la cuantización se midió en WikiText-2 (256 tokens) y prompts de chat EN+KO; no hay validación pública en los otros seis idiomas ni en tareas de código o matemáticas.
- El rendimiento reportado (20,20 tok/s) es de una configuración concreta de hardware y firmware; puede variar con otra versión de firmware, versión de PCIe o tamaño de lote.
- Los modelos de la familia LFM2.5 están orientados a despliegue en dispositivo; no se recomienda su uso como sustituto de modelos grandes en tareas de razonamiento complejo sin validación previa.
- Sin descargas ni "likes" en el momento de la consulta: no existe evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-2.6B-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-2.6B (commit `3048f2902e`)
- Modelo base pre-entrenado: https://huggingface.co/LiquidAI/LFM2.5-2.6B-Base
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-2-6b
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground: https://playground.liquid.ai/
- Demo WebGPU: https://huggingface.co/spaces/LiquidAI/LFM2.5-2.6B-WebGPU
- Discord: https://discord.com/invite/liquid-ai
- Compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Árbol del proyecto Tensix/BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia arXiv citada en los tags: arxiv:2511.23404

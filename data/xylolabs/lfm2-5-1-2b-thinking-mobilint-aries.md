# Xylolabs/LFM2.5-1.2B-Thinking-Mobilint-ARIES

## Resumen

LFM2.5-1.2B-Thinking-Mobilint-ARIES es un paquete cuantizado del modelo de razonamiento LiquidAI/LFM2.5-1.2B-Thinking, empaquetado en formato `.mxqpack` para su ejecución en la NPU Mobilint MLA100 (ARIES). Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Mobilint, Inc. Su propósito es ofrecer inferencia de razonamiento de 1.2B parámetros directamente sobre hardware NPU, con un único archivo de 1.46 GB en precisión W8A16 que ocupa 1.10 GiB de DRAM de la NPU.

El modelo base es miembro de la familia LFM2.5 de Liquid AI, diseñada para despliegue en el dispositivo (on-device). Emplea una arquitectura híbrida con capas `shortconv`, preentrenada hasta 28T de tokens y ajustada con aprendizaje por refuerzo en múltiples etapas. La variante Thinking incorpora etiquetas think para razonamiento explícito antes de producir la respuesta final.

Su relevancia radica en que demuestra una ruta de despliegue alternativa para modelos de 1.2B en hardware especializado: el paquete se distribuye con compilador, runtime y driver open source (`aries-open-compiler`, `aries-open-runtime`, `aries-open-driver`), y en la MLA100 alcanza 45.34 tok/s de generación con un TTFT de 98.5 ms a 128 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida basada en LFM2 con capas `shortconv` (modelo base); empaquetado `.mxqpack` para NPU Mobilint ARIES (MLA100) |
| Parametros totales | 1.2B (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (entrada/activación 16 bits, salida 16 bits) con esquema Global8 de 8 núcleos |
| Idiomas soportados | en, ar, zh, fr, de, ja, ko, es |
| Licencia | LFM Open License v1.0 (`lfm1.0`, licencia `other`) |
| Formato de pesos | `.mxqpack` (paquete específico de Mobilint ARIES; el original es BF16 safetensors) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura LFM2 de Liquid AI, una familia híbrida pensada para inferencia en el dispositivo, que combina capas convolucionales cortas (`shortconv`) con mecanismos de atención en un diseño de múltiples capas. El modelo base se preentrenó con un escala de 28T de tokens (frente a los 10T de la generación anterior) y se sometió a un ajuste con aprendizaje por refuerzo en varias etapas, según la model card upstream. La variante Thinking incorpora un modo de razonamiento que produce sus trazas antes de la respuesta final mediante etiquetas think.

El empaquetado realizado por Xylolabs parte del checkpoint BF16 (`fa4681e33c`) y lo cuantiza a W8A16/O16, con un esquema Global8 de 8 núcleos y prefill por lotes (`M=64`), compilado con `aries-open-compiler` (`aa00f0a`) para el runtime `aries-open-runtime` (v0.2.1 o superior) y el driver `aries-open-driver` (`13c3856`). El resultado es un único `.mxqpack` de 1.46 GB con 1.10 GiB de DRAM de NPU, pensado para ejecutarse en `/dev/aries0`. La cuantización introduce una pérdida medida de Wiki KL 0.0073 (96.48% top-1) y Chat KL 0.0026 (97.27% top-1) respecto al FP32 de Hugging Face.

## Capacidades

- Generación de texto en modo de razonamiento explícito (etiquetas think) antes de la respuesta final.
- Razonamiento matemático paso a paso (el ejemplo de la model card es cálculo aritmético con `--chat` y hasta 1024 tokens).
- Generación de texto en 8 idiomas: inglés, árabe, chino, francés, alemán, japonés, coreano y español.
- Diálogo multi-turno mediante plantilla de chat incorporada en `aries-rt` (requiere v0.2.1 o superior para aplicar la plantilla correctamente).
- Ejecución en NPU Mobilint MLA100 a través del código abierto de Xylolabs.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, visión ni audio para esta variante empaquetada.

## Casos de uso

- Razonamiento aritmético y resolución de problemas paso a paso en el borde: el modo thinking permite obtener trazas intermedias verificables antes de la respuesta final, útil en asistentes embebidos con poca latencia y sin dependencia de la nube.
- Asistente de chat multilingüe en dispositivos con NPU MLA100: la ventana de idiomas cubre inglés, árabe, chino, francés, alemán, japonés, coreano y español, y el paquete incluye la plantilla de chat en `aries-rt` para conversaciones multi-turno.
- Prototipado e investigación sobre compilación a NPU: el repositorio incluye el compilador y el runtime abiertos (`aries-open-compiler`, `aries-open-runtime`), lo que permite reproducir el empaquetado, medir KL y comparar con el checkpoint FP32.
- Evaluación de cuantización W8A16 en hardware especializado: los informes de `BENCHMARKS.md`, `MANIFEST` y `npu-benchmarks` permiten auditar hashes SHA-256, salidas en vivo y la degradación frente a FP32 (96.48% top-1 en WikiText-2 y 97.27% en chat EN+KO).
- Inferencia local de baja huella de memoria: con 1.10 GiB de DRAM de NPU y un archivo de 1.46 GB, encaja en despliegues donde no hay GPU disponible y se busca un consumo contenido.
- Generación de texto en placas con NPU MLA100 y Linux: el flujo de inicio (`hf download` + `aries-rt pack-llm`) ofrece un camino reproducible para integrar el modelo en pipelines de inferencia local.

## Benchmarks y rendimiento

Resultados de la cuantización y la ejecución en NPU MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill Global8 de 8 núcleos con `M=64`), según la model card:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del archivo | 1.46 GB |
| NPU DRAM | 1.10 GiB |
| WikiText-2 KL / top-1 (256 tokens) | 0.0073 / 96.48% |
| Chat EN+KO KL / top-1 | 0.0026 / 97.27% |
| Throughput en MLA100 | 45.34 tok/s (`tg128`) |
| TTFT a 128 tokens | 98.5 ms |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint MLA100 (ARIES), con 1.10 GiB de DRAM de NPU ocupados por el modelo.
- Interfaz: PCIe 4.0 x8 en la configuración medida; el dispositivo expuesto es `/dev/aries0`.
- Host de pruebas: Ryzen 5 9600X, 64 GB DDR5 y Ubuntu 26.04.1 LTS.
- Software obligatorio: `aries-open-driver`, `aries-open-runtime` (v0.2.1 o superior) y `aries-open-compiler` (`aa00f0a`) para compilar el paquete.
- No es un formato GGUF ni safetensors, por lo que no se ejecuta en llama.cpp, Ollama, vLLM, MLX o TGI; solo mediante el runtime de Xylolabs.
- El modelo base upstream sí tiene soporte en llama.cpp, MLX y vLLM y se ejecuta por debajo de 1 GB de memoria, con 239 tok/s de decodificación en CPU AMD y 82 tok/s en NPU móvil, según Liquid AI.
- Latencia y throughput en esta variante en NPU: 45.34 tok/s y TTFT de 98.5 ms a 128 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Thinking-Mobilint-ARIES | 1.2B | no disponible | 45.34 tok/s en MLA100, Wiki KL 0.0073, Chat KL 0.0026 | LFM Open License v1.0 | Formato `.mxqpack` para NPU MLA100 |
| LiquidAI/LFM2.5-1.2B-Thinking (base upstream, BF16) | 1.2B | no disponible | Sin resultados cuantizados publicados en esta ficha; referencia FP32 | LFM Open License v1.0 | Safetensors; soporte day-one en llama.cpp, MLX y vLLM |
| LiquidAI/LFM2.5-1.2B-Instruct | 1.2B | no disponible | no disponible | LFM Open License v1.0 | Safetensors |
| LiquidAI/LFM2.5-1.2B-JP | 1.2B | no disponible | no disponible | LFM Open License v1.0 | Safetensors, optimizado para japonés |

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 exige una licencia comercial separada de Liquid AI, Inc. para entidades con ingresos anuales de 10 millones de dólares o más.
- Es un proyecto comunitario independiente: no está afiliado, avalado ni patrocinado por Mobilint, Inc. Mobilint y ARIES son marcas de Mobilint, Inc.
- El formato `.mxqpack` solo es compatible con el stack de Xylolabs (`aries-open-compiler`, `aries-open-runtime`, `aries-open-driver`); no hay soporte declarado en llama.cpp, Ollama, vLLM, TGI ni MLX.
- Con `aries-rt` anterior a v0.2.1, el modo `--chat` no aplica correctamente la plantilla de chat del modelo, lo que degrada la calidad del diálogo.
- La cuantización W8A16 introduce pérdida respecto al FP32 (Wiki KL 0.0073 y Chat KL 0.0026); los usuarios deben validar la degradación en sus tareas concretas.
- La model card no documenta la longitud de contexto, las particularidades de sesgos ni una evaluación de tasas de alucinación.
- El modo de razonamiento consume tokens adicionales en las trazas think, lo que reduce el presupuesto efectivo de salida por petición (el ejemplo usa hasta 1024 tokens).
- No se documentan capacidades de tool calling, visión ni audio para esta variante empaquetada.
- Las métricas reportadas provienen de una configuración de hardware concreta (MLA100, PCIe 4.0 x8, firmware 1.2.8, Ubuntu 26.04.1 LTS, decodificación greedy); otros entornos pueden variar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Thinking-Mobilint-ARIES
- Modelo base upstream: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Thinking
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- Blog de Liquid AI: https://www.liquid.ai/blog/lfm2-5-1-2b-thinking-on-device-reasoning-under-1gb
- Playground: https://playground.liquid.ai/
- Documentación: https://docs.liquid.ai/lfm/getting-started/welcome
- LEAP: https://leap.liquid.ai/
- Discord: https://discord.com/invite/liquid-ai

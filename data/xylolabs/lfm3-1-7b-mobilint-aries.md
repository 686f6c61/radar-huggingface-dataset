# Xylolabs/LFM3-1.7B-Mobilint-ARIES

## Resumen

LFM3-1.7B-Mobilint-ARIES es un bundle cuantizado y empaquetado del modelo LiquidAI/LFM3-1.7B (checkpoint `f72dfe953f`), publicado por Xylolabs para ejecutarse en el NPU Mobilint ARIES (MLA100). No es un modelo nuevo ni un reentrenamiento: es la conversión del checkpoint original BF16 a precisión W8A16/O16 y su empaquetado en el formato propietario `.mxqpack`, compilado con `aries-open-compiler` y consumido por el stack `aries-open-runtime` / `aries-open-driver` (v0.2.1 o posterior).

El modelo base es un transformer de Liquid AI con capas de convolución corta (ShortConv) y 1.700 millones de parámetros, orientado a generación de texto multilingüe en 12 idiomas. La relevancia de este paquete es concreta: demuestra la ejecución local de un LLM de 1.7B sobre un acelerador dedicado, con métricas publicadas de 30,41 tok/s en decodificación, TTFT de 140,8 ms a 128 tokens y un consumo de 24,06 W (0,791 J/token).

El paquete ocupa 2,30 GB en disco, de los cuales 1,63 GiB residen en la DRAM del NPU. La precisión W8A16 mantiene una fidelidad alta frente al modelo FP32 de referencia: divergencia KL de 0,0023 en WikiText-2 (97,27 % de coincidencia top-1) y 0,0031 en prompts de chat EN+KO (96,48 % top-1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con convolución corta (ShortConv), según el modelo base LiquidAI/LFM3-1.7B |
| Parametros totales | 1.7B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16/O16 (pesos 8 bits, activaciones 16 bits), esquema Global8 de 8 núcleos |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th |
| Licencia | Other (LFM Open License v1.0) |
| Formato de pesos | `.mxqpack` (formato empaquetado para NPU Mobilint ARIES MLA100) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B sigue la línea de los Liquid Foundation Models: un transformer con convolución corta (ShortConv) en lugar de atención convencional en una parte de la pila, lo que reduce el coste de memoria de la ventana de contexto frente a la atención cuadrática estándar. El paquete no añade entrenamiento; aplica cuantización de pesos a 8 bits con activaciones en 16 bits en un esquema llamado Global8 (reparto entre 8 núcleos del NPU, con prefill por lotes de M=64).

La compilación se realizó con `aries-open-compiler` (commit `aa00f0a`) para `aries-open-runtime` (`>= ac6bfd3`) y `aries-open-driver` (`13c3856`). Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no se detallan en la información disponible.

## Capacidades

- Generación de texto en 12 idiomas (en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th).
- Conversación multi-turno mediante plantilla de chat, aplicada por `aries-rt` v0.2.1 o posterior con la opción `--chat`.
- Inferencia local sobre NPU dedicada con prefill por lotes y decodificación voraz (greedy) en la configuración publicada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento visible: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en dispositivos con NPU ARIES: el modelo aplica plantilla de chat y mantiene la búsqueda de contexto del modelo base; adecuado para entornos sin GPU y con presupuesto de potencia reducido (24,06 W medidos).
- Clasificación y anonimización de documentos confidenciales en el borde: al ejecutarse íntegramente en local sin salida a red, permite procesar texto sensible sin salir del dispositivo.
- Atención al cliente automática multi-turno en inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita o tailandés, aprovechando los 12 idiomas declarados.
- Generación de borradores y resúmenes en aplicaciones de escritorio: con TTFT de 140,8 ms para 128 tokens, el modelo ofrece una experiencia interactiva aceptable para un LLM de 1.7B en NPU.
- Integración en pipelines de preprocesamiento de texto: traducción o reformateo entre idiomas en un caja ligera con NPU, sin necesidad de servidor GPU.
- Pruebas de cuantización y despliegue de modelos Liquid en hardware alternativo: el paquete sirve como referencia reproducible para validar la fidelidad de la cuantización W8A16 frente al FP32 (KL 0,0023 en WikiText-2).

## Benchmarks y rendimiento

| Metrica | Valor | Referencia / condiciones |
|---|---|---|
| WikiText-2 KL | 0,0023 | 256 tokens, frente a HF FP32 |
| WikiText-2 top-1 | 97,27 % | Coincidencia con modelo FP32 |
| Chat EN+KO KL | 0,0031 | 256 tokens, prompts de chat EN+KO |
| Chat EN+KO top-1 | 96,48 % | Coincidencia con modelo FP32 |
| Throughput decodificación | 30,41 tok/s | `tg128`, MLA100, greedy, 8 núcleos |
| TTFT a 128 tokens | 140,8 ms | MLA100, prefill Global8 M=64 |
| Potencia | 24,06 W | MLA100 PCIe 4.0 x8 |
| Energía por token | 0,791 J/tok | MLA100 PCIe 4.0 x8 |
| Tamaño en disco | 2,30 GB | `lfm3_1p7b_w8a16o16_global8.mxqpack` |
| DRAM del NPU | 1,63 GiB | Configuración Global8 |

No se publican benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible; las métricas son de fidelidad frente al modelo FP32 y de rendimiento en el hardware.

## Requisitos de hardware

- Hardware objetivo: NPU Mobilint ARIES MLA100 con interfaz PCIe 4.0 x8, firmware 1.2.8.
- DRAM residente en el NPU: 1,63 GiB para el bundle Global8.
- Almacenamiento: 2,30 GB para el archivo `.mxqpack`.
- Plataforma de medidas: Ryzen 5 9600X con 64 GB DDR5, Ubuntu 26.04.1 LTS.
- Cabe en GPU consumer: no aplica; el formato `.mxqpack` es específico del NPU MLA100 y no se ejecuta en CUDA.
- Opciones de despliegue: `aries-rt` v0.2.1 o posterior con `aries-open-driver`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 30,41 tok/s en `tg128`, TTFT de 140,8 ms a 128 tokens, 24,06 W y 0,791 J/token.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Hardware | Licencia |
|---|---|---|---|---|---|
| LFM3-1.7B-Mobilint-ARIES | 1.7B | No disponible | `.mxqpack` | NPU MLA100 | LFM Open License v1.0 |
| LiquidAI/LFM3-1.7B | 1.7B | No disponible | BF16 (safetensors) | GPU/CPU genérica | LFM Open License v1.0 |
| Alternativa cuantizada en GGUF W8 | no disponible | no disponible | GGUF | CPU/GPU consumer | depende del repositorio |

La comparación directa con otros aceleradores NPU (Hailo, Rockchip) o con variantes GGUF del mismo modelo base no está documentada en la información disponible.

## Limitaciones y advertencias

- Restricción de licencia: uso comercial por entidades con 10 millones de dólares o más de ingresos anuales requiere licencia separada de Liquid AI, Inc.
- El paquete es un proyecto comunitario de Xylolabs, no afiliado ni respaldado por Mobilint, Inc.; Mobilint y ARIES son marcas registradas de Mobilint.
- Dependencia de hardware y software muy específicos: solo se ejecuta en NPU MLA100 con el stack `aries-open-runtime` (v0.2.1 o posterior); no hay portabilidad a CUDA, ROCm o CPU.
- Versiones anteriores de `aries-rt` a la v0.2.1 no aplican correctamente la plantilla de chat al usar `--chat`.
- Riesgo de alucinación: inherente a un LLM de 1.7B; los datos de fidelidad publicados solo cubren WikiText-2 y prompts de chat EN+KO, no tareas abiertas.
- La longitud de contexto, el procedimiento de entrenamiento y los datos de evaluación de tareas no están documentados en la información disponible.
- Los benchmarks publicados son de cuantización y rendimiento; no sustituyen a evaluaciones de calidad en tareas como razonamiento, código o matemáticas.
- Sesgos: no se documentan sesgos específicos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LFM3-1.7B-Mobilint-ARIES
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Compilador ARIES: https://github.com/XylolabsInc/aries-open-compiler
- Runtime ARIES: https://github.com/XylolabsInc/aries-open-runtime
- Driver ARIES: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks NPU: https://github.com/XylolabsInc/npu-benchmarks
- Paper (tag arxiv): 2612.00514
- Documentación Liquid: https://docs.liquid.ai/lfm/getting-started/welcome
- Playground Liquid: https://playground.liquid.ai/
- Consola API Liquid: https://console.liquid.ai/dashboard

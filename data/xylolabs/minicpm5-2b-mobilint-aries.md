# Xylolabs/MiniCPM5-2B-Mobilint-ARIES

## Resumen

MiniCPM5-2B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo openbmb/MiniCPM5-2B, preparado por Xylolabs Inc. para su ejecución en el acelerador NPU Mobilint ARIES (MLA100). No es un modelo nuevo: es una conversión del checkpoint base (commit `d51d4c66ed`) a un formato propietario de pesos que puede cargarse con el runtime `aries-rt` sobre el driver `/dev/aries0`. La cuantización aplicada es W8A16 con esquema Global8, lo que reduce el tamaño del repo a 2,8 GB.

El modelo base MiniCPM5-2B es un transformer denso de 2.000 millones de parámetros de la serie MiniCPM5 de OpenBMB, pensado para despliegue local y en dispositivo. Según la model card del autor, alcanza rendimiento SOTA en su clase de 2B y compite con modelos de 4B en tareas de código, matemáticas, contexto largo, uso de herramientas y agentes.

Su relevancia es acotada: sirve para quien quiera ejecutar MiniCPM5-2B sobre hardware NPU de Mobilint con un runtime concreto, no para despliegue general en GPU. El proyecto es comunitario e independiente de Mobilint, Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base MiniCPM5-2B); empaquetado `.mxqpack` para NPU Mobilint ARIES MLA100 |
| Parametros totales | 2B (según nombre y model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | W8A16 con esquema Global8 (pesos 8 bits, activaciones 16 bits, salidas 16 bits) |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle propietario para `aries-rt`); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 2B parámetros de la familia MiniCPM5 de OpenBMB, que escala la receta de entrenamiento de MiniCPM5-1B. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. La model card del modelo base menciona el MiniCPM Tech Report (arXiv:2506.07900) como referencia técnica.

La contribución específica de este repositorio es la cuantización y el empaquetado: se generó con `aries-open-compiler` (commit `ce5b43b`) para `aries-open-runtime` (>= `2933c50`) y `aries-open-driver` (`13c3856`). El bundle W8A16 Global8 ocupa 2,83 GB en disco y 2,12 GiB de DRAM en la NPU. Las métricas de calidad frente a FP32 de Hugging Face son Wiki KL 0,0043 (95,31 % top-1) y Chat KL 0,0073 (95,70 % top-1), medidas sobre WikiText-2 de 256 tokens y prompts de chat EN+KO.

## Capacidades

- Generación de texto en inglés, chino y multilingüe.
- Razonamiento, código, matemáticas, comprensión de contexto largo, uso de herramientas y tareas agénticas, según la model card del modelo base.
- Soporte de tool calling / function calling (declarado en la model card del base).
- Modo chat mediante la opción `--chat` de `aries-rt pack-llm`.
- Ejecución exclusiva sobre NPU Mobilint MLA100 a través de `aries-rt`; no hay soporte documentado para GPU, CPU ni otros backends en esta información.
- No se documentan capacidades de visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Inferencia local en hardware Mobilint: ejecutar MiniCPM5-2B en una NPU MLA100 con el runtime `aries-rt`, útil en entornos donde se quiere descargar la inferencia de la CPU o GPU principal.
- Asistentes de chat en inglés y chino: el bundle incluye modo chat (`--chat`) y prompts multilingües; adecuado para asistentes conversacionales de baja latencia en dispositivo.
- Despliegue en entornos con restricciones de consumo: la medición reporta 24,01 W activos y 1,069 J/token, lo que lo hace apto para sistemas con presupuesto energético ajustado.
- Evaluación de cuantización: comparar la calidad W8A16 Global8 frente a FP32 usando las métricas KL y top-1 publicadas en BENCHMARKS.md.
- Prototipado de pipelines de generación de texto con tool calling sobre NPU, aprovechando las capacidades del modelo base.
- Investigación en eficiencia de hardware: el repo incluye hashes SHA-256, manifiesto y benchmarks reproducibles para estudiar el compromiso precisión/rendimiento en NPU.

## Benchmarks y rendimiento

Datos medidos en Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificación greedy, prefill batcheado Global8 de 8 núcleos con M=64) frente a FP32 de Hugging Face:

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano en disco | 2,83 GB |
| DRAM en NPU | 2,12 GiB |
| Wiki KL | 0,0043 (95,31 % top-1) |
| Chat KL | 0,0073 (95,70 % top-1) |
| Throughput | 22,47 tok/s (`tg128`) |
| TTFT@13 | 101,3 ms |
| Consumo activo | 24,01 W |
| Energia por token | 1,069 J/tok |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU Mobilint MLA100 (ARIES) obligatoria; el bundle `.mxqpack` no es portable a otros aceleradores.
- DRAM en NPU: 2,12 GiB para el bundle W8A16 Global8.
- Requiere `aries-open-driver` y `aries-rt` de `aries-open-runtime` (>= `2933c50`) sobre `/dev/aries0`.
- No cabe en GPU de consumo: el formato no es compatible con CUDA, llama.cpp, vLLM, Ollama ni TGI según la información disponible.
- Rendimiento medido: 22,47 tok/s en `tg128`, TTFT de 101,3 ms, 24,01 W activos y 1,069 J/token.
- Entorno de referencia: Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, PCIe 4.0 x8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Mobilint-ARIES | 2B | No disponible | `.mxqpack` (NPU) | Apache-2.0 | Hugging Face, runtime `aries-rt` |
| openbmb/MiniCPM5-2B | 2B | No disponible | Safetensors (FP32/BF16) | Apache-2.0 | Hugging Face, backends estándar |
| openbmb/MiniCPM5-1B | 1B | No disponible | Safetensors | Apache-2.0 | Hugging Face |

La comparativa con modelos de otras familias (por ejemplo, Qwen o Llama de 2B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El bundle solo funciona en NPU Mobilint MLA100 con el runtime y driver específicos; no es un formato estándar ni portable.
- La cuantización W8A16 introduce una pérdida de calidad medible (KL 0,0043 en Wiki, 0,0073 en chat); no es equivalente a FP32.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario e independiente: no está afiliado, respaldado ni patrocinado por Mobilint, Inc.; "Mobilint" y "ARIES" son marcas de Mobilint.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- No se documentan capacidades de visión, audio ni modo thinking; no asumir que el modelo base las tenga.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-Mobilint-ARIES
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver: https://github.com/XylolabsInc/aries-open-driver
- Benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- MiniCPM Tech Report: https://arxiv.org/pdf/2506.07900
- Repo MiniCPM: https://github.com/OpenBMB/MiniCPM
- Wiki MiniCPM: https://openbmb.cn/docs/
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo

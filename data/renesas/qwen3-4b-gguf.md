# Renesas/Qwen3-4B-GGUF

## Resumen

Repositorio de despliegue de Qwen3-4B en formato GGUF para la NPU NPX6 del SoC Renesas R-Car X5H, publicado por Renesas con el SDK NPX_Toolkit (una versión de llama.cpp con backend de NPU). No contiene pesos propios: enlaza el GGUF FP16 publicado por ggml-org en el commit exacto con el que se midieron los resultados. El modelo base es Qwen/Qwen3-4B, un transformer denso de 4.000 millones de parámetros con licencia Apache 2.0.

Su relevancia es de integración hardware-software: demuestra la ejecución de un LLM de 4B en una NPU embebida de 12 núcleos a 1066 MHz con 18 GB de memoria asignada, ofreciendo métricas reproducibles de decodificación y prefill, así como una comparativa de precisión entre FP16 y cuantización W8A8 (KL divergence frente a CPU en F32). Es un caso práctico de inferencia local en automoción/embebido sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-4B); ejecución vía llama.cpp con backend NPU (NPX6) |
| Parametros totales | 4B (modelo base Qwen/Qwen3-4B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo del SDK (contexto máximo del modelo base: no disponible en la información proporcionada) |
| Tipos de cuantizacion | FP16 (GGUF) y W8A8 (cuantización en carga mediante `NPX_W8A8=1`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (FP16 enlazado desde ggml-org/Qwen3-4B-GGUF, commit `2f3b082`) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-4B, un transformer denso de 4.000 millones de parámetros desarrollado por Alibaba Qwen. Este repositorio no entrena ni modifica pesos: es un paquete de despliegue que documenta la ejecución del GGUF FP16 sobre la NPU NPX6 del R-Car X5H con NPX_Toolkit 1.0-rc5, un fork de llama.cpp con backend NPU que expone `llama-cli`, `llama-server` (API compatible con OpenAI) y `llama-bench`.

La innovación destacable es la cuantización W8A8 aplicada en tiempo de carga sobre el fichero FP16, con métricas de fidelidad publicadas: KL divergence de 0,00011 (FP16) y 0,039 (W8A8) frente a CPU en F32, y coincidencia del token top-1 del 99,3% (FP16) y 94,6% (W8A8). Los datos de entrenamiento del modelo base no se detallan en la información proporcionada.

## Capacidades

- Generación de texto autoregresiva (pipeline `text-generation`).
- Inferencia en NPU NPX6 (12 núcleos, 1066 MHz) mediante NPX_Toolkit, con soporte de flash attention (`-fa on`) y memoria configurable (`NPX_MEMORY_MB`).
- Servidor compatible con la API de OpenAI vía `llama-server`, lo que permite integrarlo en aplicaciones existentes sin adaptadores propietarios.
- Ejecución en precisión FP16 y W8A8 con cuantización en carga.
- Benchmarking integrado con `llama-bench` y evaluación de perplejidad/KL con `llama-perplexity`.
- Capacidades específicas del modelo base Qwen3-4B (razonamiento, código, tool calling, etiquetas think): no verificadas en esta información, aunque heredadas del modelo base.

## Casos de uso

- Asistentes embebidos en vehículo: el modelo se ejecuta en la NPU del R-Car X5H sin GPU externa, con 6,91 tok/s en FP16 y 4,64 tok/s con 2048 tokens en caché, adecuado para interacción por voz o texto en cabina.
- Generación de resúmenes y clasificación de documentos en el borde: el prefill de 449 tok/s (FP16) permite procesar prompts de 512 tokens en poco más de un segundo antes de la generación.
- Servidor local con API OpenAI: `llama-server` expone un endpoint compatible que permite conectar clientes existentes (chatbots, pipelines de datos) a la NPU del dispositivo.
- Prototipado de pipelines de IA en automoción: útil para validar latencia y precisión (KL divergence, coincidencia top-1) antes de portar a producción o comparar contra ejecución en CPU.
- Control de calidad de cuantización: el script de `llama-perplexity --kl-divergence` permite comparar FP16 y W8A8 y decidir el compromiso velocidad/precisión (10,0 tok/s frente a 6,91 tok/s con 0,039 de KL).
- Evaluación comparativa de modelos en hardware Renesas: el repositorio enlaza al Renesas AI Dashboard para comparar este modelo con otros sobre el mismo SoC.

## Benchmarks y rendimiento

Mediciones sobre una instancia NPU NPX6 (12 núcleos, 1066 MHz), batch 1:

| SDK | Precisión | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL divergence vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 6,91 | 449 | 0,00011 | 99,3% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 10,0 | 430 | 0,039 | 94,6% |

Con 2048 tokens ya en caché:

| SDK | Precisión | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 4,64 | 288 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 5,89 | 285 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU NPX6 del SoC Renesas R-Car X5H, con 12 núcleos a 1066 MHz y 18 GB de memoria asignada (`NPX_MEMORY_MB=18432` en los ejemplos).
- No se indica compatibilidad con GPU de consumo (RTX 4090, etc.); el paquete está orientado a la NPU Renesas.
- Despliegue: SDK NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`), obtenido del portal seguro de Renesas (myRenesas). Incluye `llama-cli`, `llama-server` y `llama-bench`.
- Requisito de software: xOS v4.32 y driver de NPU cargado.
- Fichero de pesos: GGUF FP16 descargado de ggml-org/Qwen3-4B-GGUF en el commit `2f3b082` (SHA-256 `086aef7f...bbe4674`).
- Throughput/latencia: 6,91 tok/s decode y 449 tok/s prefill en FP16; 10,0 tok/s decode y 430 tok/s prefill en W8A8 (batch 1, 512 tokens).

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la información proporcionada. El repositorio enlaza al Renesas AI Dashboard para comparar este modelo con otros ejecutados sobre el mismo SoC, pero no se incluyen los valores en la información disponible.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de un fichero GGUF externo (ggml-org/Qwen3-4B-GGUF) y de un commit concreto; si ese fichero cambia o desaparece, el despliegue se ve afectado.
- El SDK NPX_Toolkit se distribuye por portal seguro con login myRenesas, lo que limita la reproducibilidad pública.
- Las métricas son específicas de una NPU NPX6 (12 núcleos, 1066 MHz) y no son extrapolables a otras configuraciones.
- Con 2048 tokens en caché la decodificación cae a 4,64 tok/s (FP16) y 5,89 tok/s (W8A8), lo que puede ser insuficiente para aplicaciones interactivas exigentes.
- La cuantización W8A8 introduce una KL divergence de 0,039 y reduce la coincidencia top-1 al 94,6%: puede degradar tareas sensibles a la precisión.
- No se documentan sesgos, riesgo de alucinación ni idiomas soportados en esta información.
- Licencia Apache 2.0 del modelo base: permite uso comercial, pero conviene revisar los términos del SDK NPX_Toolkit y del portal Renesas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Qwen3-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- GGUF FP16 (ggml-org): https://huggingface.co/ggml-org/Qwen3-4B-GGUF/blob/2f3b082b1356a6123f7ed71e65aea340da25d53c/Qwen3-4B-f16.gguf
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Renesas Electronics: https://www.renesas.com/en

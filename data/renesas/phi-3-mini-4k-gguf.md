# Renesas/Phi-3-mini-4k-GGUF

## Resumen

Renesas/Phi-3-mini-4k-GGUF es una distribución cuantizada de microsoft/Phi-3-mini-4k-instruct orientada al acelerador NPU NPX6 del SoC Renesas R-Car X5H, publicada por Renesas con su SDK NPX_Toolkit (llama.cpp con backend de NPU). El modelo base es un transformer denso de 3.821.079.552 parámetros (3.8B) con ventana de contexto de 4.096 tokens, originalmente entrenado por Microsoft para generación de texto conversacional, razonamiento y código.

El aporte de este repositorio es un archivo GGUF en precisión W8A8 (Q8_0 con una escala por fila, manteniendo `ffn_down` en FP16) generado a partir del GGUF FP16 oficial de Microsoft con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16`. En una instancia NPX6 (12 núcleos a 1066 MHz, batch 1) el modelo alcanza 8,24 tok/s en decodificación con W8A8 frente a 6,35 tok/s en FP16, con una divergencia KL de 0,018 respecto a CPU FP32 y un 96,2% de coincidencia en el token top.

Es relevante para desarrolladores de sistemas embebidos y automoción que necesitan ejecutar un LLM de 3,8B en hardware R-Car X5H sin GPU, con API compatible con OpenAI (`llama-server`) y herramientas de medición (`llama-bench`, `llama-perplexity`). La licencia MIT del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Phi-3-mini-4k-instruct) |
| Parámetros totales | 3.821.079.552 (3,8B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (según nombre del modelo base; en las pruebas se usa `-c 4096`) |
| Tipos de cuantización | FP16 (GGUF de Microsoft) y W8A8 / Q8_0 row-scale con `ffn_down` en FP16 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (compatible con llama.cpp y backend NPU de NPX_Toolkit) |

## Arquitectura y entrenamiento

El repositorio no documenta detalles de entrenamiento propios: es una conversión/cuantización del modelo base microsoft/Phi-3-mini-4k-instruct. La arquitectura es un transformer denso de 3,8B parámetros con contexto de 4.096 tokens, ajustado para instrucciones (variante `-instruct`). Los datos de entrenamiento, número de tokens, composición del dataset y si hubo RLHF o DPO no están disponibles en la información proporcionada y deben consultarse en la model card de Microsoft.

La innovación técnica de esta ficha está en la cuantización W8A8: pesos en enteros de 8 bits con una escala por fila y la proyección `ffn_down` mantenida en FP16 para preservar calidad. El archivo se genera de forma reproducible con `llama-quantize --q8-0-row-scale --tensor-type ffn_down=f16` y se verifica por SHA-256. El SDK NPX_Toolkit expone además la variable `NPX_W8A8=1` para cuantizar al cargar desde el GGUF FP16; el archivo W8A8 pregenerado se validó contra esa ejecución con una perplejidad dentro del 2% o inferior.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y otros idiomas (los idiomas concretos no están listados en la información disponible).
- Razonamiento, matemáticas y generación de código, heredados de Phi-3-mini-4k-instruct.
- Ejecución en NPU NPX6 del R-Car X5H mediante llama.cpp con backend NPU.
- Servidor con API compatible con OpenAI (`llama-server` del NPX_Toolkit).
- Herramientas de evaluación y rendimiento: `llama-cli`, `llama-bench`, `llama-perplexity --kl-divergence`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible (el modelo base es solo texto).

## Casos de uso

- Asistente conversacional embebido en el R-Car X5H: el modelo corre en la NPU NPX6 con 4.096 tokens de contexto y `llama-server` expone una API compatible con OpenAI, lo que permite integrarlo en la interfaz de voz o HMI del vehículo sin depender de la nube.
- Generación de código en herramientas de desarrollo para automoción: con 3,8B parámetros y contexto de 4K puede autocompletar y explicar fragmentos de código en un entorno de desarrollo integrado local.
- Razonamiento y resolución de problemas matemáticos en un asistente técnico: Phi-3-mini-4k-instruct está ajustado para instrucciones y tareas de razonamiento, adecuado para consultas de cálculo y explicaciones paso a paso.
- Chat de soporte técnico en el propio vehículo o equipo: la ventana de 4.096 tokens permite mantener conversaciones multi-turno con historial moderado y el modelo cabe en el presupuesto de memoria de la NPU (`NPX_MEMORY_MB=18432` en las pruebas).
- Evaluación comparativa de modelos en hardware Renesas: el repositorio incluye comandos `llama-bench` y `llama-perplexity` para medir throughput, latencia y divergencia KL frente a CPU FP32, útil para seleccionar modelos en el Renesas AI Dashboard.
- Validación de cuantización en producción: el flujo reproducible (descarga del FP16 de Microsoft, generación del W8A8, verificación SHA-256) permite auditar que los pesos desplegados coinciden con los medidos y cumplir requisitos de trazabilidad.
- Prototipado de aplicaciones de texto en el borde: con 8,24 tok/s de decodificación en W8A8 y 365 tok/s de prefill para un prompt de 512 tokens, es viable para asistentes de resumen, clasificación o extracción de información en el dispositivo.

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPX6 del R-Car X5H (12 núcleos, 1066 MHz), batch 1, con `llama-bench` (pp512 prefill, tg64 decode) y `llama-perplexity --kl-divergence` frente a CPU FP32 (6 x 256 tokens):

| SDK | Precisión | Decode (tok/s) | Prefill 512 tokens (tok/s) | Divergencia KL vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 6,35 | 367 | 0,0002 | 99,5% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 8,24 | 365 | 0,018 | 96,2% |

Con 2.048 tokens ya en caché:

| SDK | Precisión | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 229 | 2,62 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 227 | 2,91 |

Nota: los benchmarks de referencia del modelo base (MMLU, HumanEval, GSM8K) no se reproducen en la información proporcionada; deben consultarse en la model card de microsoft/Phi-3-mini-4k-instruct.

## Requisitos de hardware

- Hardware objetivo: NPU NPX6 del Renesas R-Car X5H (12 núcleos a 1066 MHz), con el driver de NPU cargado y xOS v4.32 según las pruebas del SDK.
- Presupuesto de memoria NPU: las ejecuciones usan `NPX_MEMORY_MB=18432` (18 GB reservados).
- Tamaño del repositorio: 4,8 GB en total; el GGUF FP16 de Microsoft se descarga aparte.
- GPU de consumo: no aplica; el despliegue documentado es en la NPU del SoC, no en GPU NVIDIA/AMD.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, disponible en el portal seguro de Renesas con login myRenesas), con `llama-cli`, `llama-server` (API compatible OpenAI) y `llama-bench`. El GGUF FP16 también es compatible con llama.cpp estándar.
- Latencia y throughput: ver tabla de benchmarks (8,24 tok/s decode W8A8, 365 tok/s prefill de 512 tokens, batch 1).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Renesas/Phi-3-mini-4k-GGUF | 3,8B | 4.096 tokens | FP16 y W8A8 (Q8_0 row-scale) | MIT | Hugging Face (Renesas) |
| microsoft/Phi-3-mini-4k-instruct | 3,8B | 4.096 tokens | FP16/BF16, GGUF oficial | MIT | Hugging Face (Microsoft) |
| microsoft/Phi-3-mini-4k-instruct-gguf | 3,8B | 4.096 tokens | GGUF (incluye FP16 medido) | MIT | Hugging Face (Microsoft) |

No se dispone en la información proporcionada de benchmarks comparativos frente a modelos de 3-4B de otros fabricantes (Llama 3.2 3B, Qwen2.5 3B, Gemma 2 2B); no disponibles.

## Limitaciones y advertencias

- Sesgos: no se documentan en la información disponible; hereda los sesgos del modelo base Phi-3-mini de Microsoft.
- Riesgo de alucinación: es un LLM de 3,8B con contexto de 4.096 tokens; la cuantización W8A8 introduce una divergencia KL de 0,018 y un 96,2% de coincidencia en el token top, por lo que puede haber degradación perceptible en tareas sensibles a precisión.
- Contexto limitado: 4.096 tokens; con 2.048 tokens en caché la decodificación cae a aproximadamente 2,9 tok/s.
- Idiomas: no se lista la cobertura lingüística en el repositorio; verificar en la model card de Microsoft antes de desplegar en idiomas distintos del inglés.
- Licencia: MIT, sin restricciones conocidas para uso comercial; se requiere conservar `LICENSE` y `NOTICE.md` del repositorio.
- Dependencia de hardware y SDK: la ejecución optimizada depende del NPX_Toolkit (distribución privada con login myRenesas), xOS v4.32 y del driver NPU; no hay paquetes públicos abiertos del SDK en el repositorio.
- Trazabilidad: verificar siempre los SHA-256 publicados antes de desplegar, tanto del GGUF FP16 como del W8A8.
- Tool calling / agentes: no hay evidencia en la información disponible de soporte nativo; no asumirlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Renesas/Phi-3-mini-4k-GGUF
- Modelo base: https://huggingface.co/microsoft/Phi-3-mini-4k-instruct
- GGUF FP16 de Microsoft (commit medido): https://huggingface.co/microsoft/Phi-3-mini-4k-instruct-gguf/blob/a64113399c2f6b8ad3e11c394733a2ddadaa7f33/Phi-3-mini-4k-instruct-fp16.gguf
- NPX_Toolkit (Space): https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guía de inicio de NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI: https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia MIT: https://opensource.org/license/mit

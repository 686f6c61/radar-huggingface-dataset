# Renesas/DeepSeek-R1-Distill-Qwen-1.5B-GGUF

## Resumen

DeepSeek-R1-Distill-Qwen-1.5B-GGUF es un repositorio de Renesas que documenta la ejecución del modelo DeepSeek-R1-Distill-Qwen-1.5B (destilado de la familia DeepSeek-R1 sobre la base Qwen 1.5B) en la NPU NPX6 del sistema en chip Renesas R-Car X5H mediante el SDK NPX_Toolkit. No contiene pesos propios: el archivo GGUF FP16 es público y procede de `bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF`, fijado a un commit concreto con su hash SHA-256 para garantizar reproducibilidad.

La relevancia de esta ficha radica en que aporta números de rendimiento reales y verificables sobre hardware automovilístico y de borde: 17,5 tok/s en decodificación en FP16 y 24,4 tok/s en W8A8 con una única instancia NPX6 de 12 núcleos a 1066 MHz, con una divergencia KL frente a CPU F32 de 0,00056 (FP16) y 0,027 (W8A8). Además, detalla el procedimiento exacto de despliegue con llama.cpp modificado (llama-cli, llama-server con API compatible con OpenAI y llama-bench), lo que permite reproducir las mediciones.

El modelo subyacente es un transformer de 1.500 millones de parámetros, destilado con razonamiento de tipo chain-of-thought (etiquetas think), con licencia MIT, adecuado para inferencia en entornos con restricciones de memoria y cómputo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (destilado de DeepSeek-R1 sobre Qwen 1.5B) |
| Parámetros totales | 1.500 millones |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 4096 tokens en los ejemplos de despliegue (los benchmarks incluyen caché de 2048 tokens); límite máximo no disponible |
| Tipos de cuantización | FP16 (GGUF) y W8A8 on-the-fly con `NPX_W8A8=1` |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | MIT |
| Formato de pesos | GGUF (FP16); W8A8 se genera al cargar el modelo, no hay archivo pre-cuantizado |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-R1-Distill-Qwen-1.5B, un transformer denso de 1.500 millones de parámetros obtenido por destilación de DeepSeek-R1 sobre Qwen 1.5B, con entrenamiento orientado a razonamiento que emplea etiquetas think en la salida. Los detalles exactos de composición del dataset, número de tokens de entrenamiento y si hubo RLHF/DPO no están disponibles en la información proporcionada.

Este repositorio no aporta un entrenamiento nuevo, sino una integración y validación de ejecución en el backend NPU de llama.cpp para el R-Car X5H: el SDK cuantiza el archivo FP16 al vuelo a W8A8 cuando se activa `NPX_W8A8=1`, y las mediciones publicadas cuantifican tanto la velocidad (decode y prefill) como la degradación de precisión mediante divergencia KL frente a CPU en F32 sobre 6 ventanas de 256 tokens.

## Capacidades

- Generación de texto autoregresiva y razonamiento con cadena de pensamiento (etiquetas think) heredadas de DeepSeek-R1.
- Capacidad de razonamiento matemático y de código (el original DeepSeek-R1 es conocido por tareas de matemáticas y programación; no hay evaluación publicada aquí en este repositorio).
- Inferencia con contexto de hasta 4096 tokens en las configuraciones de ejemplo, con soporte de `-fa on` (flash attention) en el backend.
- Despliegue como servidor con API compatible con OpenAI (`llama-server`), lo que faculta integración directa con clientes existentes.
- Soporte de tool calling, agentes y multilingüismo: no disponible explícitamente en la información proporcionada.
- Modo de pensamiento: el modelo base produce trazas de razonamiento mediante etiquetas think.

## Casos de uso

- **Asistente embarcado en automoción con NPU dedicada**: el modelo se ejecuta en la NPU NPX6 del R-Car X5H sin cargar la CPU, con 17,5 tok/s en FP16 o 24,4 tok/s en W8A8, adecuado para asistentes de voz embarcados con respuestas de baja latencia.
- **Razonamiento en el borde con memoria restringida**: 1.500 millones de parámetros en FP16 y cuantización W8A8 al cargar permiten ejecutar inferencia en un entorno con 18432 MB reservados en NPU (`NPX_MEMORY_MB=18432`), apto para plataformas automovilísticas con presupuesto de memoria acotado.
- **Servicio de chat interno con API OpenAI-compatible**: `llama-server` del NPX_Toolkit expone una API compatible con OpenAI, de modo que aplicaciones existentes pueden apuntar al endpoint local sin cambios de cliente.
- **Generación de borradores técnicos y resúmenes en texto**: con prefill de 1318 tok/s (512 tokens) en FP16, el modelo procesa rápidamente documentos de entrada medianos antes de generar respuestas, útil en procesamiento de tickets o informes.
- **Benchmark reproducible de modelos en hardware Renesas**: la model card incluye comandos exactos de `llama-bench` y `llama-perplexity` con hashes y revisiones, lo que permite validar regresiones entre versiones del SDK o del modelo.
- **Razonamiento de múltiples pasos en tareas de puzzles y planificación simple**: las trazas con etiquetas think (heredadas de DeepSeek-R1) son apropiadas para tareas de razonamiento sobre contextos cortos en entornos offline.

## Benchmarks y rendimiento

| SDK | Precisión | Decode (tok/s) | Prefill 512 tokens (tok/s) | KL div. vs CPU F32 | Mismo token top |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 17,5 | 1318 | 0,00056 | 99,5% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 24,4 | 1178 | 0,027 | 92,7% |

Condiciones adicionales con 2048 tokens ya en caché:

| SDK | Precisión | Prefill (tok/s) | Decode (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 877 | 14,0 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 830 | 18,2 |

Mediciones con `llama-bench` pp512 y tg64, sobre una instancia NPX6 de 12 núcleos a 1066 MHz y batch 1. La evaluación de precisión emplea `llama-perplexity --kl-divergence` frente a CPU en F32 sobre 6 ventanas de 256 tokens. No hay benchmarks de precisión (MMLU, HumanEval, GSM8K) publicados en la información disponible.

## Requisitos de hardware

- **Hardware de referencia**: Renesas R-Car X5H con una instancia NPX6 NPU (12 núcleos, 1066 MHz), xOS v4.32.
- **Memoria reservada en el ejemplo**: `NPX_MEMORY_MB=18432` (18 GB) en los comandos documentados para FP16 y W8A8.
- **VRAM/GPU consumer**: no disponible. El despliegue documentado apunta a NPU embarcada, no a GPU de escritorio; el archivo GGUF FP16 sí puede ejecutarse en llama.cpp estándar en CPU o GPU, pero no hay cifras publicadas en esta ficha.
- **Opciones de despliegue**: NPX_Toolkit (llama.cpp con backend NPU), que incluye `llama-cli`, `llama-server` (API compatible con OpenAI) y `llama-bench`. El SDK se obtiene en el portal seguro de Renesas (myRenesas) en el paquete `npx-llm-b001-1.0-rc5.tgz` con SHA-256 `f098788c5e6cfa8076497356e06d0c4ed2c8cf7bcec59f427416ca1a096d7d3c`.
- **Rendimiento**: ver tabla de benchmarks (17,5 / 24,4 tok/s en decode; 1318 / 1178 tok/s en prefill de 512 tokens).
- **Requisito de sistema**: el driver de la NPU debe cargarse antes de la ejecución y `--list-devices` debe listar NPX.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-R1-Distill-Qwen-1.5B (origen) | 1,5B | no disponible en esta ficha | Base del destilado; sin cifras aquí | MIT | Hugging Face, público |
| DeepSeek-R1-Distill-Qwen-1.5B-GGUF (bartowski) | 1,5B | no disponible en esta ficha | Mismos pesos que el archivo medido | MIT | Hugging Face, público |
| Renesas/DeepSeek-R1-Distill-Qwen-1.5B-GGUF (esta ficha) | 1,5B | hasta 4096 en ejemplos | 17,5 tok/s FP16 y 24,4 tok/s W8A8 en NPX6 | MIT | Hugging Face (repositorio de documentación); SDK tras login |

No se dispone de datos de benchmarks (MMLU, HumanEval, GSM8K) para comparar la precisión entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- **Sin pesos propios**: el repositorio no contiene archivos de pesos; la ejecución depende de descargar el GGUF FP16 de `bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF` en el commit `9cc28b17e86fa2415fcb070f8ee5ec27c965aa61` y verificar el SHA-256 `c96782c9c74110d23da375c0194dd0e5d05a10b8dd475d87972b97022b5ac9d4`.
- **Dependencia del SDK y del portal seguro**: el NPX_Toolkit se descarga tras login en myRenesas; no es un paquete público directo, lo que complica la reproducibilidad externa.
- **Precisión en W8A8**: la cuantización reduce la coincidencia del token top al 92,7% y eleva la divergencia KL a 0,027; evaluar impacto en tareas sensibles antes de usarla en producción.
- **Contexto efectivo**: las cifras decaen con caché de 2048 tokens (decode 14,0 tok/s en FP16); contextos largos penalizan el rendimiento.
- **Hardware específico**: los números solo están verificados en el R-Car X5H con xOS v4.32; no hay datos para GPU o CPU.
- **Idiomas y sesgos**: no hay información sobre idiomas soportados ni evaluación de sesgos; no asumir cobertura multilingüe.
- **Alucinación**: como modelo de 1,5B destilado con razonamiento, la precisión en dominios técnicos puede degradarse; requerirá validación en aplicaciones críticas.
- **Licencia**: MIT permite uso comercial y modificación, con obligación de conservar aviso de copyright y licencia.

## Enlaces

- Hugging Face (esta ficha): https://huggingface.co/Renesas/DeepSeek-R1-Distill-Qwen-1.5B-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- GGUF FP16 de referencia (bartowski): https://huggingface.co/bartowski/DeepSeek-R1-Distill-Qwen-1.5B-GGUF/blob/9cc28b17e86fa2415fcb070f8ee5ec27c965aa61/DeepSeek-R1-Distill-Qwen-1.5B-f16.gguf
- Portal seguro de Renesas (Gen5 R-Car X5x SW AI): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Licencia MIT: https://opensource.org/license/mit

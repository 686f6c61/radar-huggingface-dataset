# Renesas/Gemma-3-4B-it-GGUF

## Resumen

Renesas/Gemma-3-4B-it-GGUF es un repositorio de integración, no un modelo nuevo: publica las instrucciones, los checksums y los resultados de rendimiento de google/gemma-3-4b-it ejecutado sobre la NPU NPX6 del SoC Renesas R-Car X5H mediante NPX_Toolkit, un fork de llama.cpp con backend de NPU. El repositorio no contiene pesos; enlaza el GGUF FP16 y el mmproj (codificador de visión) publicados por ggml-org en la revisión exacta con la que se midieron los números.

El modelo base es un VLM (image-text-to-text) de 4B parámetros de Google, con licencia Gemma Terms of Use y acceso restringido (gated) en Hugging Face. La relevancia de esta ficha es que documenta por primera vez el rendimiento de Gemma 3 4B en hardware de automoción embebido: 7,58 tok/s en decodificación FP16 y 11,0 tok/s en W8A8 con una instancia NPX6 de 12 núcleos a 1066 MHz, además de un prefill de 309-356 tok/s para prompts de 512 tokens.

Está pensado para desarrolladores de sistemas embebidos y de automoción que quieran ejecutar un VLM localmente en el R-Car X5H sin GPU dedicada, usando el SDK NPX_Toolkit (llama-cli, llama-server con API compatible con OpenAI, llama-bench).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (VLM) del modelo base google/gemma-3-4b-it; no se detalla en la información disponible |
| Parametros totales | 4B (según el nombre del modelo base; cifra exacta no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo del SDK; la ventana nativa del modelo base no se indica en la información disponible |
| Tipos de cuantizacion | FP16 (GGUF f16) y W8A8 (cuantización en carga mediante NPX_W8A8=1; no hay fichero pre-cuantizado) |
| Idiomas soportados | No disponible |
| Licencia | Gemma Terms of Use (heredada del modelo base; acceso gated) |
| Formato de pesos | GGUF (FP16) + mmproj F16 para el codificador de visión |

## Arquitectura y entrenamiento

El repositorio no entrena ni modifica el modelo: es una guía de despliegue de google/gemma-3-4b-it sobre la NPU NPX6 del R-Car X5H. La arquitectura subyacente es la de Gemma 3 4B instruct, un transformer multimodal que acepta texto e imágenes (pipeline image-text-to-text) y que en este despliegue se ejecuta con llama.cpp adaptado por Renesas (NPX_Toolkit 1.0-rc5), con backend NPU y soporte de atención flash (`-fa on`), 4 hilos (`-t 4`) y gestión de memoria NPU de 18432 MB (`NPX_MEMORY_MB=18432`).

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) no se detallan en la información proporcionada. La innovación técnica destacable de este repositorio es la cuantización W8A8 en tiempo de carga: el SDK cuantiza el GGUF FP16 al cargar el modelo, sin necesidad de un fichero cuantizado aparte. La precisión se valida con `llama-perplexity --kl-divergence` frente a CPU en F32 (6 x 256 tokens), obteniendo una divergencia KL de 0,00024 en FP16 y 0,043 en W8A8, con coincidencia del token top-1 del 99,2% y 93,6% respectivamente.

## Capacidades

- Generación de texto e instrucciones (modelo instruct, `-it`).
- Comprensión de imágenes: descripción de imágenes mediante el mmproj (codificador de visión) con `llama-mtmd-cli` y el flag `--image`.
- Razonamiento y conversación multi-turno dentro de la ventana configurada (4096 tokens en los ejemplos).
- Ejecución en NPU embebida (NPX6, 12 núcleos, 1066 MHz) con backend de llama.cpp.
- Servidor con API compatible con OpenAI mediante `llama-server` del NPX_Toolkit.
- Medición de rendimiento integrada con `llama-bench` (prefill pp512 y decode tg64).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling y modo agente: no disponibles en la información proporcionada.

## Casos de uso

- Asistente visual en vehículo o cabina: el modelo puede describir escenas capturadas por cámara (por ejemplo, "Describe an image" con `llama-mtmd-cli --image photo.jpg`) ejecutándose íntegramente en la NPU del R-Car X5H, sin depender de conectividad ni de GPU externa.
- Inspección visual en producción embebida: análisis de imágenes de cámaras industriales para generar descripciones o alertas textuales con un prefill de 309-356 tok/s, adecuado para respuestas cortas en tiempo casi real.
- Asistente de voz/texto a bordo con API OpenAI: desplegando `llama-server` del NPX_Toolkit se expone un endpoint compatible con OpenAI que permite integrar el modelo en aplicaciones existentes del vehículo sin reescribir clientes.
- Evaluación de hardware para automoción: los datos de `llama-bench` (7,58 tok/s FP16, 11,0 tok/s W8A8 en decode; 309/356 tok/s en prefill pp512) permiten dimensionar presupuestos de latencia antes de comprometer un diseño con el SoC R-Car X5H.
- Documentación automática de imágenes en sistemas de registro: generar pies de foto o descripciones para archivos de imágenes capturadas por el sistema, con la ventaja de que todo el procesamiento permanece local en el dispositivo.
- Prototipado de asistentes multimodales en el board: usando `start-llama-cli.sh` y `start-llama-mtmd-cli.sh` con los ficheros verificados por SHA-256, se puede validar el comportamiento del VLM antes de integrarlo en la pila de software del vehículo.
- Comparación de precisión FP16 frente a W8A8: el repositorio facilita medir el compromiso entre velocidad (11,0 frente a 7,58 tok/s) y fidelidad (KL 0,043 frente a 0,00024) para elegir la configuración de producción.

## Benchmarks y rendimiento

Rendimiento medido en una instancia NPX6 (12 núcleos, 1066 MHz), batch 1, con NPX_Toolkit 1.0-rc5:

| SDK | Precisión | Decode (tok/s) | Prefill, prompt de 512 tokens (tok/s) | KL vs CPU F32 | Mismo token top-1 |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 7,58 | 309 | 0,00024 | 99,2% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 11,0 | 356 | 0,043 | 93,6% |

Con 2048 tokens ya en caché:

| SDK | Precisión | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 5,78 | 276 |
| NPX_Toolkit 1.0-rc5 | W8A8 | 7,59 | 308 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Renesas R-Car X5H con NPU NPX6 (12 núcleos, 1066 MHz), xOS v4.32 y driver de NPU cargado.
- Memoria NPU configurada en los ejemplos: `NPX_MEMORY_MB=18432` (18 GB) para FP16 y W8A8 con contexto de 4096 tokens.
- No cabe en GPU de consumo: el despliegue documentado es exclusivamente sobre la NPU del R-Car X5H; no se proporcionan requisitos de VRAM para GPU.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (`npx-llm-b001-1.0-rc5.tgz`, disponible en el portal seguro de Renesas con login myRenesas), que incluye `start-llama-cli.sh`, `start-llama-mtmd-cli.sh`, `start-llama-bench.sh` y `llama-server` con API compatible con OpenAI.
- Ficheros necesarios: `gemma-3-4b-it-f16.gguf` (SHA-256 `29f4b518...`) y `mmproj-model-f16.gguf` (SHA-256 `8c0fb064...`), ambos de ggml-org/gemma-3-4b-it-GGUF en la revisión `d097622`.
- Latencia y throughput: ver tabla de benchmarks (decode 7,58-11,0 tok/s; prefill 309-356 tok/s para 512 tokens).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en NPX6 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-3-4B-it (este despliegue) | 4B | 4096 en ejemplos | 7,58 tok/s FP16; 11,0 tok/s W8A8 | Gemma Terms of Use (gated) | GGUF FP16 vía ggml-org; SDK vía portal Renesas |
| Otros modelos del Renesas AI Dashboard | No disponible | No disponible | No disponible | No disponible | Comparativa en el dashboard de Renesas |

No se dispone de datos de otros modelos comparables en la información proporcionada; el repositorio remite al Renesas AI Dashboard para comparar con otros modelos.

## Limitaciones y advertencias

- El repositorio no contiene pesos: depende de ficheros externos de ggml-org y de un SDK distribuido tras login en el portal seguro de Renesas.
- El modelo base está gated: es necesario aceptar los términos en la página de google/gemma-3-4b-it antes de usar los ficheros enlazados.
- Licencia Gemma Terms of Use: existen restricciones y obligaciones específicas para uso comercial que deben revisarse antes de producción.
- La cuantización W8A8 reduce la fidelidad (KL 0,043 frente a 0,00024; coincidencia top-1 del 93,6% frente al 99,2%), por lo que puede degradar tareas sensibles a la precisión.
- El rendimiento medido es específico del R-Car X5H con una instancia NPX6 y batch 1; no es extrapolable a otras configuraciones.
- La ventana de contexto usada en los ejemplos es de 4096 tokens; no se documenta la ventana nativa del modelo base ni su comportamiento más allá de ese límite.
- Idiomas soportados, sesgos conocidos y riesgo de alucinación no están documentados en la información disponible.
- El SDK se probó con xOS v4.32 y requiere el driver de NPU cargado; versiones distintas de firmware o SDK no están validadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Renesas/Gemma-3-4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- GGUF FP16 (ggml-org, revisión d097622): https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF/blob/d0976223747697cb51e056d85c532013931fe52e/gemma-3-4b-it-f16.gguf
- mmproj visión (ggml-org, revisión d097622): https://huggingface.co/ggml-org/gemma-3-4b-it-GGUF/blob/d0976223747697cb51e056d85c532013931fe52e/mmproj-model-f16.gguf
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Portal seguro Gen5 R-Car X5x SW AI (SDK NPX_Toolkit): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Web de Renesas: https://www.renesas.com/en

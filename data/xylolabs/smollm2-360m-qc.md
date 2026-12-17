# Xylolabs/SmolLM2-360M-QC

## Resumen

SmolLM2-360M-QC es una versión cuantizada del modelo SmolLM2-360M de HuggingFaceTB, empaquetada como binarios de contexto QNN (Qualcomm Neural Network) para ejecutarse sobre la NPU Hexagon de Qualcomm. El proyecto lo mantiene Xylolabs, un proyecto comunitario independiente no afiliado a Qualcomm, y su objetivo es llevar un modelo de lenguaje de 360 millones de parámetros a hardware móvil y de borde con aceleración NPU, un escenario donde las GPU y las CPU no ofrecen la eficiencia energética necesaria.

La relevancia de esta ficha radica en que no se trata de un modelo nuevo, sino de un artefacto de despliegue: el mismo SmolLM2-360M, pero con pesos en W8A16 y caché KV en UINT8, compilado para el runtime `onnxruntime-qnn`. El repositorio ocupa 0,8 GB e incluye binarios de 366,8 MB (`AR=1` con cabeza) y 322,5 MB (`AR=64`), con una longitud de contexto fijada en 1024 tokens.

Para desarrolladores que trabajan en dispositivos con Snapdragon o Dragonwing, este artefacto elimina la necesidad de compilar y cuantizar manualmente el modelo: basta con instalar `onnxruntime-qnn` y ejecutar el script incluido. La contrapartida es que el modelo está atado a un backend y a un hardware concretos, por lo que no es portable a GPU o CPU genéricas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M) |
| Parametros totales | 360M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens (`ctx_len=1024`, fijada en los binarios QNN) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) + KV cache UINT8 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | Binarios de contexto QNN (`.bin`) para `onnxruntime-qnn`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

SmolLM2-360M-QC no introduce cambios arquitectónicos respecto a su modelo base. SmolLM2-360M es un transformer decoder-only de 360 millones de parámetros entrenado por HuggingFaceTB sobre un corpus de texto en inglés; la model card de este artefacto no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO, por lo que esos datos deben consultarse en la ficha del modelo original.

La innovación de esta versión es exclusivamente de despliegue. Los pesos se cuantizan a W8A16 (8 bits para pesos, 16 bits para activaciones) y la caché KV se almacena en UINT8, lo que reduce la huella de memoria a 126 MB de RSS en ejecución. Los binarios se compilan para el Hexagon Tensor Processor v68 en modo `burst`, con dos variantes de atención: `AR=1` (autoregresiva token a token, con cabeza incluida, 366,8 MB) y `AR=64` (procesamiento por bloques de 64 tokens, 322,5 MB). La longitud de contexto está fijada en compilación a 1024 tokens, lo que implica que no se puede extender sin recompilar los binarios.

## Capacidades

- Generación de texto autoregresiva en inglés, con decodificación token a token (`AR=1`) o por bloques (`AR=64`).
- Razonamiento básico y respuesta a preguntas de conocimiento general, limitado por el tamaño de 360M parámetros.
- Generación de código y matemáticas elementales, con calidad propia de un modelo pequeño.
- Ejecución en NPU Hexagon mediante `onnxruntime-qnn`, con soporte del modo `burst` para mayor rendimiento.
- Contexto de 1024 tokens, suficiente para prompts cortos y conversaciones de pocos turnos.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistentes embebidos en dispositivos móviles con Snapdragon: el modelo se ejecuta en la NPU Hexagon con 126 MB de RSS, lo que permite mantener un asistente de texto activo en segundo plano sin agotar la batería ni competir por la CPU.
- Autocompletado y sugerencias en aplicaciones de notas o correo: con 22,87 tokens/s en generación y 364,90 tokens/s en prefill, el modelo puede completar frases cortas de forma interactiva en local, sin enviar datos a la nube.
- Clasificación y etiquetado de texto en el borde: prompts de pocas decenas de tokens caben de sobra en el contexto de 1024, y el prefill rápido (364,90 tokens/s) hace viable procesar lotes pequeños en dispositivos IoT o industriales.
- Transcripción de comandos de voz a acciones: combinado con un motor ASR local, el modelo puede interpretar la transcripción y devolver una respuesta o una acción estructurada en inglés.
- Filtrado de contenido y moderación en dispositivo: el modelo puede evaluar mensajes cortos antes de que salgan del terminal, reduciendo la dependencia de servicios externos.
- Prototipado de pipelines LLM en hardware Qualcomm: útil para validar latencias reales de un modelo de 360M en NPU antes de invertir en modelos mayores o en cuantizaciones más agresivas.
- Demostraciones de inferencia local sin conectividad: al no requerir red, sirve para entornos aislados donde la privacidad o la disponibilidad de conexión son críticas.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son los de la model card, medidos en una placa QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, `ctx_len=1024`):

| Hardware | Precision | Binario (`AR=1` / `AR=64`) | `pp128` (tokens/s) | `tg32` (tokens/s) | RSS / Temp |
| --- | --- | ---: | ---: | ---: | --- |
| QCS6490 DragonWing | W8A16 + UINT8 KV | `366.8 MB` (`AR=1` + head) / `322.5 MB` (`AR=64`) | 364.90 | 22.87 | 126 MB / 46.5 °C |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El autor remite a un archivo `BENCHMARKS.md` del repositorio para el desglose completo de precisión y detalles.

## Requisitos de hardware

- VRAM/RAM estimada: 126 MB de RSS durante la inferencia en la configuración medida; el repositorio completo ocupa 0,8 GB en disco.
- GPU recomendadas: no aplica; el artefacto está compilado exclusivamente para la NPU Hexagon de Qualcomm (HTP v68 en las pruebas publicadas).
- Compatibilidad con GPU de consumo: no. No se distribuyen pesos en GGUF ni safetensors, por lo que no se puede ejecutar en RTX 4090, A100, H100 ni en CPU genérica sin volver al modelo base.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn`, con el script `run_qnn_llm.py` incluido en el repositorio. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 364,90 tokens/s en prefill de 128 tokens (`pp128`) y 22,87 tokens/s en generación de 32 tokens (`tg32`) sobre QCS6490 DragonWing, con temperatura de 46,5 °C.
- Dependencias de software: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `tokenizers` y `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-QC (este) | 360M | 1024 | NPU Hexagon (QNN) | Apache-2.0 | Hugging Face, binarios QNN |
| SmolLM2-360M (base) | 360M | 8192 (según ficha original) | CPU/GPU genérica (safetensors) | Apache-2.0 | Hugging Face |
| SmolLM2-135M | 135M | 8192 (según ficha original) | CPU/GPU genérica | Apache-2.0 | Hugging Face |
| Qwen2.5-0.5B | 500M | 32768 (según ficha original) | CPU/GPU genérica | Apache-2.0 | Hugging Face |

La comparativa con modelos de la misma categoría (LLM pequeños para borde) muestra que SmolLM2-360M-QC sacrifica contexto (1024 frente a 8192 del base) y portabilidad a cambio de ejecución acelerada en NPU con un consumo de memoria muy bajo. Frente a alternativas como Qwen2.5-0.5B, el modelo de Xylolabs es más pequeño pero está atado a hardware Qualcomm; para despliegues en CPU o GPU conviene usar el SmolLM2-360M original o cuantizaciones GGUF.

## Limitaciones y advertencias

- El modelo solo soporta inglés; no hay capacidades multilingües documentadas.
- La longitud de contexto está fijada en 1024 tokens en los binarios QNN; no se puede ampliar sin recompilar.
- Al ser un modelo de 360M parámetros, la tasa de alucinación en preguntas factuales es alta y el razonamiento multi-paso es limitado.
- Los binarios están compilados para Hexagon HTP v68 en modo `burst`; en otras revisiones de NPU Qualcomm el rendimiento o la compatibilidad pueden variar y no están garantizados.
- No hay soporte de tool calling, function calling ni agentes; cualquier flujo de ese tipo requiere envolver el modelo con lógica externa.
- La licencia Apache-2.0 permite uso comercial, pero el proyecto es comunitario e independiente: no hay soporte oficial de Qualcomm ni de HuggingFaceTB para este artefacto.
- El repositorio no incluye pesos en formatos estándar (safetensors, GGUF), lo que dificulta la inspección, el fine-tuning o la migración a otros runtimes.
- Las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated; el autor declara explícitamente que no existe afiliación ni patrocinio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/SmolLM2-360M-QC
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M
- Repositorio de assets y herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de `onnxruntime-qnn`: no disponible en la información proporcionada
- Paper o blog técnico del autor: no disponible en la información proporcionada

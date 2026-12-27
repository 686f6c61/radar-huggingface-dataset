# Renesas/Jamba-Reasoning-3B-GGUF

## Resumen

Jamba-Reasoning-3B-GGUF es una publicación de Renesas que adapta el modelo upstream ai21labs/AI21-Jamba-Reasoning-3B al acelerador NPU NPX6 integrado en el SoC Renesas R-Car X5H (entorno automoción y edge). El repositorio distribuye una cuantización W8A8 (Q8_0 con escala por fila) generada a partir del GGUF FP16 oficial de AI21, junto con los comandos e instrucciones para ejecutarlo con NPX_Toolkit, un derivado de llama.cpp con backend NPU (llama-cli, llama-server con API compatible con OpenAI y llama-bench).

El modelo base tiene 3.197.109.632 parámetros (≈3,2 mil millones) y la etiqueta "Reasoning" indica que está orientado a tareas de razonamiento con modo "thinking" (etiquetas think). Su relevancia actual radica en que demuestra la ejecución de un LLM de 3B en un NPU de 12 núcleos a 1066 MHz con 8,23 tok/s en decodificación FP16 y 11,6 tok/s en W8A8, con una divergencia KL frente a CPU F32 de solo 0,0067 en W8A8, lo que permite desplegar razonamiento en hardware embebido de automoción con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Jamba (familia híbrida transformer-Mamba/MoE de AI21); detalles concretos de capas no disponibles en la información proporcionada |
| Parametros totales | 3.197.109.632 |
| Parametros activos | No disponible |
| Longitud de contexto | 4096 tokens en los comandos de ejemplo de la model card; contexto nativo no disponible |
| Tipos de cuantizacion | FP16 (fichero externo de AI21) y W8A8 Q8_0 con escala por fila (ffn_down en FP16); también cuantización en carga con NPX_W8A8=1 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / NPX_Toolkit); ficheros: jamba-reasoning-3b-F16.gguf y jamba-reasoning-3b-Q8_0-rowscale.gguf |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del upstream AI21-Jamba-Reasoning-3B, presentado como "Jamba-Reasoning-3B", con 3,2 mil millones de parámetros. La información proporcionada no detalla la composición exacta de bloques, número de tokens de entrenamiento, dataset de preentrenamiento ni si hubo RLHF/DPO; tampoco confirma explícitamente si es MoE híbrido, aunque la familia Jamba de AI21 se basa en atención transformer combinada con espacio de estado Mamba y mezcla de expertos. Renesas no modifica los pesos: reempaqueta el GGUF FP16 oficial de AI21 (commit 462e08a) y produce una versión W8A8 con llama-quantize --q8-0-row-scale y --tensor-type ffn_down=f16.

La innovación destacable de esta publicación no está en el modelo sino en la pila de despliegue: NPX_Toolkit 1.0-rc5 añade un backend NPU al runtime de llama.cpp para el NPU NPX6 del R-Car X5H, con soporte de cuantización dinámica W8A8 (variable de entorno NPX_W8A8=1), flash attention en NPU (-fa on) y servidor compatible con OpenAI (llama-server). Se documentan verificaciones de integridad SHA-256 de ambos ficheros y comparativas de perplejidad frente a ejecución CPU F32.

## Capacidades

- Generación de texto conversacional (tag "conversational") en formato chat.
- Razonamiento en modo "thinking" con etiquetas think, según la denominación "Reasoning" del modelo base.
- Razonamiento multi-paso y resolución de problemas (capacidad inferida del nombre; sin datos de benchmarks en la información).
- Generación de código y matemáticas: no confirmado explícitamente en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información.
- Capacidades de agente: no disponible en la información.
- Multilingüismo: no disponible (la ficha de Hub no lista idiomas).
- Ejecución en NPU con API compatible con OpenAI mediante llama-server de NPX_Toolkit.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Asistentes conversacionales en vehículo (automoción): el R-Car X5H es un SoC de cabina; el modelo se ejecuta localmente en el NPU NPX6 con API compatible con OpenAI mediante llama-server, evitando dependencia de la nube y preservando privacidad.
- Razonamiento en el edge industrial: con 8-11 tok/s y 4096 tokens de ventana, permite asistentes de diagnóstico o resolución de incidencias en pasarelas industriales con NPU embebido.
- Prototipado de asistentes locales para desarrolladores: el fichero W8A8 Q8_0 puede ejecutarse también en llama.cpp en CPU/GPU de escritorio antes de portar al board, gracias al formato GGUF estándar.
- Validación de cuantización en pipelines ML: la documentación incluye comandos llama-perplexity y llama-bench, útil para pipelines de CI que comparan FP16 vs W8A8 con criterios de KL divergence y "same top token".
- Evaluación de hardware automoción: el modelo sirve como referencia de rendimiento NPU (prefill 48,7 tok/s FP16 / 49,6 W8A8) para dimensionar aplicaciones reales en R-Car X5H.
- Despliegue con tooling OpenAI-compatible: llama-server permite conectar frameworks clientes existentes (LangChain, SDK OpenAI) apuntando al endpoint local del board.
- Investigación en modelos híbridos Jamba: la reproducción del FF16 oficial permite experimentar con arquitecturas híbridas en entornos restringidos de memoria (repo de 4,0 GB).

## Benchmarks y rendimiento

Rendimiento medido en R-Car X5H (una instancia NPX6, 12 núcleos, 1066 MHz, batch 1) con NPX_Toolkit 1.0-rc5:

| SDK | Precision | Decode (tok/s) | Prefill 512-tok (tok/s) | KL vs CPU F32 | Same top token |
|---|---|---:|---:|---:|---:|
| NPX_Toolkit 1.0-rc5 | FP16 | 8,23 | 48,7 | 2,8e-05 | 99,5% |
| NPX_Toolkit 1.0-rc5 | W8A8 | 11,6 | 49,6 | 0,0067 | 96,3% |

Con 2048 tokens en caché, NPX_Toolkit 1.0-rc5 obtiene en FP16 prefill 49,1 tok/s y decode 8,02 tok/s; en W8A8 prefill 49,7 tok/s y decode 11,2 tok/s. La cuantización W8A8 mejora la decodificación aproximadamente un 41% frente a FP16.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/NPU: la model card usa NPX_MEMORY_MB=18432 (18 GB de memoria reservada del NPU NPX6) para ambos ficheros, con contexto 4096 y flash attention.
- Acelerador objetivo: una instancia NPU NPX6 del SoC Renesas R-Car X5H (12 núcleos, 1066 MHz).
- Repositorio: 4,0 GB totales; se distribuyen FP16 (fichero externo de AI21) y W8A8 Q8_0 (fila escalada, ffn_down en FP16).
- Ejecución en consumer GPU/CPU: no documentada en la información; al ser GGUF estándar de llama.cpp es teóricamente ejecutable en hardware compatible con llama.cpp (p. ej., RTX o Apple Silicon) aunque Renesas no aporta número alguno.
- Opciones de despliegue: NPX_Toolkit 1.0-rc5 (llama-cli, llama-server con API OpenAI-compatible, llama-bench) sobre R-Car X5H con xOS v4.32; no se mencionan vLLM, Ollama ni TGI.
- Latencia/throughput: decode 8,23 tok/s (FP16) y 11,6 tok/s (W8A8) en NPX6; prefill ~49 tok/s para prompt de 512 tokens; con 2048 tokens en caché, decode 8,02/11,2 tok/s.
- Requisitos de plataforma: driver NPU cargado, login myRenesas para descargar el SDK, y ejecución como root en el board.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Renesas/Jamba-Reasoning-3B-GGUF | 3,2B | 4096 (configuración de ejemplo) | Apache 2.0 | Hugging Face (este repo) |
| ai21labs/AI21-Jamba-Reasoning-3B | 3,2B | No disponible | Apache 2.0 | Hugging Face (upstream) |
| ai21labs/AI21-Jamba-Reasoning-3B-GGUF (F16) | 3,2B | No disponible | Apache 2.0 | Hugging Face (revisión 462e08a) |
| Otros LLM de 3B orientados a razonamiento (p. ej. Qwen2.5-3B-Instruct) | ~3B | No disponible | No disponible | No disponible en la información |

No hay comparación de rendimiento con estos modelos publicada en la información disponible: los únicos números son los de NPX6, específicos de este hardware.

## Limitaciones y advertencias

- El modelo está verificado solo en R-Car X5H con xOS v4.32 y NPX_Toolkit 1.0-rc5; cualquier otro entorno carece de validación por parte de Renesas.
- La cuantización W8A8 reduce la fidelidad: KL divergence 0,0067 y 96,3% de "same top token" frente a 99,5% en FP16; riesgo de degradación en tareas sensibles.
- Idiomas soportados no documentados; no se garantiza calidad en español ni en idiomas distintos del inglés.
- La ventana de contexto usada en los ejemplos es 4096 tokens; no se especifica si el modelo soporta más.
- Riesgo de alucinación inherente a un modelo de 3B; no se documentan evaluaciones de fiabilidad.
- El modelo base de AI21 está etiquetado como "Reasoning" pero no se aportan benchmarks que lo respalden en este repositorio.
- Para uso comercial: licencia Apache 2.0 (permisiva), pero la ejecución en producción en R-Car X5H depende de acceso a un portal seguro de Renesas con login myRenesas y del cumplimiento de la documentación del SDK.
- Sesgos conocidos: no hay documentación de sesgos en la información proporcionada.
- El fichero W8A8 debe reconstruirse o descargarse en la revisión exacta c255638 (SHA-256: 86d171c2...); no usar otras revisiones sin verificar integridad.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Renesas/Jamba-Reasoning-3B-GGUF
- Modelo base: https://huggingface.co/ai21labs/AI21-Jamba-Reasoning-3B
- GGUF FP16 (ruta directa al commit 462e08a): https://huggingface.co/ai21labs/AI21-Jamba-Reasoning-3B-GGUF/blob/462e08a43c3c32f6b8b85f79ff0796e484d7b65a/jamba-reasoning-3b-F16.gguf
- Space NPX_Toolkit: https://huggingface.co/spaces/Renesas/NPX_Toolkit
- Guía de inicio NPX_Toolkit: https://renesas-npx-toolkit.static.hf.space/getting-started.html
- Renesas AI Dashboard: https://huggingface.co/spaces/Renesas/AI-Dashboard
- Portal seguro Gen5 R-Car X5x SW AI (requiere login myRenesas): https://www.renesas.com/en/myrenesas/secure-portals/gen5-r-car-x5x-sw-ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

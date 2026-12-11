# Xylolabs/Qwen3-8B-Tenstorrent-Tensix

## Resumen

Qwen3-8B-Tenstorrent-Tensix es una versión cuantizada del modelo Qwen3-8B de Alibaba Qwen, adaptada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent (arquitectura Tensix). El trabajo lo publica Xylolabs, que aplica su propia técnica de cuantización de punto flotante por bloques (block floating point, BFP) para generar pesos en formatos nativos de Tensix (`bfloat4_b` y `bfloat8_b`), evitando la conversión en tiempo de ejecución. El modelo base es un transformer denso de 8.200 millones de parámetros con una ventana de contexto de 32.768 tokens, licencia Apache 2.0.

El problema que resuelve es la brecha entre los formatos de pesos habituales (BF16/safetensors estándar) y los formatos de tile que consumen las NPU Tensix de Tenstorrent. El repositorio ofrece cuatro carpetas: BFP4, BFP4 empaquetado en tiles, BFP8 y BFP8 empaquetado, con tamaños que van de 7,15 GB a 9,88 GB, frente a los aproximadamente 16 GB del modelo en BF16. La cuantización BFP8 mantiene una divergencia muy baja respecto a BF16 (KL media de 0,00100), mientras que BFP4 sube a 0,0342.

Es relevante ahora porque permite desplegar un modelo de 8B con capacidades de razonamiento, agentes y multilingüismo sobre hardware Tenstorrent, una alternativa emergente en el espacio de aceleradores de inferencia. La model card incluye scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) y una comparativa de precisión frente a otras alternativas en `BENCHMARKS.md`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado para NPU Tensix |
| Parametros totales | 8.200 millones (heredados de Qwen3-8B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (modelo base Qwen3-8B) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atención bfloat8_b, resto bf16); BFP8 (atención y MLP bfloat8_b, resto bf16); ambos en versión sin empaquetar y empaquetada en tiles Tensix |
| Idiomas soportados | no disponible en la model card del derivado; el modelo base Qwen3 soporta multilingüismo amplio |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con metadatos de cuantización (`quant4.json`, índice de safetensors); carpetas `-packed` almacenan bytes de tile Tensix |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de la familia Qwen3 con 8.200 millones de parámetros y contexto nativo de 32.768 tokens. Qwen3 incorpora un modo de razonamiento con etiquetas think que puede activarse o desactivarse de forma fluida, además de entrenamiento con refuerzo para razonamiento, seguimiento de instrucciones y capacidades de agente. La información sobre el número exacto de tokens de entrenamiento y la composición del dataset no está disponible en la documentación proporcionada.

La contribución de Xylolabs no es un reentrenamiento, sino una cuantización post-entrenamiento orientada al hardware. Se aplica block floating point (BFP) con formatos `bfloat4_b` y `bfloat8_b` de Tensix: los pesos de MLP se cuantizan a 4 bits en la variante BFP4, mientras que atención y MLP usan 8 bits en BFP8, dejando el resto de tensores en bf16. La carpeta `-packed` reordena los mismos valores como tiles Tensix para que se carguen directamente con `tensix-runner` (commit 1cd8d64 o posterior), sin paso de conversión. Los scripts permiten empaquetar una matriz con `ttnn.as_tensor` y verificar la equivalencia tensor a tensor; según la model card, los valores empaquetados coinciden con los de la carpeta original salvo el signo del cero.

## Capacidades

- Generación de texto y razonamiento complejo, con modo de razonamiento activable mediante etiquetas think.
- Razonamiento matemático y resolución de problemas de varios pasos.
- Generación y edición de código, con soporte para instrucciones técnicas.
- Seguimiento de instrucciones multi-turno en conversaciones.
- Capacidades de agente: razonamiento multi-step y encadenamiento de acciones.
- Soporte multilingüe heredado de Qwen3 (la model card del derivado no detalla la lista de idiomas).
- Cuantización nativa para NPU Tensix con formatos BFP4 y BFP8.
- Carga directa en Tensix mediante tiles empaquetados (`tensix-runner`).

## Casos de uso

- Despliegue de un asistente conversacional sobre NPU Tenstorrent: el modelo puede gestionar diálogos multi-turno con hasta 32.768 tokens de contexto, aprovechando la cuantización BFP8 para minimizar la pérdida de calidad respecto a BF16.
- Inferencia de razonamiento en entornos con aceleradores Tensix: activando el modo de razonamiento con etiquetas think, el modelo resuelve problemas matemáticos y lógicos paso a paso, adecuado para pipelines de análisis automatizado.
- Generación de código en producción sobre hardware Tenstorrent: el modelo base soporta instrucciones de programación y puede integrarse en flujos de revisión o autocompletado, con la variante BFP8 como opción de mayor fidelidad.
- Prototipado e investigación en cuantización: las carpetas BFP4 y BFP8, junto con los scripts de empaquetado y verificación, permiten comparar el impacto de la precisión en la calidad de salida sobre el mismo hardware.
- Evaluación de NPU Tensix como alternativa a GPU: sirve para medir latencia y throughput de un modelo de 8B en aceleradores Tenstorrent frente a despliegues en GPU.
- Procesamiento de documentos largos: con 32.768 tokens de contexto, el modelo puede resumir o extraer información de documentos extensos en una sola pasada.
- Sistemas de agentes con tool calling: el modelo base Qwen3 soporta function calling, lo que permite orquestar herramientas en flujos automatizados sobre Tensix.

## Benchmarks y rendimiento

La model card del derivado proporciona métricas de divergencia KL respecto a BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos disponibles.

| Variante | Formato | Tamano (GB, empaquetado) | KL media a BF16 |
|---|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 7,152 | 0,0342 |
| Xylolabs BFP4 empaquetado (`bfp4-packed/`) | Igual, en tiles Tensix | 7,164 | 0,0342 |
| Xylolabs BFP8 (`bfp8/`) | Atención y MLP bfloat8_b; resto bf16 | 9,870 | 0,00100 |
| Xylolabs BFP8 empaquetado (`bfp8-packed/`) | Igual, en tiles Tensix | 9,881 | 0,00100 |

La divergencia KL se calcula sobre 16.240 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en formato plano y con la plantilla de chat. La model card remite a `BENCHMARKS.md` para la comparativa completa con otras alternativas, pero los resultados de benchmarks de tareas no están incluidos en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 7,15 GB para BFP4 y 9,87 GB para BFP8 (tamaños de las carpetas sin empaquetar); el repo completo ocupa 43,6 GB.
- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix, ejecutando `tt-metal`/`ttnn` y `tensix-runner` (commit 1cd8d64 o posterior) para las carpetas empaquetadas.
- Compatibilidad con GPU de consumo: no es el objetivo del artefacto; la carga vía `transformers` con `dtype="bfloat16"` requiere memoria suficiente para los pesos en BF16 (aproximadamente 16 GB), por lo que encajaría en GPU con 24 GB o más, pero no se ha validado en la información disponible.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` y `device_map="auto"`; empaquetado y verificación con `pack_tensix.py` y `verify_grid.py`; ejecución en Tensix con `ttnn` y `tensix-runner`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen3-8B-Tenstorrent-Tensix | 8,2B | 32.768 | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-8B (base) | 8,2B | 32.768 | BF16, GPU/CPU | Apache 2.0 | Hugging Face |
| Versiones GGUF de Qwen3-8B (comunidad) | 8,2B | 32.768 | GGUF, llama.cpp | Apache 2.0 | Hugging Face |

La comparativa se limita a la familia Qwen3-8B porque la información proporcionada no incluye datos de rendimiento de modelos alternativos de otros autores. No se dispone de benchmarks de tareas para comparar la calidad de esta variante cuantizada frente a otras cuantizaciones.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,0342 respecto a BF16, notablemente superior a la de BFP8 (0,00100); para tareas sensibles a la precisión conviene usar BFP8.
- El artefacto está orientado a NPU Tensix; fuera de ese hardware, las carpetas empaquetadas no se cargan directamente y las no empaquetadas requieren conversión a BF16.
- La model card no detalla la lista de idiomas soportados ni evalúa sesgos; el comportamiento multilingüe se hereda del modelo base sin verificación específica en esta variante.
- Riesgo de alucinación inherente al modelo base Qwen3-8B; la cuantización puede amplificarlo en la variante BFP4.
- La licencia Apache 2.0 permite uso comercial, pero deben conservarse el aviso de cambios (`NOTICE`) y la atribución al modelo base.
- Los scripts `pack_tensix.py` y `verify_grid.py` provienen de `tensix-bfp-gptq v0.1.0` y requieren la versión de `tensix-runner` indicada para garantizar la compatibilidad de los tiles.
- No se han publicado latencias ni throughput en la información disponible, por lo que no puede garantizarse un rendimiento de producción concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- README del modelo base (commit referenciado): https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Tensix-runner (commit 1cd8d64): https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Qwen3-8B-Tenstorrent-Tensix/blob/main/LICENSE
- Chat de Qwen: https://chat.qwen.ai/
- Paper de referencia (block floating point): https://arxiv.org/abs/2309.00071
- Paper de referencia (Qwen3): https://arxiv.org/abs/2505.09388

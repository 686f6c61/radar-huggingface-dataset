# zazeen123/Mew-mini

## Resumen

Mew-mini es un modelo de lenguaje de tipo texto, derivado de Qwen/Qwen3.5-0.8B, desarrollado por el usuario zazeen123 y publicado en Hugging Face bajo licencia Apache 2.0. Está especializado en llamada a herramientas (tool calling), pasos de agente y lectura de texto largo, con soporte principal para tailandés e inglés. El modelo parte de la arquitectura transformer de Qwen3.5, pero sustituye el vocabulario original de 248k tokens por uno nuevo de 48k tokens (49.152 filas incluyendo tokens especiales) orientado a tailandés, inglés y código, y reentrena las capas de texto sobre ese vocabulario.

El modelo completo tiene 24 capas y 548.444.992 parámetros (aproximadamente 0,55B), con pesos en bf16 de unos 1,05 GB. Se distribuye en múltiples formatos: safetensors para transformers, GGUF Q4_K_M (343 MB) para llama.cpp y LM Studio, y ONNX (fp16, q4 y q4f16) para transformers.js y onnxruntime. Además, el repositorio incluye una variante reducida denominada Mew-mini-L0, de 12 capas y unos 0,3B parámetros, destilada por logits del modelo de 24 capas y pensada para ejecutarse en el navegador vía WebGPU con un archivo ONNX q4f16 de 214 MB.

La relevancia actual del modelo reside en su orientación a despliegues de borde: un modelo pequeño, con ventana de contexto extendida a 16k tokens mediante escalado YaRN RoPE, capacitado específicamente para elegir herramientas de una lista, rellenar argumentos, hacer llamadas en paralelo y responder a partir de texto largo sin invocar herramientas. La actualización del 9 de diciembre de 2026 introduce entrenamiento sobre ventanas de 16k tokens y reporta mejoras medibles frente a la versión anterior en comparaciones ítem por ítem.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3_5ForCausalLM), 24 capas, con vocabulario propio de 48k tokens |
| Parametros totales | 548.444.992 (aproximadamente 0,55B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 16k tokens (entrenado con ventanas de 16k; YaRN RoPE factor 4 sobre 4096 posiciones originales) |
| Tipos de cuantizacion | bf16 (safetensors), GGUF Q4_K_M con imatrix, ONNX fp16, ONNX q4, ONNX q4f16 |
| Idiomas soportados | Tailandés (th) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

El modelo parte de las capas de texto de Qwen/Qwen3.5-0.8B y reemplaza el vocabulario original de 248k tokens por uno nuevo de 48k tokens (49.152 filas con especiales) orientado a tailandés, inglés y código. En una primera fase se entrenaron únicamente los embeddings para adaptarse al nuevo vocabulario. Después, el preentrenamiento continuado utilizó Wikipedia en tailandés e inglés, código, conversaciones de chat, llamadas a herramientas y diálogos de ingeniería de software; durante esta fase las 12 capas centrales se entrenaron como un bucle que podía ejecutarse 0, 1 o 2 veces, y la versión publicada es la de una sola pasada, exportada como un Qwen3_5ForCausalLM estándar de 24 capas.

El ajuste supervisado posterior se centró en llamadas a herramientas y pasos de agente de codificación en tailandés e inglés: elección de herramienta, relleno de argumentos, llamadas en paralelo y rechazo cuando ninguna herramienta de la lista encaja. Las rondas posteriores emplean ventanas de 16k tokens que comienzan en límites de documento y añaden tareas de lectura (hechos en documentos largos, resultados de herramientas, texto pegado) y respuesta a partir del texto sin invocar herramientas. El escalado de contexto usa YaRN con `rope_type: yarn`, factor 4, `original_max_position_embeddings` 4096 y `attention_factor` fijado manualmente a 1.0, ya que el valor automático (1.139) medía peor. La variante L0 se obtiene eliminando las 12 capas centrales y destilando por logits desde el modelo de 24 capas sobre unos 25M tokens.

## Capacidades

- Generación de texto en tailandés e inglés, con foco en conversación multi-turno.
- Llamada a herramientas (tool calling): selección a partir de la lista proporcionada, relleno de argumentos, llamadas en paralelo y rechazo cuando ninguna herramienta encaja.
- Pasos de agente y razonamiento multi-paso orientado a tareas de codificación y automatización.
- Lectura de texto largo: extracción de hechos en documentos de hasta 16k tokens y respuesta a partir de texto pegado sin invocar herramientas.
- Capacidad de solicitar argumentos faltantes (por ejemplo, un código de pedido o una plataforma) en lugar de inventarlos.
- Control de escritorio mediante herramientas estilo computer-mcp (`see` / `do` / `read`), incluyendo abrir Notepad y escribir texto en tailandés e inglés.
- Ejecución en navegador mediante transformers.js y WebGPU con la variante L0 en ONNX q4f16.
- Modo de razonamiento desactivable (thinking off) para evaluación y uso directo.

## Casos de uso

- Agentes de atención al cliente en tailandés e inglés: el modelo gestiona conversaciones multi-turno con hasta 16k tokens de contexto, elige herramientas de consulta de pedidos o plataformas y pide los datos faltantes en lugar de inventarlos.
- Automatización de escritorio: integrado con herramientas estilo computer-mcp, puede abrir aplicaciones como Notepad y escribir texto, lo que sirve para prototipos de asistentes de escritorio ligeros.
- Lectura y resumen de documentos largos: con ventanas de 16k tokens que empiezan en límites de documento, puede extraer hechos de contratos, informes o resultados de herramientas sin necesidad de llamar a funciones externas.
- Asistentes de codificación en pipelines de CI/CD: el ajuste supervisado en pasos de agente de codificación permite elegir herramientas de construcción, ejecutar comandos y rellenar argumentos en flujos automatizados.
- Despliegue en navegador: la variante L0 en ONNX q4f16 (214 MB) permite ejecutar un asistente de chat o de selección de herramientas directamente en el cliente vía WebGPU, sin backend.
- Prototipado rápido en local: el GGUF Q4_K_M de 343 MB se ejecuta en llama.cpp o LM Studio en hardware de consumo, útil para validar flujos de tool calling antes de escalar.
- Enrutamiento de herramientas en sistemas multi-agente: el modelo puede actuar como selector de herramienta y generador de argumentos en un pipeline mayor, dado su entrenamiento específico en elección desde una lista dada.

## Benchmarks y rendimiento

La model card reporta comparaciones ítem por ítem con decodificación greedy y thinking desactivado, usando la herramienta local model-surgery `eval-gen`. El formato "+a / −b" indica ítems que este modelo acierta y el otro falla, y viceversa.

| Comparación | Conjunto | Resultado | Significación |
|---|---|---|---|
| Mew-mini (9 dic 2026) frente a Mew-mini anterior | 592 ítems | +263 / −25 (mejor) | p < 0.001 |
| Mew-mini (9 dic 2026) frente a Mew-mini anterior, tailandés | 592 ítems | +139 / −12 | no disponible |
| Mew-mini (9 dic 2026) frente a Mew-mini anterior, inglés | 592 ítems | +124 / −13 | no disponible |
| L0 ronda 2 frente a primera destilación de 12 capas | 416 ítems | +119 / −36 (mejor) | no disponible |
| L0 con datos de escritorio frente a ronda 2 | 442 ítems | +66 / −25 (mejor); tailandés +46 / −9; inglés +20 / −16 sin diferencia fiable | no disponible |
| L0 versión subida frente a ronda de escritorio | 442 ítems | +58 / −27 (mejor); inglés +22 / −8; tailandés +36 / −19 sin diferencia fiable | no disponible |

Movimientos destacados reportados para L0: comportamiento del 69% al 84%, lectura de 1k tokens en tailandés del 70% al 94% y llamadas a herramientas nuevas del 61% al 74%. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el modelo completo en bf16: aproximadamente 1,05 GB de pesos más overhead de activaciones y KV cache; con contexto de 16k la caché KV añade consumo adicional no cuantificado en la información disponible.
- VRAM estimada para el GGUF Q4_K_M: 343 MB de pesos, ejecutable en CPU o GPU con llama.cpp.
- VRAM estimada para la variante L0 en ONNX q4f16: 214 MB, pensada para WebGPU en navegador.
- GPU recomendadas: cualquier GPU de consumo moderna sirve para el modelo completo en bf16 o cuantizado; para la variante de navegador se requiere soporte WebGPU (Chrome/Edge recientes). No se especifican modelos concretos como A100, H100 o RTX 4090 en la información disponible.
- Cabe en GPU de consumo: sí, tanto el modelo completo cuantizado como la variante L0.
- Opciones de despliegue: transformers (safetensors), llama.cpp y LM Studio (GGUF), onnxruntime y transformers.js (ONNX), con compatibilidad declarada con endpoints.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Mew-mini | 548M (24 capas) | 16k (YaRN) | th, en | Apache 2.0 | Especializado en tool calling y lectura de texto largo |
| Mew-mini-L0 | ~0,3B (12 capas) | 16k (heredado del profesor) | th, en | Apache 2.0 | Destilado del anterior, para navegador |
| Qwen/Qwen3.5-0.8B | 0,8B | no disponible | no disponible | no disponible | Modelo base del que deriva Mew-mini |

No se dispone de datos de benchmarks comparativos con otras alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La variante L0 es más débil que el modelo de 24 capas en todas las tareas evaluadas (3 capas de atención completa frente a 6).
- L0, cuando no encuentra una herramienta adecuada, a veces inventa un nombre de herramienta en lugar de responder.
- L0 no responde de forma fiable a preguntas sobre un documento pegado en el chat.
- L0 tiene rendimiento débil en aritmética, fechas en argumentos de herramientas, traducción y código.
- L0 no rechaza de forma fiable peticiones dañinas.
- El modelo está orientado a tailandés e inglés; no se declaran otros idiomas soportados.
- El ajuste con `attention_factor` 1.0 es deliberado; cambiarlo puede degradar el rendimiento en contexto largo.
- Riesgo de alucinación inherente a modelos pequeños, especialmente en tareas de razonamiento y matemáticas.
- No se han publicado datos de sesgos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Qwen/Qwen3.5-0.8B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zazeen123/Mew-mini
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B

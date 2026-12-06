# Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4

## Resumen

Qwen3.5-27B-Tenstorrent-Tensix-BFP4 es una versión cuantizada del modelo Qwen3.5-27B de Qwen Team, adaptada por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El trabajo no entrena un modelo nuevo, sino que aplica una cuantización de bloque en punto flotante (block floating point, BFP4 con formato bfloat4_b) sobre las capas DeltaNet, de atención y MLP, manteniendo el resto de pesos en bf16 o float32. El resultado es un checkpoint de aproximadamente 18,8 GB empaquetado, frente a los 55,6 GB del repositorio completo, con una divergencia media de 0,0254 en KL respecto al modelo BF16 de referencia.

El modelo base Qwen3.5-27B es un transformer multimodal de tipo image-text-to-text con 27.781.427.952 parámetros, orientado a tareas de agente nativo y razonamiento multimodal. Esta variante conserva la licencia Apache 2.0 y los idiomas declarados (inglés y coreano), y se distribuye con scripts de empaquetado y verificación (`pack_tensix.py`, `verify_grid.py`) procedentes del repositorio tensix-bfp-gptq v0.1.0.

Su relevancia es doble: por un lado, demuestra que es viable ejecutar un modelo de 27B con capacidades multimodales en hardware NPU de Tenstorrent con una pérdida de calidad medible y acotada; por otro, ofrece un pipeline reproducible de cuantización BFP4 específico para Tensix, un nicho con pocas alternativas públicas. Es un artefacto pensado para despliegue en hardware Tenstorrent, no para GPU convencional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con capas DeltaNet, atención y MLP; base Qwen3.5-27B |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en DeltaNet, atención y MLP; resto en bf16/float32 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (carpeta `bfp4/`), con empaquetado específico para Tensix |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-27B emplea una arquitectura transformer con capas DeltaNet, mecanismo de atención y bloques MLP, según se desprende de la descripción de la cuantización. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base dentro de la información proporcionada.

La innovación de esta variante reside en el esquema de cuantización: se aplica block floating point de 4 bits (bfloat4_b) a las capas DeltaNet, de atención y MLP, mientras que el resto de tensores permanece en bf16 o float32. Según la model card, la divergencia media en KL respecto al BF16 es de 0,0254, y el tamaño empaquetado baja a 18,788 GB. El repositorio incluye herramientas para empaquetar los pesos al formato Tensix (`pack_tensix.py`) y verificar la rejilla resultante (`verify_grid.py`), con opción `--device` para validar el round-trip de los valores empaquetados. No se detallan datos de calibración, número de muestras ni metodología GPTQ más allá del nombre del repositorio (tensix-bfp-gptq).

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.5-27B.
- Procesamiento multimodal image-text-to-text (pipeline declarado en Hugging Face).
- Modo de pensamiento configurable mediante el parámetro `enable_thinking` en la plantilla de chat (etiquetas think).
- Soporte de conversaciones multi-turno mediante `apply_chat_template`.
- Capacidades multilingües limitadas a inglés y coreano según los metadatos.
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) tras el empaquetado con las herramientas incluidas.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: el caso principal es ejecutar un modelo de 27B multimodal en NPUs Wormhole o Blackhole, aprovechando el empaquetado BFP4 para reducir el espacio de pesos a 18,8 GB y validar la rejilla con `verify_grid.py`.
- Investigación en cuantización de bajo bit: sirve como referencia reproducible para estudiar el impacto de BFP4 en capas DeltaNet, atención y MLP, con una métrica objetiva de divergencia KL (0,0254) frente a BF16.
- Evaluación comparativa de hardware: permite medir latencia y throughput de un modelo 27B en Tensix frente a GPU, usando el mismo checkpoint base y el pipeline de transformers documentado.
- Prototipado multimodal en entornos con restricciones de memoria: la reducción de 55,6 GB a 18,8 GB facilita alojar el modelo en nodos con memoria limitada, manteniendo la interfaz `AutoModelForImageTextToText`.
- Desarrollo de pipelines de cuantización propios: las herramientas `pack_tensix.py` y `verify_grid.py` (Apache 2.0) pueden reutilizarse para adaptar otros modelos al formato Tensix.
- Pruebas de regresión de calidad: el valor de KL medio permite establecer umbrales de aceptación al comparar nuevas versiones de cuantización contra el BF16 de referencia.

## Benchmarks y rendimiento

La model card únicamente publica la métrica de fidelidad de cuantización. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Metrica | Valor |
|---|---|
| Divergencia media KL a BF16 | 0,0254 |
| Tamano empaquetado | 18,788 GB |
| Tamano del repo completo | 55,6 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint empaquetado ocupa 18,788 GB, por lo que en GPU se requeriría al menos esa cifra más overhead de activaciones y contexto.
- Hardware objetivo: NPUs Tenstorrent Tensix, arquitecturas Wormhole y Blackhole.
- GPU recomendadas: no disponible; el modelo está optimizado para Tensix, no para CUDA.
- Compatibilidad con GPU de consumo: no confirmada; el formato BFP4 y el empaquetado Tensix no son estándar en llama.cpp ni Ollama.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` (dtype bfloat16, `device_map="auto"`) y el pipeline Tensix mediante `pack_tensix.py` y `verify_grid.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4 | 27,78B | no disponible | BFP4 + bf16/fp32 | Apache 2.0 | Tenstorrent Tensix |
| Qwen/Qwen3.5-27B (base) | 27,78B | no disponible | BF16 | Apache 2.0 | GPU/NPU genérica |
| Alternativas BFP4 para Tensix | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos cuantizados para Tensix con los que comparar directamente en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media de KL de 0,0254 frente a BF16; puede degradar tareas sensibles a precisión numérica.
- Solo se declaran los idiomas inglés y coreano; el rendimiento en castellano no está garantizado.
- El modelo está diseñado para Tensix; su ejecución en GPU requiere validación adicional y no se documenta soporte en llama.cpp, vLLM u Ollama.
- No se publican resultados de benchmarks de tareas, por lo que la calidad real en MMLU, código o matemáticas no está verificada.
- Riesgo de alucinación inherente al modelo base, no cuantificado en esta ficha.
- Sesgos conocidos del modelo base no documentados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero las modificaciones se listan en el fichero NOTICE y deben respetarse.
- El repositorio tiene 102 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5

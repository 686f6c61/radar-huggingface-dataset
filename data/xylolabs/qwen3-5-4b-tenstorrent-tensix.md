# Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix

## Resumen

Qwen3.5-4B-Tenstorrent-Tensix es una cuantización del modelo multimodal Qwen/Qwen3.5-4B realizada por Xylolabs para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Tensix Wormhole y Blackhole). El modelo base, desarrollado por el equipo Qwen, es un transformer multimodal de 4.000 millones de parámetros con pipeline image-text-to-text, orientado a agentes multimodales nativos. Esta versión no altera la arquitectura ni el comportamiento del modelo original: aplica cuantización de bloque en coma flotante (block floating point, BFP) mediante el toolkit tensix-bfp-gptq, generando pesos en formato bfloat4_b y bfloat8_b compatibles con tt-metal y ttnn.

La relevancia de esta ficha radica en que permite desplegar un modelo multimodal de 4B en hardware de inferencia de bajo consumo energético (Tenstorrent) sin depender de GPU NVIDIA, manteniendo una degradación de calidad medida y documentada. El repositorio incluye dos carpetas independientes (bfp4 y bfp8) con distintos compromisos entre tamaño y fidelidad respecto al modelo en BF16.

El modelo se distribuye bajo licencia Apache 2.0, heredada del modelo base, e incluye scripts de empaquetado y verificación (pack_tensix.py y verify_grid.py) para validar la cuantización sobre el dispositivo. El repositorio ocupa 17,7 GB e incluye tanto los pesos cuantizados como los artefactos auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); el modelo base Qwen3.5-4B incluye atención, capas DeltaNet y MLP segun la model card |
| Parametros totales | 4.000 millones (modelo base Qwen3.5-4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el demo de Tenstorrent referencia variantes "traced_128" y "traced_128k") |
| Tipos de cuantizacion | bfloat4_b (BFP4) y bfloat8_b (BFP8) sobre atención, DeltaNet y MLP; resto en bf16/float32 |
| Idiomas soportados | no disponible de forma explicita; la evaluacion KL cubre ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json y model.safetensors.index.json); compatible con ttnn |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B es un transformer multimodal de 4B parámetros. Según la model card de esta cuantización, la arquitectura incluye bloques de atención, capas DeltaNet y capas MLP, lo que sugiere una arquitectura híbrida con componentes de atención lineal o recurrentes (DeltaNet) combinados con atención estándar. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO.

La innovación técnica de esta ficha no reside en el entrenamiento sino en la cuantización: Xylolabs aplica block floating point (BFP) con el toolkit tensix-bfp-gptq, que agrupa valores en bloques con un exponente compartido, un formato nativo de los tensores Tensix. La cuantización afecta a atención, DeltaNet y MLP, dejando el resto de tensores en bf16/float32. La model card reporta la divergencia KL media frente a BF16 sobre 16.312 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en plantilla plana y de chat, con un límite de 1,5 veces la KL de la referencia Q4_K_M de llama.cpp.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con soporte de plantilla de chat (apply_chat_template).
- Procesamiento multimodal image-text-to-text, según el pipeline declarado del modelo base.
- Capacidades de agente multimodal nativo, según el título del paper del modelo base ("Towards Native Multimodal Agents").
- Ejecución sobre NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal y ttnn.
- Compatibilidad con transformers para inferencia en GPU/CPU usando los pesos cuantizados (dtype bfloat16 en carga).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información proporcionada.
- Capacidades multilingües: evaluado en inglés y coreano; catálogo completo de idiomas no disponible.
- Modo thinking: no confirmado en la información proporcionada.

## Casos de uso

- Inferencia multimodal en hardware Tenstorrent: despliegue de un modelo image-text-to-text de 4B sobre NPU Wormhole o Blackhole para reducir dependencia de GPU NVIDIA en entornos de borde o centros de datos con eficiencia energética.
- Validación de pipelines de cuantización: uso de los scripts pack_tensix.py y verify_grid.py para verificar que los pesos empaquetados en BFP4/BFP8 se reconstruyen correctamente sobre el dispositivo (round-trip con --device).
- Prototipado de agentes multimodales: aprovechar el pipeline image-text-to-text del modelo base para construir asistentes que combinen imagen y texto en flujos de razonamiento multi-paso.
- Evaluación comparativa de fidelidad de cuantización: emplear las métricas KL reportadas (0,04447 para BFP4 y 0,00084 para BFP8 frente a BF16) para decidir qué carpeta usar según la tolerancia a degradación.
- Investigación en formatos block floating point: servir como referencia reproducible de cuantización BFP sobre arquitecturas híbridas con DeltaNet, útil para estudiar el impacto de la cuantización en capas recurrentes.
- Despliegue de bajo consumo en entornos con restricciones de memoria: la carpeta bfp4 (3,281 GB empaquetados) permite ejecutar el modelo en dispositivos con DRAM limitada frente a los 8,41 GB del BF16.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Sí reporta métricas de fidelidad de cuantización (divergencia KL media frente a BF16):

| Formato | Tamano empaquetado (GB) | KL media a BF16 | Notas |
|---|---|---|---|
| bfp4 | 3,281 | 0,04447 | Atención, DeltaNet y MLP en bfloat4_b |
| bfp8 | 5,065 | 0,00084 | Atención, DeltaNet y MLP en bfloat8_b |
| BF16 (base) | 8,41 | 0 | Referencia |
| Q4_K_M (llama.cpp) | 2,783 | 0,03981 | Referencia externa |

La KL se calcula sobre 16.312 posiciones de inglés y coreano (WikiText-2 test y Wikipedia en coreano), en plantilla plana y de chat, con límite de 1,5 veces la KL de Q4_K_M.

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 3,281 GB (bfp4) o 5,065 GB (bfp8) para los pesos empaquetados; el modelo base BF16 requiere 8,41 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole), con tt-metal v0.81.1 y ttnn.
- GPU de consumo: no se documenta soporte específico; los pesos pueden cargarse con transformers en dtype bfloat16 y device_map="auto", lo que en la práctica requiere memoria suficiente para la representación bf16 (aproximadamente 8 GB o más, según el resto de tensores).
- Opciones de despliegue: tt-metal/ttnn sobre Tensix (demo en models/demos/blackhole/qwen36/demo/text_demo.py); transformers para carga y validación; no se menciona soporte de vLLM, llama.cpp u Ollama para estos pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Tenstorrent-Tensix (esta ficha) | 4B | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-4B (base) | 4B | no disponible | BF16, GPU/CPU | Apache 2.0 | Hugging Face |
| Qwen3.5-4B Q4_K_M (llama.cpp) | 4B | no disponible | GGUF 4-bit, CPU/GPU | Apache 2.0 | Referencia de cuantización citada en la model card |

No se dispone de datos de benchmarks de tareas para comparar rendimiento entre estas variantes; la comparación se limita a formato, tamaño y fidelidad KL.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,04447 frente a BF16, superior a la de BFP8 (0,00084); para tareas sensibles a la precisión conviene usar bfp8.
- La evaluación de fidelidad solo cubre inglés y coreano; el comportamiento en otros idiomas no está verificado.
- El soporte está limitado al ecosistema Tenstorrent (tt-metal v0.81.1, ttnn); no se documenta compatibilidad con vLLM, llama.cpp u otros runtimes para estos pesos.
- No se publican benchmarks de tareas (razonamiento, código, matemáticas), por lo que el rendimiento real del modelo base en producción no está cuantificado en esta ficha.
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas.
- Sesgos conocidos del modelo base no documentados en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con los cambios introducidos por Xylolabs.
- El repositorio incluye scripts propios (pack_tensix.py, verify_grid.py) bajo la misma licencia; su uso en producción requiere validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio del toolkit de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Blog del modelo base Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Licencia: https://huggingface.co/Xylolabs/Qwen3.5-4B-Tenstorrent-Tensix/blob/main/LICENSE

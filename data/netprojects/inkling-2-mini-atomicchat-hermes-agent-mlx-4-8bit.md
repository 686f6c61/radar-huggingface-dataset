# netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-MLX-4-8bit

## Resumen

Inkling 2 Mini AtomicChat Hermes Agent MLX 4-8bit es una conversión nativa al formato MLX de Apple Silicon del modelo AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA, publicada por el usuario netprojects. Se trata de un modelo multimodal de tipo image-text-to-text en el que el adaptador LoRA de AtomicChat (entrenado con Unsloth sobre una base de 4 bits) se ha fusionado con el modelo base Inkling 2 Mini aplicando un multiplicador externo de 0,5. El resultado es un artefacto autónomo que no requiere cargar el LoRA por separado.

El modelo cuenta con 26.388.641.280 parámetros totales (unos 26,4 mil millones) y se distribuye en safetensors con cuantización mixta de 4 y 8 bits, ocupando 20,2 GB en el repositorio. La arquitectura interna se etiqueta como `inkling2_loop`, un detalle que sugiere un diseño con capas recurrentes o de bucle, aunque la model card no desarrolla la arquitectura. Está pensado para ejecutarse con MLX-VLM 0.8.2 sobre hardware Apple Silicon, lo que lo convierte en una opción para inferencia local en Mac.

La relevancia de esta ficha es doble: por un lado documenta un caso de port y cuantización comunitaria de un modelo con adaptador de agente (Hermes Agent), y por otro advierte de que el autor solo validó un smoke test de imagen y una prueba de tool-call de dos turnos. No hay benchmarks, ni evaluación de calidad comparativa, ni pruebas de decodificación especulativa. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop` (detalle no disponible en la model card) |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | mixta 4-bit y 8-bit (mixed-precision) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La model card identifica la arquitectura como `inkling2_loop` y describe el proceso de construcción: el adaptador AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA se fusiona en el Inkling 2 Mini original con un multiplicador LoRA externo de 0,5. El adaptador se entrenó sobre la base de 4 bits de Unsloth y este build lo transfiere al layout stock de NetProjects. Los tensores empaquetados no modificados se verificaron byte a byte, y los pesos draft incluidos no se ejercitaron.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO. El tag `harness-adapter` y el nombre Hermes Agent sugieren un ajuste orientado a uso agéntico y tool calling, pero no se aportan métricas de ese entrenamiento. Tampoco se documenta ninguna innovación de decodificación especulativa activa: los pesos draft están presentes pero el autor indica que no se probaron.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `conversational`).
- Entrada de imagen y texto (`image-text-to-text`), validada con un smoke test de imagen.
- Tool calling / function calling, validado con una prueba de dos turnos contra la API local.
- Orientación a agentes: el tag `harness-adapter` y el nombre Hermes Agent apuntan a uso en flujos agénticos.
- Capacidades multilingües: no disponible.
- Modo thinking, visión avanzada, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistente local en Mac: ejecución con `mlx_vlm.server` sobre Apple Silicon para conversaciones privadas sin salida a la nube, aprovechando el formato MLX nativo.
- Automatización agéntica con tool calling: integración en un harness que invoque funciones locales (ficheros, shell, APIs) mediante el soporte de function calling validado por el autor.
- Análisis de imágenes en escritorio: descripción o extracción de información de capturas y documentos escaneados gracias al pipeline image-text-to-text.
- Prototipado de agentes Hermes: base para experimentar con el adaptador Hermes Agent sin gestionar un LoRA separado, al venir fusionado.
- Evaluación comparativa de cuantizaciones: referencia para medir el impacto de la cuantización mixta 4/8-bit frente a otras conversiones del mismo modelo.
- Desarrollo offline en portátiles Apple: despliegue en un Mac con memoria unificada suficiente, útil para demos y pruebas de concepto sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta un smoke test de imagen y una prueba de tool-call de dos turnos; no hay datos de MMLU, HumanEval, GSM8K ni comparativas de calidad.

## Requisitos de hardware

- VRAM/memoria: el repo pesa 20,2 GB en safetensors; en memoria unificada de Apple Silicon se necesita espacio para pesos más overhead de MLX y contexto, por lo que se recomienda un Mac con al menos 32 GB de memoria unificada.
- GPU: orientado a Apple Silicon (M-series) mediante MLX; no se documenta soporte para A100, H100 ni RTX 4090 en esta conversión.
- Consumer GPU: no aplica directamente; el formato MLX no está pensado para GPUs NVIDIA.
- Despliegue: `mlx_vlm.server --model netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-MLX-4-8bit --host 127.0.0.1 --port 8000` con MLX-VLM 0.8.2.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-MLX-4-8bit | 26,4 B | no disponible | MLX safetensors 4/8-bit | Apache 2.0 | Port comunitario, sin benchmarks |
| AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA | no disponible | no disponible | LoRA | no disponible | Adaptador original fusionado en este build |
| Inkling 2 Mini (stock) | no disponible | no disponible | no disponible | no disponible | Modelo base sobre el que se aplica el adaptador |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Sin benchmarks publicados: no hay evidencia de calidad frente al modelo base ni frente a otras cuantizaciones.
- Validación mínima: solo se probaron un smoke test de imagen y un tool-call de dos turnos; el rendimiento del cliente Hermes Agent no se probó.
- Decodificación especulativa: los pesos draft están incluidos pero no se ejercitaron, por lo que no debe asumirse aceleración.
- Idiomas y contexto: no documentados, lo que impide garantizar comportamiento multilingüe o ventanas largas.
- Sesgos y alucinaciones: no evaluados en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar LICENSE y NOTICE del repositorio por posibles atribuciones adicionales.
- Dependencia de ecosistema: requiere MLX-VLM 0.8.2 y hardware Apple Silicon; no es portable a stacks CUDA sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-AtomicChat-Hermes-Agent-MLX-4-8bit
- Modelo base (LoRA): https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA
- Revisión concreta del adaptador citada: https://huggingface.co/AtomicChat/Inkling-2-Mini-Hermes-Agent-LoRA/tree/9abe79568bf21dd60ca23ee98b8007c7b766fddc

# pastashrimps/Agent-Venus-35BA3B-oQ6h-Vision-MTP

## Resumen

Agent-Venus-35BA3B-oQ6h-Vision-MTP es una conversión cuantizada del modelo inclusionAI/Agent-Venus-35BA3B, publicada por el usuario pastashrimps para ejecutarse en Apple Silicon mediante oMLX. El modelo base es un MoE multimodal (visión-lenguaje) construido sobre el backbone Qwen4-35B-A3B, con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Esta versión conserva las 40 capas del decodificador, los 256 expertos enrutados por capa, la capa de borrador nativa para multi-token prediction y el codificador de visión en BF16.

La conversión emplea cuantización Trellis V2 de 6 bits (esquema oQ6h de oMLX) para las proyecciones de los expertos enrutados, con 45,21 GiB de pesos totales en 10 ficheros safetensors. Está orientada a agentes y uso de herramientas (tool calling, function calling), con soporte de razonamiento en múltiples pasos, generación de texto y comprensión de imagen-texto. Su relevancia reside en hacer viable un MoE multimodal de ~35B en hardware Apple Silicon con una reducción del 57,3 % frente a los pesos originales.

No incluye benchmarks de tareas, mediciones de throughput ni evaluación de contexto largo; la propia model card advierte de ello.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (Qwen4-35B-A3B) con capa de borrador MTP y codificador de visión |
| Parametros totales | ~35B (nombre 35BA3B; recuento no verificado) |
| Parametros activos | ~3B por token (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Trellis 6-bit (oQ6h), afín 6-bit y 8-bit con grupos de 32/64/128; visión y ruters en BF16; media de 6,834 bits por valor fuente |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (10 ficheros, 48,54 GB / 45,21 GiB), librería mlx |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal con 40 capas de decodificador, 256 expertos enrutados por capa, un experto compartido y una capa de borrador nativa para decodificación especulativa (multi-token prediction). El codificador de visión y los 41 ruters de top-k se mantienen en BF16; el resto se cuantiza mediante el esquema oQ6h de oMLX con códigos Trellis V2 de 6 bits, que cubren el 80,5 % de los valores de proyección de los expertos enrutados. La tabla PLE de n-gramas aporta 16,69 GiB al total de pesos.

La conversión no realiza entrenamiento adicional, fusionado ni poda de expertos: solo cambia el formato de pesos y el empaquetado del tokenizer y del procesador. El calibrado se hizo en streaming sobre el BF16 original con 1.024 secuencias de 512 tokens y 122.880 posiciones de token adicionales para la codificación Trellis y el refinado afín, alcanzando 10.457 de 10.496 expertos enrutados (quedan 39 expertos sin observar, conservados en el modelo). El autor no proporciona datos de composición del dataset de entrenamiento original, número de tokens ni si hubo RLHF/DPO, que corresponderían al modelo base inclusionAI/Agent-Venus-35BA3B.

## Capacidades

- Generación de texto y razonamiento multi-paso, con nivel de esfuerzo de razonamiento configurable (`low` a `xhigh`; por defecto `xhigh`).
- Comprensión de imagen-texto (pipeline `image-text-to-text`).
- Tool calling y function calling, con guía explícita del empaquetado de resultados de herramientas y medios.
- Uso en agentes: la model card indica que una sola copia cargada puede servir a varios clientes; cada conversación necesita memoria adicional para su contexto.
- Decodificación especulativa nativa mediante la cabecera MTP (modo Lightning MTP), habilitable en oMLX.
- Soporte multilingüe limitado a inglés y chino.

## Casos de uso

- Agentes con invocación de herramientas sobre Apple Silicon: servir un flujo de function calling en una máquina con chip M-series mediante oMLX, aprovechando que el modelo está cuantizado a 45,21 GiB y usa solo ~3B parámetros activos por token.
- Asistentes multimodales locales: procesar capturas de pantalla o documentos escaneados junto con instrucciones de texto gracias al codificador de visión en BF16 y al pipeline image-text-to-text.
- Automatización de tareas de escritorio en macOS: integrar el modelo en un agente que lea imágenes de pantalla y ejecute llamadas a herramientas, con varios clientes compartiendo una copia cargada.
- Generación de código asistida en local: usar el modo de razonamiento (`low` para respuestas cortas) en tareas de autocompletado y refactorización con contexto de repositorio, siempre validando los argumentos de herramienta antes de ejecutarlos.
- Respuestas conversacionales en inglés y chino: atención a usuarios bilingües con un único modelo, sin requerir conexión a un proveedor en la nube.
- Despliegue con múltiples conversaciones concurrentes: repartir un solo checkpoint entre varios clientes, teniendo en cuenta la memoria adicional por contexto en cada conversación.
- Pruebas de decodificación especulativa en MLX: comparar el rendimiento con la cabecera MTP activada y desactivada para evaluar el speedup en hardware concreto (no hay cifras publicadas).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que esta versión no incluye evaluación de tareas, medición de throughput ni evaluación de contexto largo.

## Requisitos de hardware

- 45,21 GiB de pesos (48,54 GB en disco) solo para el checkpoint; la model card recomienda reservar memoria adicional para búferes de inferencia, procesamiento de imagen y cachés de contexto.
- La tabla PLE de n-gramas suma 16,69 GiB al total de pesos, lo que condiciona fuertemente el requisito base.
- Chip Apple Silicon con memoria unificada; no está indicado el mínimo exacto, pero el tamaño del checkpoint descarta configuraciones por debajo de ~64 GB de memoria unificada para uso cómodo con contexto.
- No está pensado para GPUs NVIDIA: la librería es `mlx` y los kernels Trellis de oMLX son específicos de Apple. En GPUs consumer (RTX 4090, etc.) no hay soporte documentado.
- Despliegue: oMLX (versión parcheada 0.8.9 con MLX 0.32.5 en la conversión) con el motor VLM y `Trust Remote Code off`; los cargadores MLX genéricos pueden carecer de los kernels Trellis.
- Latencia y throughput: no disponibles (sin mediciones publicadas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Plataforma |
|---|---|---|---|---|---|
| pastashrimps/Agent-Venus-35BA3B-oQ6h-Vision-MTP | ~35B totales / ~3B activos | no disponible | Trellis 6-bit (45,21 GiB) | Apache 2.0 | MLX / Apple Silicon |
| pastashrimps/Agent-Venus-35BA3B-oQ8e-Vision-MTP | ~35B totales / ~3B activos | no disponible | 8-bit (16,93 GiB más de pesos que oQ6h) | Apache 2.0 | MLX / Apple Silicon |
| pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP | ~35B totales / ~3B activos | no disponible | 4-bit (12,41 GiB menos de pesos que oQ6h) | Apache 2.0 | MLX / Apple Silicon |
| inclusionAI/Agent-Venus-35BA3B | ~35B totales / ~3B activos | no disponible | BF16 (modelo original) | Apache 2.0 | Multiplataforma |

El rendimiento comparado no está disponible en ninguno de los casos. El artículo referencia el checkpoint oQ8e y oQ4e publicados por el mismo autor como alternativas de precisión mayor y menor respectivamente.

## Limitaciones y advertencias

- Calidad de cuantización no evaluada: 39 expertos enrutados nunca se observaron durante el calibrado y quedan sin refinar; no hay evaluación de tareas que respalde el rendimiento tras la cuantización.
- Riesgo de alucinación y de argumentos de herramienta erróneos: la model card recomienda comprobar los argumentos generados antes de ejecutarlos.
- Idiomas: solo inglés y chino; no hay soporte documentado de español.
- Longitud de contexto: no disponible, lo que impide planificar cargas de trabajo de contexto largo.
- Licencia Apache 2.0, con las restricciones estándar del modelo base; no hay cláusulas adicionales documentadas en la conversión.
- Dependencia de oMLX parcheado y kernels Trellis: otros cargadores MLX pueden no cargar correctamente el modelo.
- El tokenizer y la plantilla de chat proceden del paquete de compatibilidad del editor original; se deben seguir sus guías sobre tokens de control y orden de resultados de herramientas con medios.
- La conversión no realiza entrenamiento adicional ni fusionado; cualquier limitación del modelo base se mantiene.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ6h-Vision-MTP
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/tree/b462b7c093d38d35e2fb877cf90a160667fc4a34
- Backbone Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante oQ8e: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ8e-Vision-MTP
- Variante oQ4e: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ4e-Vision-MTP
- Notas de conversión: ./CONVERSION.md (relativa al repositorio)
- Precisión por módulo: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ6h-Vision-MTP/blob/main/details/precision.csv
- Cambios respecto al upstream: ./CHANGES.md (relativa al repositorio)
- Checksums SHA-256: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ6h-Vision-MTP/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/pastashrimps/Agent-Venus-35BA3B-oQ6h-Vision-MTP/blob/main/LICENSE
- oMLX: https://github.com/jundot/omlx
- Guía de tokenizer y compatibilidad: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/b462b7c093d38d35e2fb877cf90a160667fc4a34/README-tokenizer.md#compatibility
- Instrucciones de inferencia del upstream: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/b462b7c093d38d35e2fb877cf90a160667fc4a34/README.md#inference
- Citación del upstream: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B/blob/b462b7c093d38d35e2fb877cf90a160667fc4a34/README.md#citation
- Layout de cuantización: ./details/quantization.json (relativa al repositorio)

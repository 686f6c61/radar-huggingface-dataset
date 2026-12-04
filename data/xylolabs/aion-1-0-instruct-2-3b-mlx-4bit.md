# Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit

## Resumen

Aion 1.0 Instruct 2.3B MLX 4-bit es una cuantización en 4 bits del modelo instructivo Aion 1.0 Instruct 2.3B de Microsoft, publicada por Xylolabs y empaquetada en formato MLX para su ejecución nativa en Apple Silicon. El modelo base es un transformer decoder-only de 2.288.831.488 parámetros (aproximadamente 2,3 mil millones), afinado para instrucciones y conversación, con soporte declarado para ocho idiomas: inglés, alemán, español, portugués, italiano, francés, chino y japonés. Esta versión concreta no es un modelo nuevo, sino una conversión de pesos a 4 bits con un puerto propio del código del modelo (`aion_instruct.py`) para la librería `mlx-lm`.

La relevancia de esta ficha radica en que permite ejecutar un modelo instructivo multilingüe de 2,3B parámetros en equipos de consumo con memoria unificada de Apple, con un peso de solo 1,64 GB y una ventana de contexto declarada de 32K tokens. Es una opción práctica para prototipado local, asistentes conversacionales en el dispositivo y despliegues de baja latencia en macOS, sin depender de GPUs dedicadas ni de servicios en la nube.

La cuantización está documentada con métricas de fidelidad frente a los pesos BF16: divergencia KL media de 0,01738 y acuerdo top-1 del 94,17% en texto mixto (chat y WikiText-2), lo que sitúa la pérdida de calidad en un rango aceptable para uso conversacional, aunque no despreciable para tareas de alta precisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo instructivo; detalles internos de capas y atención no disponibles en la informacion proporcionada) |
| Parametros totales | 2.288.831.488 (~2,3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens (según la tabla de recomendación de hardware de la model card) |
| Tipos de cuantizacion | MLX 4-bit (esta versión); la model card referencia también MLX 8-bit (2,43 GB) |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja |
| Licencia | MIT |
| Formato de pesos | safetensors en formato MLX (librería `mlx-lm`); requiere `--trust-remote-code` |
| Tamano del repositorio | 1,7 GB (pesos 4-bit: 1,64 GB) |
| Modelo base | microsoft/Aion-1.0-Instruct-2.3B |
| Libreria | mlx (`mlx-lm==0.32.2` en el ejemplo de la model card) |
| Fecha de publicacion | 2026-11-20 (actualizado 2026-11-29) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 2,3B parámetros afinado para instrucciones. La información disponible no detalla el número de capas, la dimensión oculta, el esquema de atención ni la composición del dataset de entrenamiento (número de tokens, mezcla de dominios, uso de RLHF/DPO). Tampoco se especifican innovaciones técnicas del modelo base como decodificación especulativa o atención lineal; estos datos figuran como no disponibles en la información proporcionada.

Lo que sí está documentado es el proceso de cuantización realizado por Xylolabs: conversión de los pesos BF16 a MLX 4-bit y port del código del modelo a `aion_instruct.py`, un módulo Python que `mlx-lm` carga únicamente con `--trust-remote-code`. La evaluación de fidelidad se hizo en float32 contra los pesos BF16 sobre un conjunto reservado de chat y WikiText-2, reportando divergencia KL media y acuerdo top-1 (ver sección de benchmarks). No se documenta ningún reentrenamiento ni ajuste adicional sobre el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, con formato instructivo (chat).
- Soporte multilingüe en ocho idiomas: inglés, alemán, español, portugués, italiano, francés, chino y japonés.
- Razonamiento y respuesta a instrucciones dentro de la categoría de modelos pequeños (2,3B), adecuado para tareas de complejidad moderada.
- Ejecución local en Apple Silicon mediante MLX, con contexto de hasta 32K tokens.
- No se documenta en la información disponible soporte de tool calling, function calling, modo agente, visión, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente conversacional en el dispositivo: el modelo puede mantener diálogos multi-turno con hasta 32K tokens de contexto en un Mac con memoria unificada, sin enviar datos a la nube, lo que resulta adecuado para aplicaciones con requisitos de privacidad.
- Prototipado rápido de chatbots: con 1,64 GB de pesos y `mlx-lm`, se puede levantar un endpoint de generación en minutos en un portátil Apple, ideal para validar prompts y flujos antes de escalar a modelos mayores.
- Procesamiento de documentos multilingües: su cobertura de ocho idiomas permite resumir, extraer y reformular texto en inglés, español, francés, alemán, portugués, italiano, chino y japonés dentro de una misma aplicación.
- Generación de texto asistida en editores: integración como motor de autocompletado o reescritura en herramientas de escritura para macOS, aprovechando la baja latencia de la inferencia local en MLX.
- Clasificación y etiquetado de texto por lotes: para volúmenes moderados, un modelo de 2,3B cuantizado a 4 bits permite ejecutar pipelines de etiquetado sin coste de API, aceptando una ligera pérdida de fidelidad (94,17% de acuerdo top-1).
- Educación y demostraciones: útil en entornos docentes o de investigación para experimentar con cuantización, evaluación de fidelidad KL/top-1 y despliegue local en hardware de consumo.
- Filtrado y preprocesado previo a modelos mayores: usar este modelo como primera etapa para tareas simples (normalización, extracción de entidades, respuestas cortas) y reservar modelos grandes para los casos complejos.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente a los pesos BF16, no resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de capacidad en la información disponible.

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 1,64 GB | 2,43 GB |
| Divergencia KL media (texto mixto) | 0,01738 | 0,00047 |
| Acuerdo top-1 | 94,17% | 98,96% |

La evaluación se realizó en float32 contra los pesos BF16, sobre un conjunto reservado de chat y WikiText-2. La diferencia entre 4 y 8 bits es sustancial en KL (unas 37 veces mayor en 4-bit), lo que sugiere que la versión de 8 bits es preferible cuando la fidelidad de distribución importa.

## Requisitos de hardware

- VRAM/memoria estimada: 1,64 GB de pesos en 4-bit; con contexto de 32K y caché KV, el consumo real será mayor y dependerá de la implementación (no se publica una cifra exacta).
- Hardware objetivo: Apple Silicon con memoria unificada. La model card recomienda desde un Mac Studio M5 Max o MacBook Pro de 14 pulgadas M5 Max con 32 GB hasta configuraciones de 512 GB (M5 Ultra).
- GPU de consumo: no aplica de forma nativa; MLX está diseñado para Apple Silicon. Para GPUs NVIDIA/AMD sería necesario reconvertir los pesos a otro formato (GGUF, safetensors estándar), lo cual no se documenta en esta ficha.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 en el ejemplo), con `mlx_lm.generate`; requiere `--trust-remote-code` para cargar `aion_instruct.py`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Aion 1.0 Instruct 2.3B MLX 4-bit (esta ficha) | 2,3B | 32K | MIT | MLX safetensors 4-bit | Cuantización de Xylolabs; requiere Apple Silicon |
| Aion 1.0 Instruct 2.3B (Microsoft, base) | 2,3B | no disponible | MIT (según herencia) | safetensors BF16 | Modelo original; sin cuantizar |
| Versión MLX 8-bit del mismo modelo | 2,3B | 32K | MIT | MLX safetensors 8-bit | Mayor fidelidad (KL 0,00047), 2,43 GB |

No se dispone en la información proporcionada de comparaciones con otros modelos de 2-3B (por ejemplo, familias tipo Qwen, Llama o Gemma en ese rango), por lo que la comparativa se limita a las variantes del propio modelo.

## Limitaciones y advertencias

- La cuantización 4-bit introduce una pérdida de fidelidad medible: KL media de 0,01738 y acuerdo top-1 del 94,17%, lo que implica que aproximadamente 1 de cada 17 tokens predichos difiere del modelo BF16. Para tareas sensibles a la precisión, considerar la variante 8-bit.
- El modelo base es de 2,3B parámetros: su capacidad de razonamiento, matemáticas y código es limitada en comparación con modelos de mayor tamaño; no se han publicado benchmarks que cuantifiquen estas capacidades.
- No se documenta soporte de tool calling, function calling ni modo agente; no asumir estas capacidades sin validación empírica.
- Riesgo de alucinación inherente a los modelos generativos pequeños, especialmente en consultas factuales y en idiomas con menos datos de entrenamiento.
- La cobertura de ocho idiomas está declarada, pero no se aportan métricas por idioma; el rendimiento en chino, japonés o portugués puede ser inferior al del inglés.
- Requiere `--trust-remote-code`: el código del modelo (`aion_instruct.py`) se ejecuta desde el repositorio, lo que implica un riesgo de seguridad si no se audita previamente.
- Dependencia de Apple Silicon y `mlx-lm`: no es directamente portable a CUDA sin reconversión de pesos.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones del modelo base de Microsoft y citar adecuadamente la autoría.
- Sesgos: no se documentan evaluaciones de sesgo en la información disponible.

## Enlaces

- Hugging Face (esta versión): https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit
- Modelo base en Hugging Face: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Repositorio de código de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería `mlx-lm`: https://github.com/ml-explore/mlx-lm
- Licencia (copia en el repo): https://huggingface.co/Xylolabs/Aion-1.0-Instruct-2.3B-MLX-4bit/blob/main/LICENSE

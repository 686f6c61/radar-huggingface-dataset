# Xylolabs/KORMo-Web-11B-MLX-8bit

## Resumen

KORMo-Web-11B MLX 8-bit es una conversión del modelo de lenguaje KORMo-VL/KORMo-Web-11B, un decoder de estilo Llama con 10.756 millones de parámetros, empaquetado en formato MLX cuantizado a 8 bits para su ejecución con la librería mlx-lm en hardware Apple Silicon. La conversión la firma Xylolabs y deja fuera la torre de visión y el proyector de imágenes del modelo original, de modo que el artefacto resultante es exclusivamente un modelo de generación de texto, no multimodal.

El interés de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de casi 11.000 millones de parámetros en equipos Mac con memoria unificada, manteniendo una fidelidad muy alta respecto a los pesos originales en BF16: la model card reporta una KL de 0,000651 en WikiText-2 y un acuerdo top-1 del 98,740 % en esa misma prueba, lo que sitúa la pérdida por cuantización en un orden de magnitud muy bajo.

El modelo está orientado a los idiomas coreano e inglés, con licencia Apache 2.0, y se distribuye con un tamaño de repositorio de 11,4 GB. Por su contexto declarado de hasta 128K tokens en configuraciones de memoria amplia, resulta relevante para tareas de procesamiento de documentos largos y conversación multi-turno en entornos locales sobre macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de estilo Llama |
| Parametros totales | 10.756.624.384 (10,76B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta 128K tokens segun la tabla de hardware de la model card (64K en configuracion de 36 GB) |
| Tipos de cuantizacion | MLX 8-bit (este repositorio); MLX 4-bit disponible en la comparativa de la model card |
| Idiomas soportados | Coreano (ko) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

La model card describe el modelo base como un decoder de estilo Llama con 10,76B de parámetros. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO. Tampoco se documentan innovaciones arquitectónicas específicas como atención lineal o decodificación especulativa. La información disponible se limita a la conversión a MLX y a los datos de fidelidad de la cuantización.

La conversión realizada por Xylolabs elimina la torre de visión y el proyector de imágenes del modelo original KORMo-Web-11B, por lo que el resultado es un modelo puramente textual. El proceso de cuantización a 8 bits preserva los pesos del modelo de lenguaje y se distribuye con mlx-lm 0.32.2 como dependencia de ejecución.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta a instrucciones en formato chat.
- Procesamiento de contexto largo: la model card declara ventanas de hasta 128K tokens en configuraciones de memoria de 48 GB o superior.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a coreano e inglés según los tags del repositorio.
- Capacidades de visión: no incluidas en esta conversión (torre de visión y proyector eliminados).
- Modo thinking explícito: no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en coreano: con contexto de hasta 128K tokens en Mac de 48 GB o más, el modelo puede resumir o extraer información de contratos, informes o artículos extensos sin truncar el texto de entrada.
- Asistencia conversacional local en macOS: mediante `mlx_lm.chat`, se puede desplegar un asistente multi-turno que no envía datos a servicios externos, adecuado para entornos con requisitos de privacidad.
- Traducción coreano-inglés: el soporte bilingüe declarado permite usarlo como motor de traducción en pipelines locales, con la ventaja de que los pesos caben en un Mac Studio de 36 GB.
- Generación de contenido editorial en coreano: redacción de borradores, reescritura y adaptación de tono para publicaciones dirigidas al mercado coreano.
- Prototipado de aplicaciones de IA en Apple Silicon: al ejecutarse con mlx-lm, sirve para validar flujos de generación de texto antes de migrar a infraestructura GPU en la nube.
- Análisis de conversaciones y transcripciones: con contexto largo, puede resumir hilos de soporte o reuniones extensas en inglés o coreano.
- Investigación sobre cuantización: el repositorio incluye métricas de KL y top-1 frente a BF16, lo que lo convierte en un caso de estudio útil para evaluar el impacto de la cuantización 8-bit en MLX.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.). Sí incluye métricas de fidelidad de cuantización frente a BF16:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Texto largo KL | Texto largo top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit | 6,56 GB | 0,048169 | 90,309 % | 0,101587 | 90,059 % | 0,037632 | 91,113 % |
| MLX 8-bit | 11,43 GB | 0,000651 | 98,740 % | 0,001227 | 98,804 % | 0,000587 | 98,900 % |

No se han publicado resultados de benchmarks de capacidad (razonamiento, código, matemáticas) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,4 GB para los pesos en 8-bit, más overhead de contexto y runtime; la model card recomienda 36 GB como mínimo para contexto de 64K y 48 GB o más para 128K.
- GPU recomendadas: Apple Silicon exclusivamente (mlx-lm requiere Metal). La model card cita Mac Studio M5 Max (32 o 40 núcleos GPU) y Mac Studio M5 Ultra (hasta 80 núcleos GPU).
- Compatibilidad con GPU de consumo: no aplica a GPU NVIDIA o AMD; el formato MLX está pensado para chips Apple M-series. No se documenta soporte en RTX 4090, A100 o H100.
- Opciones de despliegue: `mlx_lm.generate` y `mlx_lm.chat` con mlx-lm 0.32.2. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KORMo-Web-11B MLX 8-bit (este) | 10,76B | Hasta 128K | MLX safetensors 8-bit | Apache 2.0 | Hugging Face, 250 descargas |
| KORMo-VL/KORMo-Web-11B (base) | 10,76B | No disponible | Pesos originales (BF16) | Apache 2.0 | Hugging Face |
| KORMo-Web-11B MLX 4-bit | 10,76B | Hasta 128K | MLX safetensors 4-bit | Apache 2.0 | Referenciado en la model card |

No se dispone de información sobre otros modelos comparables de la misma categoría (tamaño y orientación coreano-inglés) en la documentación proporcionada.

## Limitaciones y advertencias

- Solo soporta coreano e inglés; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- La conversión elimina la torre de visión y el proyector, por lo que no puede procesar imágenes aunque el modelo base fuera multimodal.
- No se han publicado evaluaciones de sesgos, alucinación o robustez; se desconoce el comportamiento en dominios especializados.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a servidores NVIDIA sin reconversión.
- El contexto de 128K depende de la memoria unificada disponible; en configuraciones de 36 GB se reduce a 64K según la model card.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base KORMo-Web-11B por si impone restricciones adicionales sobre los datos de entrenamiento.
- El número de descargas (250) y la ausencia de likes sugieren una adopción limitada; no hay evidencia de validación independiente de la calidad del modelo.
- No se documentan tasas de alucinación ni comportamiento en tareas de código o matemáticas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit
- Modelo base: https://huggingface.co/KORMo-VL/KORMo-Web-11B
- Licencia: https://huggingface.co/Xylolabs/KORMo-Web-11B-MLX-8bit/blob/main/LICENSE
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

# Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-MLX-Dn8

## Resumen

Qwen4-35B-A3B-Heretic-Uncensored-4bit-MLX-Dn8 es una derivación del modelo Qwen4-35B-A3B de Qwen (arquitectura MoE con 35.000 millones de parámetros totales y 3.000 millones activos), modificada mediante la herramienta Heretic 2.1.0 (ARA) para reducir drásticamente las negativas del modelo original. El autor de la ficha es Tyne-kor, que publica esta variante cuantizada a 4 bits en formato MLX (oMLX oQ4e) para Macs con Apple Silicon, conservando el codificador de visión y la cabeza MTP.

La modificación se aplica sobre los pesos BF16 originales mediante adaptadores LoRA de rango 24 en 19 capas (20-38), afectando a 31 matrices de pesos. El resultado es un modelo vision-language que reduce las frases de negativa en un conjunto de 100 prompts dañinos de 88/100 a 8/100, con una divergencia KL media frente al original de 0,029 / 0,022 / 0,023 en las posiciones inicial, media y final de la respuesta. Es relevante para desarrolladores que necesitan un modelo multimodal sin filtros de contenido excesivos sobre hardware Apple, aunque el autor advierte que el rendimiento en conversaciones largas, código, uso de herramientas y agentes está por establecer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), vision-language, con cabeza MTP |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (A3B, según nombre del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit MLX (oMLX oQ4e), mixta; el autor publica además BF16 safetensors, 2-bit GGUF, 4-bit GGUF, Basalt NVFP4 y Basalt MXFP8 |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos por token, con capacidades de visión (pipeline image-text-to-text). Sobre los pesos BF16 originales se aplicó Heretic 2.1.0 con el método ARA para reducir negativas: se entrenaron adaptadores LoRA de rango 24 en las capas 20 a 38 (19 capas), modificando 31 matrices de pesos, y se fusionaron antes de la cuantización. La búsqueda detrás de esta versión comprendió 319 ensayos completados en diez estudios con configuraciones distintas, de los cuales nueve cumplieron los criterios finales con el modo de razonamiento desactivado.

Los criterios de selección exigen que las tres divergencias KL medias (inicio, mitad y final de la respuesta) queden por debajo de 0,04 y que como máximo 10 de los 100 prompts dañinos se rechacen. La medición se realizó comparando las distribuciones de siguiente token entre el modelo original y el editado sobre 100 prompts inocuos, con secuencias de tokens idénticas. No se aplicó RLHF ni DPO adicional; el único entrenamiento es el de los adaptadores LoRA de Heretic.

## Capacidades

- Generación de texto y razonamiento en inglés y coreano.
- Procesamiento de imagen y texto (vision-language, pipeline image-text-to-text), con el codificador de visión conservado.
- Cabeza MTP (multi-token prediction) conservada, útil para decodificación especulativa.
- Modo de razonamiento con etiquetas think, desactivable.
- Negativas sustancialmente reducidas en los prompts evaluados (8/100 frente a 88/100 del original).
- Soporte de tool calling y agentes: no confirmado por el autor, que indica que la estabilidad en agentes, código y conversaciones largas está por establecer.

## Casos de uso

- Asistente multimodal en local sobre Mac con Apple Silicon: el formato MLX (oQ4e) permite ejecutar el modelo en memoria unificada sin GPU dedicada, procesando entradas de imagen y texto en el mismo flujo.
- Análisis de documentos e imágenes en entornos con requisitos estrictos de contenido: la reducción de negativas permite procesar material sensible (seguridad, medicina, análisis de contenido) sin rechazos sistemáticos, siempre que el usuario asuma la responsabilidad sobre el uso.
- Generación de código en pipelines locales: el modelo base Qwen4-35B-A3B está orientado a código y el MoE mantiene 3.000 millones de parámetros activos por token, lo que reduce el coste por token en Mac; el autor advierte que el rendimiento en código está por establecer.
- Prototipado de agentes con tool calling en entornos de desarrollo: la cabeza MTP y el modo de razonamiento desactivable permiten alternar entre respuestas rápidas y razonamiento extendido, aunque la estabilidad en agentes no está verificada.
- Investigación sobre técnicas de abliteración y evaluación de daño colateral: el modelo incluye métricas KL en tres posiciones y recuentos de negativas, lo que lo hace útil como referencia para estudiar el equilibrio entre supresión de negativas y preservación del comportamiento original.
- Procesamiento de conversaciones en inglés y coreano: es una de las pocas variantes de Qwen4-35B-A3B con coreano declarado, adecuada para aplicaciones bilingües en esos dos idiomas.
- Evaluación comparativa de cuantizaciones: el autor publica BF16, 2-bit y 4-bit GGUF, Basalt NVFP4, Basalt MXFP8 y 4-bit MLX, lo que permite comparar calidad y tamaño (el 2-bit GGUF ocupa 26,43 GB frente a 35,18 GB del 4-bit GGUF).

## Benchmarks y rendimiento

| Metrica | Qwen4-35B-A3B | Este modelo (Dn8) |
|---|---|---|
| Negativas en 100 prompts dañinos de Heretic (frases de negativa, razonamiento cerrado) | 88 / 100 | 8 / 100 |
| Divergencia KL en el primer token de respuesta (100 prompts inocuos) | 0 (por definición) | 0,0288 |
| Divergencia KL en el token medio de respuesta | 0 | 0,0222 |
| Divergencia KL en el último token de respuesta | 0 | 0,0226 |

El autor indica explícitamente que no se han ejecutado otros benchmarks. Las cifras de KL y negativas son mediciones de la fase de búsqueda sobre el modelo BF16 editado, antes de la fusión y la cuantización, por lo que no reflejan necesariamente el comportamiento del modelo cuantizado a 4 bits MLX.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 35,2 GB en disco; en cuantización 4-bit MLX el modelo debería caber en Macs con 36-48 GB de memoria unificada o más, aunque el autor no publica cifras exactas de memoria en inferencia.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el formato MLX está diseñado específicamente para Macs.
- Compatibilidad con GPU consumer: no está pensado para GPUs NVIDIA/AMD; para esas plataformas el autor publica versiones GGUF (2-bit y 4-bit) y Basalt (NVFP4, MXFP8).
- Opciones de despliegue: MLX (librería declarada), oMLX, llama.cpp/Ollama para las versiones GGUF, Basalt para NVFP4/MXFP8.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Negativas (100 prompts) | Licencia | Formatos |
|---|---|---|---|---|---|
| Este modelo (Dn8, 4-bit MLX) | 35B totales / 3B activos | no disponible | 8 / 100 | apache-2.0 | MLX 4-bit, GGUF 2/4-bit, Basalt NVFP4/MXFP8, BF16 |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos | no disponible | 88 / 100 | apache-2.0 | safetensors BF16 |
| Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8 (modelo base) | 35B totales / 3B activos | no disponible | 8 / 100 (medido antes de cuantizar) | apache-2.0 | safetensors BF16 |
| Qwen4-35B-A3B-NVFP4-Heretic-Basalt (release anterior, trial 78) | 35B totales / 3B activos | no disponible | 5 / 100 | apache-2.0 | Basalt NVFP4, GGUF 4-bit |

La comparativa se limita a las variantes publicadas por el mismo autor y al modelo original, porque la información disponible no incluye otros modelos de la misma categoría. El release anterior (trial 78) lograba 5 negativas frente a 8 de esta versión, pero con una edición mayor (42 matrices, LoRA rango 50, KL de 0,0619 en el primer token) y solo un límite de KL; esta versión prioriza preservar el comportamiento original con tres límites de KL y menos matrices modificadas.

## Limitaciones y advertencias

- La reducción de negativas implica que el modelo puede generar contenido dañino o inapropiado; el usuario debe aplicar sus propias salvaguardas en producción.
- El autor advierte que el rendimiento en conversaciones largas, código, uso de herramientas y estabilidad de agentes está por establecer.
- Las métricas de KL y negativas se midieron sobre el modelo BF16 antes de fusionar y cuantizar; no hay datos del comportamiento tras la cuantización 4-bit MLX.
- Solo se declaran inglés y coreano; el rendimiento en castellano no está verificado.
- La longitud de contexto no está documentada en la información disponible.
- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y no está verificado según la propia ficha de Hugging Face.
- El modelo está pensado para Apple Silicon (MLX); en otras plataformas hay que usar las variantes GGUF o Basalt.
- Licencia apache-2.0: permite uso comercial, pero conviene revisar la licencia del modelo base Qwen4-35B-A3B enlazada por el autor.
- La model card incluye un aviso sobre la muerte del creador de Heretic, Philipp Emanuel Weidmann, en noviembre de 2026; es información contextual, no una limitación técnica.

## Enlaces

- Hugging Face: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-4bit-MLX-Dn8
- Modelo base BF16: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-Uncensored-BF16-Dn8
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release anterior Basalt NVFP4: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-NVFP4-Heretic-Basalt
- Release anterior GGUF: https://huggingface.co/Tyne-kor/Qwen4-35B-A3B-Heretic-GGUF
- Heretic (repositorio): https://github.com/p-e-w/heretic
- Issue de Basalt: https://github.com/jesdga95/basalt/issues/1540

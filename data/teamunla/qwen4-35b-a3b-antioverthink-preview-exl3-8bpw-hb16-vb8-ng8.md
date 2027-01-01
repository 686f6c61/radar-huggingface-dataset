# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-8bpw-hb16-vb8-ng8

## Resumen

Qwen4-35B-A3B-AntiOverthink-Preview-exl3-8bpw-hb16-vb8-ng8 es una conversión cuantizada a ExLlamaV3 (EXL3) del modelo TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16, un fine-tune de la familia Qwen4 en arquitectura MoE (Mezcla de Expertos) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Lo desarrolla TeamUNLa (Comunidad de Sistemas de la UNLa), y su propósito principal es reducir la tendencia del modelo base a extender en exceso los bloques de razonamiento (etiquetas think), lo que se traduce en menor tiempo de cómputo despilfarrado en divagaciones internas y en una respuesta más ágil sin pérdida apreciable de calidad.

El modelo está pensado para ejecutarse en equipos domésticos: la cuantización de 8 bits por peso (8 bpw) con asignación no uniforme de bits por tensor reduce el tamaño de descarga a unos 54,4 GB, y gracias al offloading de capas y expertos entre VRAM y RAM puede funcionar con tan solo 8 GB de VRAM dedicada. La versión publicada es una preview; según la model card, la versión v1.0 incorporará mejoras en el ajuste, la plantilla de chat, las cabezas MTP y un modelo borrador DFlash dedicado.

Su relevancia actual radica en que ofrece una alternativa pragmática para despliegues locales de razonamiento en español e inglés, combinando arquitectura MoE, cuantización optimizada para velocidad y un control del overthinking que mejora la relación calidad/tiempo en flujos de agentes y generación conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), tipo `qwen4_moe` |
| Parametros totales | ~35B (modelo base), desglosado en 35B parámetros + 20B embeddings n-gram + 2B MTP; pesos completos según metadatos del Hub: 18.795.285.632 |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (exl3), 8 bpw, receta `hb16-vb8-ng8` con asignación no uniforme de bits por tensor |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato ExLlamaV3 / EXL3) |

Datos complementarios: tamaño del repositorio de 58,5 GB (descarga de 54,4 GB según la model card), biblioteca declarada `exllamav3`, pipeline `text-generation` y fecha de creación 2026-12-29.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura MoE de la familia Qwen4: aproximadamente 35.000 millones de parámetros totales con unos 3.000 millones activos por token, a los que se añaden 20.000 millones de parámetros correspondientes a una caché de embeddings n-gram y 2.000 millones adicionales para cabezas MTP (Multi-Token Prediction). La cuantización EXL3 de 8 bpw utiliza una asignación no uniforme de bits entre tensores, diseñada para preservar la calidad del modelo original reduciendo el footprint a aproximadamente la mitad.

El detalle del entrenamiento del fine-tune AntiOverthink (número de tokens, composición del dataset, uso de RLHF o DPO) no está disponible en la información proporcionada. Según la model card, el ajuste parte del trabajo de harness-hub en Qwen4-35B-A3B-opencode-adapted-xhigh-preview y su objetivo concreto es acortar los bloques de razonamiento del modelo base. La verificación de calidad de la cuantización EXL3 se realizó con la propia herramienta ExLlamaV3. Se advierte de que la caché de embeddings n-gram de 20B parámetros puede leerse de disco en tiempo de ejecución, pero debe residir obligatoriamente en un SSD, ya que la latencia de búsqueda aleatoria en un disco mecánico no es suficiente para inferencia en tiempo real.

## Capacidades

- Generación de texto conversacional en español e inglés.
- Razonamiento con modo de pensamiento (etiquetas think) acortado por el proceso de ajuste AntiOverthink.
- Razonamiento multi-paso y uso como agente local (la model card sugiere su uso como agente en VS Code y otros IDE mediante servidor compatible con la API de OpenAI).
- Generación de código y matemáticas: capacidad inherente al modelo base Qwen4-35B-A3B, aunque sin benchmarks específicos publicados en esta variante.
- Soporte de decodificación especulativa mediante heads MTP y un borrador DFlash previsto para la versión v1.0.
- Capacidad MoE con avance de capas/expertos entre VRAM y RAM (offloading), lo que permite ejecución en equipos de consumo con VRAM limitada.

## Casos de uso

- Agente de programación local en IDE: el modelo puede exponerse mediante TabbyAPI como servidor compatible con la API de OpenAI y configurarse como agente en VS Code y otros editores, aprovechando el control del overthinking para reducir latencia en bucles de razonamiento.
- Asistente conversacional de escritorio en español: el soporte de español e inglés y la ventana de contexto (no disponible) permiten mantener conversaciones multi-turno localmente, sin coste de API ni fuga de datos a terceros.
- Automatización de tareas con razonamiento: pipelines que requieran decidir pasos intermedios (clasificación, planificación, resumen de documentación) se benefician de que el modelo no dilate innecesariamente las etiquetas think, acortando el tiempo de proceso.
- Generación de código en entornos con requisitos de privacidad: equipos que no pueden enviar código a la nube pueden ejecutar el cuantizado EXL3 en una máquina con 64 GB de memoria total (VRAM + RAM) y 8 GB de VRAM dedicada.
- Prototipado de aplicaciones LLM en investigación: al ser un formato EXL3 cargable con ExLlamaV3 y TabbyAPI, resulta útil para pruebas de inferencia local, benchmarking de cuantizaciones y experimentos con decodificación especulativa.
- Atención al cliente o soporte técnico de bajo volumen: con la API compatible de TabbyAPI se puede integrar en un backend interno que gestione consultas en español e inglés, siempre que el hardware del equipo cumpla los requisitos de memoria.
- Evaluación de calidad de cuantización: el propio formato EXL3 y la receta hb16-vb8-ng8 sirven como referencia para comparar el impacto de distintas cuantizaciones frente al modelo BF16 base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

La model card solo afirma cualitativamente que la cuantización de 8 bpw ofrece una «calidad indistinguible del modelo original a la mitad del tamaño» y que el ajuste AntiOverthink entrega «resultados iguales o mejores en menos tiempo», sin cifras concretas de MMLU, HumanEval, GSM8K ni comparativas numéricas.

## Requisitos de hardware

- VRAM mínima recomendada: 8 GB, repartiendo capas/expertos entre VRAM y RAM del sistema.
- Memoria total recomendada (VRAM + RAM): aproximadamente 64 GB.
- GPU recomendadas: cualquier GPU NVIDIA desde la generación GeForce GTX 10 en adelante con suficiente VRAM para CUDA; GPUs AMD serie RX 7000 o superiores para ROCm (las RX 6800 y superiores de la serie RX 6000 deberían funcionar según la model card, aunque no fueron probadas). GPUs Intel no están soportadas.
- Cabe en GPU de consumo: sí, gracias al offloading VRAM+RAM, con al menos 8 GB de VRAM, idealmente SSD para la caché de embeddings n-gram.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (servidor compatible con la API de OpenAI); la librería declarada en el Hub es `exllamav3`. El repo no está empaquetado para llama.cpp/Ollama al ser formato EXL3.
- Parámetros de muestreo recomendados: temperature=0.75, top_p=0.95, top_k=20, min_p=0.0, presence_penalty=0.6.
- Latencia y throughput estimados: no disponibles; la model card no publica cifras, aunque indica que el ajuste de overthinking y la cuantización 8 bpw mejoran la velocidad de ejecución respecto al modelo BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-8bpw-hb16-vb8-ng8 | ~35B + 20B n-gram + 2B MTP | ~3B | no disponible | EXL3 (safetensors) | apache-2.0 | Hugging Face (66 descargas) |
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16 | ~35B + 20B n-gram + 2B MTP (mismos) | ~3B | no disponible | BF16 (safetensors) | apache-2.0 (según repo) | Hugging Face |
| harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview | ~35B base | ~3B | no disponible | BF16 (safetensors) | no disponible | Hugging Face |

La comparativa de rendimiento numérico entre variantes no está disponible. La diferencia principal entre esta versión y la BF16 base es el formato y tamaño: EXL3 8 bpw ocupa unos 54,4 GB frente a los ~58,5 GB del repo BF16, con la ventaja adicional de que EXL3 está optimizado para velocidad de inferencia en ExLlamaV3.

## Limitaciones y advertencias

- Es una versión preview: la model card indique que el ajuste, la plantilla de chat, las cabezas MTP y el modelo borrador DFlash de la v1.0 llegarán en unas semanas; el comportamiento actual puede cambiar.
- Riesgo de alucinación: al ser un modelo de 35B con ~3B activos y una cuantización de 8 bpw, existe riesgo inherente de alucinación, y no hay benchmarks que cuantifiquen su fiabilidad. Para aplicaciones críticas, es recomendable validar con evaluación propia frente al modelo BF16.
- Dependencia de SSD: la caché de embeddings n-gram de 20B parámetros debe ubicarse en un SSD; en discos mecánicos la latencia de búsqueda aleatoria impide el uso en tiempo real.
- Requisito de memoria elevado: 64 GB de memoria total (VRAM + RAM) es un umbral considerable para equipos domésticos; con menos memoria, el rendimiento se degrada por el offloading.
- Restricciones de plataforma: GPUs Intel no soportadas; ROCm requiere RX 7000 o superior (RX 6000 con dudas).
- Licencia apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 (el repo declara apache-2.0, aunque no se detallan restricciones adicionales en la información disponible).
- Idiomas limitados a español e inglés; el rendimiento en otros idiomas no está documentado.
- El modelo está ajustado para acortar el razonamiento: en tareas que requieren cadenas de pensamiento muy largas o exploratorias, el acortamiento puede reducir la calidad frente al modelo base sin ajuste.
- El repo emplea la etiqueta de idioma `es`, `en` en el Hub, pero no se documenta la proporción ni la calidad efectiva en cada idioma.

## Enlaces

- Hugging Face: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-8bpw-hb16-vb8-ng8
- Modelo base BF16: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16
- Índice de modelos LLMs-UNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- Modelo de partida (harness-hub): https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- ExLlamaV3 (herramienta de cuantización): https://github.com/turboderp-org/exllamav3
- TabbyAPI (servidor compatible con la API de OpenAI): https://github.com/theroyallab/tabbyAPI

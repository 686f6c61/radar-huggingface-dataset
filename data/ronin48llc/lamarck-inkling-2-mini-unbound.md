# Ronin48LLC/Lamarck-Inkling-2-Mini-Unbound

## Resumen

Lamarck-Inkling-2-Mini-Unbound es un ajuste fino mediante LoRA de continua preentrenamiento en ciberseguridad sobre Inkling-2-Mini-Unbound (la variante Unbound de Inkling-2-Mini de Thinking Machines, publicada por nokeepai). Lo desarrolla Ronin48LLC dentro de la serie Lamarck y su objetivo es especializar un modelo de lenguaje ya existente en dominio de seguridad informática sin degradar sus capacidades generales.

El modelo hereda la arquitectura `Inkling2LoopForConditionalGeneration`, una mezcla de expertos (MoE) de 26.400 millones de parámetros con 128 expertos enrutados y top-8 por capa, un núcleo en bucle con tres pasadas de pesos compartidos y atención híbrida de ventana deslizante más atención completa. Es un modelo de "pensamiento" (thinking) que emite un razonamiento antes de la respuesta final.

Es relevante porque demuestra que un adaptador LoRA de apenas 215 millones de parámetros entrenables (0,8 % del modelo base) puede reducir de forma sustancial la perplejidad en dominio de seguridad (de 6,15 a 4,90 en el conjunto de validación) manteniendo estable el control de matemáticas, lo que lo hace utilizable para evaluación de seguridad y asistencia técnica especializada sin reentrenar el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Inkling2LoopForConditionalGeneration` (MoE con núcleo en bucle) |
| Parametros totales | 26,4 B |
| Parametros activos | 128 expertos enrutados, top-8 por capa (total de activos no disponible) |
| Longitud de contexto | Hasta 1 M tokens; 512 K en servicio |
| Tipos de cuantizacion | Q4_K_M GGUF (distribución); BF16 en pesos base |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M); LoRA adapter sin cuantizar; BF16 para el modelo base |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con 128 expertos enrutados y enrutamiento top-8 por capa, combinada con un núcleo en bucle que aplica la misma matriz de pesos en tres pasadas. La atención es híbrida: ventana deslizante más atención completa, complementada con convolución corta y sesgo de posición relativa. El vocabulario tiene 201.024 entradas en tokenizador tiktoken. El modelo base se distribuye en BF16.

El ajuste fino (Lamarck) aplica LoRA sobre las proyecciones de atención (r=32) y sobre las proyecciones fusionadas de expertos (r=8), sumando aproximadamente 215 M de parámetros entrenables (0,8 % del total). El entrenamiento consiste en continua preentrenamiento en un corpus de texto de seguridad, con parada temprana guiada por validación y selección del mejor checkpoint mediante evaluación en conjuntos reservados. El adaptador se fusiona en los pesos del modelo base para su distribución como un único GGUF autocontenido. No se indica el número de tokens de entrenamiento ni si se empleó RLHF o DPO. La parte de expertos utiliza un LoRA de GEMM agrupada fusionado, no un LoRA estándar por capa lineal, por lo que cargar el adaptador sin fusionar requiere el script `inkling_lora_min.py`.

## Capacidades

- Generación de texto y razonamiento de tipo "thinking": emite una traza de razonamiento antes de la respuesta final.
- Razonamiento en ciberseguridad: el ajuste reduce la perplejidad en conjuntos de seguridad en dominio y fuera de dominio.
- Generación de código y matemáticas: heredado del binario base; GSM8K se reporta en 0,90 tras el ajuste.
- Capacidades multilingües: inglés (en) y chino (zh).
- Servido con API compatible con OpenAI (`/v1/chat/completions`) y con la API de mensajes de Anthropic (`/v1/messages`) a través de `llama-server`.
- Soporte de llama.cpp con la arquitectura `inkling2_loop` para inferencia local.
- Soporte de tool calling / function calling: no disponible en la información disponible.

## Casos de uso

- Asistencia en análisis de incidentes de seguridad: el modelo puede procesar informes y trazas de seguridad en contextos muy largos (hasta 512 K tokens en servicio) dado su ventana amplia, y razonar sobre artefactos en inglés o chino.
- Revisión de configuración y código de seguridad: se puede desplegar vía `llama-server` con la API compatible con OpenAI para examinar fragmentos de configuración, scripts o políticas de firewall, aprovechando su especialización en dominio de seguridad.
- Evaluación y benchmarking de ciberseguridad: útil como componente en pipelines de evaluación de seguridad (SecQA-v2, CyberMetric) dado que el repositorio publica métricas comparativas base vs. ajuste que facilitan la validación.
- Asistente técnico sobre normativa y mejores prácticas de seguridad: el descenso de perplejidad en MMLU-security permite respuestas más alineadas con el vocabulario técnico del dominio.
- Generación de explicaciones de vulnerabilidades y CVE: el modelo de pensamiento produce una traza de razonamiento intermedia que puede auditarse antes de la respuesta final, útil en procesos de triaje.
- Despliegue local en entornos con restricciones: el GGUF Q4_K_M puede servirse con llama.cpp sin requisitos de nube, lo que encaja con entornos aislados o de defensa.
- Aplicaciones educativas en seguridad informática: el ajuste mejora la coherencia terminológica en inglés y chino, lo que puede usarse para generar material de formación.

## Benchmarks y rendimiento

Resultados de la evaluación de continua preentrenamiento en ciberseguridad (modelo base frente al adaptador, ckpt-300, parada temprana por validación). Perplejidad: menor es mejor; exactitud: mayor es mejor.

| Métrica | Base | Ajustado |
|---|---|---|
| Perplejidad de validación en seguridad | 6,15 | 4,90 |
| Perplejidad OOD CyberMetric | 16,73 | 15,76 |
| Perplejidad OOD MMLU-security | 8,03 | 7,50 |
| Perplejidad OOD SecQA-v2 | 4,79 | 4,14 |
| Perplejidad OOD control matemáticas | 6,49 | 6,47 |
| Exactitud MMLU-security | 0,170 | 0,155 |
| Exactitud SecQA-v2 | 0,20 | 0,27 |
| Exactitud GSM8K | 0,84 | 0,90 |

Nota del autor: al ser un modelo de pensamiento, las exactitudes de opción múltiple son sensibles a cómo se extrae la respuesta de la traza de razonamiento; la perplejidad es la medida independiente de este parseo. Estas son mediciones de investigación, no una certificación de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 17,9 GB, pero la documentación indica que el recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM; calcular a partir del GGUF Q4_K_M desplegado.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `llama.cpp` (arquitectura `inkling2_loop`) mediante `llama-server` con opciones `-ngl 99 -c 32768 -fa on -ctk q8_0 -ctv q8_0`. También se puede cargar el adaptador LoRA sin fusionar con `transformers` (`Inkling2LoopForConditionalGeneration`), `peft` y el loader `inkling_lora_min.py`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de comparativas con modelos de la misma categoría en la información proporcionada. El único punto de referencia es el propio modelo base `nokeepai/Inkling-2-Mini-Unbound`, cuyos valores aparecen en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no se documenta específicamente; al ser un modelo de pensamiento, la traza de razonamiento puede influir en la extracción de respuestas, como advierte el autor.
- La exactitud en MMLU-security baja de 0,170 a 0,155 tras el ajuste, aunque la perplejidad mejora; no hay garantía de mejora uniforme en todas las tareas.
- Limitaciones de idioma: solo inglés y chino; no hay soporte documentado para español ni otras lenguas.
- Contexto: el modelo soporta hasta 1 M tokens, pero el autor recomienda servicio hasta 512 K; la configuración de ejemplo usa 32 K.
- Restricciones de licencia: Apache-2.0 heredada del modelo base; no se indican restricciones comerciales adicionales en la documentación disponible.
- Las métricas son de investigación y no constituyen una certificación de seguridad; la evaluación de exactitud en modelos de pensamiento depende del método de extracción.
- La carga del adaptador sin fusionar requiere el script `inkling_lora_min.py` porque la parte de expertos usa un LoRA de GEMM agrupada fusionado, no el formato estándar de peft.
- No se documenta el número de tokens de entrenamiento ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Enlaces

- Hugging Face: https://huggingface.co/Ronin48LLC/Lamarck-Inkling-2-Mini-Unbound
- Modelo base: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound

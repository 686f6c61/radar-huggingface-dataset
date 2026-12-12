# reaperdoesntknow/TopologicalQwen

## Resumen

TopologicalQwen es un modelo de lenguaje de 1.700 millones de parámetros efectivos (2.030 millones reales según los pesos en safetensors) desarrollado por reaperdoesntknow bajo el sello Convergent Intelligence LLC. Se trata de un destilado del profesor Qwen3-30B-A3B-Thinking-2507 sobre el estudiante Disctil-Qwen3-1.7B, aplicando una metodología propietaria denominada Topological Knowledge Distillation (TKD). El objetivo declarado es transferir capacidad de razonamiento matemático y físico a un modelo pequeño desplegable en entornos edge.

La innovación que el autor reivindica es tratar la distribución de salida del profesor como una función de variación acotada y descomponer la transferencia de conocimiento en tres canales: destilación suave (componente AC, KL estándar), correcciones de salto en fronteras conceptuales y correcciones de deriva (componente singular-continuo de Cantor). Frente a la destilación clásica, que solo cubre el primer término, TKD pretende preservar estructura en los puntos donde el profesor cambia de régimen de razonamiento.

El modelo se entrenó sobre aproximadamente 1.599 muestras de chain-of-thought de física (ecuaciones diferenciales, mecánica teórica, electromagnetismo y relatividad general) reformateadas en un esquema DualMind con bloques de exploración, examen y respuesta. Su relevancia actual radica en el interés por modelos pequeños con razonamiento estructurado para despliegue local, aunque el alcance del entrenamiento es estrecho y específico del dominio físico-matemático.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.031.739.904 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible (entrenamiento en FP32, inferencia en BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otras especificaciones declaradas por el autor: hidden size 2048, 28 capas, 16 cabezas de atención Q y 8 KV (GQA), dimensión intermedia 6144, vocabulario de 151.936 tokens.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only estándar de la familia Qwen3, con atención de consultas agrupadas (GQA) y 28 capas. El modelo parte de la cadena de destilación Qwen3-1.7B → DiStil-Qwen3-1.7B-uncensored → Disctil-Qwen3-1.7B → TopologicalQwen, de modo que hereda el ajuste fino previo del estudiante y añade una capa de destilación topológica desde el profesor Qwen3-30B-A3B-Thinking-2507.

El pipeline TKD consta de cuatro fases: caché de logits del profesor con compresión top-64, pasada de topología DISC con detección de saltos a umbral 3σ y amplificación 1,25×, ventaneado adaptativo de 512 tokens cortado en posiciones de baja discrepancia (solapamiento 32-128) y destilación continua con currículo de cuatro fases. El loss combina KL a temperatura 2,0 con pesos de prueba que decaen de 2,25× a 1,1× sobre tokens de razonamiento, y α de destilación que sube de 0 a 0,45 entre el 15 % y el 45 % del entrenamiento. Batch efectivo 32, LR coseno de 5e-6 a 5e-7, warmup de 30 pasos, weight decay 1e-3, gradient clip 1,0 y precisión BF16 con autocast.

El dataset de entrenamiento son aproximadamente 1.599 muestras de CoT de física: 636 de ecuaciones diferenciales, 580 de electromagnetismo, 307 de mecánica teórica y 76 de relatividad general, reformateadas al formato DualMind con etiquetas explore, examine y response. No se documenta en la información disponible el uso de RLHF o DPO.

## Capacidades

- Generación de texto con razonamiento estructurado en tres fases: derivación, autocrítica y respuesta final.
- Razonamiento matemático y físico orientado a demostraciones y derivaciones paso a paso.
- Modo de autoverificación mediante el bloque de examen, que actúa como crítica adversarial de la propia derivación.
- Generación condicionada por rol sobre pesos compartidos, que emula un diálogo interno entre explorador y examinador.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente, aunque el formato DualMind es intrínsecamente multi-etapa.
- Capacidades multilingües: no disponible; el autor no declara idiomas.
- Capacidades especiales: modo de pensamiento estructurado DualMind con transiciones verificables entre bloques.

## Casos de uso

- Tutoría de física universitaria: el modelo puede generar derivaciones de ecuaciones diferenciales, mecánica o electromagnetismo con un bloque de examen que revisa la propia derivación antes de dar la respuesta final, lo que encaja en entornos educativos donde interesa mostrar el proceso y su verificación.
- Generación de material docente de demostraciones matemáticas: el formato explore-examine-response produce apuntes con razonamiento explícito y respuesta limpia, útil para preparar guiones de clase o problemas resueltos.
- Despliegue en dispositivos edge: con 2,03 mil millones de parámetros y pesos en safetensors de 4,1 GB, el modelo cabe en GPUs de consumo y en placas embebidas con suficiente memoria, lo que permite inferencia local sin conexión.
- Prototipado de pipelines de razonamiento autoverificado: el bloque de examen sirve como mecanismo interno de crítica que puede aprovecharse para filtrar respuestas de baja calidad antes de mostrarlas al usuario.
- Investigación en destilación de conocimiento: el modelo es un artefacto reproducible de la metodología TKD descrita en el paper del autor, útil para estudiar transferencia de estructura entre modelos de distinto tamaño.
- Asistente de resolución de problemas de relatividad y mecánica teórica: el dataset de entrenamiento incluye ejemplos específicos de estas áreas, por lo que el modelo está ajustado para ese tipo de consultas técnicas.
- Generación de cadenas de razonamiento para datasets sintéticos: el formato DualMind puede emplearse para producir trazas de razonamiento etiquetadas por fase, aprovechables como datos de entrenamiento para otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 4,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica entre 5 y 6 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 2,1 GB de pesos; en 4 bits, alrededor de 1,1 GB, aunque el autor no publica pesos cuantizados oficiales.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16, como RTX 3060, RTX 4060 Ti, RTX 4070 o superiores. Para servicio concurrente con contexto largo, A100 o H100.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 8 GB o más en BF16, y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (el modelo incluye la etiqueta text-generation-inference y endpoints_compatible). Para llama.cpp, Ollama o vLLM sería necesaria conversión a GGUF o pesos compatibles, no publicados en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TopologicalQwen | 2,03 B | 40.960 | Apache 2.0 | Hugging Face, transformers y TGI |
| Qwen3-1.7B (base) | 1,7 B | 32.768 (según familia Qwen3) | Apache 2.0 | Hugging Face, amplio ecosistema |
| Qwen3-4B | 4 B | 32.768 (según familia Qwen3) | Apache 2.0 | Hugging Face, amplio ecosistema |
| Destilados pequeños tipo Phi-3-mini | 3,8 B | 4.096-128.000 según variante | MIT | Hugging Face, ONNX, llama.cpp |

La comparación de rendimiento con estas alternativas no está disponible porque el autor no publica benchmarks. La ventaja declarada de TopologicalQwen frente a otros destilados del mismo tamaño es el formato DualMind y la preservación de estructura en fronteras conceptuales, pero no hay evidencia cuantitativa publicada en la información proporcionada.

## Limitaciones y advertencias

- El entrenamiento se limita a unas 1.599 muestras de física, por lo que la especialización es muy estrecha y el rendimiento fuera de ese dominio no está documentado.
- No se declaran idiomas soportados; el entrenamiento parece orientado al inglés y el comportamiento en castellano es incierto.
- El autor describe el estudiante base como "uncensored", lo que implica que las salvaguardas de contenido pueden ser más débiles que en el Qwen3 original; conviene evaluar el filtrado antes de exponerlo a usuarios finales.
- Riesgo de alucinación en derivaciones matemáticas: el bloque de examen es una autocrítica generada por el mismo modelo, no una verificación formal, por lo que puede validar errores propios.
- El formato DualMind exige que el prompt inicie el bloque explore; fuera de ese formato el comportamiento puede degradarse.
- Aunque la licencia es Apache 2.0, el modelo deriva de Qwen3 y de un estudiante ajustado previamente, por lo que conviene revisar las condiciones de la cadena completa antes de uso comercial.
- No hay benchmarks publicados ni evaluación independiente, así que las afirmaciones de rendimiento del autor no están contrastadas.
- La fecha de creación del repositorio (2026-03-28) y la de actualización (2026-12-10) son posteriores a la información de referencia habitual; verificar la vigencia de los pesos antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Modelo base inmediato: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Estudiante previo: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Paper de metodología "Structure Over Scale": https://doi.org/10.57967/hf/8165

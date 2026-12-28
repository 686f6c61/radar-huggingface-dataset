# reaperdoesntknow/TopologicalQwen

## Resumen

TopologicalQwen es un modelo de lenguaje de 2.031 millones de parámetros (1,7B efectivos según el autor) derivado de Qwen3-1.7B y destilado a partir de Qwen3-30B-A3B-Thinking-2507 mediante una técnica propietaria denominada Topological Knowledge Distillation (TKD), desarrollada por Convergent Intelligence LLC. El modelo pertenece a la familia Qwen3ForCausalLM y se distribuye bajo licencia Apache 2.0 en Hugging Face.

La propuesta técnica consiste en descomponer la transferencia de conocimiento del profesor en tres canales —destilación suave (componente AC), correcciones de salto (componente de variación acotada discontinua) y correcciones de deriva (componente cantor/singular-continua)— en lugar de aplicar únicamente la divergencia KL estándar. Además, el modelo se entrena con el formato DualMind, que estructura cada respuesta en bloques de derivación, autocrítica y respuesta final.

Es relevante para desarrolladores interesados en destilación de conocimiento avanzada, modelos pequeños desplegables en hardware de consumo y razonamiento estructurado en dominios de física y matemáticas, aunque la información pública sobre su rendimiento real es escasa y proviene únicamente del autor.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal denso con GQA) |
| Parámetros totales | 2.031.739.904 (metadatos del Hub); ~1,7B efectivos según el autor |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | No disponible (pesos en safetensors; inferencia BF16/FP16 sugerida) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

Datos adicionales de arquitectura proporcionados por el autor: hidden size 2048, 28 capas, 16 cabezas de atención Q y 8 de KV (GQA), dimensión intermedia 6144, vocabulario de 151.936 tokens.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso de la familia Qwen3 (Qwen3ForCausalLM) con atención de grupos de consulta (GQA) y ventana de contexto de 40.960 tokens. Se entrenó partiendo de Disctil-Qwen3-1.7B, a su vez refinado desde DiStil-Qwen3-1.7B-uncensored, con el profesor Qwen3-30B-A3B-Thinking-2507. La destilación TKD se ejecutó en cuatro fases: caché de logits del profesor con compresión top-64 en un único pase, pase de topología DISC con detección de saltos a umbral 3σ y amplificación 1,25×, ventanas adaptativas de 512 tokens cortadas en posiciones de baja discrepancia y destilación continua con currículo de cuatro fases, pesos decrecientes de 2,25× a 1,1× sobre tokens de razonamiento, α de destilación con rampa de 0 a 0,45, KL a temperatura 2,0 y learning rate coseno de 5e-6 a 5e-7.

El conjunto de entrenamiento consta de aproximadamente 1.599 muestras de razonamiento en cadena de pensamiento sobre física: ecuaciones diferenciales (636), mecánica teórica (307), electromagnetismo (580) y relatividad general (76). Cada muestra se reformateó al esquema DualMind con bloques explore (derivación), examine (verificación o autocrítica) y response (respuesta final), de modo que el modelo aprende a generar razonamiento, criticarlo y sintetizar la respuesta. En el hiperparametrizado se empleó batch efectivo de 32 (2 × 16 de acumulación), 30 pasos de warmup, weight decay 1e-3, gradient clipping 1,0 y precisión BF16 con autocast. La metodología completa se describe en el documento «Structure Over Scale» con DOI 10.57967/hf/8165.

## Capacidades

- Generación de texto y razonamiento en cadena de pensamiento estructurado mediante el formato DualMind en tres bloques: explore, examine y response.
- Razonamiento matemático y físico orientado a derivaciones y demostraciones, gracias al entrenamiento con conjuntos de física y ecuaciones diferenciales.
- Autocrítica adversarial dentro del bloque examine, que permite al modelo verificar y corregir su propia derivación antes de emitir la respuesta.
- Generación en castellano e inglés: aunque los idiomas no están listados en el Hub, la base Qwen3 tiene capacidades multilingües y los ejemplos de la model card muestran prompts en ambos idiomas (no confirmado de forma oficial).
- Compatible con text-generation-inference y endpoints de Hugging Face según las etiquetas del repositorio.
- No se documentan capacidades de tool calling, function calling, visión, audio ni agentes multi-paso.

## Casos de uso

- Asistencia en resolución de problemas de física y matemáticas: el modelo puede generar derivaciones paso a paso en el bloque explore y autocorregirse en examine, lo que resulta útil para entornos educativos donde se requiere ver el proceso de razonamiento.
- Generación de explicaciones didácticas: el bloque response produce una respuesta limpia y sintetizada a partir del diálogo interno, adecuada para sistematizar soluciones en plataformas de aprendizaje automático.
- Prototipado en hardware de consumo: con ~2B parámetros y 40.960 tokens de contexto, el modelo cabe en GPUs de gama media y permite desarrollo local de aplicaciones de razonamiento estructurado.
- Evaluación de técnicas de destilación de conocimiento: investigadores pueden reproducir o comparar el pipeline TKD y el formato DualMind frente a métodos de destilación estándar.
- Generación de código en el dominio científico: la model card incluye ejemplos en Python, pero no hay una evaluación específica de benchmarks de código; su uso en este terreno sería experimental.
- Sistemas de tutoría con contexto largo: la ventana de 40.960 tokens permite mantener conversaciones extendidas sobre un mismo tema de física sin perder el hilo, útil en sesiones de estudio prolongadas.
- Integración en endpoints de Hugging Face: las etiquetas endpoints_compatible y text-generation-inference facilitan el despliegue gestionado para aplicaciones conversacionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas comparativas frente a modelos similares, y las cifras de rendimiento solo podrían inferirse indirectamente de la descripción metodológica.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: alrededor de 4 GB para los pesos (2.031 M parámetros × 2 bytes); el repositorio ocupa 4,1 GB.
- En cuantización int8: aproximadamente 2 GB; en 4 bits (GGUF): alrededor de 1,2 GB (estimaciones calculadas a partir del número de parámetros; la model card no publica tablas de cuantización).
- GPU recomendadas por el autor: no disponibles. Por tamaño, cabría en RTX 4090, RTX 3090, RTX 4060 Ti 16 GB y similares; en consumer de gama media como RTX 3060 12 GB también resultaría viable.
- Opciones de despliegue: transformers con AutoModelForCausalLM (documentado), text-generation-inference y endpoints compatibles según las etiquetas; no se confirma soporte de llama.cpp, ollama ni vLLM en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TopologicalQwen | ~2.031 M (1,7B efectivos) | 40.960 tokens | Apache 2.0 | Hugging Face (reaperdoesntknow) |
| Qwen3-1.7B | ~1,7B | 40.960 tokens | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-30B-A3B-Thinking-2507 (profesor) | 30B totales / 3B activos (MoE) | 40.960 tokens | Apache 2.0 | Hugging Face (Qwen) |
| Disctil-Qwen3-1.7B (predecesor) | ~2.031 M | no disponible | Apache 2.0 | Hugging Face (reaperdoesntknow) |

La comparativa se basa únicamente en parámetros, contexto y licencia porque no hay datos de rendimiento publicados para TopologicalQwen. El profesor de 30B es órdenes de magnitud mayor y MoE; su comparación directa no sería justa, pero sirve de referencia del techo de conocimiento destilado.

## Limitaciones y advertencias

- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a Qwen3-1.7B o a otros modelos destilados, lo que dificulta evaluar su mejora real.
- Entrenamiento altamente especializado: los datos provienen de física (ecuaciones diferenciales, mecánica, electromagnetismo, relatividad) y solo 1.599 muestras; fuera de ese dominio el rendimiento podría degradarse.
- Riesgo de alucinación en contextos generales: un modelo de 1,7B destilado de un profesor de 30B conserva capacidad limitada de razonamiento y puede inventar detalles en dominios no cubiertos.
- Formato DualMind obligatorio en el prompt: el modelo responde con etiquetas explore, examine y response; integrarlo en aplicaciones existentes requiere adaptar el parseo de la salida a este esquema.
- Idiomas no verificados: aunque la familia Qwen3 es multilingüe, no se confirma oficialmente qué idiomas maneja TopologicalQwen.
- Dependencia de la cadena de destilación: el modelo parte de un ancestro «uncensored» (DiStil-Qwen3-1.7B-uncensored), lo que puede implicar sesgos o comportamientos distintos a los del Qwen3 original.
- Adopción escasa: 0 likes y 3.088 descargas en el momento de la consulta; no hay reportes externos de producción.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución y las condiciones del modelo base Qwen3.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Modelo base (en la cadena): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Predecesor: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Publicación metodológica (DOI): https://doi.org/10.57967/hf/8165
- Profesor: Qwen3-30B-A3B-Thinking-2507 (disponible en Hugging Face bajo el espacio de Qwen)

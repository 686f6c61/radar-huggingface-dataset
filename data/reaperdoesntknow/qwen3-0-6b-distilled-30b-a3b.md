# reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B

## Resumen

Qwen3-0.6B-Distilled-30B-A3B es un modelo de lenguaje causal de 0,6 mil millones de parámetros (751.632.384 pesos reales en safetensors) desarrollado por el usuario reaperdoesntknow bajo la división de investigación de Convergent Intelligence LLC. Se trata de un destilado por conocimiento del modelo profesor Qwen/Qwen3-30B-A3B-Thinking-2507 sobre el alumno Qwen/Qwen3-0.6B, empleando 6.122 muestras de cadena de pensamiento (CoT) de dominios STEM. La propuesta central es comprimir 50 veces el tamaño del profesor (30B a 0,6B) preservando la estructura de deliberación característica de la variante Thinking.

El modelo está especializado en derivaciones matemáticas, físicas e ingenieriles estructuradas con el formato `Problem:` / `Proof:` / `Final Answer:`. Su relevancia radica en la combinación de dos técnicas poco habituales en destilados pequeños: el uso de un profesor Thinking (con distribuciones softmax de mayor entropía) y una función de pérdida ponderada por prueba que amplifica el peso de los tokens de derivación. El resultado es un modelo ligero, orientado a inferencia en el borde y a la tutoría educativa, con licencia Apache 2.0 y arquitectura Qwen3 estándar.

La ventana de contexto es de solo 1.024 tokens según la model card, lo que limita su uso a problemas compactos. El modelo está publicado en Hugging Face con 2.306 descargas y cero likes, y su fecha de creación indicada es 2026-03-22.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 causal LM con RoPE y GQA |
| Parametros totales | 751.632.384 (0,6B nominales) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens (entrenamiento) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (la model card menciona "under 500MB quantized" sin especificar formato) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3 para el alumno de 0,6B: transformer causal denso con RoPE y atención por grupos (GQA), inicializado desde Qwen/Qwen3-0.6B. El profesor es Qwen3-30B-A3B-Thinking-2507, un modelo MoE de 30B totales con 3B activos en variante Thinking. La destilación se realizó sobre 6.122 muestras CoT de 12 dominios STEM procedentes del usuario 0xZee, con un reparto de 5.815 muestras de entrenamiento (95%) y 307 de evaluación (5%). El dataset se compone de Física (2.254), Álgebra Lineal (667), Ecuaciones Diferenciales (636), Electromagnetismo (580), Matemáticas (576), Ingeniería (574), Mecánica Clásica (343), Mecánica Teórica (307), Cálculo Avanzado (268), Física Moderna (177), Fisiología (114) y Biología Molecular (71).

La innovación técnica reside en la función de pérdida combinada: 55% entropía cruzada ponderada por prueba (con peso 2,5x sobre los tokens entre `Proof:` y `Final Answer:`, decayendo linealmente a 1,5x) y 45% divergencia KL de destilación a temperatura T=2,0 escalada por T². Los hiperparámetros incluyen 1 época, batch efectivo 8, AdamW con weight decay 0,01, learning rate 1,5e-5 a 1e-6 con decaimiento coseno y 30 pasos de warmup, gradient clipping 1,0 y precisión bf16. La model card menciona además un marco matemático propio denominado Discrepancy Calculus (DISC) con una "Mesh Fundamental Identity", sin que se aporten detalles verificables sobre su aplicación práctica al entrenamiento.

## Capacidades

- Generación de texto y razonamiento matemático estructurado en formato de derivación explícita.
- Resolución de problemas de cálculo, álgebra lineal, ecuaciones diferenciales, física clásica y moderna, electromagnetismo e ingeniería.
- Razonamiento de cadena de pensamiento (CoT) con separación entre pasos de prueba y respuesta final.
- Generación de borradores de demostraciones y derivaciones paso a paso.
- Inferencia ligera en dispositivos de borde, móviles e IoT por su reducido tamaño.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada; la propia model card advierte dificultades más allá de ~8 pasos de razonamiento.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales: no se declaran modos de visión, audio ni thinking explícito más allá del formato de derivación.

## Casos de uso

- Tutoría educativa de matemáticas y física: el modelo genera derivaciones paso a paso en el formato `Problem:` / `Proof:` / `Final Answer:`, adecuado para plataformas de aprendizaje que necesitan explicaciones estructuradas y ligeras en dispositivos de estudiante.
- Generación de borradores de demostraciones en entornos de investigación: útil como primer borrador de derivaciones en cálculo avanzado o mecánica teórica que el investigador revisa y formaliza después.
- Componente razonador en pipelines multi-modelo: por su tamaño inferior a 500 MB cuantizado, puede actuar como primer filtro o generador de propuestas en arquitecturas con un modelo mayor de verificación.
- Inferencia en el borde e IoT: despliegue en dispositivos con recursos limitados (Raspberry Pi, móviles, microcontroladores con acelerador) para resolver problemas STEM compactos sin conexión.
- Asistente de resolución de ejercicios en aplicaciones móviles: integración en apps educativas que requieren latencia baja y funcionamiento offline para problemas de álgebra lineal o ecuaciones diferenciales de enunciado corto.
- Preprocesamiento de problemas técnicos en documentación: generación de explicaciones derivadas para manuales de ingeniería o material docente, siempre con revisión humana posterior.
- Experimentación en investigación sobre destilación: el modelo sirve como referencia reproducible de la técnica de pérdida ponderada por prueba y destilación desde profesor Thinking.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,5 GB para los pesos (751M parámetros × 2 bytes) más overhead de activaciones y caché KV; en la práctica, unos 2 GB.
- VRAM estimada en cuantización de 8 bits: en torno a 0,8-1 GB; en 4 bits, alrededor de 0,5 GB (la model card afirma "under 500MB quantized" sin especificar el esquema).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; RTX 3060, RTX 4060, RTX 4090, así como A100/H100 para despliegues por lotes de alto rendimiento.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM, incluidas GTX 1650 y superiores.
- Opciones de despliegue: transformers (soporte nativo declarado), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), llama.cpp y Ollama mediante conversión a GGUF (no confirmado en la información), vLLM (compatible con arquitectura Qwen3, no confirmado explícitamente).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-Distilled-30B-A3B | 0,6B | 1.024 | Apache 2.0 | Hugging Face | Destilado STEM con pérdida ponderada por prueba |
| Qwen/Qwen3-0.6B (base) | 0,6B | no disponible en la información | Apache 2.0 | Hugging Face | Modelo base sin especialización STEM |
| Qwen/Qwen3-30B-A3B-Thinking-2507 (profesor) | 30B totales / 3B activos | no disponible en la información | Apache 2.0 | Hugging Face | Profesor MoE con razonamiento extendido; 50x mayor |
| Qwen3-1.7B | 1,7B | no disponible en la información | Apache 2.0 | Hugging Face | Alternativa de mayor capacidad dentro de la familia Qwen3 |

## Limitaciones y advertencias

- Capacidad restringida por el tamaño: 0,6B es un límite duro; la model card reconoce dificultades con demostraciones de más de ~8 pasos de razonamiento y problemas multivariable complejos.
- Riesgo de alucinación en pasos intermedios: puede generar derivaciones plausibles pero incorrectas; la model card insiste en verificar siempre.
- Contexto muy limitado: 1.024 tokens impiden razonamiento de contexto largo o conversaciones multi-turno extensas.
- Solo inglés declarado: sin soporte multilingüe confirmado, lo que limita su uso en castellano u otros idiomas.
- Dominios infrarrepresentados: biología molecular (71 muestras) y fisiología (114) tienen cobertura escasa y probablemente peor rendimiento.
- No apto para verificación formal de pruebas, análisis de seguridad crítica, consejo médico o legal.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B conserva su propia licencia Apache 2.0, sin conflictos conocidos.
- La model card incluye referencias a un marco matemático propio (Discrepancy Calculus) sin validación externa ni detalles reproducibles; tratar con cautela.
- El identificador usado en el ejemplo de código de la model card (`reaperdoesntknow/Qwen3-0.6B-STEM-Proof-Distilled-Thinking`) no coincide con el ID real del repositorio, lo que puede causar errores de carga.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-0.6B-Distilled-30B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Modelo profesor: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
- Autor del dataset: https://huggingface.co/0xZee
- Convergent Intelligence LLC: https://convergentintel.com

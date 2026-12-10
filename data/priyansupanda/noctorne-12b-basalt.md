# priyansupanda/Noctorne-12B-Basalt

## Resumen

Noctorne-12B-Basalt es una conversión cuantizada del modelo Noctorne-12B, un modelo de lenguaje de 12.000 millones de parámetros construido sobre la arquitectura Gemma 4 Unified y orientado específicamente a escritura creativa, roleplay, narrativa de ficción y conversación inmersiva. Lo publica el usuario priyansupanda como repositorio comunitario, no oficial, que empaqueta los pesos originales en formato `.basalt`, el contenedor propietario del motor de inferencia Basalt.

El modelo base Noctorne-12B está afinado para mantener voces de personaje consistentes, adherirse a la memoria de contexto y al world-building, y evitar dos problemas clásicos del roleplay con LLM: la repetición de fórmulas vacías y el "godmodding" (que el modelo decida por el usuario). La conversión que nos ocupa ofrece dos variantes: FP8, orientada a calidad, y NVFP4 (solo en las capas MLP), orientada a eficiencia de memoria y pensada para GPUs Blackwell.

La relevancia de esta ficha es doble: por un lado documenta un caso de cuantización comunitaria sobre una arquitectura reciente (Gemma 4 Unified); por otro, advierte de una dependencia fuerte de un motor de inferencia no estándar (Basalt), lo que limita la portabilidad frente a formatos como GGUF o safetensors. El repositorio tiene 24,2 GB y, en el momento de la consulta, cero descargas y un like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 4 Unified (atención local/global intercalada); detalles completos no disponibles |
| Parametros totales | 12B (según nombre y model card) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32.768 tokens recomendados (configuración Basalt: `max-context` 32.000) |
| Tipos de cuantizacion | FP8 (orientada a calidad) y NVFP4 en capas MLP (orientada a memoria) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (contenedor propietario del motor Basalt); no se publican safetensors ni GGUF |
| Tamano del repositorio | 24,2 GB |
| Motor de inferencia | Basalt (obligatorio) |
| Modo de razonamiento | NoThink (`reasoning-effort: none`) |
| Ajustes de muestreo recomendados | temperature 0.8, top-p 0.92, min-p 0.06, repetition penalty 1.1, KV cache FP16 |

## Arquitectura y entrenamiento

Noctorne-12B se apoya en la arquitectura Gemma 4 Unified, que según la model card emplea una estructura de atención local/global intercalada. Esa estructura es la que el autor del modelo base aprovecha para mantener la coherencia de contexto largo en conversaciones de roleplay y para rastrear detalles de world-building a lo largo de sesiones extensas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF, DPO o similares.

La aportación de este repositorio no es el entrenamiento sino la conversión: parte del checkpoint BF16 original de Noctorne-12B y genera dos artefactos `.basalt`, uno en FP8 y otro con cuantización NVFP4 aplicada únicamente a las capas MLP. El autor declara que las dos variantes no se han comparado entre sí con benchmarks independientes y que la cuantización puede alterar calidad, comportamiento de salida, consumo de memoria y velocidad. No se documentan innovaciones de decodificación (especulativa, atención lineal, etc.) más allá de las propias de la arquitectura base.

## Capacidades

- Generación de texto orientada a ficción, prosa atmosférica y narrativa inmersiva.
- Roleplay multi-turno con consistencia de personaje: mantiene voz, personalidad y continuidad emocional a lo largo de conversaciones largas.
- Adherencia a lore y memoria de contexto, apoyada en la atención intercalada de Gemma 4 y en la ventana de 32.768 tokens.
- Diálogo reactivo y minimización de repeticiones ("AI slop") según las notas del autor.
- Comportamiento anti-godmodding: evita escribir acciones, diálogos o pensamientos del personaje del usuario.
- Modo NoThink: el modelo se usa sin modo de razonamiento explícito (etiquetas think desactivadas vía `reasoning-effort: none`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas; el enfoque declarado es creativo/conversacional, no agéntico.
- Capacidades multilingües: solo inglés declarado.
- Visión, audio u otras modalidades: no disponibles.

## Casos de uso

- Roleplay conversacional de larga duración: el modelo mantiene la voz del personaje y la continuidad emocional durante sesiones extensas gracias a la ventana de 32.768 tokens y a la atención local/global de Gemma 4, lo que permite conservar el hilo sin reinyectar resúmenes constantemente.
- Escritura de ficción asistida: generación de prosa atmosférica y diálogo reactivo con menos repeticiones, adecuada para borradores de relatos, novelas por entregas o guiones.
- Motores de narrativa interactiva y videojuegos de texto: como backend de un NPC o narrador que respeta las decisiones del jugador (anti-godmodding) y recuerda el estado del mundo.
- Creación de personajes y simulacros de entrevista: útil para generar fichas de personaje coherentes, probar arcos narrativos o simular conversaciones con perfiles definidos.
- Prototipado de experiencias conversacionales inmersivas: con los ajustes de muestreo recomendados (temperature 0.8, top-p 0.92, min-p 0.06) se obtiene un comportamiento estable para demos de producto.
- Despliegue en GPUs Blackwell con la variante NVFP4: cuando la VRAM es el cuello de botella, la cuantización NVFP4 de las capas MLP reduce el consumo a costa de cierta pérdida de fidelidad respecto a FP8.
- Evaluación de cuantizaciones: el repositorio sirve como caso práctico para comparar FP8 frente a NVFP4 sobre el mismo checkpoint BF16 en tareas creativas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las variantes FP8 y NVFP4 no se han comparado entre sí de forma independiente y que no se garantiza ninguna mejora de rendimiento o calidad.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo de 12B, FP8 ronda los 12-14 GB de pesos y NVFP4 en MLP reduce esa cifra, pero el repositorio no publica cifras exactas ni el desglose por componente.
- GPU recomendadas: la variante NVFP4 está pensada para GPUs Blackwell (según la model card); FP8 requiere soporte de FP8 en el hardware. No se listan modelos concretos (A100, H100, RTX 4090) en la documentación.
- ¿Cabe en GPU de consumo? No confirmado. Un 12B en FP8 es plausible en GPUs de consumo con 16-24 GB, pero el motor Basalt y sus kernels pueden imponer requisitos adicionales no documentados.
- Opciones de despliegue: exclusivamente el motor Basalt (https://basalt.jgulfo.com/). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, dado que los pesos están en formato `.basalt`.
- Latencia y throughput: no disponibles. El autor señala que la velocidad real depende del hardware y del soporte de kernels de Basalt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Noctorne-12B-Basalt (esta ficha) | 12B | 32.768 tokens | Roleplay y ficción | Apache-2.0 | `.basalt` (solo Basalt) |
| Noctorne-12B (base) | 12B | No disponible | Roleplay y ficción | Apache-2.0 | BF16 (formato original) |
| Gemma 4 12B (arquitectura base) | 12B | No disponible | Uso general | Términos de Gemma (no confirmado para este derivado) | safetensors y ecosistema estándar |
| Alternativas de roleplay de 12B (p. ej. derivados de Mistral/Llama) | ~12B | Variable | Roleplay y ficción | Variable | GGUF y safetensors |

La comparación cuantitativa de rendimiento no está disponible: no hay benchmarks publicados para Noctorne-12B-Basalt ni datos que permitan situarlo frente a alternativas. La diferencia principal frente a otros derivados es el formato propietario y la dependencia del motor Basalt, que reduce la portabilidad.

## Limitaciones y advertencias

- Dependencia total del motor Basalt: los pesos no son cargables en vLLM, llama.cpp, Ollama ni TGI, lo que complica la integración en pipelines estándar.
- Solo inglés: no hay soporte multilingüe declarado.
- Cuantización con pérdida: el autor advierte de posible degradación de calidad en NVFP4 frente a FP8 y frente al BF16 original; no hay evaluación independiente.
- Riesgo de alucinación: inherente a los LLM de esta escala; en ficción puede manifestarse como inconsistencias de lore o hechos inventados dentro del mundo narrativo.
- Sesgos: no se documentan evaluaciones de sesgo; el modelo está afinado para ficción y puede reproducir estereotipos presentes en sus datos de entrenamiento.
- Licencia: el repositorio se declara Apache-2.0, pero al derivar de Gemma 4 conviene verificar los términos de la licencia original de Gemma antes de uso comercial.
- Repositorio no oficial: es una conversión comunitaria, no una release del autor original; sin garantías de mantenimiento ni soporte.
- Madurez: cero descargas y un like en el momento de la consulta; sin comunidad ni validación externa.
- Contexto: los 32.768 tokens son la recomendación, no necesariamente el máximo absoluto de la arquitectura; superarlos puede degradar la calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/priyansupanda/Noctorne-12B-Basalt
- Modelo base original: https://huggingface.co/priyansupanda/Noctorne-12B
- Motor de inferencia Basalt: https://basalt.jgulfo.com/
- Repositorio GitHub de Basalt: enlace no disponible en la información proporcionada
- Paper o blog técnico de Noctorne-12B: no disponible
- Demos: no disponibles

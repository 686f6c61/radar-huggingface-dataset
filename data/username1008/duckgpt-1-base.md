# Username1008/duckgpt-1-base

## Resumen

DuckGPT 1 Base es un modelo de lenguaje de 8.190.735.360 parámetros (aproximadamente 8,2 mil millones) publicado por el usuario Username1008 en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una fusión de pesos (model merge) que combina Qwen3-8B con Esper3-8B, un fine-tune basado en Qwen3, aplicando una proporción 80/20. El autor lo presenta como su primer modelo DuckGPT exitoso y como base para desarrollos futuros.

El modelo se distribuye en dos formatos: los pesos originales en safetensors (para experimentación y desarrollo) y una versión cuantizada GGUF con cuantización Q4_K_M pensada para inferencia local mediante llama.cpp. La licencia declarada es Apache 2.0, sujeta a los términos de los modelos originales, y el único idioma declarado es el inglés.

La relevancia de este modelo es limitada y debe contextualizarse: se trata de un proyecto personal sin benchmarks publicados, sin pipeline declarado y con un aviso explícito del autor de que el adaptador LoRA que pretendía incorporar no funciona correctamente y de que no habrá actualizaciones. Su interés es principalmente el de un experimento de fusión de modelos de código abierto, no el de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-8B, fusionada con Esper3-8B) |
| Parametros totales | 8.190.735.360 (aproximadamente 8,2 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M; safetensors en precisión original |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (sujeta a las licencias de los modelos originales Qwen3 y Esper3) |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

DuckGPT 1 Base no es un modelo entrenado, sino el resultado de una fusión de pesos entre Qwen3-8B (modelo base de Qwen) y Esper3-8B (un fine-tune construido sobre Qwen3). La fusión se realizó con una proporción 80/20, combinando ambos conjuntos de pesos en un único modelo. Al heredar la arquitectura de Qwen3-8B, se trata de un transformer decoder-only de aproximadamente 8,2 mil millones de parámetros, aunque no se detallan en la información disponible aspectos como el número de capas, dimensiones ocultas, mecanismos de atención o tamaño de vocabulario.

El autor menciona que durante el desarrollo se empleó un adaptador LoRA para introducir información y guía adicionales, pero que dicho adaptador no está incluido en el repositorio y, según la actualización de la model card, no parece estar funcionando correctamente sobre el modelo fusionado. No se especifican datos de entrenamiento (número de tokens, composición del dataset) ni procesos de RLHF o DPO, dado que no hubo entrenamiento desde cero. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, heredada de la base Qwen3.
- Comportamiento declarado como "relativamente sin censura" y con restricciones mínimas, según el autor.
- Posible respuesta a solicitudes controvertidas, sensibles o potencialmente ilegales, según advierte la propia model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Experimentación con fusiones de modelos: el modelo sirve como caso práctico para estudiar el efecto de un merge 80/20 entre un modelo base y un fine-tune, comparando salidas con Qwen3-8B original.
- Inferencia local en hardware de consumo: la versión GGUF Q4_K_M permite ejecutar el modelo en equipos con recursos moderados mediante llama.cpp, útil para pruebas offline.
- Investigación sobre alineación y censura: dado su carácter declaradamente poco restrictivo, puede emplearse en estudios controlados sobre comportamiento de modelos sin alineación fuerte, siempre en entornos de laboratorio.
- Desarrollo de prototipos conversacionales en inglés: para demos internas o pruebas de concepto donde no se requiera garantía de calidad ni benchmarks.
- Base para nuevos fine-tunes personales: al publicarse los safetensors, otros desarrolladores pueden partir de estos pesos para sus propios experimentos de ajuste.
- Docencia y aprendizaje sobre model merging: útil como ejemplo didáctico de cómo se combinan pesos y de las limitaciones de este enfoque cuando el adaptador no se integra correctamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se realizaron pruebas formales de benchmark ni se ofrecen garantías de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión original (safetensors, aproximadamente 16 GB en FP16): alrededor de 16-18 GB, lo que requiere GPU de gama alta o profesional.
- VRAM estimada con cuantización GGUF Q4_K_M: aproximadamente 5-6 GB, apta para GPU de consumo.
- GPU recomendadas: A100 o H100 para los safetensors en FP16; RTX 4090, RTX 3090 o RTX 4080 para la versión GGUF.
- Cabe en GPU de consumo: sí, en la versión GGUF Q4_K_M, en tarjetas con 8 GB de VRAM o más.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors (no confirmado por el autor).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DuckGPT 1 Base | ~8,2 B | no disponible | Apache 2.0 | Hugging Face (safetensors + GGUF) | Merge 80/20 de Qwen3-8B y Esper3-8B, sin benchmarks |
| Qwen3-8B | ~8 B | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente disponible | Modelo base original, con documentación y benchmarks propios |
| Esper3-8B | ~8 B | no disponible en esta ficha | no disponible | Hugging Face | Fine-tune de Qwen3 usado como componente del merge |
| Llama 3.1 8B | ~8 B | 128 K (según documentación pública de Meta) | Llama 3.1 Community License | Hugging Face, Ollama, etc. | Alternativa consolidada de tamaño similar con ecosistema amplio |

## Limitaciones y advertencias

- El autor reconoce que el adaptador LoRA que debía incorporar información adicional no funciona correctamente y que no habrá actualizaciones del modelo.
- No se han realizado benchmarks formales; no hay garantía de calidad ni de rendimiento.
- El modelo está declarado como poco restrictivo y puede responder a solicitudes controvertidas, sensibles o potencialmente ilegales; su uso requiere supervisión y cumplimiento legal.
- Riesgo elevado de alucinación: el autor advierte que las respuestas pueden ser inexactas, incompletas o engañosas.
- La cuantización Q4_K_M puede degradar la calidad de las respuestas.
- Idioma limitado al inglés; no se declara soporte multilingüe.
- Longitud de contexto no documentada, lo que dificulta planificar su uso en tareas de contexto largo.
- No debe emplearse para decisiones de alto riesgo (médicas, legales, financieras).
- La licencia Apache 2.0 está sujeta a las licencias de los modelos originales; es necesario conservar las atribuciones de Qwen3 y Esper3 al redistribuir.
- El sitio web asociado (duckgpt.carrd.co) y el servidor de chat ya no funcionan según el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Username1008/duckgpt-1-base
- Formulario de feedback: https://forms.gle/CBvj5uDyzYdRDjyA6
- Sitio web del proyecto: https://duckgpt.carrd.co/

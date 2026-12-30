# Tuwhy/Olmo-3-7B-Instruct-OPSD-RKL

## Resumen

Olmo-3-7B-Instruct-OPSD-RKL es un ajuste fino (fine-tune) del modelo allenai/Olmo-3-7B-Instruct, desarrollado por el usuario Tuwhy y publicado en Hugging Face. El modelo se ha especializado en razonamiento matemático mediante una técnica de destilación denominada on-policy self-distillation (OPSD) con divergencia KL inversa (RKL) sobre el vocabulario completo.

El procedimiento de entrenamiento parte del propio modelo base: el estudiante (el modelo que se entrena) genera respuestas ante los prompts originales, y una copia congelada del modelo de partida puntúa esas respuestas teniendo acceso a una solución de referencia. Este esquema de auto-destilación busca reforzar la capacidad matemática sin depender de un modelo profesor externo de mayor tamaño.

El modelo cuenta con 7.298.011.136 parámetros en formato Safetensors y un tamaño de repositorio de 14,6 GB. Su relevancia radica en que demuestra una receta de ajuste relativamente ligera para especializar modelos instruct de 7B en dominios concretos como las matemáticas, aunque la información pública disponible sobre el modelo es muy limitada (sin licencia declarada, sin idiomas especificados y sin benchmarks publicados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la información proporcionada (derivada de OLMo 3, transformer decoder-only) |
| Parametros totales | 7.298.011.136 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en Safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | Safetensors |
| Modelo base | allenai/Olmo-3-7B-Instruct |
| Pipeline | text-generation |
| Librería | transformers |
| Tamaño del repo | 14,6 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de allenai/Olmo-3-7B-Instruct, un transformer decoder-only de aproximadamente 7.300 millones de parámetros. La model card no detalla la arquitectura interna (número de capas, dimensiones, mecanismo de atención ni longitud de contexto), por lo que estos datos deben consultarse en la ficha del modelo base.

El entrenamiento consistió en un ajuste fino con on-policy self-distillation (OPSD) y divergencia KL inversa (RKL) sobre el vocabulario completo. En este esquema, el estudiante genera respuestas a los prompts originales; una copia congelada del modelo de partida puntúa dichas respuestas con acceso a una solución de referencia. El objetivo declarado es el razonamiento matemático. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas adicionales como RLHF o DPO.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational` y pipeline `text-generation`).
- Razonamiento matemático reforzado mediante el ajuste fino OPSD-RKL, según declara el autor.
- Uso de plantilla de chat incluida en el repositorio para la inferencia.
- Compatibilidad con la librería `transformers` y con endpoints compatibles (etiqueta `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles (idiomas no especificados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Resolución de problemas matemáticos paso a paso: el modelo está ajustado específicamente para razonamiento matemático, por lo que puede emplearse en entornos educativos o de asistencia a estudiantes para resolver ejercicios de álgebra, cálculo o aritmética con explicaciones intermedias.
- Generación de soluciones verificables en pipelines de evaluación: al estar entrenado con una señal de referencia (solución de referencia en la fase de puntuación), puede integrarse en sistemas que comparen la respuesta del modelo con una solución canónica para filtrar resultados.
- Asistente conversacional especializado en ciencias exactas: gracias a la plantilla de chat y al pipeline de generación de texto, puede desplegarse como chatbot de apoyo en asignaturas cuantitativas dentro de plataformas de e-learning.
- Investigación sobre métodos de auto-destilación: el modelo sirve como artefacto reproducible para estudiar el efecto de OPSD con divergencia KL inversa sobre un modelo instruct de 7B, comparando su comportamiento frente al modelo base allenai/Olmo-3-7B-Instruct.
- Generación de datos sintéticos matemáticos: el modelo puede utilizarse para producir problemas y soluciones que alimenten otros procesos de entrenamiento o evaluación, siempre que se valide la corrección de las salidas.
- Prototipado en entornos con recursos limitados: con 7,3B parámetros y pesos en Safetensors, es viable cargarlo en una GPU de gama alta para experimentación local antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp16/bf16): aproximadamente 14-15 GB solo para pesos, más overhead de activaciones y KV cache (el tamaño del repo es de 14,6 GB).
- VRAM estimada con cuantización a 8 bits: en torno a 8 GB; a 4 bits: en torno a 4-5 GB (estimaciones basadas en el número de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100, H100 o GPUs con 24 GB o más (RTX 3090, RTX 4090) para fp16 sin cuantizar; GPUs consumer de 8-16 GB si se aplica cuantización.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en fp16; en GPUs de 8-12 GB solo con cuantización.
- Opciones de despliegue: `transformers` (librería declarada), y potencialmente vLLM, llama.cpp, Ollama o TGI si se generan o convierten pesos a los formatos soportados (no confirmado en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tuwhy/Olmo-3-7B-Instruct-OPSD-RKL | 7,3B | No disponible | No disponible | Fine-tune matemático con OPSD-RKL |
| allenai/Olmo-3-7B-Instruct | ~7B | No disponible en esta ficha | No disponible en esta ficha | Modelo base; consultar su ficha para licencia y contexto |
| Otros instruct de 7B (p. ej. familia Qwen/Llama) | ~7-8B | Variable | Variable | Alternativas de la misma categoría; datos concretos no disponibles en la información proporcionada |

La comparativa detallada con benchmarks no es posible porque no se han publicado resultados de evaluación del modelo en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al derivar de un modelo instruct general, puede heredar los sesgos del modelo base, que no se documentan en esta ficha.
- Riesgo de alucinación: presente como en cualquier modelo generativo; el ajuste en matemáticas no garantiza corrección de las soluciones, por lo que conviene validar las salidas.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están especificados, lo que impide garantizar su comportamiento fuera del inglés o en contextos largos.
- Restricciones de licencia para uso comercial: la licencia no está declarada en la información disponible; debe verificarse antes de cualquier uso en producción.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria; no hay benchmarks publicados ni documentación de estabilidad. Se recomienda evaluar exhaustivamente antes de desplegarlo.
- Dependencia del modelo base: cualquier limitación de allenai/Olmo-3-7B-Instruct (contexto, idiomas, licencia) se traslada a este fine-tune.

## Enlaces

- Hugging Face: https://huggingface.co/Tuwhy/Olmo-3-7B-Instruct-OPSD-RKL
- Modelo base: https://huggingface.co/allenai/Olmo-3-7B-Instruct

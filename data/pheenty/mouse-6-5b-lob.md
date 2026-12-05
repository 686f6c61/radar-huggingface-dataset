# pheenty/mouse-6.5B-lob

## Resumen

Mouse-6.5B-lob es un modelo de lenguaje publicado por el usuario pheenty en Hugging Face bajo licencia Apache 2.0. Pese a la denominación "6.5B" del repositorio, el recuento real de parámetros en los ficheros safetensors es de 4.539.265.536 (aproximadamente 4,54 mil millones), lo que sugiere un modelo de escala 4-5B con un nombre comercial o de proyecto que no coincide con el tamaño efectivo. El tag `qwen3_5` indica que la arquitectura declarada deriva de la familia Qwen 3.5, aunque no se especifica la variante concreta.

El modelo se distribuye en formato safetensors y también en GGUF, lo que facilita su despliegue tanto en entornos con GPU como en inferencia local mediante llama.cpp u Ollama. La model card publicada es prácticamente vacía: solo contiene la declaración de licencia, sin información sobre datos de entrenamiento, arquitectura detallada, idiomas, benchmarks ni capacidades. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 5 de diciembre de 2026.

Por la escasez de documentación, esta ficha se limita a los datos verificables del repositorio y marca como "no disponible" todo aquello que el autor no ha publicado. Es relevante para desarrolladores que quieran evaluar un modelo pequeño de la familia Qwen 3.5 con licencia permisiva, pero debe tratarse con cautela en producción hasta que exista documentación o evaluación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de Qwen 3.5 (tag `qwen3_5`); detalles no disponibles |
| Parametros totales | 4.539.265.536 (aprox. 4,54B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuye GGUF, pero no se listan variantes) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

El tag `qwen3_5` sugiere que el modelo reutiliza la arquitectura de la familia Qwen 3.5, presumiblemente un transformer decoder-only con atención estándar o alguna variante de atención eficiente propia de esa familia. Sin embargo, la model card no detalla la arquitectura exacta, el número de capas, la dimensión oculta, el número de cabezas de atención ni el tipo de normalización o activación empleados.

No se ha publicado información sobre el corpus de entrenamiento: ni el número de tokens, ni la composición del dataset, ni si hubo fases de ajuste supervisado, RLHF o DPO. Tampoco se documentan innovaciones técnicas como decodificación especulativa, atención lineal o modos de razonamiento extendido. Cualquier afirmación sobre estos puntos sería especulativa y no debe asumirse.

## Capacidades

- Generación de texto conversacional: el tag `conversational` indica que el modelo está orientado a diálogo, aunque no se detalla el formato de prompt ni las plantillas de chat.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse a través de la infraestructura de Inference Endpoints de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Prototipado de asistentes conversacionales: al ser un modelo de ~4,5B con licencia Apache 2.0, puede desplegarse en una sola GPU consumer para experimentar con diálogo multi-turno antes de escalar a modelos mayores.
- Inferencia local en estaciones de trabajo: la disponibilidad de GGUF permite ejecutarlo con llama.cpp u Ollama en equipos sin GPU dedicada, útil para pruebas offline y entornos con requisitos de privacidad.
- Servicio de chat de bajo coste: su tamaño reducido permite atender peticiones concurrentes en una GPU de gama media, adecuado para demos internas o entornos de staging.
- Fine-tuning específico de dominio: al ser un modelo pequeño y con licencia permisiva, es candidato para ajuste fino supervisado en tareas concretas (clasificación, extracción, resumen) sin restricciones comerciales.
- Evaluación comparativa de la familia Qwen 3.5: sirve como punto de referencia para medir el comportamiento de variantes pequeñas frente a modelos mayores de la misma familia.
- Integración en pipelines de Hugging Face: el tag `endpoints_compatible` facilita desplegarlo como endpoint gestionado para pruebas de integración con aplicaciones existentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 9-10 GB solo para pesos, más overhead de KV cache; en la práctica requiere una GPU de 16 GB o más para contexto moderado.
- VRAM estimada en cuantización de 8 bits: en torno a 5-6 GB, viable en GPUs consumer de 8 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): aproximadamente 3-4 GB, cabe en GPUs de 6-8 GB y en algunas iGPU con memoria unificada.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para FP16 con contexto largo; RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070 para cuantizaciones de 8 y 4 bits.
- Cabe en GPU consumer: sí, especialmente en cuantizaciones GGUF de 4-8 bits.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM o TGI para safetensors en FP16/BF16; endpoints gestionados de Hugging Face por el tag `endpoints_compatible`.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mouse-6.5B-lob | 4,54B | no disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen2.5-3B / Qwen2.5-7B | 3B / 7B | 32K (según variante) | Apache 2.0 (mayoría) | Hugging Face, ampliamente documentado |
| Llama 3.2 3B | 3B | 128K | Llama 3.2 Community License | Hugging Face, Meta |
| Phi-3.5-mini | 3,8B | 128K | MIT | Hugging Face, Microsoft |

La comparativa se ofrece a título orientativo: no hay datos públicos de rendimiento para mouse-6.5B-lob que permitan una comparación cuantitativa con estas alternativas. La ventaja principal del modelo es la licencia Apache 2.0 y la disponibilidad de GGUF; la desventaja, la ausencia total de documentación y evaluación.

## Limitaciones y advertencias

- Model card vacía: no se documentan datos de entrenamiento, idiomas, sesgos ni evaluación, lo que impide valorar su calidad de forma rigurosa.
- Riesgo de alucinación: desconocido, pero al no haber benchmarks ni evaluación independiente no puede descartarse un comportamiento deficiente en tareas de razonamiento o hechos verificables.
- Sesgos conocidos: no disponibles; al no documentarse el corpus, no es posible anticipar sesgos de género, idioma o dominio.
- Limitaciones de contexto e idioma: se desconocen la ventana de contexto efectiva y los idiomas soportados; el uso en producción multilingüe requeriría validación empírica.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías ni soporte.
- Madurez del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el mismo día; no hay evidencia de uso comunitario ni de mantenimiento.
- Nombre engañoso: la denominación "6.5B" no coincide con los 4,54B reales de parámetros, lo que puede inducir a error al planificar requisitos de hardware.
- Recomendación: no desplegar en producción sin una evaluación propia en las tareas objetivo y sin verificar la plantilla de chat y el tokenizador.

## Enlaces

- Hugging Face: https://huggingface.co/pheenty/mouse-6.5B-lob
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.

# XformAI-india/Zamba2-1.2B-instruct-xrt

## Resumen

Zamba2-1.2B-instruct-xrt es un paquete de pesos cuantizados en formato `.xrt` del modelo Zyphra/Zamba2-1.2B-instruct, publicado por XformAI-india para su uso con el runtime XformAI. No se trata de un modelo entrenado desde cero, sino de una conversión del modelo instruct de Zyphra a un formato propietario de despliegue con seis niveles de cuantización (q3 a q16). El repositorio ocupa 14,1 GB e incluye los ficheros `.xrt` correspondientes a cada nivel de precisión.

El modelo base, Zamba2-1.2B-instruct, es un modelo de 1.200 millones de parámetros con arquitectura híbrida Mamba2-transformer, pensado para tareas de generación de texto e instrucciones con un coste computacional reducido. La relevancia de esta ficha radica en que ofrece una vía de despliegue alternativa (runtime XformAI) para un modelo pequeño que puede ejecutarse en hardware de consumo, con tamaños de fichero que van desde 644 MB en q3 hasta 2.433 MB en q16.

La licencia declarada es Apache 2.0, heredada del modelo base. No se dispone de información sobre idiomas soportados, pipeline ni resultados de benchmarks en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba2-transformer (heredada del modelo base Zyphra/Zamba2-1.2B-instruct) |
| Parametros totales | 1.200 millones (1.2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q3, q4, q5, q6, q8, q16 (formato .xrt) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | .xrt (runtime XformAI); tamaños: q16 2433 MB, q8 1222 MB, q6 1068 MB, q5 924 MB, q4 781 MB, q3 644 MB |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Zyphra/Zamba2-1.2B-instruct, que emplea un diseño híbrido que combina capas Mamba2 (state space model) con capas de atención transformer. Este enfoque busca reducir el coste de atención cuadrática manteniendo capacidad de modelado de secuencias largas. El modelo tiene 1.200 millones de parámetros totales y no es un modelo MoE.

No se dispone de información en la documentación proporcionada sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card del repositorio xrt indica únicamente que se verificaron el tokenizer, la plantilla de chat y las puntuaciones de siguiente token contra la librería `transformers` antes de generar los paquetes, mediante el script `xrt/tests/family_check.py`. No se mencionan innovaciones técnicas adicionales específicas de esta conversión más allá de la cuantización a formato `.xrt`.

## Capacidades

- Generación de texto e instrucciones, heredadas del modelo base Zamba2-1.2B-instruct.
- Razonamiento y respuesta a prompts conversacionales mediante plantilla de chat verificada.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- Ejecución en runtime XformAI con seis niveles de cuantización para ajustar precisión y huella de memoria.

## Casos de uso

- Despliegue en dispositivos con memoria limitada: el fichero q3 de 644 MB permite ejecutar el modelo en entornos con poca RAM o VRAM, como portátiles o dispositivos embebidos, usando el runtime XformAI.
- Prototipado rápido de asistentes conversacionales: la plantilla de chat verificada y el tamaño reducido permiten iterar en local sin infraestructura GPU dedicada.
- Generación de texto en aplicaciones de bajo coste: el nivel q4 (781 MB) o q5 (924 MB) ofrece un equilibrio entre calidad y memoria para tareas de resumen o redacción.
- Integración en pipelines de inferencia con runtime XformAI: los ficheros `.xrt` están pensados para cargarse directamente en dicho runtime, simplificando el despliegue respecto a formatos genéricos.
- Evaluación comparativa de cuantizaciones: al disponer de seis niveles (q3 a q16), permite medir la degradación de calidad frente al ahorro de memoria en un mismo modelo.
- Uso educativo y de investigación: el modelo de 1.2B con licencia Apache 2.0 es adecuado para experimentos de fine-tuning o análisis de arquitecturas híbridas SSM-transformer en entornos académicos.
- Inferencia en CPU: los tamaños reducidos (644 MB en q3) permiten ejecución en CPU con el runtime adecuado, aunque no se dispone de datos de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 0,7 GB (q3) y 2,5 GB (q16) solo para los pesos, según el tamaño de los ficheros `.xrt`; hay que añadir la memoria de activaciones y del runtime, no cuantificada en la información disponible.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con 4 GB o más de VRAM debería poder cargar los niveles bajos de cuantización.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs con 4-8 GB de VRAM para cuantizaciones q3-q8, aunque no se confirma en la documentación.
- Opciones de despliegue: runtime XformAI (formato `.xrt`); no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Zamba2-1.2B-instruct-xrt (este) | 1.2B | No disponible | Apache 2.0 | .xrt (q3-q16) | Paquete cuantizado para runtime XformAI |
| Zyphra/Zamba2-1.2B-instruct | 1.2B | No disponible | Apache 2.0 | safetensors (transformers) | Modelo base original |
| Otros modelos de ~1.2B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 1.2B, la capacidad de razonamiento y factualidad es limitada en comparación con modelos mayores.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los pesos son del modelo base y están sujetos a su licencia; la model card indica que "the weights are the base model's, under its licence".
- Caveat de producción: el formato `.xrt` es específico del runtime XformAI; no se documenta compatibilidad con ecosistemas estándar (transformers, vLLM, llama.cpp). El repositorio tiene 0 descargas y 0 likes, lo que sugiere poca validación comunitaria.
- La verificación de tokenizer, plantilla de chat y puntuaciones de siguiente token se realizó contra `transformers`, pero no se detallan métricas de calidad por nivel de cuantización.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XformAI-india/Zamba2-1.2B-instruct-xrt
- Modelo base: https://huggingface.co/Zyphra/Zamba2-1.2B-instruct

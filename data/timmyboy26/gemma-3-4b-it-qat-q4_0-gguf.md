# timmyboy26/gemma-3-4b-it-qat-q4_0-gguf

## Resumen

Este repositorio no es un modelo original, sino una copia sin modificaciones de una selección de ficheros del repositorio oficial `google/gemma-3-4b-it-qat-q4_0-gguf` (revisión `15f73f5eee9c28f53afefef5723e29680c2fc78a`), publicada por el usuario timmyboy26 para dar servicio a la aplicación LLM Hub. El modelo subyacente es Gemma 3 4B IT, la variante instruida del modelo de lenguaje de 4.000 millones de parámetros desarrollado por Google DeepMind, cuantizado con cuantización consciente del entrenamiento (QAT) en formato q4_0 y empaquetado en GGUF.

El interés de esta ficha radica en que permite ejecutar un modelo Gemma 3 instruido de 4B parámetros en hardware de consumo mediante llama.cpp y derivados (Ollama, LM Studio, LLM Hub), con la ventaja de que la cuantización q4_0 se aplicó durante el entrenamiento (QAT) en lugar de a posteriori, lo que en la práctica reduce la degradación de calidad respecto a una cuantización post-entrenamiento equivalente. El repositorio ocupa 4,0 GB y acumula 941 descargas en el momento de la consulta.

Conviene subrayar que el autor no aporta model card técnica propia ni documentación adicional: se limita a redistribuir los pesos oficiales bajo los Términos de Uso de Gemma. Cualquier dato de arquitectura, entrenamiento o benchmarks debe atribuirse a la familia Gemma 3 de Google, no a este repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (familia Gemma 3); detalles específicos no disponibles en la información proporcionada |
| Parámetros totales | 3.880.099.328 (≈3,88 B) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | q4_0 con cuantización consciente del entrenamiento (QAT); otras variantes no disponibles en este repositorio |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Gemma Terms of Use (licencia "gemma") |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia Gemma 3 de Google DeepMind, una arquitectura transformer decoder-only con capacidades multimodales (texto e imagen) en las variantes que la soportan. Este repositorio concreto redistribuye la variante instruida de 4B parámetros en su versión QAT q4_0: Google aplicó la cuantización de 4 bits durante el proceso de entrenamiento, de modo que los pesos entregados ya están adaptados a esa precisión en lugar de sufrir una conversión posterior.

No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO u otras innovaciones técnicas específicas. El autor del repositorio no documenta nada de esto y se limita a copiar los ficheros oficiales; para esos detalles habría que consultar la model card de Google. Tampoco se especifica qué subconjunto exacto de ficheros se ha copiado (por ejemplo, si incluye todas las variantes de split GGUF o solo algunas).

## Capacidades

- Generación de texto conversacional en modo instruido (etiqueta `conversational` en los metadatos), adecuada para diálogo multi-turno.
- Razonamiento y respuesta a instrucciones, heredados del ajuste instruido de Gemma 3 4B IT.
- Capacidades multimodales (visión) propias de la familia Gemma 3: no confirmadas explícitamente para este repositorio GGUF concreto en la información disponible.
- Soporte multilingüe: no disponible en la información proporcionada para este repositorio.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que sugiere uso en infraestructura de inferencia estándar.

## Casos de uso

- Asistente conversacional local: al ser un GGUF q4_0 de 4 GB, puede ejecutarse en un portátil con GPU de consumo o incluso en CPU, sirviendo como chatbot privado sin conexión a servicios en la nube.
- Prototipado rápido con Ollama o LM Studio: el formato GGUF permite cargar el modelo directamente en estas herramientas sin conversión, ideal para validar ideas antes de invertir en modelos mayores.
- Aplicaciones de escritorio integradas en LLM Hub: el repositorio existe precisamente para alimentar esa aplicación, de modo que encaja como motor de inferencia embebido en un cliente de escritorio.
- Generación de texto asistida en entornos con recursos limitados: resúmenes, reescritura y clasificación de textos donde no se justifica un modelo de 70B y se prioriza baja latencia y bajo coste.
- Educación e investigación sobre cuantización: útil para comparar la calidad de un modelo QAT q4_0 frente a cuantizaciones post-entrenamiento del mismo modelo base.
- Despliegue en el borde (edge computing): el tamaño de 4 GB permite distribuirlo en dispositivos con poca memoria, siempre que se acepten las limitaciones de un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor del repositorio no incluye métricas propias, y los datos de la familia Gemma 3 no se han proporcionado en esta consulta, por lo que no se reproducen cifras.

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5–3,5 GB para el fichero q4_0 de 4 GB una vez cargado, dependiendo del backend y del contexto configurado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.); en GPU de datacenter (A100, H100) funciona pero está infrautilizada.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU dedicadas modernas con 4 GB o más; también puede ejecutarse en CPU con llama.cpp, aunque con mayor latencia.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, LLM Hub y cualquier runtime compatible con GGUF; los tags indican compatibilidad con endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Gemma 3 4B IT QAT q4_0 (este repo) | 3,88 B | No disponible | Gemma Terms | GGUF | Copia no modificada de Google; QAT q4_0 |
| Gemma 3 4B IT (versión oficial) | 3,88 B | No disponible | Gemma Terms | Safetensors / GGUF | Referencia original de Google |
| Otros modelos de ~4B | No disponible | No disponible | No disponible | No disponible | Sin datos en la información proporcionada |

No se dispone de información suficiente para comparar rendimiento con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Este repositorio es una copia no oficial: el autor no garantiza sincronización con futuras revisiones de Google ni aporta soporte técnico.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y una política de usos prohibidos; es responsabilidad del usuario revisarlas antes de desplegar en producción.
- Un modelo de 4B parámetros tiene capacidad de razonamiento limitada en comparación con modelos de 7B–70B; puede fallar en tareas complejas de matemáticas, código o razonamiento multi-paso.
- Riesgo de alucinación inherente a los modelos de lenguaje de este tamaño, especialmente en dominios especializados.
- La cuantización q4_0, aunque sea QAT, introduce cierta pérdida de calidad frente a los pesos en precisión completa.
- No hay información sobre sesgos conocidos, idiomas soportados ni limitaciones de contexto en la documentación de este repositorio.
- Al ser una redistribución, la trazabilidad y la integridad de los ficheros dependen del autor del repositorio; conviene verificar los hashes frente al repositorio oficial de Google.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/timmyboy26/gemma-3-4b-it-qat-q4_0-gguf
- Repositorio oficial de Google: https://huggingface.co/google/gemma-3-4b-it-qat-q4_0-gguf
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy
- Aplicación LLM Hub: https://github.com/timmyy123/LLM-Hub

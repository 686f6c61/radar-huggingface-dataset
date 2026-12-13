# woofwoof61/zils-flash-m13a

## Resumen

zils-flash-m13a es un modelo de decisión (decision model) publicado por el usuario woofwoof61 en Hugging Face. Se trata de un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B, orientado a tareas de decisión dentro de lo que el autor denomina "subnet 127 d3-flash pool" de Zils. El modelo conserva la arquitectura y el tamaño del modelo base, con 8.392.695.024 parámetros de pesos completos según los metadatos del Hub, y se distribuye bajo licencia Apache-2.0.

La información pública disponible es muy escasa: la model card se limita a una descripción de una línea y a la declaración de licencia y atribuciones. No se detallan datos de entrenamiento, composición del dataset, metodología de ajuste ni resultados de evaluación. Por tanto, esta ficha se apoya en los metadatos del Hub y en las características conocidas del modelo base Qwen3.5-9B, marcando explícitamente como "no disponible" todo aquello que el autor no ha publicado.

El modelo es relevante para quienes trabajan con el ecosistema Zils y necesitan un cuerpo de decisión basado en un transformer de ~8.400 millones de parámetros con licencia permisiva. No obstante, la ausencia de benchmarks, de documentación de entrenamiento y de casos de uso declarados obliga a una validación empírica propia antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen/Qwen3.5-9B; detalles no publicados por el autor) |
| Parametros totales | 8.392.695.024 (pesos completos, metadatos del Hub) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene safetensors; no se publican GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | Qwen/Qwen3.5-9B |
| Tamano del repo | 16,8 GB |
| Etiquetas | decision-model, zils, d3-flash, endpoints_compatible |
| Region del Hub | us |

## Arquitectura y entrenamiento

El autor no publica detalles sobre la arquitectura interna más allá de la herencia del modelo base Qwen/Qwen3.5-9B, un transformer decoder-only de aproximadamente 9.000 millones de parámetros según la nomenclatura del modelo base (los metadatos del Hub reportan 8.392.695.024 pesos). No se especifica si se han modificado capas, cabezas de atención, mecanismos de atención lineal, decodificación especulativa u otras innovaciones.

Tampoco se documenta el proceso de entrenamiento: no hay información sobre el número de tokens utilizados, la composición del dataset, si hubo RLHF, DPO, SFT u otro método de alineación, ni sobre el procedimiento de ajuste que convierte el modelo base en un "decision body". La única pista es la etiqueta decision-model y la referencia al "subnet 127 d3-flash pool" de Zils, un contexto que no se describe en la model card. Todo ello debe considerarse no disponible a efectos de evaluación técnica.

## Capacidades

- Generación de texto y razonamiento: capacidad heredada del modelo base Qwen3.5-9B, aunque no se documenta específicamente para este finetune.
- Toma de decisiones: el autor lo etiqueta como decision-model, lo que sugiere un uso orientado a seleccionar acciones o respuestas dentro de un pipeline de decisión, sin que se detalle el formato de entrada/salida.
- Tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Compatibilidad con endpoints: la etiqueta endpoints_compatible indica que puede desplegarse en la infraestructura de inferencia del Hub, aunque no se detallan los requisitos.

## Casos de uso

- Clasificación y enrutamiento de decisiones en pipelines internos: el modelo puede utilizarse como componente de decisión que recibe contexto y selecciona una acción entre un conjunto predefinido, aprovechando su condición de decision-model dentro del ecosistema Zils.
- Experimentación en el subnet 127 d3-flash pool: investigadores que trabajen con la infraestructura Zils pueden desplegarlo como cuerpo de decisión para comparar su comportamiento frente a otros modelos del pool.
- Base para ajuste fino adicional: al ser un finetune de Qwen3.5-9B con licencia Apache-2.0, sirve como punto de partida para especializaciones posteriores en dominios concretos, siempre que se valide su comportamiento previo.
- Evaluación comparativa de modelos de decisión: útil en entornos de investigación para medir cómo un transformer de ~8.400 millones de parámetros se comporta en tareas de selección frente a alternativas del mismo tamaño.
- Prototipado de asistentes con lógica de decisión: en fases tempranas de desarrollo, puede integrarse en un servicio de inferencia con transformers para validar flujos de decisión antes de invertir en modelos más documentados.
- Despliegue en infraestructura compatible con endpoints del Hub: gracias a la etiqueta endpoints_compatible, puede servirse mediante la infraestructura de inferencia gestionada, lo que simplifica pruebas de concepto sin montar un clúster propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 16,8 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 24 GB para contexto corto.
- VRAM estimada en cuantización de 8 bits: en torno a 9-10 GB de pesos, más overhead; viable en GPUs de 16 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 5-6 GB de pesos, más overhead; viable en GPUs de 8-12 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para producción en precisión completa; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090 (24 GB) como alternativa consumer.
- Cabe en GPU consumer: sí, en RTX 4090/3090 con FP16 y contexto limitado, o en GPUs de 12-16 GB si se aplican cuantizaciones no oficiales.
- Opciones de despliegue: transformers (soporte declarado), vLLM y TGI como opciones habituales para transformers decoder-only, llama.cpp/Ollama solo si se generan cuantizaciones GGUF propias (no publicadas).
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| zils-flash-m13a | 8.392.695.024 | no disponible | Apache-2.0 | Hugging Face (woofwoof61) | Finetune de decision-model, sin benchmarks publicados |
| Qwen/Qwen3.5-9B | ~9B (nomenclatura) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face (Qwen) | Modelo base del que deriva zils-flash-m13a |
| Alternativas de ~8-9B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

La comparación cuantitativa con alternativas no es posible con la información disponible, ya que no se han publicado benchmarks ni especificaciones detalladas del modelo base en esta ficha.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni ninguna otra tarea, lo que impide evaluar su calidad frente a alternativas.
- Documentación mínima: la model card no describe el proceso de entrenamiento, los datos utilizados ni el formato esperado de entrada/salida para tareas de decisión.
- Riesgo de alucinación: al ser un modelo generativo basado en transformer, mantiene el riesgo inherente de generar contenido plausible pero incorrecto, agravado por la falta de evaluación.
- Sesgos: no se documenta ningún análisis de sesgos; se heredan los posibles sesgos del modelo base y del dataset de ajuste, que se desconoce.
- Idiomas: no se declaran idiomas soportados, por lo que el comportamiento multilingüe es incierto.
- Contexto: se desconoce la longitud de contexto efectiva, lo que limita el diseño de aplicaciones que dependan de ventanas largas.
- Licencia: Apache-2.0 permite uso comercial, pero deben revisarse los ficheros LICENSE y NOTICE del repositorio para confirmar las atribuciones de componentes upstream.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- Producción: no se recomienda su uso en producción sin una evaluación empírica previa y sin un plan de contingencia ante fallos de decisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woofwoof61/zils-flash-m13a
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio del autor en Hugging Face: https://huggingface.co/woofwoof61
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.

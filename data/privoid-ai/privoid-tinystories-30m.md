# Privoid-ai/Privoid-TinyStories-30M

## Resumen

Privoid-TinyStories-30M es un modelo de lenguaje de 29,9 millones de parámetros entrenado desde cero por Privoid-ai para generar cuentos cortos en inglés con vocabulario y estructuras gramaticales propias de la lectura infantil temprana. Se distribuye como un transformer de arquitectura tipo Llama, con su propio tokenizador BPE de 8.000 tokens, su propio código de modelo y su propio bucle de entrenamiento, partiendo de pesos aleatorios.

El modelo destaca por su eficiencia en parámetros: según sus métricas declaradas, iguala a Microsoft TinyStories-33M en el conjunto de validación V1 de TinyStories (0,4768 frente a 0,4772 bits por byte) con menos de la mitad de parámetros (29,9 millones frente a 68,5 millones), y supera a Microsoft TinyStories-28M y TinyStories-8M en ambos conjuntos de validación.

Es relevante ahora porque demuestra que un modelo de lenguaje puede entrenarse íntegramente desde cero, con tokenizador propio, en un dominio restringido y con una licencia Apache-2.0 permisiva, alcanzando calidad comparable a referentes de investigación de Microsoft Research. Además, sus pesos están disponibles en formato safetensors y GGUF, lo que permite desplegarlo desde un ordenador de sobremesa hasta un entorno de producción ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia llama), entrenada desde cero con código propio |
| Parametros totales | 29.893.120 (29,9 M), incluidos embeddings |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (ficheros desde 32 MB); el resto de cuantizaciones no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de arquitectura Llama, con 29,9 millones de parámetros totales contando embeddings, ajustado a las convenciones de la librería transformers para que sea compatible con text-generation-inference, endpoints de Hugging Face y llama.cpp. No es un modelo MoE ni híbrido: la arquitectura es densa, lo que simplifica inferencia y despliegue en hardware modesto.

El entrenamiento partió de pesos aleatorios y empleó el dataset roneneldan/TinyStories, concretamente el fichero V2 (solo historias generadas por GPT-4), con las historias que aparecen en los conjuntos de validación eliminadas del entrenamiento. El tokenizador fue desarrollado por el autor (BPE de 8.000 tokens) y el bucle de entrenamiento también es propio. No hay datos en la información disponible sobre número de tokens de entrenamiento, composición exacta del dataset, ni sobre uso de RLHF o DPO. Tampoco se detallan innovaciones técnicas en la atención o en la decodificación.

## Capacidades

- Generacion de cuentos cortos en ingles sencillo, con frases cortas y vocabulario infantil.
- Continuacion de texto a partir de un prompt parcial ("Once upon a time...").
- Modelo de lenguaje autoregresivo de dominio restringido: no se han documentado capacidades de razonamiento general, matematicas o codigo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso.
- Capacidad multilingue: solo ingles.
- Capacidad especial: no se documenta modo de pensamiento (etiquetas think), vision ni audio.

## Casos de uso

- Generacion de cuentos infantiles: el modelo puede completar prompts de inicio de historia y producir relatos cortos coherentes en ingles sencillo, utiles para herramientas educativas de lectura temprana.
- Creacion de materiales de lectura en aplicaciones de aprendizaje de ingles: puede servir como generador de microtextos para ejercicios de lectura graduados por dificultad, dado su vocabulario limitado.
- Data augmentation para modelos mas grandes: puede generar historias sinteticas de dominio infantil que sirvan como corpus de entrenamiento o de validacion para modelos de lenguaje pequenos.
- Demostracion de pipelines de entrenamiento desde cero: el repositorio incluye tokenizador y bucle de entrenamiento propios, por lo que puede usarse como referencia didactica para investigar preentrenamiento con presupuesto minimo.
- Inferencia local en dispositivos con memoria reducida: gracias a los ficheros GGUF desde 32 MB y a sus 29,9 M de parametros, cabe en Raspberry Pi, portatiles sin GPU o entornos embebidos con llama.cpp u Ollama.
- Generacion en entornos de bajo coste con la API de transformers: es compatible con text-generation-inference y endpoints de Hugging Face, lo que permite servirlo en contenedores de CPU sin GPU dedicada.
- Benchmark de tokenizadores y metricas: al usar un tokenizador propio, sirve para experimentos academicos sobre comparabilidad de bits por byte frente a perplejidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index y model card). Menor valor de bits por byte es mejor.

| Modelo | Parametros totales | TinyStories V1 validation (split de Microsoft) | TinyStories V2 validation (historias GPT-4) |
|---|---|---|---|
| Privoid-TinyStories-30M | 29,9 M | 0,4768 | 0,3759 |
| Microsoft TinyStories-33M | 68,5 M | 0,4772 | 0,4389 |
| Microsoft TinyStories-28M | 52,0 M | 0,4846 | 0,4392 |
| Microsoft TinyStories-8M | 19,7 M | 0,5562 | 0,5113 |

El autor advierte de que los modelos de Microsoft se entrenaron con TinyStories V1 (mezcla de historias GPT-3.5 y GPT-4), mientras que este modelo se entrenó con el fichero V2 (solo GPT-4), lo que le da ventaja en el conjunto V2. Por tanto, la métrica V1 es la comparación más estricta. Ninguno de los resultados está marcado como verificado.

## Requisitos de hardware

- VRAM estimada: por debajo de 1 GB en cualquier cuantizacion relevante; los ficheros GGUF del repositorio de cuantizacion parten de 32 MB.
- Cabe en GPU de consumo: cualquier GPU con 1-2 GB de memoria, incluidas GTX 1050, RTX 3060 y superiores; tambien en GPU integradas.
- Puede ejecutarse en CPU sin problema: el modelo completo ocupa alrededor de 0,1 GB en el repositorio.
- Opciones de despliegue: transformers, llama.cpp, Ollama, text-generation-inference y endpoints compatibles de Hugging Face, gracias a las etiquetas endpoints_compatible y text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | V1 validation (bits/byte) | Revision de datos |
|---|---|---|---|---|---|
| Privoid-TinyStories-30M | 29,9 M | No disponible | Apache-2.0 | 0,4768 | Datos V2 (solo GPT-4), historias de validación eliminadas |
| Microsoft TinyStories-33M | 68,5 M | No disponible | Microsoft Research License (no disponible en esta ficha) | 0,4772 | Datos V1 (GPT-3.5 + GPT-4) |
| Microsoft TinyStories-28M | 52,0 M | No disponible | Microsoft Research License (no disponible en esta ficha) | 0,4846 | Datos V1 (GPT-3.5 + GPT-4) |
| Microsoft TinyStories-8M | 19,7 M | No disponible | Microsoft Research License (no disponible en esta ficha) | 0,5562 | Datos V1 (GPT-3.5 + GPT-4) |

La comparativa clave es de parámetros y de licencia: Privoid-TinyStories-30M iguala en V1 al modelo de Microsoft de 68,5 M con menos de la mitad de parámetros y ofrece licencia Apache-2.0 permisiva, lo que facilita su uso comercial y la reutilización de sus pesos.

## Limitaciones y advertencias

- Dominio muy restringido: solo genera cuentos infantiles sencillos en inglés; no es un modelo de lenguaje general.
- Idiomas: únicamente inglés, según la model card.
- Alucinación: en su dominio declarado no se ha publicado evaluación específica; fuera del dominio puede producir texto incoherente o repetitivo.
- Sin datos de entrenamiento detallados: se desconoce el número de tokens, la composición exacta del dataset y si hubo ajuste con RLHF o DPO.
- Los benchmarks declarados no están verificados por terceros y, según el propio autor, el conjunto V2 favorece a este modelo porque comparte distribución de entrenamiento; la comparación fiable es V1.
- Licencia Apache-2.0: permisiva y apta para uso comercial, siempre que se cumplan las condiciones de atribución y aviso de licencia.
- Sin metadatos de longitud de contexto: es necesario revisar la configuración de transformers o la model card para conocer el máximo de contexto antes de desplegarlo en producción.
- Sin soporte documentado de tool calling, agentes, vision o audio: no apto para tareas que requieran esas capacidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-TinyStories-30M
- Version GGUF en Hugging Face: https://huggingface.co/Privoid-ai/Privoid-TinyStories-30M-GGUF
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Paper original de TinyStories: no disponible en la información proporcionada
- Otros enlaces (blog, repositorio, demo): no disponible en la información proporcionada

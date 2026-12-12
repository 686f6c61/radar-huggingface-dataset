# Younicorn/bge-m3-CT2

## Resumen

bge-m3-CT2 es una conversión a formato CTranslate2 del modelo de embeddings multilingüe BAAI/bge-m3, publicada por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue: el mismo modelo base BGE-M3 empaquetado en dos carpetas con distintos tipos de almacenamiento (float16 e int8_float16), de modo que el tipo de cómputo concreto se elige en el momento de la carga. Está pensado para equipos que quieren servir BGE-M3 con la librería CTranslate2 en lugar de con PyTorch o Transformers.

El modelo base BGE-M3 (BAAI) es un modelo de representaciones densas para recuperación de información, con una longitud de contexto de hasta 8192 tokens y capacidad de producir embeddings densos, dispersos y multi-vector en una sola pasada. Esta conversión hereda esas capacidades del modelo original, pero no añade ni modifica pesos: su valor está en el formato y en la reducción de tamaño de descarga.

La relevancia práctica es la eficiencia de despliegue: la carpeta float16 ocupa 1.163 MB y la int8_float16 606 MB, aproximadamente la mitad, lo que facilita servir el modelo en CPU o en GPUs modestas con CTranslate2. La licencia es MIT y el repositorio tiene un tamaño total de 1,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de BAAI/bge-m3; no se detalla en la información proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible en esta ficha (el modelo base BGE-M3 soporta hasta 8192 tokens) |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (int16 solo en CPUs Intel); la carpeta int8_float16 carga los tipos int8 |
| Idiomas soportados | no disponibles |
| Licencia | MIT |
| Formato de pesos | CTranslate2 (carpetas float16 e int8_float16) |

## Arquitectura y entrenamiento

Esta publicación no entrena ni afina el modelo: es una conversión del checkpoint BAAI/bge-m3 al formato de CTranslate2, una librería de inferencia optimizada para CPU y GPU que serializa los pesos en un formato propio y aplica optimizaciones de bajo nivel (fusión de operadores, cuantización de pesos y activaciones). La model card indica que se almacenan dos variantes: float16 (1.163 MB) e int8_float16 (606 MB), y que el tipo de cómputo efectivo se selecciona al cargar el modelo, no al descargarlo.

No se proporciona información sobre la arquitectura interna, el número de parámetros, los datos de entrenamiento ni el proceso de alineación del modelo base. Para esos detalles hay que consultar la model card y el paper de BAAI/bge-m3. La innovación de esta publicación es exclusivamente de despliegue: permitir elegir entre precisión completa en float16 y una variante int8 con la mitad de tamaño, ambas ejecutables en CPU y CUDA.

## Capacidades

- Generación de embeddings para recuperación de información, heredada del modelo base BGE-M3.
- Representaciones densas, dispersas y multi-vector en una sola pasada (capacidad del modelo base; no verificada en esta conversión).
- Procesamiento multilingüe y de contexto largo, según las capacidades del modelo base.
- Inferencia en CPU y en CUDA mediante CTranslate2.
- Selección del tipo de cómputo en tiempo de carga entre float16, bfloat16, int8 y float32.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Búsqueda semántica en producción: cargar la carpeta int8_float16 en CTranslate2 para indexar y consultar un corpus con embeddings densos, reduciendo el tamaño en disco y memoria a la mitad respecto a float16.
- Servicio de embeddings en CPU: desplegar la variante int8 en servidores sin GPU, aprovechando las optimizaciones de CTranslate2 para CPU y el tipo int16 en procesadores Intel.
- Recuperación aumentada (RAG): usar el modelo como codificador de documentos y consultas en un pipeline RAG, eligiendo float16 cuando la precisión sea prioritaria e int8 cuando lo sea el coste.
- Deduplicación y clustering de documentos: generar embeddings de grandes volúmenes de texto y agrupar por similitud, con la ventaja de que la variante int8 reduce el espacio de almacenamiento del índice vectorial.
- Búsqueda multilingüe: aprovechar las capacidades multilingües del modelo base para consultar un corpus en varios idiomas con un único codificador.
- Evaluación comparativa de cuantizaciones: cargar la misma conversión con distintos tipos de cómputo (float16, int8_float16, int8) para medir la pérdida de calidad frente a la ganancia de velocidad en un entorno controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la carpeta float16 ocupa 1.163 MB y la int8_float16 606 MB en disco; el consumo en memoria en inferencia no se detalla en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada; la model card solo indica compatibilidad con CUDA y CPU.
- GPU de consumo: no se especifica compatibilidad con modelos concretos (RTX 4090, etc.); dado el tamaño de las variantes, es plausible que quepan en GPUs de consumo, pero no hay dato confirmado.
- Opciones de despliegue: CTranslate2 (formato nativo de esta publicación); otras herramientas no se mencionan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bge-m3-CT2 (esta publicación) | no disponible | no disponible (base: 8192) | CTranslate2 | MIT | Hugging Face |
| BAAI/bge-m3 (original) | no disponible | 8192 tokens (modelo base) | safetensors / PyTorch | MIT | Hugging Face |
| Otras conversiones CTranslate2 de BGE-M3 | no disponible | no disponible | CTranslate2 | según autor | no disponible |

La comparación relevante es con el modelo base original: esta publicación no cambia los pesos, solo el formato y el tamaño de descarga. No se dispone de datos de benchmarks que permitan comparar calidad o velocidad con alternativas.

## Limitaciones y advertencias

- Es una conversión de formato, no un modelo nuevo: cualquier sesgo, limitación o riesgo de alucinación del modelo base BGE-M3 se hereda sin cambios.
- No se documentan los idiomas soportados en esta ficha; hay que remitirse al modelo base.
- No hay información sobre la calidad de la cuantización int8 frente a float16 en tareas de recuperación; conviene evaluarla antes de usarla en producción.
- El repositorio tiene 0 descargas y 0 likes, y el autor no es el equipo de BAAI: no hay validación comunitaria de la conversión.
- La fecha de creación indicada (2026-12-12) es futura respecto a la información habitual de Hugging Face; conviene verificar la integridad del repositorio antes de usarlo.
- Licencia MIT: permite uso comercial, pero debe conservarse el aviso de copyright correspondiente.
- No se especifican requisitos de memoria ni latencia, por lo que el dimensionamiento del despliegue debe hacerse empíricamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/bge-m3-CT2
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Paper de BGE-M3: no disponible en la información proporcionada
- Documentación de CTranslate2: no disponible en la información proporcionada
- Demos o blogs del autor: no disponibles en la información proporcionada

# yuanhau/Qwen4-35B-A3B-VortexQ

## Resumen

Qwen4-35B-A3B-VortexQ es una compresión del modelo Qwen/Qwen4-35B-A3B publicada por el usuario yuanhau en Hugging Face. Se trata de una conversión de los pesos originales en BF16 (aproximadamente 70 GB) a un formato propietario denominado `.vxq`, que reduce el peso en GPU a 7,50 GiB y añade una tabla N-gram en INT4 alojada en host de 10.376 MB. La compresión se realiza mediante la herramienta VortexQ v2 Turbo, que combina una transformación aleatoria de Hadamard por bloques de 256 (Block-256 RHT), una cuantización vectorial de 8 dimensiones con 4.096 centroides y simetría Hadamard-8 a 1,625 bits por peso, junto con un motor CUDA independiente basado en `int8 dp4a`.

El modelo base es un Qwen4-35B-A3B, es decir, un transformer con arquitectura de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones de parámetros activos por token, según la nomenclatura habitual de la familia Qwen. La relevancia de esta ficha radica en que documenta una técnica de compresión agresiva (por debajo de 2 bits por peso) aplicada a un modelo MoE de gran tamaño, lo que permitiría, en teoría, ejecutarlo en hardware de consumo con una huella de VRAM muy reducida.

No obstante, la información pública disponible es extremadamente escasa: el repositorio no incluye model card detallada, licencia, idiomas soportados, pipeline ni resultados de evaluación. La model card únicamente describe el proceso de compresión y menciona que fue construido con "Gemini 4 Neon", sin aportar especificaciones funcionales del modelo resultante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivado de Qwen4-35B-A3B); compresión VortexQ v2 Turbo con Block-256 RHT y VQ 8D |
| Parametros totales | 35.000 millones (aproximado, según nomenclatura del modelo base) |
| Parametros activos | 3.000 millones (aproximado, según nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `.vxq` a 1,625 bpw (GPU) + tabla N-gram INT4 en host (10.376 MB) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | `.vxq` (formato propietario VortexQ); requiere motor CUDA `int8 dp4a` |
| Tamano del repo | 18,9 GB |
| Huella en GPU | 7,50 GiB (pesos `.vxq`) |
| Huella en host | 10.376 MB (tabla N-gram INT4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35.000 millones de parámetros totales y 3.000 millones activos, según la convención de nombres de la familia Qwen. Sin embargo, no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO, ya que la model card del repositorio no incluye estos datos y no se ha publicado documentación adicional.

La innovación técnica de esta publicación no reside en el entrenamiento, sino en la compresión. VortexQ v2 Turbo aplica una transformación aleatoria de Hadamard por bloques de 256 (Block-256 RHT) para rotar los pesos y facilitar su cuantización, seguida de una cuantización vectorial de 8 dimensiones con 4.096 centroides y simetría Hadamard-8, alcanzando 1,625 bits por peso. El resultado se almacena en formato `.vxq` y se ejecuta mediante un motor CUDA independiente que usa instrucciones `int8 dp4a`. Además, se añade una tabla N-gram en INT4 alojada en host (10.376 MB) que presumiblemente asiste en la decodificación o en la predicción de tokens, aunque la model card no detalla su función exacta.

## Capacidades

- Generación de texto: el modelo base Qwen4-35B-A3B es un modelo de lenguaje generativo, por lo que se espera que conserve esta capacidad tras la compresión, aunque no se han publicado evaluaciones que lo confirmen.
- Razonamiento y matemáticas: no disponible (sin datos de benchmarks).
- Generación de código: no disponible (sin datos de benchmarks).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se especifican idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.
- La model card no menciona ninguna capacidad específica del modelo comprimido más allá de la propia compresión.

## Casos de uso

- Despliegue de un MoE de 35B en GPU de consumo: gracias a la huella de 7,50 GiB en GPU, el modelo podría ejecutarse en tarjetas con 8-12 GB de VRAM, como una RTX 3060 Ti o RTX 4060, siempre que se disponga del motor CUDA VortexQ y de la tabla N-gram en host. Es el caso de uso principal que sugiere la compresión.
- Investigación en compresión extrema de modelos: el formato `.vxq` a 1,625 bpw y la técnica Block-256 RHT + VQ 8D son un objeto de estudio para investigadores interesados en cuantización por debajo de 2 bits y su impacto en la calidad.
- Prototipado rápido en entornos con VRAM limitada: permite probar un modelo de 35B en estaciones de trabajo modestas sin necesidad de infraestructura multi-GPU.
- Evaluación comparativa de técnicas de cuantización: sirve como referencia para comparar VortexQ con otros métodos (GPTQ, AWQ, GGUF Q4, etc.) en términos de tamaño y fidelidad.
- Experimentación con decodificación asistida por N-gram: la tabla N-gram INT4 en host podría emplearse para estudiar técnicas de decodificación especulativa o de recuperación de contexto.
- Docencia y demostraciones: al reducir drásticamente los requisitos de hardware, facilita demostraciones en vivo de un MoE de gran tamaño en aulas o laboratorios con equipos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 7,50 GiB para los pesos `.vxq` en GPU, más overhead del motor CUDA y de activaciones (no cuantificado en la model card).
- Memoria host: 10.376 MB para la tabla N-gram INT4, además de la RAM necesaria para el sistema operativo y el motor.
- GPU recomendadas: no especificadas por el autor. Por la huella de VRAM, cabría en GPUs consumer con 8 GB o más (RTX 3060 Ti, RTX 4060 Ti, RTX 3070, RTX 4070), siempre que el motor CUDA `int8 dp4a` sea compatible. Para mayor margen, se recomiendan GPUs con 12-16 GB (RTX 4070 Ti, RTX 4080, RTX 4090).
- ¿Cabe en consumer GPU? Sí, según la huella declarada de 7,50 GiB, en GPUs con al menos 8 GB de VRAM, sujeto a la disponibilidad del motor VortexQ.
- Opciones de despliegue: el formato `.vxq` es propietario y requiere el motor CUDA `int8 dp4a` de VortexQ. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Huella GPU |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-VortexQ | 35B totales / 3B activos (aprox.) | no disponible | no disponible | `.vxq` (1,625 bpw) | 7,50 GiB + 10.376 MB host |
| Qwen4-35B-A3B (original) | 35B totales / 3B activos (aprox.) | no disponible | no disponible | BF16 (safetensors) | ~70 GB |
| Alternativas de cuantización estándar (GPTQ/AWQ 4-bit) | 35B totales / 3B activos (aprox.) | no disponible | según modelo base | safetensors | ~18-20 GB (estimado) |

No se dispone de datos de rendimiento (benchmarks) para ninguna de las alternativas en la información proporcionada, por lo que la comparación se limita a parámetros, formato y huella de memoria.

## Limitaciones y advertencias

- Información pública insuficiente: no se especifican licencia, idiomas, contexto, ni resultados de evaluación, lo que impide validar el comportamiento del modelo comprimido.
- Riesgo de degradación por compresión: la cuantización a 1,625 bpw es extremadamente agresiva y puede degradar la calidad de las respuestas respecto al modelo original en BF16; no se han publicado métricas que cuantifiquen esta pérdida.
- Formato propietario: el uso de `.vxq` requiere el motor CUDA VortexQ, lo que limita la portabilidad y la integración con herramientas estándar (vLLM, llama.cpp, Ollama, TGI).
- Dependencia de la tabla N-gram en host: la necesidad de 10.376 MB de RAM adicional en host puede ser un cuello de botella en entornos con memoria limitada.
- Sesgos y alucinaciones: no disponibles; se heredan presumiblemente los del modelo base Qwen4-35B-A3B, pero no se documentan.
- Restricciones de licencia para uso comercial: no disponible; al no especificarse licencia, no se puede garantizar su uso comercial.
- Repositorio sin actividad: 0 descargas y 0 likes en el momento de la consulta, lo que sugiere que no ha sido validado por la comunidad.
- Fecha de creación futura (2026-12-06): el repositorio tiene una fecha de creación posterior a la actual, lo que puede indicar un error de metadatos o una publicación programada; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuanhau/Qwen4-35B-A3B-VortexQ
- Modelo base (referencia): https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información disponible.

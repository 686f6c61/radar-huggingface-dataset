# TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ2.5e

## Resumen

LFM2.5-1.2B-Instruct-MLX-oQ2.5e es una cuantización mixta del modelo LFM2.5-1.2B-Instruct, publicada por el usuario TiGa-RCE en Hugging Face. El modelo base pertenece a la familia LFM (Liquid Foundation Models) de Liquid AI, aunque la model card del repositorio no incluye información sobre el modelo original, su entrenamiento ni su licencia. Esta versión concreta ha sido generada con la herramienta oQ de oMLX (versión v0.8.6rc1), que aplica cuantización de precisión mixta sobre los pesos originales.

El resultado es un checkpoint de 1.170.340.608 parámetros (aproximadamente 1,17 mil millones) almacenado en unos 0,45 GiB, con un promedio efectivo de 3.300 bits por peso. La práctica totalidad de los pesos (el 86,998%) se almacena en formato affine de 3 bits con grupo de 128, mientras que una fracción menor usa 3 bits con grupo de 64, 4 bits, 5 bits o BF16. El formato está pensado para la librería MLX de Apple, lo que lo orienta a la inferencia en hardware Apple Silicon (chips M1, M2, M3, M4 y posteriores).

La relevancia de esta ficha es doble: por un lado, ilustra una técnica de cuantización de precisión mixta que reduce drásticamente el espacio de almacenamiento de un modelo de 1,2B; por otro, sirve como ejemplo de los riesgos de los repositorios derivados, ya que el autor no documenta el modelo base, los idiomas soportados, la licencia ni los benchmarks. Cualquier uso en producción debería remitirse al repositorio original de LFM2.5-1.2B-Instruct para verificar esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LFM2.5, familia Liquid AI; arquitectura no documentada en la model card) |
| Parametros totales | 1.170.340.608 (1,17B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Cuantizacion mixta oQ: affine 3-bit grupo 128 (86,998% de los pesos), affine 3-bit grupo 64 (11,468%), affine 4-bit grupo 64 (1,434%), affine 5-bit grupo 64 (0,090%), BF16 (0,011%); promedio efectivo 3,300 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria mlx) |
| Tamano del repositorio | 0,5 GB (0,450 GiB de pesos) |
| Fecha de publicacion | 2026-12-09 |
| Herramienta de cuantizacion | oQ de oMLX v0.8.6rc1 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base LFM2.5-1.2B-Instruct, por lo que no se puede confirmar si se trata de un transformer denso, un modelo de estado recurrente, un hibrido o una mezcla de expertos. Tampoco se documentan los datos de entrenamiento, el número de tokens, la composición del dataset ni si hubo etapas de RLHF, DPO o ajuste por instrucciones. El sufijo "Instruct" del nombre sugiere que el modelo base ha pasado por un proceso de ajuste para seguir instrucciones, pero no hay detalles disponibles.

La innovación técnica documentada en este repositorio es exclusivamente la cuantización. oQ aplica una asignación de precisión no uniforme por tensor: la gran mayoría de los pesos se guarda en 3 bits con grupo de 128, mientras que un pequeño subconjunto (1,4% en 4 bits y 0,1% en 5 bits) recibe mayor precisión, presumiblemente por ser más sensible a la cuantización. El resultado es un promedio de 3,300 bits por peso que reduce el checkpoint a 0,45 GiB, frente a los aproximadamente 2,3 GB que ocuparía el mismo modelo en BF16. Esta técnica es relevante para desplegar modelos en dispositivos con memoria unificada limitada, como portátiles con Apple Silicon.

## Capacidades

- Generación de texto y seguimiento de instrucciones: el sufijo "Instruct" indica que el modelo base está ajustado para responder a instrucciones, aunque no se detallan las capacidades concretas.
- Razonamiento y código: no disponible en la información proporcionada.
- Matemáticas: no disponible en la información proporcionada.
- Visión: no disponible; el repositorio solo contiene pesos de lenguaje (1,170B parámetros lógicos en el componente "Language model").
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; la model card no declara idiomas.
- Modo thinking: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX y el tamaño de 0,45 GiB permiten ejecutar el modelo en un Mac con memoria unificada de 8 GB o más, dejando espacio para el contexto y otras aplicaciones. Es adecuado para prototipos y pruebas de concepto en local.
- Aplicaciones de escritorio con MLX: al estar cuantizado para la librería MLX, puede integrarse en aplicaciones macOS nativas que usen el framework de Apple para IA, con latencia baja al ejecutarse en la GPU integrada.
- Evaluación de técnicas de cuantización: el repositorio sirve como referencia para estudiar el impacto de la cuantización mixta de 3,3 bits/peso en un modelo de 1,2B, comparando su salida con el checkpoint original en BF16.
- Generación de texto en entornos con memoria restringida: para tareas de completado, resumen o reescritura en dispositivos con poca VRAM o memoria unificada, el tamaño reducido del checkpoint facilita el despliegue.
- Experimentación educativa: útil en cursos y talleres sobre cuantización, formatos de pesos y despliegue de modelos en hardware de consumo, dado el bajo coste de almacenamiento.
- Prototipado de asistentes conversacionales: si el modelo base conserva las capacidades de instrucción, podría usarse para construir prototipos de chat en local, siempre validando la calidad frente al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al menos 0,45 GiB solo para los pesos; con contexto y buffers de activación, se recomienda un mínimo de 2-4 GB de memoria unificada o VRAM, aunque la cifra exacta no está documentada.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el formato MLX. No se documenta soporte para GPU NVIDIA o AMD en este repositorio.
- ¿Cabe en GPU de consumo? Sí, en cualquier Mac con chip Apple Silicon y memoria unificada de 8 GB o superior; el checkpoint de 0,45 GiB es muy ligero.
- Opciones de despliegue: MLX (librería mlx y mlx-lm) es el entorno natural. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, ya que el formato es específico de MLX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-MLX-oQ2.5e (este) | 1,17B | no disponible | Mixta 3,3 bits/peso (MLX) | no disponible | Hugging Face, 0 descargas |
| LFM2.5-1.2B-Instruct (modelo base) | 1,17B (presumible) | no disponible | BF16 original | no disponible | Referencia no incluida en la información |
| Alternativas de ~1B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoría. Se recomienda consultar el repositorio del modelo base LFM2.5-1.2B-Instruct para obtener parámetros, contexto y licencia verificables.

## Limitaciones y advertencias

- La model card no declara licencia, lo que impide confirmar si el uso comercial está permitido. Es imprescindible verificar la licencia del modelo base antes de cualquier despliegue en producción.
- No se documentan los idiomas soportados; no se puede asumir un buen rendimiento en castellano sin evaluarlo.
- La cuantización a 3,3 bits/peso promedio puede degradar la calidad de las respuestas frente al modelo en BF16, especialmente en tareas de razonamiento, matemáticas y código. No se han publicado evaluaciones comparativas.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-09), lo que indica que no ha pasado por una validación comunitaria.
- El autor advierte que la versión actual se recuantizó con oMLX v0.8.6rc1 y que las copias anteriores deben descargarse de nuevo; esto sugiere posibles cambios en los pesos sin un historial de versiones detallado.
- El formato es específico de MLX; no es portable directamente a otros runtimes sin conversión.
- Riesgo de alucinación y sesgos: no documentados en la información disponible, pero aplicables a cualquier modelo de lenguaje de este tamaño.
- No hay información sobre la longitud de contexto, lo que limita la planificación de aplicaciones que requieran ventanas largas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-MLX-oQ2.5e
- Herramienta oQ de oMLX: https://github.com/jundot/omlx
- Modelo base LFM2.5-1.2B-Instruct: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada

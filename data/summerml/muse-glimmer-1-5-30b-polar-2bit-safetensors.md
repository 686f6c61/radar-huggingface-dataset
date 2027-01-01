# SummerML/Muse-Glimmer-1.5-30B-Polar-2bit-Safetensors

## Resumen

Muse-Glimmer-1.5-30B-Polar-2bit-Safetensors es una conversión experimental de pesos del modelo base Muse-Glimmer-1.5-30B de Meta, publicada por SummerML bajo licencia Apache 2.0. No se trata de un modelo entrenado desde cero, sino de una cuantización a 2 bits del checkpoint original mediante un códec polar propio (`MusePolar2V1`) que comprime 29.774.090.240 parámetros en un único fichero `polar2.safetensors` de 7.448.984.176 bytes (2,001297 bits por parámetro original, incluyendo sobrecarga).

Su relevancia es logística más que de rendimiento: reduce el checkpoint a unos 7,5 GB de descarga, lo que facilita almacenar y transportar un modelo de 30B. Sin embargo, los propios autores advierten de que la cifra de 2 bits describe únicamente el almacenamiento: la inferencia densa requiere expandir los pesos a un fichero de unos 59,55 GB, además de la memoria de ejecución. El repositorio incluye el decodificador de referencia en C, las tablas de reconstrucción, la configuración y el tokenizador.

La versión es experimental y de uso diagnósticos, con resultados de generación muy limitados en las pruebas publicadas. No cuenta con descargas ni valoraciones en el momento de esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base Muse-Glimmer-1.5-30B; el repositorio almacena pesos cuantizados con un códec polar de 2 bits y no detalla la arquitectura interna. El entorno de prueba usa 52 capas de texto |
| Parametros totales | 29.774.090.240 parámetros codificados más 2.536.448 parámetros en BF16 sin codificar |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | Códec polar propietario (`MusePolar2V1`) a 2,001297 bits por parámetro original; reconstrucción a BF16 tras expansión a FP64 y FP32 |
| Idiomas soportados | No disponible (la model card solo prueba japonés e inglés en una prueba diagnóstica) |
| Licencia | Apache 2.0 (con Muse Glimmer Usage Policy adicional) |
| Formato de pesos | Safetensors empaquetado (`polar2.safetensors`, 7.448.984.176 bytes) más safetensors denso tras expansión (`model.safetensors`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el entrenamiento del modelo base: la configuración, el tokenizador, la plantilla, el procesador y los ajustes de generación se copian sin cambios de la revisión original de Meta (`meta-models/Muse-Glimmer-1.5-30B`, commit `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`). Solo se puede afirmar que el entorno de inferencia del autor usa 52 capas de texto y que el modelo tiene 30B parámetros.

La innovación técnica del repositorio es el códec `MusePolar2V1`. El manifiesto de metadatos guarda el orden de tensores original, las formas y los indicadores de codificación. Cinco tensores de carga útil usan almacenamiento U8: `raw` conserva 2.536.448 valores sin codificar de tensores con menos de dos dimensiones en BF16; `packets` almacena 1.817.266 bloques de 16.384 valores en 4.096 bytes cada uno, sin bloques de escape, seguidos de una cola uniforme de 1.024 bytes para 4.096 valores (los últimos ocho valores de la cola decodifican a cero); y `masks`, `frequencies` y `steps` contienen las tablas del decodificador. El decodificador de referencia reconstruye en FP64, convierte a FP32 y redondea a BF16 con redondeo al más cercano y empate al par. El error cuadrático medio normalizado medido por el codificador sobre los pesos codificados antes del redondeo final a BF16 es 0,0684908; esta métrica solo mide la reconstrucción de los pesos. No se indica que haya habido RLHF, DPO ni entrenamiento adicional.

## Capacidades

- Generación de texto autoregresiva mediante la clase nativa `MuseGlimmerForConditionalGeneration`, distinta de los cargadores estándar de Transformers.
- El processor incluido se copia del modelo base, por lo que se infiere soporte de modalidad condicional de texto, aunque la model card no lo documenta de forma explícita.
- Lectura parcial de tensores en CPU: `PackedModel.load` con rangos de offsets y `chunks` para acotar el uso de memoria.
- Verificación de integridad del checkpoint completo con SHA-256 (hash `100ac5c748f94473f888e8b0169edb4998cedb5d0ef3f067f898e58fa0a11a53`).
- Conversión de paquetes a safetensors denso mediante `unpack.py`, en flujo con 1.436 tensores.
- Comprensión multilingüe básica en la prueba diagnóstica: reconoce el japonés y el inglés en preguntas sobre la capital de Japón, aunque con repetición inmediata.
- No disponible: tool calling, modo de razonamiento con etiquetas think, visión, audio, capacidades de agente o soporte de contexto largo certificado; nada de esto se menciona en la información proporcionada.

## Casos de uso

- Archivo y distribución de un checkpoint de 30B: el paquete de 7,5 GB permite guardar el modelo en medios con poco espacio y reconstruirlo bajo demanda con el decodificador incluido, sin necesitar tool calling ni servicios externos durante la descarga.
- Empaquetado para entornos con ancho de banda restringido: transferir 7,5 GB en lugar de 59,55 GB reduce el coste de transmisión, y la verificación SHA-256 del checkpoint completo da integridad de extremo a extremo.
- Investigación sobre compresión de modelos: los 2,001297 bits por parámetro y el error cuadrático normalizado de 0,0684908 ofrecen un punto de referencia medido para comparar códecs polares frente a cuantizaciones habituales de 2 bits.
- Validación de pipelines de instrumentación y decodificación: un entorno con un único host Linux little-endian, Python 3.11 y GCC puede compilar `libpolar2.so` y comprobar que 64 de 64 tokens coinciden al reproducir el caché KV, una prueba de consistencia de la implementación.
- Extracción de tensores concretos para análisis de pesos: leer un rango de ocho elementos en CPU con `PackedModel.load` evita cargar los 30B en memoria mientras se estudia una capa o una matriz de atención.
- Documentación técnica de puentes entre formatos: el manifiesto `MusePolar2V1` y las tablas de decodificación sirven para escribir cargadores alternativos o validar herramientas de conversión de safetensors.
- Aviso: la generación real con este repositorio es de calidad no concluyente (repeticiones en 16 tokens), por lo que no es adecuado para atención al cliente, generación de código en producción ni razonamiento matemático.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única referencia de calidad es una prueba diagnóstica con dos prompts de 16 tokens:

| Prompt | Continuación generada (16 tokens) |
|---|---|
| 日本の首都は | 東京です。東京は日本の首都です。東京は日本の首都です。東京 |
| The capital of Japan is | Tokyo. The capital of Japan is Tokyo. The capital of Japan is Tokyo. |

Ambos aciertan la respuesta y a continuación se repiten; el límite de 16 tokens impide obtener una respuesta final en chat, en japonés o en inglés, y el autor califica el resultado de no concluyente.

Datos medidos por el autor en un arnés de inferencia personalizado sobre una NVIDIA T4, con las 52 capas de texto y cuatro secuencias simultáneas:

| Métrica | Valor |
|---|---|
| Tiempo mediano por paso de decodificación | 1,883 s |
| Throughput agregado (sin prefill) | 2,12 tokens/s |
| Coincidencia de tokens con reproducción del caché KV | 64 de 64 |
| Error cuadrático normalizado de los pesos codificados | 0,0684908 |

Estas cifras corresponden al arnés personalizado, no al proceso de desempaquetado en CPU incluido en el repositorio.

## Requisitos de hardware

- Descarga: 7,5 GB de espacio en disco para el paquete comprimido y compilación de `libpolar2.so` con GCC.
- Inferencia densa: se necesitan al menos 60 GB adicionales de disco para el fichero expandido; los pesos densos ocupan unos 59,55 GB en BF16 más la memoria del runtime.
- Memoria de inferencia: no se especifica VRAM; con 59,55 GB de pesos en BF16, cualquier GPU con 80 GB (A100, H100) resulta la opción natural, aunque no está confirmado por el autor ni probado con vLLM o TGI.
- GPU consumer: no cabe de forma cómoda en tarjetas de 24 GB (RTX 4090) sin cuantización adicional del modelo expandido; la planificación de memoria del arnés no se documenta. No hay datos sobre cuantizaciones GGUF, llama.cpp ni Ollama.
- Prueba publicada: NVIDIA T4, 2,12 tokens/s agregados y 1,883 s por paso con cuatro secuencias.
- Procedimiento de despliegue: host Linux little-endian, Python 3.11 o superior, GCC; compilar con `gcc -O3 -std=c11 -fopenmp -fPIC -shared decode_all.c -o libpolar2.so -lm`; instalar `huggingface_hub`, `numpy`, `ml_dtypes` y `safetensors`; expandir con `OMP_NUM_THREADS=4 python unpack.py polar2.safetensors model.safetensors --decoder ./libpolar2.so`, que se niega a sobrescribir una salida existente y exige borrar salidas incompletas antes de reintentar; cargar después con una versión de Transformers compatible con Muse Glimmer.
- Latencia: la decodificación en CPU con el decodificador de referencia no tiene tiempos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SummerML/Muse-Glimmer-1.5-30B-Polar-2bit-Safetensors | 29.774.090.240 codificados a 2,001297 bits/parámetro | No disponible | Prueba diagnóstica con repeticiones; 2,12 tokens/s en T4 | Apache 2.0 | Repositorio recién publicado, 0 descargas y 0 likes |
| meta-models/Muse-Glimmer-1.5-30B | 30B | No disponible | No disponible | No disponible en la información proporcionada | Modelo base enlazado en el README |
| Otras cuantizaciones de 2 bits | No disponible | No disponible | No disponible | No disponible | No disponible |

No se identifican alternativas comparables con datos suficientes en la información proporcionada.

## Limitaciones y advertencias

- Los cargadores estándar de Transformers no leen `polar2.safetensors`: hay que expandirlo primero y usar la clase nativa del modelo.
- La expansión a denso exige al menos 60 GB de disco y alrededor de 59,55 GB de pesos en BF16; la cifra de 2 bits es solo de almacenamiento.
- El códec es experimental y la expansión conserva el error de cuantización; el autor reporta 0,0684908 de error cuadrático normalizado, aunque no valida el impacto en la calidad lingüística.
- La prueba diagnóstica muestra repetición inmediata y no produce respuesta final en 16 tokens; la conclusión del autor es que la prueba es no concluyente y no establece calidad general.
- La fuente de los códigos C y Python es del tercero, no auditada: el autor pide revisarlos antes de ejecutarlos; además, conviene fijar la revisión con el hash.
- La verificación SHA-256 recorre el checkpoint completo incluso en lecturas parciales, lo que penaliza el acceso aleatorio a un único tensor.
- El fichero no se puede cargar si hay una salida previa en disco; el script se niega a sobrescribir y una expansión parcial puede dejar basura si no se limpia.
- Riesgo de sesgos, alucinación e idiomas no documentados: la model card no informa nada sobre sesgos ni sobre cobertura lingüística.
- Licencia Apache 2.0, pero sujeta a la Muse Glimmer Usage Policy adjunta; el uso comercial debe revisar sus términos y el cumplimiento de la licencia del modelo base.
- Al no haber benchmarks ni datos de entrenamiento, no se recomienda usar el modelo en producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/SummerML/Muse-Glimmer-1.5-30B-Polar-2bit-Safetensors
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Licencia Apache 2.0: https://huggingface.co/SummerML/Muse-Glimmer-1.5-30B-Polar-2bit-Safetensors/blob/main/LICENSE
- Politica de uso de Muse Glimmer: https://huggingface.co/SummerML/Muse-Glimmer-1.5-30B-Polar-2bit-Safetensors/blob/main/USAGE_POLICY.md

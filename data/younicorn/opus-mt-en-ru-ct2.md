# Younicorn/opus-mt-en-ru-CT2

## Resumen

`opus-mt-en-ru-CT2` es una conversión a CTranslate2 del modelo de traducción automática `Helsinki-NLP/opus-mt-en-ru`, publicada por el usuario Younicorn. Resuelve la traducción de inglés a ruso con un modelo compacto y optimizado para inferencia, ofreciendo dos carpetas de pesos con cuantización distinta (float16 e int8_float16) sobre el mismo modelo base.

Es relevante porque el formato CTranslate2 permite ejecutar el modelo en CPU y GPU con tipos de cómputo seleccionables en carga, reduciendo el peso en disco a 160 MB (float16) o 84 MB (int8_float16) y el consumo de memoria del proceso a 473 MB y 377 MB respectivamente. El modelo base pertenece a la familia OPUS-MT de Helsinki-NLP, orientada a traducción neuronal multilingüe.

La ficha se centra en los datos disponibles del repositorio; no se han publicado detalles adicionales sobre entrenamiento ni benchmarks más allá de la métrica chrF en fleurs-en-ru incluida en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (OPUS-MT, Helsinki-NLP) |
| Parametros totales | no disponible |
| Parametros activos | no es MoE |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs); int8 para la carpeta int8_float16 |
| Idiomas soportados | ingles (en), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos de `Helsinki-NLP/opus-mt-en-ru` al formato de CTranslate2. La arquitectura corresponde a la familia OPUS-MT: un transformer encoder-decoder de traducción automática neuronal entrenado por Helsinki-NLP para el par inglés-ruso. No se han publicado en la información disponible detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO.

La innovación práctica del repositorio reside en la distribución: se ofrecen dos carpetas con precisión almacenada y tipos de cómputo alternativos seleccionables en el momento de la carga. La carpeta `float16/` puede cargarse con tipos float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este último para CPUs Intel); la carpeta `int8_float16/` ocupa la mitad del espacio y solo carga tipos int8.

## Capacidades

- Traducción de inglés a ruso en formato texto.
- Ejecución en CUDA y CPU mediante CTranslate2.
- Selección del tipo de cómputo en el momento de la carga sin recolocar pesos manualmente.
- Cuantización int8 e int8_float16 para despliegue con menor huella de memoria.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni visión.
- Cobertura lingüística limitada a inglés y ruso.

## Casos de uso

- Traducción de contenido editorial de inglés a ruso en pipelines de publicación: el modelo admite inferencia en CPU o GPU con CTranslate2 y procesa aproximadamente 214,5 frases/s en GPU con float16, adecuado para volumen medio.
- Localización de documentación técnica: el tamaño reducido (84-160 MB) permite incluirlo en contenedores ligeros sin GPU dedicada.
- Traducción de mensajes en aplicaciones de soporte en tiempo real: la reducida huella de memoria del proceso (377-473 MB) facilita el despliegue junto a otros servicios en la misma máquina.
- Procesamiento por lotes de corpus en investigación: la elección de tipo int8 permite aumentar el paralelismo o reducir costes de infraestructura.
- Microservicio de traducción en entornos con CPU: el formato CTranslate2 soporta tipos int8_float32 e int16 sobre Intel, útil cuando no hay GPU disponible.
- Traducción de titulares y metadatos en agregadores de noticias: la baja latencia relativa y el tamaño del modelo favorecen despliegues escalados horizontalmente.

## Benchmarks y rendimiento

Valores medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, con carga ligera (un batch mayor consume más memoria):

| Carpeta | Tamano | Plataformas | Calidad (fleurs-en-ru, chrF) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `float16/` | 160 MB | CUDA, CPU | 54,45 | 214,5 frases/s (GPU) | 473 MB |
| `int8_float16/` | 84 MB | CUDA, CPU | 53,90 | 162,9 frases/s (GPU) | 377 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/ memoria del proceso: 473 MB con la carpeta float16 y 377 MB con int8_float16 en carga ligera, según la medición del autor en RTX 4070 Ti.
- GPU recomendadas: no hay lista oficial; el autor midió con una RTX 4070 Ti (12 GB) y el repositorio indica ejecución en CUDA y CPU.
- Cabe en cualquier GPU consumer actual: el proceso rounda los 0,4-0,5 GB de memoria en carga ligera.
- Opciones de despliegue: CTranslate2 sobre CUDA o CPU; el tipo int16 está dirigido a CPUs Intel.
- Latencia y throughput: 214,5 frases/s (float16) y 162,9 frases/s (int8_float16) en GPU en la medición del autor; no hay datos de latencia ni throughput en CPU.

## Comparativa con modelos similares

| Modelo | Formato | Tamano aproximado | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| Younicorn/opus-mt-en-ru-CT2 | CTranslate2 | 160 MB (float16) / 84 MB (int8_float16) | en, ru | Apache 2.0 | Conversiones cuantizadas del modelo base; mediciones chrF publicadas |
| Helsinki-NLP/opus-mt-en-ru | safetensors/PyTorch (repositorio base) | no disponible | en, ru | Apache 2.0 | Modelo base original; sin cuantización CTranslate2 |
| Otros modelos en,ru (familia OPUS-MT o M2M) | no disponible | no disponible | según modelo | no disponible | No hay datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información del repositorio.
- Riesgo de alucinación en traducción neuronal: el modelo puede generar traducciones aceptables en chrF (54,45) con errores semánticos en frases largas o técnicas; la métrica disponible se limita a fleurs-en-ru.
- Cobertura limitada a inglés y ruso; no soporta otras lenguas.
- No se documenta la longitud de contexto ni límites de secuencia.
- La carpeta int8_float16 solo admite tipos int8, lo que restringe las opciones de cómputo frente a la carpeta float16.
- Licencia Apache 2.0: permite uso comercial con atribución; revisar el aviso de licencia del modelo base Helsinki-NLP/opus-mt-en-ru.
- 0 descargas y 0 likes en el momento de la creación de la ficha: repositorio sin validación comunitaria.
- Las mediciones de calidad y velocidad provienen de una única configuración del autor (RTX 4070 Ti, carga ligera); extrapolar a otros lotes o hardware requiere verificación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/opus-mt-en-ru-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-en-ru

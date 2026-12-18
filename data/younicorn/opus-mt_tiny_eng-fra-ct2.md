# Younicorn/opus-mt_tiny_eng-fra-CT2

## Resumen

`opus-mt_tiny_eng-fra-CT2` es una conversión a CTranslate2 del modelo de traducción automática neuronal `Helsinki-NLP/opus-mt_tiny_eng-fra`, publicado por el usuario Younicorn. Se trata de un modelo Marian (transformer encoder-decoder) de tamaño "tiny" especializado en traducción de inglés a francés, empaquetado en dos carpetas con precisión float16 e int8_float16 para su uso con el motor de inferencia CTranslate2.

El modelo resuelve la necesidad de traducción en y hacia entornos de producción con requisitos de latencia y memoria muy bajos: el repositorio ocupa 0,1 GB y las carpetas pesan entre 21 MB y 38 MB. Es relevante porque demuestra un flujo de cuantización reproducible (int8) que mantiene la calidad de traducción (61,02 chrF frente a 61,09 chrF en float16) con la mitad del tamaño de descarga, lo que facilita el despliegue en CPU o GPU de gama media.

No se trata de un modelo de propósito general: es un traductor unidireccional inglés-francés, sin capacidades de razonamiento, código ni tool calling, orientado a pipelines de traducción de alto volumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Marian (transformer encoder-decoder) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 |
| Idiomas soportados | en, fr |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo base es `Helsinki-NLP/opus-mt_tiny_eng-fra`, un modelo Marian de la familia OPUS-MT entrenado por el grupo Language Technology de la Universidad de Helsinki dentro del proyecto OPUS. La arquitectura es un transformer encoder-decoder estándar con configuración "tiny", pensada para minimizar el coste computacional en tareas de traducción.

La conversión a CTranslate2 no implica reentrenamiento: se almacenan dos variantes de pesos (float16 e int8_float16) y el tipo de cómputo se selecciona en tiempo de carga. La carpeta `float16/` puede cargarse como cualquiera de los tipos soportados (float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16), mientras que `int8_float16/` ocupa la mitad y se carga con los tipos int8. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Traducción automática unidireccional de inglés a francés.
- Inferencia optimizada mediante CTranslate2 con selección de precisión en tiempo de carga.
- Ejecución tanto en CPU como en GPU (CUDA).
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.
- Capacidad multilingüe limitada exclusivamente al par en-fr.

## Casos de uso

- Traducción de documentación técnica en pipelines de CI/CD: el modelo puede traducir ficheros Markdown o cadenas de recursos de forma automática en cada commit, con 177-183 frases por segundo en GPU, lo que permite procesar lotes grandes sin cuello de botella.
- Localización de interfaces de usuario: integrado en un servicio HTTP con CTranslate2, traduce cadenas cortas en tiempo real con un consumo de memoria de 281-345 MB, adecuado para contenedores pequeños.
- Traducción de correos y mensajes de soporte: al ser un modelo ligero y rápido, puede desplegarse en una CPU para traducir conversaciones de atención al cliente sin necesidad de GPU.
- Procesamiento por lotes de corpus: con 183 frases por segundo en una RTX 4070 Ti, puede traducir millones de frases al día en tareas de investigación o análisis de datos.
- Traducción embebida en aplicaciones de escritorio: los 21 MB de la variante int8 permiten distribuir el modelo dentro de una aplicación sin dependencias de red.
- Generación de subtítulos o transcripciones traducidas: combinado con un ASR, puede traducir segmentos de audio en tiempo casi real gracias a su baja latencia.
- Prototipado de sistemas de traducción sin GPU: la variante int8 corre en CPU con un footprint reducido, útil para entornos de desarrollo y pruebas.

## Benchmarks y rendimiento

| Variante | Tamano | Calidad (WMT en-fr, chrF) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| `float16/` | 38 MB | 61,09 | 183,4 frases/s | 281 MB |
| `int8_float16/` | 21 MB | 61,02 | 177,4 frases/s | 345 MB |

Mediciones realizadas en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, con carga ligera. Un lote mayor incrementa el consumo de memoria. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 281 MB (float16) y 345 MB (int8_float16) en carga ligera; aumenta con el tamaño de lote.
- GPU recomendadas: cualquier GPU con CUDA; el autor midió en una RTX 4070 Ti (12 GB), pero el modelo cabe en GPU consumer de gama baja.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, y también en CPU.
- Opciones de despliegue: CTranslate2 (librería nativa), con soporte de CPU y CUDA. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 183,4 frases/s (float16) y 177,4 frases/s (int8_float16) en GPU; no se proporcionan datos de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/opus-mt_tiny_eng-fra-CT2` | no disponible | no disponible | 61,09 chrF (WMT en-fr, float16) | apache-2.0 | Hugging Face |
| `Helsinki-NLP/opus-mt_tiny_eng-fra` | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |
| `Helsinki-NLP/opus-mt-en-fr` | no disponible | no disponible | no disponible | apache-2.0 | Hugging Face |

La comparativa se limita al modelo base y a la variante estándar en-fr de OPUS-MT, ya que no se dispone de datos de benchmarks de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo unidireccional: solo traduce de inglés a francés, no al revés.
- Sin datos sobre sesgos; al ser un modelo de traducción, puede heredar sesgos del corpus OPUS.
- Riesgo de alucinación en traducción: como cualquier NMT, puede generar traducciones plausibles pero incorrectas en frases ambiguas o dominios especializados.
- Longitud de contexto no documentada; probablemente limitada a frases o párrafos cortos, no apta para documentos largos sin segmentación.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base.
- El modelo es de tamaño "tiny", por lo que su calidad en dominios técnicos o con terminología especializada será inferior a modelos más grandes.
- No se proporcionan datos de rendimiento en CPU ni de latencia en producción.
- El repositorio tiene muy pocas descargas (73) y ningún like, lo que indica poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/opus-mt_tiny_eng-fra-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt_tiny_eng-fra
- CTranslate2: https://github.com/OpenNMT/CTranslate2
- Proyecto OPUS-MT: https://github.com/Helsinki-NLP/OPUS-MT-train

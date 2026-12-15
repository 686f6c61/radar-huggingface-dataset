# Younicorn/opus-mt-fr-en-CT2

## Resumen

`Younicorn/opus-mt-fr-en-CT2` es una conversión a CTranslate2 del modelo de traducción automática `Helsinki-NLP/opus-mt-fr-en`, publicado por el usuario Younicorn bajo licencia Apache 2.0. El repositorio no contiene pesos en formato original de Hugging Face, sino dos carpetas con modelos precompilados para el motor CTranslate2: `float16/` (154 MB) e `int8_float16/` (80 MB), que permiten elegir el tipo de cómputo en el momento de la carga.

El modelo resuelve la tarea de traducción neuronal francés-inglés. Al estar basado en la familia OPUS-MT de Helsinki-NLP, hereda su arquitectura transformer encoder-decoder orientada a traducción, aunque la model card no detalla parámetros, longitud de contexto ni datos de entrenamiento. Su relevancia práctica reside en el formato: al estar convertido a CTranslate2, se puede desplegar con el servidor de inferencia de CTranslate2 o con herramientas compatibles como Argos Translate, con requisitos de memoria muy bajos (569 MB en `float16` y 729 MB en `int8_float16` según mediciones del autor).

El autor reporta métricas de calidad en el conjunto WMT francés-inglés con chrF de 60,09 para `float16/` y 59,99 para `int8_float16/`, y velocidades de 93,1 y 85,6 frases por segundo respectivamente en una NVIDIA RTX 4070 Ti. El repositorio tiene un tamaño total de 0,2 GB y apenas 29 descargas, lo que indica un uso muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (familia OPUS-MT de Helsinki-NLP; detalles concretos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPUs) |
| Idiomas soportados | frances a ingles (fr-en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. El modelo es una conversión a CTranslate2 de `Helsinki-NLP/opus-mt-fr-en`, un modelo de traducción automática de la familia OPUS-MT desarrollada por el grupo Language Technology de la Universidad de Helsinki. La información pública de OPUS-MT indica que se trata de modelos transformer encoder-decoder entrenados sobre corpus paralelos de OPUS, pero el repositorio analizado no aporta el número de tokens, la composición del dataset ni si hubo fases de ajuste fino con RLHF o DPO.

La innovación técnica del repositorio es exclusivamente de despliegue: el autor almacena dos versiones del modelo convertido a CTranslate2 y permite seleccionar el tipo de cuantización en el momento de la carga. La carpeta `float16/` puede cargarse como `float16`, `bfloat16`, `int8_float16`, `int8_bfloat16`, `int8_float32`, `int8`, `float32` o `int16` (este último para CPU Intel); la carpeta `int8_float16/` ocupa la mitad y se carga con los tipos int8. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Traducción automática de francés a inglés, tarea única del modelo.
- Inferencia en GPU CUDA y en CPU, según la carpeta y el tipo de cuantización seleccionado.
- Procesamiento por lotes, con consumo de memoria creciente según el tamaño del lote.
- No dispone de generación de texto libre, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas a la pareja fr-en.
- No se documenta modo de pensamiento ni capacidades de audio.

## Casos de uso

- Traducción de documentación técnica de francés a inglés en pipelines de localización: el modelo puede procesar lotes de frases con CTranslate2 a velocidades superiores a 85 frases por segundo en GPU, integrándose en un flujo de conversión de ficheros Markdown o HTML.
- Traducción en tiempo real de contenido web o foros: al requerir menos de 1 GB de memoria en inferencia, cabe en servidores modestos o incluso en máquinas sin GPU mediante CPU con cuantización int8.
- Preprocesado de corpus para investigación en PLN: el modelo permite traducir grandes volúmenes de texto francés a inglés para construir datasets o alinear corpus paralelos.
- Atención al cliente bilingüe en mercados francófonos: se puede usar como componente de traducción dentro de un sistema mayor que gestione conversaciones, traduciendo los mensajes del usuario antes de pasarlos a un LLM en inglés.
- Traducción de reseñas y opiniones de usuarios: el modelo puede procesar lotes de textos cortos para análisis de sentimiento o minería de opiniones en inglés.
- Despliegue en dispositivos con recursos limitados: la versión `int8_float16/` de 80 MB permite ejecutar traducción en entornos con poca memoria, como contenedores pequeños o Raspberry Pi con CTranslate2 en CPU.
- Traducción de subtítulos o transcripciones: con velocidades de decenas de frases por segundo, es adecuado para traducir transcripciones de audio en francés a inglés en procesos por lotes.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA, con carga ligera:

| Carpeta | Tamano | Calidad (WMT fr-en, chrF) | Velocidad (GPU) | Memoria |
|---|---|---|---|---|
| `float16/` | 154 MB | 60,09 | 93,1 frases/s | 569 MB |
| `int8_float16/` | 80 MB | 59,99 | 85,6 frases/s | 729 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 569 MB en `float16/` y 729 MB en `int8_float16/` con carga ligera, según mediciones del autor en RTX 4070 Ti; lotes mayores incrementan el consumo.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA y al menos 1 GB de VRAM libre; el autor midió en una RTX 4070 Ti de 12 GB.
- Cabe en GPU de consumo: sí, en cualquier GPU NVIDIA moderna (RTX 3060, RTX 4060, RTX 4070, etc.) e incluso en GPUs integradas con soporte CUDA.
- Opciones de despliegue: CTranslate2 (librería nativa), servidor de CTranslate2, Argos Translate y herramientas compatibles con el formato CTranslate2; también ejecutable en CPU.
- Latencia y throughput estimados: 93,1 frases/s en `float16/` y 85,6 frases/s en `int8_float16/` en GPU RTX 4070 Ti; no se reportan cifras para CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (WMT fr-en, chrF) | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/opus-mt-fr-en-CT2 (`float16/`) | no disponible | no disponible | 60,09 | Apache 2.0 | CTranslate2 |
| Younicorn/opus-mt-fr-en-CT2 (`int8_float16/`) | no disponible | no disponible | 59,99 | Apache 2.0 | CTranslate2 |
| Helsinki-NLP/opus-mt-fr-en | no disponible | no disponible | no disponible en la informacion proporcionada | Apache 2.0 (según el modelo base) | PyTorch / safetensors |
| Otros modelos OPUS-MT fr-en de la misma familia | no disponible | no disponible | no disponible | Apache 2.0 | no disponible |

La comparativa se limita al modelo base y a sus variantes de cuantización, ya que la información proporcionada no incluye datos de modelos alternativos como NLLB, M2M-100 o modelos comerciales de traducción.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de OPUS-MT puede heredar sesgos de los corpus paralelos de OPUS.
- Riesgo de alucinación: en traducción automática el riesgo se manifiesta como omisiones, inserciones o traducciones incorrectas, especialmente en textos especializados o fuera de dominio.
- Limitaciones de contexto: no se documenta la longitud máxima de secuencia; textos largos pueden requerir segmentación previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar las condiciones del modelo base Helsinki-NLP/opus-mt-fr-en.
- Caveat para producción: el repositorio tiene muy pocas descargas (29) y ningún like, lo que reduce la validación comunitaria; se recomienda verificar la calidad en el dominio concreto antes de desplegar.
- Solo traduce de francés a inglés; no soporta la dirección inversa ni otros idiomas.
- Las métricas de memoria y velocidad provienen de una única medición del autor en una RTX 4070 Ti y pueden variar en otro hardware.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/opus-mt-fr-en-CT2
- Modelo base: https://huggingface.co/Helsinki-NLP/opus-mt-fr-en
- Organización Helsinki-NLP: https://huggingface.co/Helsinki-NLP
- CTranslate2 (documentación del motor): https://github.com/OpenNMT/CTranslate2

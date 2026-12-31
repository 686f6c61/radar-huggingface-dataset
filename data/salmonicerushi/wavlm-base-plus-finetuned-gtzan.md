# salmonicerushi/wavlm-base-plus-finetuned-gtzan

## Resumen
`salmonicerushi/wavlm-base-plus-finetuned-gtzan` es un modelo de clasificación de audio publicado en Hugging Face por el usuario salmonicerushi el 31 de diciembre de 2026. Por su nombre y su origen, se trata de un ajuste fino (fine-tuning) del checkpoint base `WavLM-base-plus` de Microsoft sobre el conjunto de datos GTZAN, el corpus de referencia para clasificación de géneros musicales con 10 clases (blues, classical, country, disco, hip-hop, jazz, metal, pop, reggae y rock).

WavLM es un modelo de representación del habla basado en arquitectura Transformer con preentrenamiento enmascarado y modelado de predicción de habla, pensado originalmente para tareas de voz (diarización, verificación de hablante, reconocimiento de habla). Su reutilización aquí para clasificación de música es una práctica común: los embeddings de audio de WavLM capturan información espectral y temporal útil más allá del habla. El modelo está pensado para uso experimental o de investigación y no cuenta con documentación ni métricas publicadas en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (WavLM-base-plus, ajustado para clasificación de audio) |
| Parametros totales | no disponible (la variante base-plus de WavLM ronda los ~94M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la variante WavLM-base-plus admite ventanas de audio de hasta 10 s en su configuracion estandar; no confirmado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo procesa audio, no texto) |
| Licencia | no disponible |
| Formato de pesos | no disponible (por defecto en Hugging Face, probablemente safetensors o PyTorch binario; no confirmado) |

## Arquitectura y entrenamiento
El modelo se basa en WavLM-base-plus, un Transformer de tipo encoder preentrenado por Microsoft sobre grandes volúmenes de audio de habla con dos objetivos: enmascaramiento de características y predicción de habla (denoising de habla). A diferencia de wav2vec 2.0, WavLM introduce atención con sesgo relativo condicionado por contenido, lo que mejora el modelado de mezclas de hablantes. La variante base-plus añade capas adicionales convolucionales de extracción de características respecto a WavLM-base.

Sobre ese checkpoint, el autor ha realizado un ajuste fino supervisado con la cabeza de clasificación de 10 clases de género musical sobre GTZAN. No se dispone en la información proporcionada de detalles sobre hiperparámetros, número de épocas, técnicas de aumento de datos, ni si se empleó RLHF u otras fases de alineación (en clasificación de audio esto no aplica habitualmente). Tampoco se ha publicado información sobre la composición exacta del conjunto de entrenamiento ni sobre protocolos de evaluación.

## Capacidades
- Clasificación de audio en 10 géneros musicales (según las clases estándar de GTZAN).
- Extracción de representaciones de audio a partir de la salida del encoder WavLM.
- Procesamiento de fragmentos cortos de audio (típicamente ventanas de 3 a 10 segundos, no confirmado).
- No dispone de capacidad de generación de texto, razonamiento lingüístico ni diálogo.
- No soporta tool calling, function calling ni comportamiento de agente.
- No es multilingüe en el sentido textual; procesa señal de audio independientemente del idioma del habla que contenga.
- No se le conocen capacidades de visión, audio a texto (ASR) ni traducción directa en este ajuste.

## Casos de uso
- **Clasificación de géneros musicales en catálogos**: el modelo puede etiquetar automáticamente pistas de una biblioteca musical con uno de los 10 géneros de GTZAN, acelerando la organización de catálogos en plataformas de streaming o archivos personales.
- **Prototipado de investigación en MIR**: como punto de partida para experimentos de Music Information Retrieval, el checkpoint sirve para evaluar cómo los embeddings de WavLM se transfieren a tareas musicales y comparar con modelos como MERT o Music2Vec.
- **Sistemas de recomendación musical**: usar la etiqueta de género predicha como característica adicional en un recomendador basado en contenido, combinada con otras señales de audio o metadatos.
- **Moderación y catalogación de contenido subido**: en una plataforma donde los usuarios suben audio, esta etiqueta puede servir como clasificación preliminar de tipo de contenido musical (útil para genera descriptores automáticos o filtrar).
- **Demos y tutoriales didácticos**: por su base en un modelo conocido (WavLM) y un dataset de referencia (GTZAN), es útil para enseñar pipelines de audio con Hugging Face `transformers`/`torchaudio`.
- **Investigación en transferencia desde habla a música**: permite estudiar hasta qué punto los modelos preentrenados con voz mantienen información útil para clasificación musical, un tema de interés en MIR.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- Modelo de tamaño ~94M de parámetros (estimación basada en WavLM-base-plus; no confirmado). En inferencia, con cuantización no disponible, puede caber en GPU de consumo como RTX 3060, RTX 4070 o RTX 4090 en fp32 o fp16.
- Ejecutable en CPU para lotes pequeños, aunque con mayor latencia.
- Ocupa aproximadamente 380 MB en fp32 y ~190 MB en fp16 (cifras orientativas basadas en el tamaño estimado; no confirmadas).
- Opciones de despliegue: inferencia con `transformers` y `torchaudio` (no se han publicado scripts específicos ni soporte confirmado en vLLM, llama.cpp, Ollama o TGI, que no son opciones habituales para modelos de audio como este).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de una comparativa detallada en la información proporcionada. Alternativas cualitativas dentro de la clasificación musical con audio incluyen:

| Modelo | Categoria | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|
| salmonicerushi/wavlm-base-plus-finetuned-gtzan | Clasificación de género musical sobre WavLM | No disponible | No disponible | Hugging Face |
| MERT (m-a-p/MERT-v1-95M) | Auto-encoder de audio musical (MMT) | ~95M parámetros, ventanas ~5 s | CC-BY-NC 4.0 / MIT en distintas variantes | Hugging Face |
| Wav2Vec2-based genre classifiers (múltiples) | Clasificación sobre GTZAN con wav2vec2 | ~95M | Variable por autor | Hugging Face |
| Music2Vec | Embeddings de música basados en transformer | ~95M | Variable | GitHub / HF |

Nota: los datos concretos de la comparativa no están confirmados en la información solicitada; se ofrecen como referencia cualitativa.

## Limitaciones y advertencias
- **Sin ficha técnica visible**: la model card no proporciona métricas, hiperparámetros, partición de datos ni evaluación. Cualquier uso en producción debe validarse por el usuario.
- **Riesgo de sobreajuste a GTZAN**: este dataset es pequeño (1.000 pistas, 100 por género) y su separación train/test es problemática (contaminación por mismo artista y mismo álbum). Los modelos ajustados raramente generalizan bien fuera del dominio musical GTZAN.
- **Dominio limitado**: no está entrenado para clasificación en otros datasets musicales, ni para audio general (voz, sonidos ambientales, música de producción moderna con degradación).
- **Sesgos**: no disponibles; se desconoce su comportamiento en géneros no occidentales, canciones modernas o con voces no inglesas.
- **Licencia no disponible**: la ausencia de licencia explícita impide asumir uso comercial; hay que contactar con el autor antes de utilizar el modelo en productos.
- **Riesgo de alucinación**: aplicable en la forma de clasificaciones erroneas seguras (márgenes de confianza pobres) al haberse entrenado sin calibrar probabilidades.
- **Advertencia sobre la variante del modelo**: la variante "base-plus" de WavLM tiene una arquitectura ligeramente distinta a "base", por lo que los resultados no son directamente comparables con experimentos hechos con WavLM-base.

## Enlaces
- [Hugging Face: salmonicerushi/wavlm-base-plus-finetuned-gtzan](https://huggingface.co/salmonicerushi/wavlm-base-plus-finetuned-gtzan)
- [WavLM (paper, Microsoft): arXiv:2110.13900](https://arxiv.org/abs/2110.13900)
- [Repositorio oficial WavLM (Microsoft)](https://github.com/microsoft/unilm/tree/master/wavlm)
- [GTZAN dataset (referencia): Kaggle / MARSYAS](https://marsyas.info/downloads/datasets.html)

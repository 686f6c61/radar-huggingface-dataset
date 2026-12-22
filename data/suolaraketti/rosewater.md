# Suolaraketti/rosewater

## Resumen

Rosewater es una adaptación de texto a voz (text-to-speech) del modelo LFM3-Audio-2B de Liquid AI, publicada por el usuario Suolaraketti. No se trata de un modelo entrenado desde cero, sino de una conversión y modificación de los pesos originales para ejecutarse en el Apple Neural Engine mediante Core ML, con el objetivo de integrarse en ArcVoice, una aplicación de lectura de libros en voz alta que debe seguir funcionando con el teléfono bloqueado.

La modificación principal consiste en reestructurar el decodificador de lenguaje y el decodificador de profundidad del modelo base para procesar cuatro frases por paso, divididas en dos carriles, con pesos reducidos a 4 bits (lenguaje) y 8 bits (profundidad). El decodificador de códec se copia sin cambios desde la conversión Core ML de FluidInference. El repositorio ocupa 1,6 GB y está etiquetado únicamente para inglés.

Su relevancia radica en que demuestra una ruta práctica de despliegue de un modelo de audio de 2B parámetros en hardware de Apple con memoria muy limitada (unos 280-330 MB en ejecución) y a velocidades de 7-8x tiempo real, algo poco habitual en modelos de TTS de ese tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Derivada de LFM3-Audio-2B (decodificador de lenguaje + decodificador de profundidad + decodificador de codec), reconstruida para Core ML y Apple Neural Engine |
| Parametros totales | No disponible (modelo base de 2B; el repo pesa 1,6 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (carriles de lenguaje), 8 bits (decodificador de profundidad), fp16 (decodificador de codec) |
| Idiomas soportados | Ingles (en) |
| Licencia | LFM Open License v1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | Core ML (coreml, apple-neural-engine) |

## Arquitectura y entrenamiento

Rosewater no ha sido entrenado: es un finetune/reconversión del modelo LiquidAI/LFM3-Audio-2B. La arquitectura conserva los tres componentes del modelo base: el decodificador de lenguaje, el decodificador de profundidad y el decodificador de codec. Los dos primeros fueron reconstruidos para procesar cuatro frases simultáneamente por paso, organizadas en dos carriles (`lanes/first` y `lanes/second`) y un par de módulos de profundidad (`lanes/depth-in` y `lanes/depth-pass`). Los pesos del decodificador de lenguaje se redujeron a 4 bits y los del decodificador de profundidad a 8 bits.

El decodificador de codec (`coreml/CodecDecoder-fp16`) y los assets se copiaron sin modificar desde FluidInference/lfm3-audio-2b-coreml, que a su vez es una conversión del modelo original. Los scripts de conversión están publicados en el repositorio de ArcVoice, en la ruta `tools/lfm3-ane`. No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO, ya que el autor declara explícitamente que no entrenó el modelo.

## Capacidades

- Síntesis de voz (text-to-speech) en inglés a partir de texto.
- Procesamiento de cuatro frases por paso mediante dos carriles paralelos, pensado para lectura continua de libros.
- Ejecución en el Apple Neural Engine con el dispositivo bloqueado, lo que permite reproducción en segundo plano.
- Velocidad de 7-8x tiempo real en iPhone 16 Plus (iOS 26.7) y 7,8x en un Mac M3 de 8 GB.
- Consumo de memoria reducido: unos 280 MB en iPhone 16 Plus y unos 330 MB en Mac M3.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Lectura de libros en voz alta en iOS: ArcVoice utiliza el modelo para narrar texto de forma continua con el teléfono bloqueado, aprovechando la velocidad de 7-8x tiempo real y el bajo consumo de memoria (280 MB) para mantener la reproducción en segundo plano.
- Audiolibros y contenido largo en dispositivos Apple: el modelo permite generar narración en local sin depender de servicios en la nube, dividiendo frases largas para evitar el deterioro de la voz a partir de los 18 segundos.
- Accesibilidad para personas con discapacidad visual: integración en aplicaciones de lectura de pantalla que necesitan síntesis de voz en inglés con latencia baja y funcionamiento offline en iPhone o Mac.
- Narración de documentos y artículos en macOS: uso en herramientas de escritorio que convierten texto a voz en un Mac con 8 GB de RAM, donde el modelo ocupa unos 330 MB.
- Prototipado de aplicaciones de voz en el Apple Neural Engine: los scripts de conversión publicados en el repositorio de ArcVoice permiten reproducir el proceso de cuantización y despliegue para otros modelos de audio.
- Evaluación de TTS en hardware limitado: el modelo sirve como referencia para medir el equilibrio entre cuantización (4 y 8 bits), calidad de voz y velocidad en chips Apple.

## Benchmarks y rendimiento

| Metrica | iPhone 16 Plus (iOS 26.7) | M3 Mac, 8 GB |
|---|---|---|
| Velocidad | 7-8x tiempo real, bloqueado, a ritmo de lectura | 7,8x |
| Memoria de la app | ~280 MB | ~330 MB |
| Palabras erróneas (40 frases, reconocedor de voz) | 12 de 723 (vs. 14 en versión de 8 bits) | No disponible |

El autor indica que la prueba con reconocedor de voz no evalúa la naturalidad de la voz. La primera carga tras instalar la app tarda aproximadamente un minuto. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Ejecución orientada al Apple Neural Engine: iPhone 16 Plus con iOS 26.7 y Mac con chip M3 y 8 GB de RAM son los dispositivos medidos.
- Memoria en ejecución: aproximadamente 280 MB en iPhone 16 Plus y 330 MB en Mac M3.
- No se ha probado en iOS 27, en teléfonos con 6 GB de memoria ni el consumo de batería.
- Despliegue mediante Core ML y el Apple Neural Engine; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- La primera carga tras instalar la app tarda alrededor de un minuto.
- No se dispone de datos de latencia por frase ni de throughput en otros dispositivos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rosewater | Base de 2B (no disponible el desglose) | No disponible | 7-8x tiempo real en iPhone 16 Plus y M3; 12/723 palabras erróneas | LFM Open License v1.0 | Hugging Face (Suolaraketti/rosewater) |
| LiquidAI/LFM3-Audio-2B | 2B | No disponible | No disponible en la información proporcionada | LFM Open License v1.0 | Hugging Face (LiquidAI) |
| FluidInference/lfm3-audio-2b-coreml | Base de 2B | No disponible | No disponible en la información proporcionada | No disponible | Hugging Face (FluidInference) |

## Limitaciones y advertencias

- La voz empieza a degradarse a partir de unos 18 segundos, por lo que es necesario dividir las frases largas.
- Solo soporta inglés.
- No está entrenado por el autor: es una modificación de LFM3-Audio-2B y no cuenta con el respaldo ni la aprobación de Liquid AI.
- La licencia LFM Open License v1.0 no permite uso comercial a empresas con ingresos anuales de 10 millones de dólares o más.
- No se ha probado en iOS 27, en teléfonos con 6 GB de memoria ni el consumo de batería.
- La evaluación de calidad se limita a una prueba con reconocedor de voz sobre 40 frases; no se ha medido la naturalidad de la voz.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- El repositorio tiene 0 descargas y 1 like, lo que indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Suolaraketti/rosewater
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Conversión Core ML de referencia: https://huggingface.co/FluidInference/lfm3-audio-2b-coreml
- Repositorio ArcVoice: https://github.com/Suolaraketti/arcvoice
- Scripts de conversión: https://github.com/Suolaraketti/arcvoice/tree/lfm3-neural-engine/tools/lfm3-ane

# taobao-mnn/LFM3-Audio-2B-MNN

## Resumen

LFM3-Audio-2B-MNN es la versión cuantizada y empaquetada para MNN de LiquidAI/LFM3-Audio-2B, un modelo de lenguaje de audio de la familia LFM3 desarrollada por Liquid AI. El repositorio lo publica taobao-mnn (equipo vinculado al runtime MNN de Alibaba) y su propósito es permitir la ejecución local en CPU y Apple Silicon Metal de un modelo any-to-any que acepta y produce texto y voz. El paquete incluye el modelo de lenguaje, el codificador de audio, el módulo de profundidad y el códec necesarios para la inferencia completa.

La relevancia de esta ficha está en que traslada un modelo multimodal de audio de 2B parámetros a un formato ejecutable en hardware de consumo mediante cuantización agresiva: pesos del LLM, cabezas de salida y embeddings compartidos en HQQ INT4 con grupo 64 y escalas FP16, codificador de audio en INT8 y módulo de voz/códec en FP16. El resultado es un repositorio de 1,5 GB que corre por defecto en CPU con 4 hilos y precisión baja.

No se dispone de información sobre la longitud de contexto, los idiomas soportados ni los datos de entrenamiento en la documentación proporcionada. La licencia es la LFM Open License v1.0, con condiciones de uso comercial recogidas en su sección 5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-Audio-2B; empaquetado para runtime MNN) |
| Parametros totales | 2B (según nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | HQQ INT4 (grupo 64, escalas FP16) en LLM y embeddings; INT8 en codificador de audio; FP16 en depth/codec; BF16 en embeddings de audio |
| Idiomas soportados | No disponible (la model card cita pruebas en inglés y chino) |
| Licencia | LFM Open License v1.0 (lfm1.0) |
| Formato de pesos | MNN (llm.mnn, llm.mnn.weight, audio.mnn, depth.mnn, codec.mnn, tokenizer.mtok, audio_embeddings_bf16.bin) |

## Arquitectura y entrenamiento

El modelo base es LFM3-Audio-2B de Liquid AI, un modelo de la familia LFM3 orientado a audio y con pipeline any-to-any (entrada y salida de texto y voz). La model card no detalla la arquitectura interna del modelo original, por lo que no se puede confirmar si emplea un transformer denso, un esquema híbrido o componentes específicos de audio; esa información figura como no disponible. El paquete MNN separa el sistema en cuatro componentes: un modelo de lenguaje (llm.mnn con sus pesos), un codificador de audio (audio.mnn), un módulo de profundidad (depth.mnn) y un códec de voz (codec.mnn), además de un fichero de embeddings de audio en BF16 y el tokenizador.

En cuanto al proceso de cuantización, la conversión aplica HQQ INT4 con grupo de 64 y escalas en FP16 a los pesos del LLM, las cabezas de salida y los embeddings compartidos, INT8 al codificador de audio y FP16 al módulo de profundidad y al códec. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original pasó por RLHF o DPO. Tampoco se documentan innovaciones de decodificación o atención en la información proporcionada.

## Capacidades

- Reconocimiento de voz (speech-to-text): la model card incluye un ejemplo de transcripción con la etiqueta de audio y una instrucción de transcripción.
- Síntesis de voz (text-to-speech): se invoca mediante `Llm::generateTTS` y se recibe la forma de onda a 24 kHz mediante `setWavformCallback`.
- Generación intercalada de texto y voz: la model card menciona pruebas de generación alternando texto y audio.
- Entrada y salida multimodal any-to-any: acepta texto y voz y produce texto y voz.
- Ejecución local en CPU y en Apple Silicon con backend Metal.
- No se documenta soporte de tool calling, function calling, agentes o razonamiento multi-paso en la información disponible.
- Capacidades multilingües: no confirmadas; las pruebas documentadas cubren inglés y chino, con una incidencia conocida en la coherencia texto-voz en chino.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo acepta un fichero de audio y devuelve texto, por lo que puede integrarse en flujos de dictado o actas siempre que el audio encaje en el contexto no documentado del modelo.
- Asistentes de voz embebidos en aplicaciones de escritorio: al ejecutarse en CPU con 4 hilos y en Metal en Apple Silicon, permite construir interfaces conversacionales locales sin depender de la nube.
- Síntesis de voz para accesibilidad: la salida de forma de onda a 24 kHz permite leer contenido de texto en voz alta en lectores de pantalla o aplicaciones de apoyo.
- Prototipado de agentes conversacionales por voz en movilidad: el empaquetado MNN está pensado para despliegue en dispositivos, lo que facilita validar productos de voz antes de invertir en infraestructura mayor.
- Generación de contenido con voz y texto combinados: útil para crear material educativo o narraciones donde el modelo alterna explicación escrita y locución.
- Evaluación y comparación de modelos de audio en local: sirve como banco de pruebas reproducible en hardware de consumo para medir latencia y calidad frente a alternativas en la nube.
- Integración en pipelines de investigación sobre modelos any-to-any: el repositorio incluye un manifiesto de conversión que documenta la procedencia y la cuantización, lo que facilita auditar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente recoge pruebas de humo (smoke tests) realizadas el 2026-11-17 en macOS sobre Apple Silicon: reconocimiento de voz en inglés correcto en CPU y Metal, y síntesis de voz, re-reconocimiento tras síntesis y generación intercalada texto-voz correctos en Metal. En el caso de generación intercalada en chino se observó una inconsistencia entre texto y voz, presente tanto en el modelo original como en la versión MNN.

## Requisitos de hardware

- Tamaño del repositorio: 1,5 GB, lo que da una idea del espacio en disco necesario para los pesos cuantizados.
- VRAM/RAM estimada: no disponible de forma explícita; con HQQ INT4 en el LLM y 2B parámetros, la huella de pesos ronda el gigabyte, pero el total depende de los módulos de audio y del runtime.
- Configuración por defecto: CPU con 4 hilos, `precision=low` y `memory=low`.
- GPU recomendadas: no se documentan GPU dedicadas; el soporte documentado es CPU y Apple Silicon con backend Metal.
- Compatibilidad con GPU de consumo: no confirmada para tarjetas NVIDIA; el camino validado es CPU y Metal en Apple Silicon.
- Opciones de despliegue: runtime MNN (compilación con `-DMNN_BUILD_LLM=ON`, `-DMNN_LOW_MEMORY=ON`, `-DMNN_SUPPORT_TRANSFORMER_FUSE=ON`, `-DMNN_BUILD_AUDIO=ON`, `-DMNN_BUILD_OPENCV=ON`, `-DMNN_IMG_CODECS=ON`; Metal con `-DMNN_METAL=ON`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento ni especificaciones de modelos comparables de la misma categoría (audio any-to-any de ~2B parámetros), por lo que no es posible establecer una comparación rigurosa sin inventar cifras.

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 impone condiciones para uso comercial recogidas en su sección 5; es necesario revisarlas antes de desplegar en producción.
- Se documenta una inconsistencia entre texto y voz en generación intercalada en chino, heredada del modelo original; conviene evitarla o validar sus salidas en ese idioma.
- No hay información sobre sesgos, tasa de alucinación ni evaluación de calidad en distintos idiomas.
- La longitud de contexto no está documentada, lo que dificulta planificar entradas de audio largas.
- El formato MNN requiere compilar el runtime desde un commit concreto de MNN, lo que añade fricción frente a formatos estándar como GGUF o safetensors.
- El soporte de GPU se limita a Metal en Apple Silicon según la documentación; no hay evidencia de funcionamiento en CUDA.
- El repositorio tiene muy poca tracción (69 descargas y 0 likes en el momento de la consulta), por lo que la comunidad y el soporte son limitados.
- No se documentan capacidades de tool calling ni de agentes, por lo que no debe asumirse su disponibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/taobao-mnn/LFM3-Audio-2B-MNN
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Audio-2B
- Réplica en ModelScope: https://modelscope.cn/models/MNN/LFM3-Audio-2B-MNN
- Runtime MNN en GitHub: https://github.com/alibaba/MNN
- Documentación de MNN-LLM: https://mnn-docs.readthedocs.io/en/latest/transformers/llm.html
- Manifiesto de conversión: conversion_manifest.json (incluido en el repositorio)
- Licencia: LICENSE (incluido en el repositorio)

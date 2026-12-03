# YatharthS/VelvetVoice

## Resumen

VelvetVoice es un modelo de síntesis de voz (text-to-speech) ligero y de alta velocidad desarrollado por YatharthS. Se construye sobre una arquitectura de flow-matching de un solo paso, lo que le permite generar audio en tiempo real con una latencia muy baja y un coste computacional reducido. El modelo está pensado para escenarios donde el rendimiento y el consumo de recursos son críticos, como asistentes conversacionales, agentes de voz o aplicaciones embebidas.

Con aproximadamente 303 millones de parámetros y un repositorio de 0,7 GB, VelvetVoice ofrece clonación de voz, generación de voz guiada por prompt de texto (emoción, tono, timbre, velocidad) y normalización textual neuronal de símbolos y formatos complejos. Su licencia CC-BY-4.0 permite uso comercial con atribución, lo que lo hace atractivo para integraciones en producto.

El modelo se distribuye en formato GGUF y está etiquetado como compatible con endpoints, lo que facilita su despliegue en infraestructuras estándar de inferencia. Está orientado exclusivamente al idioma inglés y se apoya en componentes de código abierto como Pocket-TTS, MioCodec, Granite-R2-small y MNN-Pocket.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow-matching de 1 paso (text-to-speech) |
| Parametros totales | 302.830.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (distribucion en GGUF; niveles concretos no especificados) |
| Idiomas soportados | en (ingles) |
| Licencia | CC-BY-4.0 (modelo); Apache 2.0 (codigo) |
| Formato de pesos | GGUF (repositorio de 0,7 GB) |

## Arquitectura y entrenamiento

VelvetVoice se basa en una arquitectura de flow-matching de un solo paso para la generación de audio, lo que reduce drásticamente el numero de iteraciones necesarias en comparación con los modelos de difusion tradicionales. Esta eleccion arquitectonica es la responsable de su velocidad de inferencia (60x-600x en tiempo real sobre GPU y 2x-20x sobre CPU) y de su bajo consumo de memoria (desde ~250 MB hasta menos de 2 GB de RAM).

El modelo integra componentes de otros proyectos de codigo abierto: Pocket-TTS para el codigo y modelo base, MioCodec como codec de audio, Granite-R2-small como modelo de retrieval y MNN-Pocket-0.3B como modelo de lenguaje pequeno auxiliar. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se especifican innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de voz a partir de texto (text-to-speech) en ingles.
- Clonacion de voz a partir de muestras de referencia.
- Generacion de voz guiada por prompt de texto: control de emocion, tono, timbre y velocidad.
- Personajes de voz predefinidos (por ejemplo, "azelma").
- Normalizacion textual neuronal: conversion de simbolos complejos y formatos en habla natural.
- Streaming de baja latencia.
- Inferencia en CPU y GPU.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no es un modelo de lenguaje general).
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Asistentes de voz conversacionales: el modelo permite generar respuestas habladas en tiempo real gracias a su velocidad de 60x-600x en GPU, adecuado para agentes telefonicos o chatbots de voz con baja latencia.
- Clonacion de voz para locuciones personalizadas: a partir de una muestra de referencia se puede generar una voz consistente para narraciones, audiolibros o contenido corporativo.
- Generacion de voz con control emocional: el prompt de texto permite ajustar emocion, tono y velocidad, util para doblaje, videojuegos o publicidad donde se requiere variacion expresiva.
- Sistemas embebidos y edge computing: su bajo consumo de memoria (desde ~250 MB) y su rendimiento en CPU (2x-20x en tiempo real) lo hacen apto para dispositivos con recursos limitados.
- Normalizacion de texto complejo en lectores de pantalla: convierte simbolos, abreviaturas y formatos en habla natural, mejorando la accesibilidad.
- Prototipado rapido de interfaces de voz: la API simple (`VelvetVoice.gen`) y los bundles "small" y "mini" permiten integrar TTS en demos y MVPs con pocas lineas de codigo.
- Generacion de contenido educativo o de entretenimiento: locuciones para videos, podcasts o material formativo con personajes de voz predefinidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma exacta; el modelo declara un consumo de RAM de ~250 MB a menos de 2 GB, lo que sugiere requisitos muy bajos tambien en GPU.
- GPU recomendadas: no se especifican modelos concretos; el modelo soporta `device="cuda"` y funciona en GPU de forma generica.
- Cabe en GPU de consumo: si, dado su tamano (~303 M de parametros) y su bajo consumo de memoria; se espera que quepa en GPUs consumer con varios GB de VRAM, aunque no se detallan modelos concretos.
- Opciones de despliegue: el paquete `velvet_tts` (API Python), formato GGUF y compatibilidad con endpoints. No se mencionan vLLM, llama.cpp, Ollama o TGI de forma explicita.
- Latencia y throughput: 60x-600x en tiempo real sobre GPU y 2x-20x sobre CPU, segun la model card.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni comparativas con otros modelos TTS que permitan una comparacion rigurosa de parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- Solo soporta ingles; no se documentan capacidades multilingues.
- No se detallan sesgos conocidos ni riesgos de alucinacion especificos; al ser un modelo TTS, el riesgo principal es la generacion de prosodia o pronunciacion incorrecta, no de contenido factual.
- La clonacion de voz plantea riesgos de suplantacion de identidad y uso indebido; se recomienda implementar consentimiento y verificacion en produccion.
- La licencia CC-BY-4.0 permite uso comercial con atribucion; es necesario cumplir con los terminos de atribucion y revisar la licencia del codigo (Apache 2.0) por separado.
- No se especifican los niveles de cuantizacion disponibles en GGUF ni el contexto maximo, lo que limita la planificacion precisa de despliegues.
- El modelo depende de componentes de terceros (Pocket-TTS, MioCodec, Granite-R2-small, MNN-Pocket); conviene revisar sus licencias y condiciones.
- No es un modelo de lenguaje general: no soporta tool calling, razonamiento multi-paso ni generacion de texto.

## Enlaces

- Hugging Face: https://huggingface.co/YatharthS/VelvetVoice
- Repositorio GitHub: https://github.com/ysharma3501/VelvetVoice
- Notebook Colab: https://colab.research.google.com/drive/1NpWVqZz1OkqQqregF9VystcBgrwHlVJy
- Pocket-TTS: https://github.com/kyutai-labs/pocket-tts
- MioCodec: https://github.com/Aratako/MioCodec
- Granite-R2-small: https://huggingface.co/ibm-granite/granite-embedding-small-english-r2
- MNN-Pocket-0.3B: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B

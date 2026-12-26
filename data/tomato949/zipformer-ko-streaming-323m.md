# tomato949/zipformer-ko-streaming-323m

## Resumen

tomato949/zipformer-ko-streaming-323m es un modelo de reconocimiento automático del habla (ASR) en coreano, basado en la arquitectura Zipformer con decoder de tipo transducer (RNN-T) y diseñado para inferencia en streaming. Lo publica el usuario tomato949 en Hugging Face y se distribuye en formato ONNX dentro de la librería sherpa-onnx, lo que facilita su integración en aplicaciones de voz en tiempo real sin necesidad de frameworks de entrenamiento.

El modelo tiene aproximadamente 323 millones de parámetros, es de naturaleza causal (apto para flujo continuo de audio) y está entrenado con el toolkit icefall sobre k2, la cadena de herramientas habitual de la familia Zipformer. Su propósito es la transcripción de audio en coreano con baja latencia y consumo reducido de recursos, lo que lo hace adecuado para despliegues en servidores modestos o dispositivos edge.

Su relevancia actual reside en el escaso número de modelos ASR en streaming dedicados específicamente al coreano, un idioma con menor cobertura que los modelos multilingües genéricos. Al publicarse en ONNX y ser compatible con sherpa-onnx, se puede desplegar directamente en aplicaciones móviles, navegadores y sistemas embebidos. La licencia CC BY-NC 4.0 limita su uso a fines no comerciales y el acceso al repositorio está restringido (gated), requiriendo aceptar las condiciones en Hugging Face antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer (transducer/RNN-T), causal, streaming |
| Parametros totales | ~323 millones |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo causal orientado a streaming continuo) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | coreano (ko) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | ONNX (distribuido via sherpa-onnx y k2/icefall) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zipformer, una variante del transformer eficiente diseñada para tareas de reconocimiento de habla en streaming. Combina bloques convolucionales con attention de ventana descendente y mecanismos de reutilización de capas, lo que reduce el coste computacional frente a un transformer estándar manteniendo la calidad de transcripción. Al ser causal, puede procesar el audio de forma incremental conforme llega, sin esperar a una ventana completa, lo que lo habilita para aplicaciones de transcripción en tiempo real.

El entrenamiento sigue la metodología de icefall (proyecto de ASR dentro del ecosistema k2), usando el criterio de pérdida de transducer. Los tags del repositorio indican los componentes esperados (transducer, causal, streaming, korean, k2, icefall), pero no hay información pública sobre el número de tokens de audio, la composición exacta del dataset ni si se emplearon técnicas de refuerzo como RLHF, DPO o regularización específica. Tampoco se documentan innovaciones técnicos adicionales (por ejemplo, decodificación especulativa o attention linear) más allá de las que incorpora de serie la arquitectura Zipformer.

## Capacidades

- Reconocimiento automático del habla (ASR) en coreano con decoder de tipo transducer (RNN-T).
- Inferencia en streaming con naturaleza causal, adecuada para transcripción incremental de audio entrante.
- Funciona sobre entrada de audio codificado en espectrograma (features del toolkit k2) convertido a log-mel.
- Compatible con runtime sherpa-onnx, pensado para ejecución en C/C++, Python, Android, iOS y webAssembly.
- No dispone de capacidad de traducción, aunque puede combinarse con modelos de traducción para transcripción restringido a coreano y traducción posterior.
- No hay soporte documentado de tool calling, function calling ni agentes: es un modelo ASR especializado.
- No se documentan capacidades multilingües más allá del coreano.

## Casos de uso

- Transcripción en tiempo real para subtítulos automáticos en coreano: el modelo procesa flujos de audio de baja latencia mediante su carácter causal, permitiendo generar subtítulos conforme se habla en vídeos o retransmisiones.
- Asistentes de voz locales en dispositivos: por su tamaño de ~323M y formato ONNX optimizado para sherpa-onnx, puede ejecutarse en dispositivos con recursos limitados para dictado por voz sin depender de la nube.
- Atención al cliente con reconocimiento de voz en coreano: integrar el modelo en un pipeline que recoja la voz del usuario y la convierta a texto para un sistema de FAQ o RAG, aprovechando su inferencia en streaming para respuestas rápidas.
- Subtitulado y transcripción de reuniones corporativas en coreano: procesar audio de reuniones en trozos o en flujo continuo, generando actas automáticas y búsqueda de texto posterior sobre la transcripción.
- Accesibilidad y búsqueda en archivos de audio: indexación de podcasts o grabaciones en coreano para permitir búsqueda textual y recuperación de contenido sin reescuchar el audio.
- Sistemas embebidos de control por voz: el modelo cabe en entornos edge (plaquetas de bajo consumo o Raspberry Pi con aceleración adecuada), permitiendo comandos por voz en coreano sin conexión a internet.
- Evaluación de modelos ASR o investigación sobre streaming en idiomas de baja cobertura: al venir de icefall/k2, sirve como línea base reproducible para experimentos con modelos Zipformer en coreano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un modelo de 323M parámetros en ONNX, los requisitos son moderados; no se han publicado datos exactos de memoria ni cuantización en el repositorio, por lo que la estimación sería un valor orientativo dependiente del runtime y la ejecución en CPU/GPU.
- GPU recomendadas: no se especifican. Por el tamaño del modelo, una GPU de gama media (por ejemplo, RTX 3060 o superior) sería suficiente para servicio concurrente; también puede ejecutarse en CPU modernas con sherpa-onnx.
- Cabe en GPU consumer: sí, por su tamaño reducido es previsible que quepa en GPU de consumo, aunque no hay cifras oficiales en la información proporcionada.
- Opciones de despliegue: sherpa-onnx (formato nativo, según los tags), y en general runtimes ONNX. No se documentan vLLM, TGI ni llama.cpp en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de modelos comparables documentados en la información proporcionada. Por categoría (ASR en streaming Zipformer para coreano con formato ONNX/sherpa-onnx), cabría comparar con otros modelos de la familia Zipformer de icefall o los modelos ASR multilingües de sherpa-onnx, pero no hay datos disponibles para realizar una comparativa cuantitativa.

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tomato949/zipformer-ko-streaming-323m | ~323M | causal, streaming | coreano | cc-by-nc-4.0 | gated en Hugging Face |
| Modelos Zipformer de icefall (referencia) | no disponible | streaming | varios | según repositorio | público |
| Modelos ASR multilingües sherpa-onnx | no disponible | según modelo | varios | según modelo | público |

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: restringe el uso a fines no comerciales; cualquier despliegue en producto comercial requeriría negociar una licencia alternativa con el autor.
- Acceso restringido (gated): es necesario aceptar las condiciones en la página de Hugging Face antes de descargar los pesos, lo que añade fricción de integración.
- Modelo monolingüe en coreano: no reconocerá audio en otros idiomas y puede producir transcripciones erróneas con acento o habla mezclada.
- Sin datos de benchmarks ni de memoria/rendimiento publicados: existe riesgo de falta de validación externa sobre la calidad real de transcripción y el consumo de recursos.
- Como todo modelo ASR puede alucinar o generar transcripciones erróneas en situaciones de ruido, audio de baja calidad o palabras fuera de vocabulario técnico.
- Al ser un modelo causal en streaming, la precisión puede ser inferior a la de modelos offline que disponen de contexto completo para la decodificación.
- No hay información sobre sesgos en el entrenamiento ni sobre el volumen y origen de los datos, lo que impide evaluar su robustez ante variedades dialectales del coreano.
- No se documenta cuantización ni versiones optimizadas: el rendimiento real dependerá del backend de sherpa-onnx y del hardware.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomato949/zipformer-ko-streaming-323m
- Proyecto sherpa-onnx (runtime recomendado): https://github.com/k2-fsa/sherpa-onnx
- Proyecto icefall (entrenamiento): https://github.com/k2-fsa/icefall
- Proyecto k2 (toolkit): https://github.com/k2-fsa/k2
- Paper de Zipformer (referencia de arquitectura): https://arxiv.org/abs/2310.02304

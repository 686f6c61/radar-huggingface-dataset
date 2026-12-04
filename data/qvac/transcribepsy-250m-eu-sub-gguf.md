# qvac/TranscribePsy-250M-EU-sub-gguf

## Resumen

TranscribePsy-250M-EU-sub-gguf es la compilación cuantizada en formato GGUF (Q8_0) del modelo de reconocimiento automático del habla TranscribePsy-250M-EU-sub, desarrollado por qvac. Está pensado para inferencia en dispositivo (on-device) mediante el motor Parakeet de la herramienta qvac-fabric-speech.cpp, y cubre ocho idiomas europeos: neerlandés, inglés, francés, alemán, italiano, polaco, portugués y español.

El modelo resuelve el problema de la transcripción multilingüe de audio con un consumo de recursos muy bajo: sus 283 millones de parámetros y su empaquetado de 305 MB permiten ejecutarlo en teléfonos móviles de gama alta con una latencia media de 1.021 ms y un factor de tiempo real de 0,052 en el conjunto de seis dispositivos medido por el autor. La arquitectura subyacente es un transformer compacto con adaptadores enrutados por idioma (diseño CAFE), descrito en el artículo arXiv 2610.19134.

Su relevancia actual radica en que combina una precisión competitiva en la pista multilingüe del Open ASR Leaderboard (situándose en la frontera de Pareto entre tamaño y WER) con un despliegue totalmente local, sin dependencia de servicios en la nube y con licencia Apache 2.0. Es la variante recomendada cuando se despliega con el motor propio del autor y solo se necesitan los ocho idiomas de Multilingual LibriSpeech.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer compacto con adaptadores enrutados por idioma (CAFE); motor de inferencia Parakeet |
| Parametros totales | 283.492.118 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio en ventanas de 60 s con solapamiento del 25 %; configurable a 30 s) |
| Tipos de cuantizacion | Q8_0 (8 bits) |
| Idiomas soportados | nl, en, fr, de, it, pl, pt, es (8 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo transcribepsy-250m-eu-sub.gguf, 305 MB) |

## Arquitectura y entrenamiento

El modelo base TranscribePsy-250M-EU-sub emplea un transformer compacto de 283 millones de parámetros con un diseño de adaptadores enrutados por idioma denominado CAFE (Confining Feature Distillation to Language-Routed Adapters), descrito en el artículo arXiv 2610.19134. Este esquema destila características hacia adaptadores específicos por idioma, lo que permite mantener un único tronco compartido y un rendimiento bajo por idioma sin multiplicar el coste paramétrico. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO.

La compilación GGUF se limita a una cuantización Q8_0 de 8 bits que preserva prácticamente la precisión del modelo original en PyTorch. La inferencia se realiza a través del motor Parakeet de qvac-fabric-speech.cpp, que gestiona el audio de entrada en ventanas de 60 segundos con un 25 % de solapamiento para grabaciones largas, manteniendo el pico de memoria por debajo de 2 GB en grabaciones de 10 a 30 minutos. El motor no remuestrea: exige WAV mono a 16 kHz.

## Capacidades

- Reconocimiento automático del habla (ASR) multilingüe en ocho idiomas europeos.
- Transcripción por lotes de audio de hasta decenas de minutos mediante ventanas solapadas.
- Ejecución totalmente local en dispositivos móviles y sistemas embebidos, sin conexión a red.
- Inferencia de baja latencia: factor de tiempo real de 0,052 y 1.021 ms de latencia media en el conjunto de seis teléfonos medido.
- Arranque en frío rápido (252 ms de media) y pico de memoria de 534 MiB a 10 segundos de audio.
- Integración mediante CLI (`parakeet --model ... --wav ... --threads N`) y API en C++.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de transcripción.
- No dispone de modo de pensamiento ni capacidades de visión o audio más allá del ASR.

## Casos de uso

- Transcripción de reuniones en el dispositivo: el modelo procesa grabaciones de 10 a 30 minutos en ventanas de 60 s con solapamiento del 25 %, manteniendo el pico de memoria por debajo de 2 GB, lo que permite transcribir reuniones completas en un portátil o un móvil sin enviar audio a la nube.
- Subtitulado y notas de voz en aplicaciones móviles: con 534 MiB de pico de memoria y 252 ms de arranque en frío, encaja en apps de iOS y Android que necesitan transcribir dictados cortos de forma instantánea y offline.
- Asistentes de voz para atención al cliente en kioscos o terminales de punto de venta: la latencia de 633 a 1.570 ms según el SoC permite interacciones conversacionales con respuesta casi inmediata en hardware de gama alta.
- Cumplimiento normativo y privacidad de datos: al ejecutarse íntegramente en el dispositivo, el audio sensible (sanitario, legal, financiero) no abandona el terminal, lo que facilita el cumplimiento del RGPD en despliegues europeos.
- Indexación y búsqueda de archivos de audio corporativos: la transcripción por lotes de grabaciones largas con memoria acotada permite procesar archivos históricos en servidores modestos o estaciones de trabajo sin GPU.
- Aplicaciones de accesibilidad: transcripción en tiempo casi real de conversaciones presenciales para personas con discapacidad auditiva en un teléfono de gama alta, con ocho idiomas europeos cubiertos.
- Investigación lingüística de campo: transcripción local en portátiles sin conectividad durante trabajo de campo en regiones con mala cobertura, usando los ocho idiomas soportados.

## Benchmarks y rendimiento

El autor no publica cifras de WER desglosadas en esta model card; remite a la model card del modelo base para precisión, arquitectura y detalles de entrenamiento. Sí se indica que el modelo base figura en la pista multilingüe del Open ASR Leaderboard (versión 26-10-2026) en la frontera de Pareto entre tamaño y WER, con el WER promediado sobre alemán, francés, italiano, español, portugués y neerlandés.

Rendimiento en dispositivo (media de las tres mejores de cinco ejecuciones; conjunto de 160 enunciados de Multilingual LibriSpeech, 20 por idioma, 40 minutos de audio):

| Dispositivo | SoC | Latencia de inferencia (ms) | Arranque en frío (ms) | Pico de memoria a 10 s (MiB) |
|---|---|---|---|---|
| Galaxy S26 Ultra | 8 Elite Gen5 | 633 | 213 | 530 |
| Galaxy S25 Ultra | 8 Elite | 771 | 241 | 533 |
| iPhone 17 Pro Max | A19 Pro | 1.059 | 153 | 542 |
| iPhone 15 | A16 | 854 | 221 | 537 |
| Pixel 10 | Tensor G5 | 1.240 | 327 | 530 |
| Pixel 9 | Tensor G4 | 1.570 | 356 | 530 |

No se han publicado resultados de benchmarks de precisión (WER por idioma) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el modelo pesa 305 MB en Q8_0; en ejecución el pico de memoria medido es de 530-542 MiB a 10 s de audio, y se mantiene por debajo de 2 GB en grabaciones de 10 a 30 minutos gracias al procesamiento por ventanas.
- GPU recomendadas: no requiere GPU; está optimizado para CPU de móviles y sistemas embebidos. En Apple silicon existe una compilación Core ML separada que aprovecha el Neural Engine.
- Cabe en cualquier GPU de consumo, pero su diseño objetivo es la CPU de dispositivos móviles; no se han publicado cifras de throughput en GPU de escritorio.
- Opciones de despliegue: motor Parakeet de qvac-fabric-speech.cpp (CLI y API C++), con compilación previa mediante la guía de build del repositorio. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: factor de tiempo real de 0,052 y latencia media de 1.021 ms en el conjunto de seis teléfonos; entre 633 ms (Galaxy S26 Ultra) y 1.570 ms (Pixel 9) por dispositivo.
- Requisito de entrada: audio WAV mono a 16 kHz; el motor no remuestrea (conversión con `ffmpeg -i input.m4a -ar 16000 -ac 1 audio.wav`).

## Comparativa con modelos similares

| Modelo | Idiomas | Formato | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| TranscribePsy-250M-EU-sub-gguf (este) | 8 | GGUF Q8_0, 305 MB | Apache 2.0 | On-device, motor Parakeet | Optimizado para móvil; 0,052 RTF |
| TranscribePsy-250M-EU-sub | 8 | PyTorch | Apache 2.0 | Servidor o GPU | Mismo modelo sin cuantizar; menor error que la variante de 25 idiomas |
| TranscribePsy-250M-EU | 25 | PyTorch | Apache 2.0 | Servidor o GPU | Cobertura europea amplia (25 idiomas), a costa de mayor error en los 8 idiomas MLS |
| TranscribePsy-250M-EU-sub-coreml | 8 | Core ML | Apache 2.0 | Apple Neural Engine | Más rápido en Apple silicon que la variante GGUF |

No se dispone de datos de benchmarks comparativos con modelos de terceros en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre ocho idiomas (nl, en, fr, de, it, pl, pt, es); el resto de lenguas europeas queda fuera y requiere la variante de 25 idiomas.
- Es un modelo de transcripción por lotes, no de streaming: no está diseñado para reconocimiento continuo en tiempo real con alimentación incremental de audio.
- El motor no remuestrea; es obligatorio entregar WAV mono a 16 kHz, lo que añade un paso de preprocesado.
- El procesamiento de grabaciones largas depende de la configuración de ventanas (60 s por defecto, ajustable a 30 s); una configuración inadecuada puede elevar el consumo de memoria.
- El autor declara explícitamente que no está destinado a decisiones automatizadas críticas para la seguridad ni de alto riesgo.
- No se han publicado en la información disponible datos sobre sesgos por acento, dialecto o ruido ambiental, ni tasas de alucinación en ASR.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del motor qvac-fabric-speech.cpp, que se distribuye en un repositorio separado.
- La model card no detalla el dataset de entrenamiento ni posibles sesgos de dominio; se recomienda validar con audio propio antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qvac/TranscribePsy-250M-EU-sub-gguf
- Modelo base: https://huggingface.co/qvac/TranscribePsy-250M-EU-sub
- Variante de 25 idiomas: https://huggingface.co/qvac/TranscribePsy-250M-EU
- Variante Core ML (8 idiomas): https://huggingface.co/qvac/TranscribePsy-250M-EU-sub-coreml
- Motor qvac-fabric-speech.cpp: https://github.com/tetherto/qvac-fabric-speech.cpp
- Motor Parakeet: https://github.com/tetherto/qvac-fabric-speech.cpp/tree/master/engines/parakeet
- Guía de compilación: https://github.com/tetherto/qvac-fabric-speech.cpp/blob/master/engines/parakeet/docs/build.md
- Flags de ventana para audio largo: https://github.com/tetherto/qvac-fabric-speech.cpp/blob/master/engines/parakeet/docs/cli.md#long-form-window-flags
- Artículo CAFE (arXiv 2610.19134): https://arxiv.org/abs/2610.19134
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard

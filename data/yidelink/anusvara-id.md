# yidelink/ANUSvara.iD

## Resumen

ANUSvara.iD es un modelo de síntesis de voz (text-to-speech) en indonesio desarrollado por el usuario yidelink, publicado bajo licencia Apache 2.0. Su propuesta principal es la inferencia completamente en el lado del cliente: el modelo está empaquetado en GGUF cuantizado a Q8_0 y diseñado para ejecutarse en navegador mediante WebAssembly SIMD128 y WebGPU, así como en Android y CPU de escritorio, sin necesidad de servidor GPU ni claves de API.

El modelo combina un TTS de 24 kHz mono con un codificador de hablante (speaker encoder) modular que permite clonación de voz a partir de 2,5 a 10 segundos de audio, generando ficheros `.safetensors` de 155 a 307 KB. La arquitectura se apoya en el ecosistema pocket-tts y en un encoder tipo Mimi, con pesos totales de aproximadamente 9,78 millones de parámetros según los metadatos del Hub.

Su relevancia radica en el tamaño reducido (128,7 MB el modelo TTS en Q8, 39,1 MB el encoder) y en el enfoque de privacidad: el audio del usuario nunca sale del dispositivo. Está especializado exclusivamente en bahasa indonesia y no cubre otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural basado en pocket-tts con speaker encoder Mimi modular; inferencia en WASM SIMD128 y WebGPU |
| Parametros totales | 9.781.792 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); pesos de referencia FP32 de 417,7 MB |
| Idiomas soportados | Indonesio (id / bahasa indonesia) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (model.q8.gguf, encoder.q8.gguf), safetensors (embeddings de voz), WASM (encoder de navegador) |

## Arquitectura y entrenamiento

El modelo se compone de dos piezas diferenciadas. Por un lado, el modelo TTS principal (`model.q8.gguf`, 128,7 MB) que sintetiza audio a 24 kHz mono con streaming en bloques de 80 ms. Por otro, un speaker encoder (`encoder.q8.gguf`, 39,1 MB) basado en Mimi que convierte 2,5 a 10 segundos de audio PCM en un embedding de voz almacenado como `.safetensors` de 155 a 307 KB. El encoder se ofrece también compilado a WebAssembly con SIMD128 (`anusvara_encoder_bg.wasm`, 3,0 MB) para ejecutar la clonación íntegramente en el navegador.

La cuantización Q8_0 reduce el peso del modelo TTS un 69 % respecto a FP32 (417,7 MB) y un 38 % respecto a un Q8 all-in-one de 206,2 MB, separando el encoder para que solo se descargue bajo demanda. No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El tokenizador específico de indonesio ocupa 666,8 KB.

## Capacidades

- Síntesis de voz en bahasa indonesia a 24 kHz mono con streaming cada 80 ms.
- Clonación de voz a partir de 2,5 a 10 segundos de audio (WAV, MP3, M4A, OGG o micrófono).
- Codificación de voz en navegador mediante WASM SIMD128, con generación de ficheros `.safetensors` reutilizables.
- Ejecución 100 % en cliente: navegador (WASM/WebGPU), Android y CPU de escritorio, sin servidor GPU ni API key.
- Caché offline en la Cache API del navegador: tras la primera descarga, las visitas posteriores no requieren red.
- Voz por defecto incluida (`default-voice.safetensors`, 307,3 KB).
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión ni audio de entrada más allá del audio usado para clonación.

## Casos de uso

- Lectura de contenidos web en indonesio: integración en el navegador mediante WASM para leer artículos o noticias en voz alta sin enviar texto a servidores externos, aprovechando la caché offline.
- Asistentes de accesibilidad en Android: síntesis de voz local para usuarios con discapacidad visual, con clonación de la propia voz del usuario a partir de unos segundos de grabación.
- Aplicaciones de aprendizaje de idiomas: generación de pronunciaciones en indonesio con voces personalizadas para prácticas de escucha y repetición.
- Sistemas de megafonía o avisos en kioscos y dispositivos edge: despliegue en CPU de escritorio o Android sin GPU, con latencia baja gracias al streaming de 80 ms.
- Privacidad en aplicaciones sanitarias o financieras: la clonación de voz se realiza en el dispositivo, de modo que las grabaciones no salen del terminal, lo que facilita el cumplimiento de requisitos de privacidad.
- Creación de voces sintéticas personalizadas para contenidos de vídeo o podcasts en indonesio: el usuario genera un fichero `.safetensors` de 155-307 KB que puede reutilizar y compartir; cien voces ocupan aproximadamente 20 MB.
- Demos web sin coste de servidor: aplicaciones estáticas alojadas en Hugging Face Spaces o CDN que ofrecen TTS y clonación sin backend GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el modo previsto; la inferencia se ejecuta en CPU o GPU integrada mediante WASM/WebGPU. El modelo TTS Q8 ocupa 128,7 MB y el encoder 39,1 MB.
- GPU recomendadas: no se especifican modelos concretos; el autor cita WebGPU en navegador, Android y CPU de escritorio.
- Cabe en GPU de consumo: sí, por tamaño (menos de 200 MB en disco), aunque no se documentan pruebas con tarjetas concretas como RTX 4090 o similares.
- Opciones de despliegue: navegador con WASM SIMD128 y WebGPU, Android, CPU de escritorio; el formato GGUF permite, en principio, otros runners compatibles, aunque la información disponible solo detalla el flujo WASM.
- Latencia y throughput: la codificación de voz en navegador tarda aproximadamente 3 segundos para 2,5-10 segundos de audio; el streaming de salida es de 80 ms por bloque. No se proporcionan cifras de throughput de síntesis.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Despliegue |
|---|---|---|---|---|---|
| ANUSvara.iD | 9,78 M | No disponible | Indonesio | Apache 2.0 | Navegador WASM/WebGPU, Android, CPU |
| TTS neurales de clonación de voz habituales (referencia del autor) | No disponible | No disponible | Multilingüe | Variable | Servidor GPU; 1,5-5 GB |
| Modelos pocket-tts genéricos | No disponible | No disponible | Variable | Variable | Edge/CPU |

La comparación se limita a los datos que aporta el propio autor: frente a los TTS de clonación de voz convencionales de 1,5 a 5 GB con servidor GPU, ANUSvara.iD es entre 10 y 30 veces más pequeño y funciona sin servidor. No se dispone de datos de benchmarks que permitan comparar calidad objetiva con alternativas concretas.

## Limitaciones y advertencias

- Solo soporta bahasa indonesia; no hay capacidades multilingües documentadas.
- No se han publicado benchmarks de calidad, inteligibilidad ni similitud de voz clonada.
- El riesgo de alucinación en TTS se traduce en posibles errores de pronunciación o prosodia; no hay evaluación publicada al respecto.
- La clonación de voz plantea riesgos de suplantación y uso indebido; aunque la licencia Apache 2.0 permite uso comercial, el despliegue debe gestionar consentimiento y marcas de agua o detección de voz sintética.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no existe validación comunitaria ni soporte contrastado.
- La información sobre entrenamiento, dataset y contexto es inexistente en la model card.
- El despliegue fuera del flujo WASM documentado (por ejemplo, vLLM o llama.cpp) no está verificado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yidelink/ANUSvara.iD
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/yidelink/ANUSvara.iD-Demo

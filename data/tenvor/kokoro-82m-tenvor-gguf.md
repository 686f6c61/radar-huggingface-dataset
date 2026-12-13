# Tenvor/Kokoro-82M-Tenvor-GGUF

## Resumen

Kokoro-82M-Tenvor-GGUF es una conversion al formato GGUF del modelo de sintesis de voz Kokoro-82M, desarrollado originalmente por hexgrad y redistribuido por Tenvor Compute. Se trata de un modelo de text-to-speech (TTS) de pesos abiertos, con 5.815.552 parametros y una licencia Apache 2.0, pensado para inferencia local mediante llama.cpp. La relevancia de esta ficha radica en que permite ejecutar un sintetizador de voz de calidad en hardware modesto, sin depender de servicios en la nube, a traves de una API compatible con OpenAI.

La conversion no incluye fine-tuning: Tenvor ha transformado el checkpoint original y las 54 voces predefinidas a un par de archivos GGUF (modelo de texto en f32 y proyector multimodal en f16) que deben cargarse conjuntamente. El modelo genera audio mono a 24 kHz y esta orientado exclusivamente al idioma ingles, con soporte para variantes estadounidense y britanica mediante el front end de texto embebido.

El interes practico esta en su tamano reducido (0,3 GB de repositorio) y en la posibilidad de desplegarlo en CPU o GPU consumer con llama.cpp, ofreciendo una alternativa local a APIs comerciales de TTS. No obstante, la model card advierte que las voces de idiomas distintos del ingles no convierten texto nativo de forma correcta sin un front end adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS de Kokoro (arquitectura no detallada en la informacion disponible); pesos divididos en modelo de texto y proyector multimodal |
| Parametros totales | 5.815.552 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f32 (modelo de texto), f16 (proyector multimodal) |
| Idiomas soportados | Ingles (en-us, en-gb); el front end embebido no convierte texto nativo de otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo original Kokoro-82M mas alla de que se distribuye en dos componentes: un modelo de texto (`kokoro-82m-f32.gguf`, 61.774.304 bytes) que incluye diccionarios de pronunciacion inglesa y una plantilla de fonemas, y un proyector multimodal (`mmproj-kokoro-82m-f16.gguf`, 208.456.544 bytes) que contiene el proyector de voz, el decodificador y 54 tablas de vectores de estilo de voz. Esta separacion es caracteristica de los modelos multimodales en llama.cpp, donde el proyector adapta la salida del modelo base al espacio de audio.

No se han publicado en la informacion proporcionada detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La conversion fue realizada por Tenvor Compute el 13 de diciembre de 2026 con llama.cpp `59b71652`, gguf-py, Python 3.14.4, PyTorch 2.11.0+cpu, transformers 5.26.0, Misaki 0.9.4 y NLTK 3.9.2, sin fine-tuning adicional. El modelo base conserva la etiqueta Apache 2.0 del publicador original, y los componentes embebidos mantienen sus licencias respectivas segun ATTRIBUTIONS.md.

## Capacidades

- Sintesis de voz a partir de texto en ingles, con salida WAV mono a 24 kHz.
- Soporte de 54 voces predefinidas: 20 de ingles estadounidense, 8 de ingles britanico y 26 etiquetadas como japones, mandarin, espanol, frances, hindi, italiano y portugues de Brasil.
- Para las 26 voces no inglesas, el front end embebido no convierte texto nativo: el texto se pasa como fonemas, por lo que el habla en ingles con esas voces es experimental.
- API HTTP compatible con el endpoint `/v1/audio/speech` de OpenAI, con extension `lang` para seleccionar `en-us` o `en-gb` en el servidor local.
- Generacion determinista no garantizada: renders repetidos pueden diferir.
- No se mencionan capacidades de tool calling, agentes, vision, audio de entrada ni razonamiento multi-paso; el modelo es exclusivamente TTS.

## Casos de uso

- **Atencion al cliente automatizada**: el modelo puede generar respuestas habladas en ingles para sistemas IVR o chatbots telefonicos, sirviendo audio WAV a 24 kHz desde un servidor local llama.cpp sin coste por caracter. Es adecuado por su baja latencia en CPU y su API compatible con OpenAI.
- **Lectura de articulos y accesibilidad**: conversion de texto a voz para aplicaciones de lectura de pantalla o podcasts generados, usando las voces `af_heart` o variantes britanicas segun la audiencia. El tamano reducido permite ejecutarlo en un portatil.
- **Generacion de audiolibros y narracion**: sintesis de pasajes largos con voces predefinidas, etiquetando claramente el audio como sintetico. Requiere revisar pronunciacion y ritmo en nombres propios y abreviaturas, como advierte la model card.
- **Prototipado de asistentes de voz**: integracion en pipelines de desarrollo con llama.cpp para probar interacciones habladas sin depender de APIs externas, usando el endpoint compatible con OpenAI para sustituir rapidamente un proveedor cloud.
- **Pruebas de calidad de TTS en investigacion**: evaluacion comparativa de voces y prosodia en ingles americano y britanico, con la posibilidad de verificar checksums de cada tensor de voz mediante `voices.json`.
- **Generacion de avisos y anuncios automatizados**: produccion de mensajes de voz para sistemas de megafonia, notificaciones o demos, con salida WAV lista para reproducir y sin necesidad de GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,3 GB y los pesos suman aproximadamente 270 MB, por lo que cabe en GPU consumer con 2 GB o menos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) o incluso CPU, dado el reducido tamano del modelo.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con al menos 1-2 GB de VRAM libre.
- Opciones de despliegue: llama.cpp mediante `llama-server` con los flags `-m kokoro-82m-f32.gguf --mmproj mmproj-kokoro-82m-f16.gguf`; requiere una version de llama.cpp con soporte Kokoro (commit `59b71652` o posterior).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Kokoro-82M-Tenvor-GGUF | 5,8 M | No disponible | Ingles (front end embebido) | Apache 2.0 | GGUF |
| Kokoro-82M (original, hexgrad) | 82 M (segun nombre) | No disponible | Ingles y otros con front end | Apache 2.0 | Safetensors / PyTorch |
| Alternativas TTS comerciales | No disponible | No disponible | Multiples | Propietaria | API |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparativa se limita a parametros, licencia y formato; el modelo original de hexgrad se distribuye en formato PyTorch y requiere un runtime distinto, mientras que esta conversion esta optimizada para llama.cpp.

## Limitaciones y advertencias

- El front end de texto embebido solo soporta ingles americano y britanico; las 26 voces de otros idiomas no convierten texto nativo y su uso en ingles es experimental.
- Riesgo de pronunciacion incorrecta en nombres propios, abreviaturas y pasajes largos; se recomienda revisar el audio antes de publicarlo.
- Los renders repetidos pueden diferir, por lo que no es adecuado para aplicaciones que exijan audio bit a bit identico.
- La model card exige etiquetar claramente el audio como sintetico y no implicar que una persona real lo ha hablado o respaldado.
- La licencia Apache 2.0 se hereda del publicador original, pero los componentes embebidos conservan sus propias licencias; es necesario revisar ATTRIBUTIONS.md antes de uso comercial.
- No se detallan sesgos conocidos ni limitaciones de contexto en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tenvor/Kokoro-82M-Tenvor-GGUF
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Checkpoint original referenciado: https://huggingface.co/hexgrad/Kokoro-82M/tree/f3ff3571791e39611d31c381e3a41a3af07b4987
- llama.cpp (rama con soporte Kokoro): https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
- Archivo de atribuciones: ATTRIBUTIONS.md (incluido en el repositorio)
- Listado de voces: voices.json (incluido en el repositorio)

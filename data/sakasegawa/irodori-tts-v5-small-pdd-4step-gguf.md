# sakasegawa/Irodori-TTS-v5-Small-PDD-4step-GGUF

## Resumen

Irodori-TTS-v5-Small-PDD-4step-GGUF es una cuantización en formato GGUF de un sistema de síntesis de voz (text-to-speech) japonés desarrollado originalmente por DeNA (dena-ai) y destilado por Aratako mediante Parallel Decoding Distillation a 4 pasos de muestreo. El paquete lo publica el usuario sakasegawa empaquetando el modelo de 1.300 millones de parámetros junto con su códec de audio (Semantic-DACVAE-Japanese-32dim) y dos decodificadores destilados de 48 kHz en archivos GGUF propios del motor speech.cpp.

La relevancia de esta ficha radica en que no es un GGUF estándar de llama.cpp: su disposición interna pertenece a speech.cpp 0.19.0 o superior, por lo que herramientas como llama.cpp, LM Studio u Ollama no pueden cargarlo. El modelo genera voz japonesa en 4 pasos de muestreo con la guía (guidance) aprendida en los pesos, a partir de una voz de referencia, una descripción textual de la voz o una voz elegida por el propio modelo, y admite etiquetas en el texto para dirigir la prosodia.

Con 1.305.031.158 parámetros y archivos que van de 1,22 GB (Q4_K) a 2,85 GB (F16), está pensado para inferencia local en GPU de consumo, con licencia MIT y soporte exclusivo del idioma japonés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de TTS con códec Semantic-DACVAE-Japanese-32dim y decodificadores destilados; arquitectura interna no detallada) |
| Parámetros totales | 1.305.031.158 |
| Parámetros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (soporta párrafos de hasta un minuto por petición) |
| Tipos de cuantización | Q8_0, F16, Q6_K, Q5_K, Q4_K |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT (el códec base incluye Apache 2.0) |
| Formato de pesos | GGUF (formato propio de speech.cpp, no compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Irodori-TTS-v5-Small-PDD-4step de dena-ai, una variante de Irodori-TTS v5-Small de Aratako destilada con Parallel Decoding Distillation hasta reducir la generación a 4 pasos de muestreo. En cada archivo GGUF se empaquetan tres componentes: el modelo principal de 1,3B parámetros, el códec Semantic-DACVAE-Japanese-32dim (de Aratako) y dos decodificadores destilados por DeNA a partir del códec original (dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder), que convierten el mismo latente en audio de 48 kHz con menos canales y mayor velocidad.

La innovación técnica destacable es doble. Por un lado, la destilación por decodificación paralela reduce los pasos de muestreo a 4 manteniendo la precisión de lectura de v5-Small y con la guía aprendida en los pesos (sin necesidad de clasificador libre de guía externo). Por otro lado, los decodificadores destilados aceleran la parte del pipeline que más tiempo consume en GPU, elevando el RTFx. En las cuantizaciones Q6_K, Q5_K y Q4_K, las matrices cuyas filas no son bloques completos de 256 valores se almacenan en Q8_0, y las proyecciones down de la FFN de los codificadores de hablante y prefijo, cuyas filas no son bloques completos de 32, se guardan en F16. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Síntesis de voz en japonés en 4 pasos de muestreo con guía integrada en los pesos.
- Clonación de voz a partir de una grabación de referencia (se genera un archivo de voz con `speech voice` y se reutiliza en peticiones posteriores).
- Control de la voz mediante descripción textual (por ejemplo, "明るく元気な若い女性").
- Selección automática de voz por parte del modelo cuando no se especifica ninguna.
- Control de la prosodia mediante etiquetas escritas en el texto (por ejemplo, `[cheerful, animated]`).
- Instrucciones de estilo de habla adicionales mediante el parámetro `--instructions`.
- Generación de párrafos de hasta un minuto en una sola petición.
- Continuación de una grabación manteniendo su voz.
- Selección del decodificador de códec (`codec_decoder`: `original` o los destilados, como `w384-48k`) para priorizar velocidad o fidelidad.
- Servidor HTTP compatible con la API de voz de OpenAI (`speech serve`) y página web de prueba (`--open`).
- No dispone de tool calling, razonamiento multi-paso ni capacidades de visión o audio de entrada más allá de la voz de referencia.

## Casos de uso

- Audiolibros y narración en japonés: el modelo acepta párrafos de hasta un minuto por petición y permite fijar una voz de referencia con `speech voice`, de modo que se puede narrar un capítulo completo manteniendo consistencia de timbre entre fragmentos.
- Atención al cliente automatizada en japonés: el servidor HTTP compatible con la API de voz de OpenAI permite integrarlo en un pipeline de IVR o chatbot que convierta las respuestas de texto en audio, eligiendo el decodificador destilado `w384-48k` para reducir latencia en conversaciones en tiempo real.
- Doblaje y locución con control de estilo: las etiquetas en el texto y el parámetro `--instructions` permiten dirigir la interpretación (tono alegre, habla calmada) sin regrabar, útil para vídeos, anuncios o contenido educativo.
- Prototipado de asistentes de voz en local: con archivos de 1,22 a 2,85 GB, cabe en GPU de consumo y permite desarrollar y probar experiencias de voz japonesas sin depender de APIs en la nube.
- Accesibilidad y lectura de contenido: conversión de artículos, documentación o notificaciones a audio en japonés con una voz descrita en palabras, sin necesidad de disponer de grabaciones de referencia.
- Generación de voces sintéticas para videojuegos o contenidos interactivos: la capacidad de continuar una grabación en su misma voz y de elegir voz por descripción facilita crear diálogos de personajes con identidad vocal estable.
- Investigación en TTS y evaluación de cuantizaciones: los cinco tipos de cuantización (Q4_K a F16) con sus hashes SHA-256 y los JSON de `speech info` permiten comparar calidad y velocidad de inferencia en un mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación sobre 20 frases con semilla 1 usando el archivo Q8_0, pero el texto proporcionado está truncado y no incluye las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 1,2 GB (Q4_K, archivo de 1,22 GB) y 2,9 GB (F16, archivo de 2,85 GB), más el espacio de trabajo del runtime; el códec y los decodificadores van en F32 dentro de cada archivo.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU con 4 GB o más de VRAM debería poder cargar las cuantizaciones bajas.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas de gama media y alta con 4-8 GB de VRAM (por ejemplo, series RTX 3060, 4060 o superiores), aunque no se detallan modelos concretos.
- Opciones de despliegue: exclusivamente speech.cpp 0.19.0 o superior (CLI `speech tts`, `speech voice`, `speech serve` con API HTTP compatible con OpenAI). No es compatible con llama.cpp, LM Studio, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card indica que el decodificador consume la mayor parte del tiempo de síntesis en GPU y que los decodificadores destilados mejoran el RTFx, pero sin cifras en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Irodori-TTS-v5-Small-PDD-4step-GGUF (esta ficha) | 1,3B | no disponible (hasta 1 min de audio por petición) | no disponible | MIT | GGUF para speech.cpp |
| dena-ai/Irodori-TTS-v5-Small-PDD-4step | no disponible | no disponible | referencia de precisión de lectura de v5-Small | no disponible | Hugging Face (formato original) |
| Aratako/Irodori-TTS v5-Small | no disponible | no disponible | no disponible | no disponible | GitHub (Aratako/Irodori-TTS) |
| Aratako/Semantic-DACVAE-Japanese-32dim | no disponible | no disponible | no disponible | Apache 2.0 (modelo base del códec) | Hugging Face |

No se dispone de datos suficientes para comparar con otros sistemas de TTS japoneses de la misma categoría.

## Limitaciones y advertencias

- Compatibilidad restringida: los archivos solo funcionan en speech.cpp 0.19.0 o superior; llama.cpp, LM Studio, Ollama y otros lectores de GGUF no pueden ejecutarlos.
- Solo japonés: el modelo está entrenado y etiquetado únicamente para el idioma japonés.
- Riesgo de alucinación y artefactos de audio: no hay datos publicados sobre tasas de error de pronunciación, omisiones o artefactos en las cuantizaciones bajas (Q4_K, Q5_K).
- Sesgos: no se documentan sesgos de voz (género, edad, acento) ni la composición del dataset de entrenamiento.
- Licencia: el modelo, el códec y los decodificadores destilados son MIT, pero el modelo base del códec es Apache 2.0; conviene revisar ambas licencias antes de uso comercial.
- Uso indebido de clonación de voz: la capacidad de clonar voces a partir de grabaciones exige consentimiento y cumplimiento normativo en producción.
- Longitud: las peticiones están pensadas para párrafos de hasta un minuto; no se documenta el comportamiento con entradas más largas.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de robustez en producción.

## Enlaces

- Hugging Face: https://huggingface.co/sakasegawa/Irodori-TTS-v5-Small-PDD-4step-GGUF
- Modelo base principal: https://huggingface.co/dena-ai/Irodori-TTS-v5-Small-PDD-4step
- Decodificadores destilados: https://huggingface.co/dena-ai/Semantic-DACVAE-Japanese-32dim-Distilled-Decoder
- Códec base: https://huggingface.co/Aratako/Semantic-DACVAE-Japanese-32dim
- Repositorio Irodori-TTS: https://github.com/Aratako/Irodori-TTS
- speech.cpp: https://github.com/nyosegawa/speech.cpp
- Instalación de speech.cpp: https://github.com/nyosegawa/speech.cpp#install
- Documentación de Irodori-TTS en speech.cpp: https://github.com/nyosegawa/speech.cpp/blob/main/docs/models/irodori-tts.md#irodori-tts-v5
- Documentación de la CLI: https://github.com/nyosegawa/speech.cpp/blob/main/docs/cli.md
- Documentación del servidor: https://github.com/nyosegawa/speech.cpp/blob/main/docs/server.md

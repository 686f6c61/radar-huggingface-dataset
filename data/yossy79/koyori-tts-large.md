# yossy79/Koyori-TTS-Large

## Resumen

Koyori-TTS Large es un sistema de síntesis de voz (text-to-speech) en japonés desarrollado por el autor yossy, que genera audio a 24 kHz en mono con la voz de la personaje Tsukuyomi-chan (CV. Rei Yumesaki). El modelo combina un estimador de lectura y acento basado en Mecari con un modelo acústico de aproximadamente 6,71 millones de parámetros y un vocoder LF-DDSP implementado en C++, todo ejecutado mediante ONNX Runtime. Su principal atractivo es que funciona íntegramente en CPU y de forma offline tras la instalación, sin necesidad de GPU.

El modelo se distribuye como un paquete Python (wheel `koyori_tts-0.1.0rc5`) para Windows x86-64 y Linux x86-64, con dependencia de Python 3.12, Node.js 24 y extensiones de CPU AVX2/FMA3. Está pensado para aplicaciones de lectura en japonés donde el coste de inferencia y la latencia importan: en pruebas del autor alcanza una mediana de 22,48 ms por frase en un Ryzen 7 8840U, lo que supone unas 111,9 veces el tiempo real.

Es relevante ahora porque demuestra que un TTS japonés de calidad razonable puede desplegarse en hardware de consumo sin GPU, compitiendo en velocidad con alternativas ONNX como tiny-voca-ja, aunque con una licencia específica y condiciones de atribución para el audio generado que deben revisarse antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo acústico + vocoder LF-DDSP (C++), con estimador de lectura/acento Mecari; inferencia vía ONNX Runtime |
| Parametros totales | Aproximadamente 6,71 millones (modelo acústico) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (síntesis por frase; las frases largas se dividen) |
| Tipos de cuantizacion | No disponible (se distribuye en formato ONNX) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Koyori Model License 1.0 (código y LF-DDSP bajo Apache 2.0; documentación bajo CC BY 4.0) |
| Formato de pesos | ONNX (con wheel Python y binario C++ para el vocoder) |

## Arquitectura y entrenamiento

Koyori-TTS Large separa el proceso en tres etapas: un estimador de lectura y acento (Mecari) que convierte el texto japonés en fonemas con acento, un modelo acústico de unos 6,71 millones de parámetros que predice la duración de los fonemas y emite, cada 128 muestras, un valor de tono, 12 bandas de periodicidad y 257 valores de envolvente espectral, y un vocoder LF-DDSP en C++ que combina señal periódica y ruido para reconstruir la onda a 24 kHz. La inferencia se ejecuta con ONNX Runtime y el vocoder en un hilo único.

El entrenamiento se realizó en dos fases: preentrenamiento con 7.647 frases de voz sintética en japonés y ajuste posterior con 100 grabaciones del corpus Tsukuyomi-chan Vol. 1. La supervisión combina tono, periodicidad y alineamiento extraídos de las grabaciones, junto con el error espectral de la forma de onda sintetizada. No se mencionan técnicas de RLHF ni DPO; el ajuste se basa en pérdidas de reconstrucción acústica. El autor indica que la lectura y el acento presentan margen de mejora en nombres propios, números, extranjerismos y desvoceado de vocales.

## Capacidades

- Generación de voz en japonés a 24 kHz, mono, a partir de texto plano.
- Estimación automática de lectura (furigana) y acento mediante Mecari; expone la lectura analizada en la API Python (`analyze`).
- Control de pausas: aproximadamente 120 ms en comas y 235 ms entre frases separadas por punto.
- Tratamiento de separadores de miles en números como parte de la lectura.
- Síntesis offline en CPU tras la primera descarga, con modo `local_files_only` y `--offline`.
- API Python (`Koyori.from_pretrained`, `synthesize`, `save`, `analyze`) y CLI (`koyori-tts`).
- No incluye clonación de voz, control emocional, salida multilingüe ni tool calling.

## Casos de uso

- Lectura de noticias o artículos en japonés: el modelo sintetiza frases individuales con pausas naturales entre comas y puntos, adecuado para generar audio de boletines o resúmenes en un servidor sin GPU.
- Asistentes de voz embebidos en electrónica: al ejecutarse en CPU con AVX2/FMA3 y ocupar un paquete de unos 0,1 GB, puede integrarse en dispositivos como Raspberry Pi o mini-PC para avisos y confirmaciones en japonés.
- Audiolibros y contenido narrado: la velocidad (más de 100 veces el tiempo real en Ryzen 7 8840U) permite procesar textos largos por lotes y generar capítulos completos en minutos.
- Sistemas de accesibilidad para aplicaciones japonesas: lectura de pantallas, notificaciones o mensajes en interfaces donde no se quiere depender de servicios TTS en la nube.
- Prototipado de videojuegos o visual novels: la voz de Tsukuyomi-chan encaja en proyectos de fans o demos con personajes de ese universo, siempre respetando las condiciones de atribución.
- Pruebas de pipelines de audio y benchmarking: el repositorio incluye scripts de medición (`tests/bench.py`, `tests/comparison.csv`) que sirven como referencia para comparar TTS en CPU.
- Generación de locuciones para vídeos y redes sociales: el autor permite uso comercial con atribución visible (nombre del software, desarrollador y hablante) en la descripción o el propio contenido.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad en un Ryzen 7 8840U con Windows, sobre 16 frases y 96 mediciones tras calentamiento, con 3 hilos para la inferencia y 1 hilo para el vocoder C++:

| TTS | Inferencia | Mediana | P95 | Tiempo real |
|---|---|---:|---:|---:|
| Koyori-TTS Large | ONNX + C++ | 22,48 ms | 29,27 ms | 111,9x |
| tiny-voca-ja v4 | ONNX | 53,18 ms | 81,01 ms | 65,0x |
| Tiny Voca Tsukuyomi-chan | ONNX | 45,29 ms | 61,55 ms | 61,9x |

En la medición aislada del wheel se reporta una mediana de 26,62 ms y P95 de 35,11 ms (95,3x tiempo real). No se han publicado resultados de benchmarks de calidad subjetiva (MOS) ni comparativas de inteligibilidad en la información disponible.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo acústico y el vocoder se ejecutan en CPU.
- CPU: se ha verificado en Windows x64 y Ubuntu x86-64 (WSL) con AVX2 y FMA3; se recomienda un procesador de escritorio o portátil moderno.
- GPU: no aplica; no se documenta soporte CUDA.
- Software: Python 3.12 de 64 bits y Node.js 24 en el PATH; el paquete se instala como wheel `koyori_tts-0.1.0rc5`.
- Despliegue: CLI `koyori-tts`, API Python `Koyori` y modo offline con caché local; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un TTS).
- Latencia y throughput: mediana de 22,48 ms por frase y P95 de 29,27 ms en Ryzen 7 8840U; más de 100 veces el tiempo real.
- Almacenamiento: el repositorio ocupa aproximadamente 0,1 GB, más los recursos de Mecari descargados en la primera ejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento (mediana CPU) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Koyori-TTS Large | TTS japonés ONNX + C++ | ~6,71 M (acústico) | No aplica | 22,48 ms (111,9x) | Koyori Model License 1.0 | Hugging Face |
| tiny-voca-ja v4 | TTS japonés ONNX | No disponible | No aplica | 53,18 ms (65,0x) | No disponible | Hugging Face |
| Tiny Voca Tsukuyomi-chan | TTS japonés ONNX | No disponible | No aplica | 45,29 ms (61,9x) | No disponible | Hugging Face |

La comparativa se limita a velocidad en el mismo equipo; no hay datos públicos de calidad (MOS) que permitan ordenar los modelos por naturalidad.

## Limitaciones y advertencias

- Solo sintetiza japonés; no hay soporte multilingüe.
- La lectura y el acento fallan con cierta frecuencia en nombres propios, números, extranjerismos y casos de desvoceado de vocales.
- Las frases largas se dividen internamente, lo que puede introducir pausas no deseadas en los cortes.
- El modelo es no oficial respecto a Tsukuyomi-chan y usa su corpus bajo condiciones específicas.
- La licencia Koyori Model License 1.0 permite uso comercial, pero el audio generado está sujeto a prohibiciones: no se puede usar para criticar o atacar a personas, para propaganda política, religiosa o ideológica, para contenido sensible sin clasificación, ni para permitir que terceros reutilicen la voz.
- Es obligatorio incluir créditos visibles (nombre del software, desarrollador y hablante) al publicar audio o productos que lo incorporen; en uso personal, investigación o electrónica no se exige.
- No se distribuyen los WAV de muestra como material reutilizable.
- Al ser una versión `0.1.0rc5`, la API y el empaquetado pueden cambiar.
- No hay datos publicados de sesgos, robustez ante texto adversario ni evaluación de calidad perceptual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yossy79/Koyori-TTS-Large
- Licencia del modelo: https://huggingface.co/Yossy79/Koyori-TTS-Large/blob/main/LICENSE-model.md
- Condiciones de uso del audio: https://huggingface.co/Yossy79/Koyori-TTS-Large/blob/main/NOTICE.md
- Corpus Tsukuyomi-chan: https://tyc.rei-yumesaki.net/material/corpus/
- Términos de la licencia de personaje: https://tyc.rei-yumesaki.net/about/terms/
- Plantilla de créditos: https://tyc.rei-yumesaki.net/wp-content/uploads/tsukuyomi-chan_credit_template1.html
- Foro de discusión: https://huggingface.co/Yossy79/Koyori-TTS-Large/discussions
- tiny-voca-ja v4: https://huggingface.co/gachimoto/tiny-voca-ja
- Tiny Voca Tsukuyomi-chan: https://huggingface.co/ayousanz/tiny-voca-ja-tsukuyomi-chan

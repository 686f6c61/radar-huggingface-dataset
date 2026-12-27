# ttsfree/mirror-openvoiceos-model-exports-hifigan-be_by-common

## Resumen

`hifigan-be_by-common` es un vocoder HiFi-GAN en formato ONNX para sintesis de voz en bielorruso (`be-BY`), desarrollado originalmente por Coqui dentro del proyecto Coqui TTS (version 0.16.6) y empaquetado para la biblioteca `phoonnx` por OpenVoiceOS Model Exports. El modelo no genera voz por si mismo: convierte espectrogramas en audio, y se usa junto a un modelo acustico como `glowtts-be_by-common-graphemes`.

El repositorio analizado es un espejo sin modificaciones de los archivos de ejecucion de `OpenVoiceOS-Model-Exports/hifigan-be_by-common`, publicado por `ttsfree` para que las voces de TTSFree4U sigan funcionando si el repositorio original se mueve. Contiene un unico archivo `model.onnx` de 55.743.657 bytes (aproximadamente 53,2 MiB, con el repositorio ocupando unos 0,1 GB).

Su relevancia es practica: permite ejecutar TTS bielorruso en navegador o en entornos sin las dependencias completas de Coqui TTS, usando un unico artefacto ONNX verificable por SHA-256 y con licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vocoder HiFi-GAN (Coqui TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de audio, no de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | bielorruso (`be`, voz `be-BY`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`model.onnx`) |

## Arquitectura y entrenamiento

HiFi-GAN es un vocoder generativo basado en redes convolucionales, no un transformer. En este caso, el modelo upstream lo proporciona Coqui en la version 0.16.6 de su lista de modelos (`vocoder_models--be--common-voice--hifigan.zip`) y corresponde a una voz bielorrusa entrenada por el proyecto Coqui TTS sobre datos de habla de Mozilla Common Voice, segun las notas de atribucion de TTSFree4U.

El artefacto se exporta a ONNX para su uso con `phoonnx`, la biblioteca de TTS en ONNX de TigreGotico. No se documentan en la informacion disponible el numero de tokens, la composicion exacta del dataset, el uso de RLHF/DPO ni innovaciones tecnicas adicionales del entrenamiento. El espejo mantiene la revision fijada `afb31a5bee83ea5744376f42f7e67ae39fda2605` del repositorio original y verifica el `model.onnx` con SHA-256 `8dc46f00e606af4c02024f8ecf94e263003c910e2a60d33c12b4fe6754570712`.

## Capacidades

- Conversion de espectrogramas a audio: es el proposito unico del modelo.
- Integracion con el modelo acustico `glowtts-be_by-common-graphemes`, que produce los espectrogramas que este vocoder convierte en audio.
- Ejecucion en Python mediante `phoonnx` y en el entorno de OVOS (OpenVoiceOS).
- Distribucion en un unico archivo ONNX, pensado para aplicaciones orientadas a navegador o a despliegues ligeros.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni vision.
- No dispone de capacidades multilingues: la unica lengua documentada es el bielorruso (`be-BY`).

## Casos de uso

- Sintesis de voz en bielorruso en aplicaciones web: al ser un ONNX autocontenido, se puede cargar en el navegador junto a un modelo acustico compatible para leer texto en bielorruso sin infraestructura servidor.
- Asistentes de voz en OpenVoiceOS: `phoonnx` lo descarga automaticamente con cada voz, por lo que un asistente de voz local en bielorruso puede reproducir respuestas habladas sin configuracion adicional de vocoder.
- Lectura de articulos o noticias en catalogo digital: se generan espectrogramas con GlowTTS a partir del texto normalizado con `scriptconv` y se convierten a audio con este vocoder para creacion de contenido en bielorruso.
- Procesado por lotes de textos para audio: el modelo puede encadenarse en un pipeline offline de TTS para generar locuciones de un corpus bielorruso.
- Aplicaciones de accesibilidad: locucion de interfaces y documentos para usuarios bielorrusos en aplicaciones sin conexion.
- Replica de voces de TTSFree4U: el espejo garantiza que las voces existentes del servicio continuen operativas si cambia el repositorio origen, gracias a la revision fijada y a las sumas SHA-256 verificadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Memoria necesaria: el archivo `model.onnx` ocupa aproximadamente 53,2 MiB, por lo que la huella en memoria es muy reducida en comparacion con modelos de lenguaje; no se documenta una estimacion de VRAM separada.
- GPU: al ser un modelo pequeno basado en convoluciones, puede ejecutarse en CPU y en cualquier GPU consumer moderna (por ejemplo, RTX 3090, RTX 4090); no se documentan pruebas sobre A100 o H100.
- Cabe sin problemas en GPU consumer e incluso en entornos sin GPU dedicada.
- Opciones de despliegue: `phoonnx` en Python y OVOS, y ejecucion directa de ONNX Runtime en navegador o servidor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia |
|---|---|---|---|---|
| `hifigan-be_by-common` (este, via phoonnx) | Vocoder HiFi-GAN | bielorruso (`be-BY`) | ONNX | CC BY-SA 4.0 |
| `glowtts-be_by-common-graphemes` | Modelo acustico Glow-TTS complementario | bielorruso | no disponible | no disponible |
| Vocoders de la coleccion PhoONNX | Vocoders HiFi-GAN | otros idiomas | ONNX | ver cada modelo |
| Vocoder original de Coqui TTS v0.16.6 | HiFi-GAN | bielorruso | contenedor original de Coqui | CC-BY-SA 4.0 (segun lista de Coqui) |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada. La comparacion se limita a disponibilidad, formato y licencia.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica como modelo de texto; no obstante, la calidad de la voz depende de la calidad del dataset Common Voice y puede degradarse con texto fuera del dominio.
- El modelo solo produce audio a partir de espectrogramas: no realiza normalizacion de texto ni fonemizacion, tareas que corresponden a `scriptconv` y al modelo acustico.
- Unica lengua documentada: bielorruso (`be-BY`); no hay soporte para otros idiomas.
- La licencia CC BY-SA 4.0 impone atribucion y compartir bajo la misma licencia las obras derivadas; conviene revisar el cumplimiento antes de uso comercial.
- Los derechos corresponden a los autores originales (Coqui, OpenVoiceOS Model Exports); el espejo no anade licencia nueva ni garantias de mantenimiento.
- Repositorio espejo con 0 descargas y 0 likes: no hay evidencia de pruebas por la comunidad.
- El espejo fija la revision `afb31a5bee83ea5744376f42f7e67ae39fda2605`; correcciones o mejoras posteriores en el origen no se reflejaran automaticamente.

## Enlaces

- [Repositorio del espejo ttsfree/mirror-openvoiceos-model-exports-hifigan-be_by-common](https://huggingface.co/ttsfree/mirror-openvoiceos-model-exports-hifigan-be_by-common)
- [Repositorio origen OpenVoiceOS-Model-Exports/hifigan-be_by-common](https://huggingface.co/OpenVoiceOS-Model-Exports/hifigan-be_by-common)
- [Modelo acustico complementario glowtts-be_by-common-graphemes](https://huggingface.co/Phoonnx/glowtts-be_by-common-graphemes)
- [Modelo original de Coqui TTS (vocoder bielorruso, HiFi-GAN)](https://github.com/coqui-ai/TTS/releases/download/v0.16.6/vocoder_models--be--common-voice--hifigan.zip)
- [Biblioteca phoonnx](https://github.com/TigreGotico/phoonnx)
- [Biblioteca scriptconv](https://github.com/TigreGotico/scriptconv)
- [Coleccion de vocoders de PhoONNX](https://huggingface.co/collections/Phoonnx/vocoders-6af8eab202014765d7fce3c9)
- [TTSFree4U](https://ttsfree4u.vercel.app)

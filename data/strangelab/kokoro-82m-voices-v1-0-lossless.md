# strangelab/kokoro-82m-voices-v1.0-lossless

## Resumen

`strangelab/kokoro-82m-voices-v1.0-lossless` no es un modelo de lenguaje propiamente dicho, sino un banco de voces empaquetado para el motor de síntesis de voz Kokoro. Se trata de una recompresión sin pérdida del fichero `voices-v1.0.bin` que distribuye el paquete Python `kokoro-onnx`, que a su vez contiene los 54 presets de voz (embeddings de estilo) del modelo TTS `hexgrad/Kokoro-82M`. El autor, Strange Lab, reorganiza el almacenamiento de los arrays NumPy en orden column-major y aplica compresión ZIP LZMA, reduciendo el tamaño de 28,21 MB a 17,69 MB sin alterar ni un solo valor float32.

El interés práctico es inmediato para quien despliegue TTS local en entornos con poco ancho de banda o almacenamiento: el banco compacto más el grafo ONNX INT8 pasa de 142,33 MB a 131,81 MB totales. El precio a pagar es la latencia de búsqueda por nombre, que sube de 0,19 ms a 47 ms en un Apple M4, algo irrelevante si se decodifica la voz una vez y se reutiliza el array.

El modelo subyacente, Kokoro-82M, es un TTS de 82 millones de parámetros con arquitectura derivada de StyleTTS 2 e iSTFTNet, licencia Apache 2.0 y pesos publicados por Hexgrad. Esta ficha cubre el paquete de voces y, en la medida en que la información lo permite, el modelo base al que sirve.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Banco de embeddings de voz (arrays NumPy float32) para el TTS Kokoro, basado en StyleTTS 2 + iSTFTNet |
| Parametros totales | 82 M (modelo base Kokoro-82M); el banco de voces no tiene parámetros entrenables |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | El banco de voces es float32 sin pérdida; el grafo ONNX de síntesis se distribuye en INT8 |
| Idiomas soportados | El banco cubre voces de inglés americano y británico, francés y español según las pruebas del autor; el listado completo de idiomas del modelo base no está disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` con arrays NumPy en orden column-major y compresión ZIP LZMA (compatible con `kokoro-onnx`); grafo de síntesis en ONNX |

## Arquitectura y entrenamiento

Este repositorio no entrena nada: es un artefacto de empaquetado. El fichero `voices-v1.0.bin` contiene 54 arrays NumPy que codifican los estilos de voz de Kokoro v1.0; el autor los guarda en orden column-major y los comprime con LZMA dentro de un ZIP, de modo que al decodificar se recuperan exactamente los mismos 27.540 valores float32 que el fichero original, byte a byte. La verificación incluyó comparación de SHA-256 tras expandir el banco y pruebas de audio idénticas en cuatro lecturas (inglés US, inglés UK, francés y español) sobre dos instalaciones limpias de Python, con `kokoro-onnx` 0.6.1 e INT8 actual y 0.4.9 con el INT8 anterior, ambas sobre ONNX Runtime 1.32.0 en CPU.

El modelo base Kokoro-82M, según los créditos recogidos en la model card, deriva de StyleTTS 2 e iSTFTNet y se entrenó con fuentes como las grabaciones tnc de Koniwa (CC BY 3.0) y SIWIS (CC BY 4.0). No se detallan en la información disponible el número de tokens, la composición completa del dataset ni si hubo etapas de RLHF o DPO, algo por otra parte poco habitual en TTS.

## Capacidades

- Síntesis de voz offline a 24 kHz en mono, mediante el runtime `kokoro-onnx` y el grafo ONNX INT8.
- Acceso a 54 presets de voz empaquetados en un único fichero de 17,69 MB.
- Búsqueda de voz por nombre (`get_voice_style`) con decodificación bajo demanda.
- Reutilización del array decodificado para lecturas repetidas con la misma voz, evitando el coste de descompresión.
- Expansión reversible al banco original de 28,21 MB mediante `numpy.savez`, preservando el SHA-256.
- Integración con Pipecat 1.16.0 a través de `KokoroTTSService` con `voices_path` y `model_path`.
- Compatibilidad con modelos de síntesis que soportan marcas de duración (phoneme times idénticos según el autor).
- No ofrece tool calling, razonamiento multi-paso, visión ni audio de entrada: es exclusivamente un banco de estilos para TTS.

## Casos de uso

- Despliegue de TTS en dispositivos con almacenamiento limitado: el pack ahorra 10,53 MB por instalación frente al banco original, relevante en imágenes de contenedor, Raspberry Pi o aplicaciones de escritorio empaquetadas.
- Asistentes de voz offline en el borde: combinado con `kokoro-v1.0.int8.onnx`, permite síntesis local sin conexión en 131,81 MB totales, adecuado para entornos sin red o con requisitos de privacidad.
- Integración en pipelines de Pipecat: el servicio `KokoroTTSService` acepta el fichero compacto directamente vía `voices_path`, de modo que un agente conversacional puede arrancar con las 54 voces disponibles.
- Servicios de lectura por voz con voz fija: si la aplicación usa una sola voz (por ejemplo, `af_heart`), se decodifica una vez al arrancar y se reutiliza el array, eliminando el impacto de los 47 ms de lookup.
- Distribución de aplicaciones de accesibilidad: lectores de pantalla o herramientas de narración que necesitan varias voces pueden incluir el banco compacto sin inflar el instalador.
- Pruebas A/B de voces en investigación: disponer de todo el catálogo en un único fichero facilita experimentar con distintos estilos sin descargar ficheros individuales de ~0,52 MB cada uno.
- Reconstrucción del banco original en servidores: cuando la latencia de lookup importa (muchas peticiones con voces distintas), se expande una vez tras la descarga y se restaura el comportamiento original de 0,19 ms.

## Benchmarks y rendimiento

Los datos publicados por el autor se limitan a tamaño y latencia; no hay benchmarks de calidad de síntesis (MOS, WER) en la información disponible.

| Metrica | Original | Pack sin perdida |
|---|---:|---:|
| Tamano del banco de voces | 28,21 MB | 17,69 MB |
| Banco + grafo INT8 actual | 142,33 MB | 131,81 MB |
| Lookup por nombre (Apple M4, mediana) | 0,19 ms | 47 ms |
| Arranque hasta primera frase (mediana, 6 procesos) | 1,81 s | 1,89 s |
| Filas de voz verificadas byte a byte | — | 27.540 de 27.540 |

## Requisitos de hardware

- VRAM: no aplica en la configuración probada; el runtime funciona en CPU con ONNX Runtime 1.32.0.
- El banco de voces ocupa 17,69 MB en disco; con el grafo INT8, 131,81 MB en total.
- Cabe en cualquier GPU consumer y en CPU convencional; no se han publicado requisitos de GPU específicos.
- Despliegue: `kokoro-onnx` 0.6.1 (o 0.4.9 con el INT8 anterior), ONNX Runtime, Pipecat 1.16.0; no se mencionan vLLM, llama.cpp ni TGI, que no aplican a este artefacto.
- Latencia: lookup de 47 ms por nombre en Apple M4; el tiempo total hasta la primera frase es de 1,89 s de mediana en arranque en frío.
- Throughput de síntesis: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Aspecto | Este pack (strangelab) | Banco original de `kokoro-onnx` | Voces individuales `onnx-community/Kokoro-82M-v1.0-ONNX` |
|---|---|---|---|
| Contenido | 54 voces, float32 sin pérdida | 54 voces, float32 | Una voz por fichero (~0,52 MB) |
| Tamano | 17,69 MB | 28,21 MB | ~0,52 MB por voz |
| Lookup por nombre | 47 ms | 0,19 ms | Descarga y carga por fichero |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Uso recomendado | Instalaciones con poco espacio o ancho de banda | Servicios con lookups frecuentes por nombre | Descarga de una única voz |

## Limitaciones y advertencias

- No es un modelo: no genera voz por sí mismo, requiere el grafo ONNX de Kokoro y el runtime `kokoro-onnx`.
- La búsqueda por nombre es unas 247 veces más lenta que con el banco original (47 ms frente a 0,19 ms); en servicios con muchas voces distintas por petición conviene expandir el banco.
- El listado completo de idiomas del modelo base no está disponible; las pruebas del autor solo cubren inglés US, inglés UK, francés y español.
- El repositorio tiene 76 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es escasa; la verificación byte a byte es responsabilidad del autor.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto), pero la calidad de la síntesis depende enteramente de Kokoro-82M y de sus sesgos de entrenamiento, no documentados aquí.
- La licencia Apache 2.0 cubre los pesos de Kokoro según Hexgrad; las fuentes de entrenamiento incluyen material CC BY 3.0 (Koniwa tnc) y CC BY 4.0 (SIWIS), cuyas obligaciones de atribución conviene revisar antes de un uso comercial.
- El tamaño del repo figura como 0,0 GB en el Hub, lo que puede despistar sobre el contenido real del fichero.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/kokoro-82m-voices-v1.0-lossless
- Modelo base Kokoro-82M: https://huggingface.co/hexgrad/Kokoro-82M
- Banco de voces y modelos originales de `kokoro-onnx`: https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1
- Voces individuales ONNX: https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/tree/main/voices
- Servicio Kokoro en Pipecat: https://reference-server.pipecat.ai/en/latest/_modules/pipecat/services/kokoro/tts.html

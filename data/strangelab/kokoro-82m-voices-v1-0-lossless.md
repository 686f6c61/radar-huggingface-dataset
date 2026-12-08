# strangelab/kokoro-82m-voices-v1.0-lossless

## Resumen

Kokoro 82M voices v1.0 lossless es un banco de 54 presets de voz empaquetados en un unico fichero NumPy de 17,69 MB, pensado para el runtime `kokoro-onnx`. No es un modelo de sintesis nuevo: es una reempaquetacion del banco de voces original (28,21 MB) que acompana al paquete Python `kokoro-onnx`, manteniendo nombres, formas y valores float32 identicos byte a byte tras la decodificacion. Lo publica el usuario `strangelab` y se distribuye como complemento del modelo base `hexgrad/Kokoro-82M`, un TTS de 82 millones de parametros bajo licencia Apache 2.0.

El problema que resuelve es de almacenamiento y ancho de banda: el banco original ocupa 28,21 MB y este lo reduce un 37,3 %, ahorrando 10,53 MB por instalacion. Combinado con el grafo INT8 de 114,12 MB, el conjunto de ficheros pasa de 142,33 MB a 131,81 MB (un 7,4 % menos). Esta pensado para despliegues offline, contenedores con imagenes ajustadas o dispositivos con almacenamiento limitado que necesitan el catalogo completo de voces.

La contrapartida es el coste de descompresion: el fichero usa orden column-major y compresion ZIP LZMA, de modo que cada busqueda de voz por nombre descomprime su array. En un Apple M4, la busqueda mediana tarda 47 ms frente a 0,19 ms del banco original. Para usos con busqueda frecuente por nombre, el autor documenta una expansion que reconstruye el fichero original con el mismo SHA-256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Banco de embeddings de voz (arrays NumPy) para el modelo TTS Kokoro 82M (StyleTTS 2 + iSTFTNet) |
| Parametros totales | 82 M (modelo base Kokoro); el banco de voces no tiene parametros, son 54 arrays float32 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a TTS; la entrada es texto por frase) |
| Tipos de cuantizacion | El banco de voces es float32 sin cuantizar; el grafo de sintesis asociado se distribuye en INT8 |
| Idiomas soportados | Voces para ingles estadounidense, ingles britanico, frances y espanol (verificados cuatro lecturas cortas); catalogo completo de 54 voces no desglosado |
| Licencia | Apache 2.0 |
| Formato de pesos | `.bin` con arrays NumPy en `npz` (ZIP + LZMA, orden column-major); el grafo de sintesis es ONNX (INT8) |

## Arquitectura y entrenamiento

El banco de voces no entrena nada: es un artefacto de empaquetado. Cada una de las 54 voces es un array NumPy float32 que actua como embedding de estilo para el modelo Kokoro, que a su vez se basa en StyleTTS 2 con un vocoder iSTFTNet. El modelo base Kokoro 82M fue desarrollado por Hexgrad y entrenado con, entre otras fuentes, grabaciones tnc de Koniwa (CC BY 3.0) y el corpus SIWIS (CC BY 4.0), segun los creditos del proyecto upstream.

La innovacion tecnica de este repositorio es puramente de almacenamiento: almacenar los arrays en orden column-major y comprimirlos con LZMA dentro de un ZIP reduce el tamano un 37,3 % sin perdida. El autor verifico que las 27.540 filas de voz coinciden byte a byte tras decodificar y que el audio generado es identico al del banco original en cuatro lecturas (en-US, en-GB, fr, es) sobre dos instalaciones limpias de Python, con `kokoro-onnx` 0.6.1 y 0.4.9 sobre ONNX Runtime 1.32.0 en CPU. La expansion documentada reproduce el SHA-256 del fichero original con NumPy 2.5.5.

## Capacidades

- Suministra las 54 voces predefinidas de Kokoro v1.0 a `kokoro-onnx` mediante una unica ruta local (`voices_path`).
- Compatible con `Kokoro(...)` del paquete `kokoro-onnx` y con `KokoroTTSService` de Pipecat 1.16.0.
- Audio de salida mono a 24 kHz, generado de forma completamente offline.
- Voces para en-US, en-GB, frances y espanol verificadas por el autor; el resto del catalogo no esta desglosado en la informacion disponible.
- Permite reconstruir el banco original de 28,21 MB con un script de expansion, preservando el ahorro de descarga.
- No incluye el grafo de sintesis: hay que aportar `kokoro-v1.0.int8.onnx` por separado.
- No soporta tool calling, agentes ni razonamiento multi-paso; es un componente de TTS.

## Casos de uso

- Sintesis de voz offline en aplicaciones de escritorio: se carga el banco una vez y se reutiliza el array decodificado de la voz elegida para leer varios pasajes, evitando el coste de 47 ms por busqueda.
- Contenedores e imagenes Docker con almacenamiento ajustado: sustituir el banco de 28,21 MB por este de 17,69 MB reduce la imagen y el tiempo de descarga en pipelines de CI/CD.
- Asistentes de voz en tiempo real con Pipecat: `KokoroTTSService` acepta la ruta del banco compacto y produce audio mono a 24 kHz sin conexion.
- Lectura de documentos y articulos en local: el modelo base Kokoro 82M sintetiza frases con las voces del banco, adecuado para herramientas de accesibilidad que no pueden enviar texto a la nube.
- Prototipado multilingue: las voces verificadas en ingles, frances y espanol permiten probar interfaces de voz en varios idiomas con un unico fichero.
- Distribucion de aplicaciones con catalogo completo de voces: empaquetar las 54 voces en un solo fichero simplifica la instalacion frente a descargar cada voz suelta (unas 0,52 MB por voz).
- Entornos con ancho de banda limitado o air-gapped: la descarga unica de 17,69 MB evita multiples peticiones al Hub.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo aporta mediciones de rendimiento del empaquetado:

| Metrica | Banco compacto | Banco original |
|---|---|---|
| Tamano en disco | 17,69 MB | 28,21 MB |
| Busqueda de voz por nombre (mediana, Apple M4) | 47 ms | 0,19 ms |
| Tiempo hasta primera frase (mediana, 6 procesos) | 1,89 s | 1,81 s |
| Filas de voz verificadas identicas | 27.540 | 27.540 |

## Requisitos de hardware

- No requiere GPU: el grafo INT8 de Kokoro corre en CPU con ONNX Runtime 1.32.0.
- Memoria: el banco de voces ocupa 17,69 MB en disco; el grafo INT8, 114,12 MB. El consumo en RAM durante la inferencia no esta documentado.
- Cabe en cualquier equipo de consumo, incluidos portatiles y dispositivos de placa unica, al ser un modelo de 82 M de parametros.
- Despliegue: `kokoro-onnx` 0.6.1 (o 0.4.9) con `onnxruntime`, `soundfile` y `huggingface_hub`; integracion con Pipecat 1.16.0.
- Latencia de busqueda de voz: 47 ms de mediana en Apple M4 con este fichero; se amortiza reutilizando el array decodificado.
- Throughput de sintesis: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Kokoro 82M voices v1.0 lossless (este) | 82 M (base) | no aplica | Apache 2.0 | NumPy `.bin` + ONNX INT8 | Banco compacto de 54 voces, 17,69 MB |
| Banco de voces original de `kokoro-onnx` | 82 M (base) | no aplica | Apache 2.0 | NumPy `.bin` | 28,21 MB, busqueda por nombre en 0,19 ms |
| Kokoro-82M v1.0 ONNX (onnx-community) | 82 M | no aplica | Apache 2.0 | ONNX + voces individuales | Voces sueltas de unos 0,52 MB cada una |

No se dispone de datos de benchmarks para comparar calidad de sintesis con otros modelos TTS.

## Limitaciones y advertencias

- No es un modelo de sintesis autonomo: sin el grafo `kokoro-v1.0.int8.onnx` no genera audio.
- La busqueda de voz por nombre es unas 247 veces mas lenta que con el banco original (47 ms frente a 0,19 ms); en rutas de baja latencia conviene decodificar la voz una vez y reutilizarla.
- El catalogo de idiomas no esta desglosado por voz en la informacion disponible; solo se verificaron cuatro lecturas (en-US, en-GB, fr, es).
- La licencia Apache 2.0 cubre los pesos de Kokoro, pero los datos de entrenamiento upstream incluyen corpus con atribucion (Koniwa CC BY 3.0, SIWIS CC BY 4.0); conviene revisar las obligaciones de atribucion en uso comercial.
- Riesgo de alucinacion y sesgos: no documentados para este artefacto; aplican los del modelo base Kokoro, no evaluados aqui.
- Repositorio con 45 descargas y 0 likes en el momento de la consulta: ecosistema pequeno y poca validacion externa.
- El fichero depende de NumPy para su decodificacion; la expansion documentada se verifico con NumPy 2.5.5.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/strangelab/kokoro-82m-voices-v1.0-lossless
- Modelo base Kokoro 82M: https://huggingface.co/hexgrad/Kokoro-82M
- Voces individuales upstream (onnx-community): https://huggingface.co/onnx-community/Kokoro-82M-v1.0-ONNX/tree/main/voices
- Releases de `kokoro-onnx` con el grafo INT8: https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.1
- Servicio TTS de Pipecat: https://reference-server.pipecat.ai/en/latest/_modules/pipecat/services/kokoro/tts.html

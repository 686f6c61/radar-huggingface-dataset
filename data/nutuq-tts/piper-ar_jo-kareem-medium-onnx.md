# nutuq-tts/piper-ar_JO-kareem-medium-ONNX

## Resumen

Piper ar_JO-kareem-medium ONNX es un port al navegador del modelo de síntesis de voz piper `ar_JO-kareem-medium`, una voz masculina en árabe jordano a 22.050 Hz desarrollada originalmente por el proyecto rhasspy/piper-voices. El modelo emplea una arquitectura VITS (variational inference with adversarial learning for end-to-end text-to-speech) y se distribuye en formato ONNX para ejecutarse en el dispositivo del usuario mediante onnxruntime-web, sin necesidad de servidor ni de conexión tras la primera carga.

La aportación principal de este port no es un reentrenamiento, sino una reingeniería del grafo: los pesos son idénticos a los originales de Piper, pero se añade una salida adicional `durations` que expone los frames por fonema y permite generar marcas de tiempo a nivel de palabra. Además, el front-end de texto a fonemas (diacritizador libtashkeel y espeak-ng compilado a WebAssembly) se ejecuta también en el navegador, produciendo los mismos fonemas que piper-tts 1.8.0.

Es relevante para desarrolladores web que necesitan TTS en árabe con alineación temporal por palabra en aplicaciones de accesibilidad, subtitulado o lectura sincronizada, con un tamaño de descarga de 60 MB en fp32 o 31 MB en fp16 y un rendimiento declarado de aproximadamente 100× tiempo real en WebGPU sobre Apple M4 Pro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (end-to-end TTS con inferencia variacional y aprendizaje adversarial) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no autoregresivo de texto) |
| Tipos de cuantizacion | fp32 y fp16 (fp16 con algunos nodos en fp32 para compatibilidad WebGPU) |
| Idiomas soportados | Árabe (variante jordana, `ar_JO`) |
| Licencia | MIT (pesos); el código del G2P portado y espeak-ng son GPL-3.0 |
| Formato de pesos | ONNX (`kareem.onnx`, `kareem_fp16.onnx`) |
| Frecuencia de muestreo | 22.050 Hz |
| Tamano del repo | 0,1 GB |
| Salidas adicionales | `durations` (frames por fonema, para timings por palabra) |
| Diacritizador incluido | libtashkeel (ONNX) en `onnx/tashkeel/` |

## Arquitectura y entrenamiento

El modelo subyacente es una voz Piper basada en VITS, un modelo generativo end-to-end que combina un codificador de texto, un prior variacional, un decodificador de audio y un discriminador adversarial durante el entrenamiento. La voz `ar_JO-kareem-medium` fue entrenada sobre el dataset [arabicttstrain](https://github.com/AliMokhammad/arabicttstrain/) y afinada a partir de la voz `lessac` en inglés estadounidense de Piper. No se dispone de información sobre el número de tokens, horas de audio ni detalles del proceso de entrenamiento en la documentación proporcionada.

La innovación técnica de este port es doble. Por un lado, se modifica el grafo ONNX para exponer la salida `durations`, que codifica los frames asignados a cada fonema y permite derivar marcas de tiempo por palabra con una desviación mediana de 0 ms en los bordes de pausa. Por otro lado, se porta el front-end completo al navegador: el diacritizador libtashkeel (en ONNX) y espeak-ng (compilado a WebAssembly) reproducen el mismo pipeline de normalización y fonemización que piper-tts 1.8.0. El port corrige además dos comportamientos del original: la lectura de «...» como "fatha" y de «!!» como "sukūn", y la ausencia de pausa en «...» con palabras encadenadas.

## Capacidades

- Síntesis de voz en árabe jordano con una única voz masculina a 22.050 Hz.
- Generación de marcas de tiempo por palabra (`{ text, start, end }` en segundos) a partir de la salida `durations` del propio modelo.
- Diacritización automática de texto árabe sin vocales mediante libtashkeel ejecutado en el navegador.
- Fonemización idéntica a piper-tts 1.8.0 mediante espeak-ng compilado a WebAssembly.
- Ejecución en el dispositivo del usuario: WebGPU (aproximadamente 100× tiempo real) y WASM (aproximadamente 30× tiempo real).
- Carga en Web Worker mediante el paquete npm `nutuq`, con caché tras la primera descarga.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es exclusivamente un modelo TTS.

## Casos de uso

- Lectura sincronizada de artículos en árabe: las marcas de tiempo por palabra permiten resaltar el texto a medida que se reproduce el audio, útil en aplicaciones de aprendizaje de idiomas o de accesibilidad.
- Subtitulado automático de contenido en árabe: la salida `durations` facilita la alineación palabra-audio sin necesidad de un alineador forzado externo, reduciendo la latencia del pipeline.
- Asistentes de voz en el navegador: al ejecutarse en WebGPU/WASM en el dispositivo, se evita enviar texto del usuario a un servidor, lo que simplifica el cumplimiento de privacidad.
- Aplicaciones educativas de árabe para niños o principiantes: la diacritización automática permite introducir texto sin vocales y obtener una pronunciación correcta sin preprocesado manual.
- Lectores de pantalla y herramientas de accesibilidad web: el modelo cabe en 31-60 MB y se cachea, por lo que puede integrarse en extensiones o PWA con funcionamiento offline tras la primera carga.
- Kioscos o demos interactivas en árabe: el rendimiento de aproximadamente 100× tiempo real en WebGPU permite síntesis casi instantánea en portátiles recientes sin GPU dedicada de gama alta.
- Prototipado de interfaces de voz en árabe jordano: el paquete `nutuq` expone una API mínima (`createVoice`, `synthesize`) que reduce el tiempo de integración en aplicaciones web.

## Benchmarks y rendimiento

| Metrica | WebGPU (Apple M4 Pro, Chrome) | WASM |
|---|---|---|
| Factor de tiempo real (RTF) | 0,010 | aproximadamente 0,033 (30× tiempo real) |
| Velocidad relativa | aproximadamente 100× tiempo real | aproximadamente 30× tiempo real |
| Desviacion mediana en bordes de pausa | 0 ms | no disponible |

No se han publicado resultados de benchmarks de calidad de audio (MOS, CMOS) ni comparativas objetivas con otras voces en la información disponible.

## Requisitos de hardware

- Inferencia en navegador: no requiere VRAM dedicada; WebGPU utiliza la GPU integrada o dedicada del dispositivo, y WASM funciona en CPU.
- Descarga inicial: 60 MB (fp32) o 31 MB (fp16), más 6 MB para el diacritizador y espeak-ng; cacheado tras la primera carga.
- GPU recomendadas: cualquier GPU compatible con WebGPU en Chrome (Apple M-series, Intel Iris Xe, NVIDIA GTX/RTX recientes, AMD RDNA). El rendimiento de 100× tiempo real se midió en Apple M4 Pro.
- Cabe en cualquier equipo consumer con navegador moderno; no requiere A100, H100 ni RTX 4090.
- Opciones de despliegue: onnxruntime-web (WebGPU o WASM) mediante el paquete npm `nutuq`; el motor `KareemEngine` también está disponible por separado en el repositorio de GitHub.
- Latencia y throughput: RTF 0,010 en WebGPU y aproximadamente 0,033 en WASM según el autor; no se proporcionan cifras absolutas de latencia por frase.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Formato | Timings por palabra | Licencia | Ejecucion |
|---|---|---|---|---|---|---|
| Piper ar_JO-kareem-medium (original) | VITS | Árabe jordano | ONNX/Python | Solo alineamientos de fonemas opcionales | MIT | Python (piper-tts) |
| Este port (nutuq-tts) | VITS | Árabe jordano | ONNX | Sí, desde `durations` | MIT (pesos) / GPL-3.0 (G2P) | Navegador (WebGPU/WASM) |
| Otras voces Piper árabes (p. ej. ar_JO variantes) | VITS | Árabe | ONNX | No disponible | MIT | Python / navegador con port |
| Coqui TTS / XTTS | Transformer TTS | Multilingüe | PyTorch | No nativo | MPL-2.0 / CPML | Servidor con GPU |

La comparativa se limita a alternativas del ecosistema Piper y TTS open source; no se dispone de datos de benchmarks objetivos para comparar calidad de audio entre ellas.

## Limitaciones y advertencias

- Una sola voz masculina en árabe jordano; no cubre otras variantes dialectales ni voces femeninas.
- El dataset de entrenamiento (`arabicttstrain`) no declara licencia explícita, lo que puede afectar a la seguridad jurídica en uso comercial aunque los pesos se distribuyan como MIT.
- El código del G2P portado y espeak-ng son GPL-3.0; integrar el motor completo en un producto propietario requiere revisar el cumplimiento de esa licencia, aunque los pesos ONNX sean MIT.
- Riesgo de alucinación no aplica en el sentido de texto generado, pero sí de pronunciación incorrecta en palabras fuera del dominio de entrenamiento o en texto sin diacritizar ambiguo.
- La diacritización automática puede introducir errores en palabras homógrafas o en nombres propios, alterando la pronunciación.
- Dependencia de WebGPU para el máximo rendimiento; en navegadores sin WebGPU se recurre a WASM con menor throughput.
- El modelo no es adecuado para otras tareas de NLP (traducción, generación de texto, razonamiento); es exclusivamente TTS.
- No se han publicado evaluaciones subjetivas de calidad (MOS) ni comparativas con otras voces árabes en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nutuq-tts/piper-ar_JO-kareem-medium-ONNX
- Demo en vivo: https://nutuq.khaledelansari.com/?utm_source=hf_model
- Paquete npm: https://www.npmjs.com/package/nutuq
- Repositorio GitHub (motor y export): https://github.com/KhaledElAnsari/nutuq
- Notas del port: https://github.com/KhaledElAnsari/nutuq/blob/main/voices/kareem/docs/PORT.md
- Voz original Piper: https://huggingface.co/rhasspy/piper-voices/tree/main/ar/ar_JO/kareem/medium
- Repositorio piper-tts: https://github.com/OHF-Voice/piper1-gpl
- Dataset arabicttstrain: https://github.com/AliMokhammad/arabicttstrain/
- Diacritizador libtashkeel: https://github.com/mush42/libtashkeel
- espeak-ng: https://github.com/espeak-ng/espeak-ng

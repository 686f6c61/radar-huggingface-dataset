# wcamon/gua-hang-taigi-tts-onnx

## Resumen

`wcamon/gua-hang-taigi-tts-onnx` es una exportación a ONNX del modelo de síntesis de voz Guā-hâng TTS (外行), desarrollado originalmente por Ryan Jelinek, orientado a la síntesis de voz en taigi (hokkien taiwanés, código `nan`). El paquete incluye los grafos ONNX del codificador de texto, el decodificador por flow matching y el vocoder Vocos, junto con los datos de front-end necesarios para construir el léxico y segmentar texto en el navegador mediante `onnxruntime-web`.

La relevancia de esta ficha radica en que permite ejecutar TTS de taigi íntegramente en cliente (JavaScript + WebAssembly/WebGPU) sin servidor, algo inusual para una lengua de bajos recursos. El modelo base es `Ryanjelly/gua-hang-taigi-tts`, revisión `c436620d4d06566b3d2cbef76ea152906dc3f34c`, checkpoint `c2` con sandhi aprendido (`learned`). El repo ocupa 0,2 GB y se distribuye bajo licencia CC BY-SA 4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS neural: codificador de texto con predictor de duración + decodificador flow matching (Euler, 10 pasos) + vocoder Vocos sin iSTFT |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de texto variable, `tok [1,L,8]`) |
| Tipos de cuantizacion | fp32 y fp16 (almacenamiento fp16, cómputo en fp32) |
| Idiomas soportados | taigi / hokkien taiwanés (`nan`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (opset 17, ejes dinámicos, exportado con torch 2.11, `dynamo=False`) |

## Arquitectura y entrenamiento

El pipeline consta de tres grafos ONNX encadenados. El codificador (`encoder_c2.onnx`) recibe tokens de texto con forma `[1,L,8]` en int64 y produce `mu [1,100,L]` y `logw [1,1,L]` (representación latente y predicción de duración). El decodificador (`flow_c2.onnx`) ejecuta un paso Euler de flow matching sobre `x, mu [1,100,T]`, `mask [1,1,T]` y el tiempo `t [1]`, devolviendo el campo de velocidad `v [1,100,T]`; se ejecutan 10 pasos. El vocoder (`vocos.onnx`) convierte el mel `[1,100,F]` en partes real e imaginaria `re, im [1,513,F]`, y la iSTFT final (n_fft 1024, hop 256, ventana Hann, `center`) se aplica fuera del grafo.

El checkpoint `c2` corresponde al modo `learned` de sandhi tonal. El front-end incluye `base.json` (fuentes no MOE del léxico: 台華線頂對照典 CC BY-SA 4.0, iTaigi CC0, Common Voice nan-tw CC0 y filas G3b de Guā-hâng), `ctx.json` y `seg.json` (lector de contexto y agrupador de palabras, minificados). El diccionario MOE (教育部《臺灣台語常用詞辭典》, CC BY-ND 3.0 TW) no se distribuye: el SDK descarga `kautian.ods` sin modificar y construye el léxico en el navegador. La diferencia máxima absoluta entre ONNX y torch es inferior a 1e-4. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Síntesis de voz (text-to-speech) en taigi/hokkien taiwanés a partir de texto.
- Una única voz: 王秀容 Ông Siù-iông, procedente del dataset 台灣媠聲 Suí-siann.
- Predicción de duración por token (`logw`) y modelado de sandhi tonal aprendido (checkpoint `c2`).
- Procesamiento de texto en front-end: lectura de contexto (`ctx.json`) y agrupación de palabras (`seg.json`).
- Ejecución en navegador mediante `onnxruntime-web` (JavaScript), sin backend servidor.
- No soporta tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso: es un modelo exclusivamente TTS.

## Casos de uso

- Lectura de contenidos en taigi en webs y aplicaciones: el SDK `taigi-tts-web` carga los grafos ONNX en la página y sintetiza texto taigi en cliente, útil para medios, blogs o materiales educativos en hokkien taiwanés.
- Accesibilidad y lectores de pantalla para hablantes de taigi: al ejecutarse en el navegador con `onnxruntime-web`, puede integrarse en extensiones o páginas que lean contenido en voz alta sin enviar texto a un servidor.
- Aplicaciones educativas de aprendizaje de taigi: la predicción de duración y el sandhi aprendido permiten generar audio de pronunciación para vocabulario y frases, con el léxico construido a partir de iTaigi y del diccionario MOE descargado en el cliente.
- Prototipado y demos interactivas: el tamaño de 0,2 GB y los formatos fp32/fp16 permiten servir el modelo como activos estáticos y probar TTS en entornos sin GPU dedicada.
- Investigación en lenguas de bajos recursos: el paquete expone grafos separados (encoder, flow, vocos) y metadatos acústicos (`acoustic.json`), lo que facilita experimentar con pasos de Euler, cuantización o vocoders alternativos.
- Integración en pipelines de generación de audio sin servidor: al no requerir backend, encaja en aplicaciones estáticas o PWA que necesiten narrar texto taigi de forma puntual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo completo ocupa 0,2 GB, por lo que el modelo cabe holgadamente en memoria de cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se especifican; al ejecutarse vía `onnxruntime-web` en navegador, el rendimiento depende del backend disponible (WebAssembly o WebGPU).
- Cabe en GPU consumer: sí, por el tamaño del paquete (0,2 GB), aunque no hay cifras oficiales de VRAM pico.
- Opciones de despliegue: `onnxruntime-web` (navegador, vía el SDK https://github.com/wcAmon/taigi-tts-web); en servidor, cualquier runtime compatible con ONNX (ONNX Runtime, etc.), no documentado por el autor.
- Latencia y throughput estimados: no disponible. El decodificador requiere 10 pasos Euler por utterance; no hay mediciones publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de TTS en taigi/hokkien taiwanés en la documentación proporcionada. Como referencia estructural, el modelo base `Ryanjelly/gua-hang-taigi-tts` es la alternativa directa (pesos PyTorch originales frente a esta exportación ONNX para navegador).

| Modelo | Formato | Idioma | Licencia | Ejecución en navegador |
|---|---|---|---|---|
| `wcamon/gua-hang-taigi-tts-onnx` | ONNX (fp32/fp16) | `nan` (taigi) | CC BY-SA 4.0 | Sí (`onnxruntime-web`) |
| `Ryanjelly/gua-hang-taigi-tts` | PyTorch (upstream) | `nan` (taigi) | CC BY-SA 4.0 | No documentado |
| Otros TTS multilingües | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Una sola voz (王秀容 Ông Siù-iông); el autor prohíbe explícitamente usarla para suplantar a esa persona o a cualquier otra.
- El diccionario MOE (CC BY-ND 3.0 TW) no se incluye: el SDK debe descargar `kautian.ods` y construir el léxico en el cliente, lo que añade un paso de preparación en tiempo de ejecución.
- `ctx.json` y `seg.json` se ajustaron parcialmente con transcripciones de Suí-siann, licenciadas solo para síntesis de voz; deben usarse únicamente en síntesis de voz.
- Licencia CC BY-SA 4.0: obliga a atribución y a compartir derivados bajo la misma licencia; revisar compatibilidad antes de uso comercial propietario.
- Ámbito lingüístico muy restringido (`nan`); no hay soporte multilingüe ni de otras variantes.
- No hay benchmarks publicados ni cifras de latencia; el rendimiento en navegador depende del dispositivo del usuario.
- Riesgo de errores de pronunciación o prosodia en texto fuera del dominio cubierto por el léxico y el front-end; no se documentan tasas de error.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wcamon/gua-hang-taigi-tts-onnx
- Modelo base (upstream): https://huggingface.co/Ryanjelly/gua-hang-taigi-tts
- Licencias y créditos upstream: https://huggingface.co/Ryanjelly/gua-hang-taigi-tts/blob/main/LICENCES.md
- SDK web (JS + onnxruntime-web): https://github.com/wcAmon/taigi-tts-web

# ttsfree/mirror-wcamon-gua-hang-taigi-tts-onnx

## Resumen

`ttsfree/mirror-wcamon-gua-hang-taigi-tts-onnx` es un espejo sin modificaciones del repositorio `wcamon/gua-hang-taigi-tts-onnx`, que a su vez contiene las exportaciones ONNX del modelo Guā-hâng Taigi TTS (外行), desarrollado por Ryan Jelinek a partir del modelo base `Ryanjelly/gua-hang-taigi-tts`. El modelo realiza síntesis de voz (text-to-speech) en taigi (hokkien taiwanés, código ISO `nan`) y está pensado para ejecutarse íntegramente en el navegador mediante onnxruntime-web, a través del SDK taigi-tts-web.

El paquete incluye el encoder de texto con predictor de duración, el decodificador de flow matching y el vocoder Vocos, además de los datos de frontend necesarios para la construcción del léxico de pronunciación. La arquitectura es de tipo flow matching con vocoder neural y trabaja con una única voz (王秀容 Ông Siù-iông, del dataset 台灣媠聲 Suí-siann). El repositorio pesa 0,1 GB y la licencia es CC BY-SA 4.0.

La relevancia de este espejo es operativa: garantiza que las voces sigan funcionando en TTSFree4U si el repositorio original se mueve o desaparece. No añade licencia nueva ni cambios respecto al origen; los SHA-256 de los ficheros están verificados contra la revisión fijada `c99e030996e9a6f5da4f4cb243de5962ade1f214`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Flow matching para TTS: encoder de texto + predictor de duración, decodificador flow matching (Euler, 10 pasos) y vocoder Vocos sin iSTFT |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | FP32 y FP16 (almacenamiento en fp16 con casting a fp32 en carga; cómputo en fp32) |
| Idiomas soportados | Taigi / hokkien taiwanés (`nan`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (opset 17, `dynamo=False`, ejes dinámicos) + JSON de frontend |

## Arquitectura y entrenamiento

El modelo es un sistema TTS de tres etapas exportado a ONNX. El encoder (`encoder_c2.onnx`, 14,7 MB en fp16) recibe tokens de texto con forma `[1,L,8]` int64 y produce `mu [1,100,L]` y `logw [1,1,L]`, es decir, la representación acústica y los logaritmos de duración. El decodificador (`flow_c2.onnx`, 22,4 MB en fp16) ejecuta un paso Euler de flow matching sobre `x, mu [1,100,T]`, `mask [1,1,T]` y `t [1]` para producir `v [1,100,T]`; la inferencia completa requiere 10 pasos. El vocoder (`vocos.onnx`, 27,1 MB en fp16) convierte el mel `[1,100,F]` en partes real e imaginaria `[1,513,F]`, y la iSTFT final se aplica fuera del grafo (n_fft 1024, hop 256, ventana Hann, center). El checkpoint exportado es **c2** con sandhi aprendido (`learned`).

La conversión a ONNX se realizó con torch 2.11 y la diferencia máxima absoluta entre ONNX y torch es inferior a 1e-4. Los datos de frontend (`base.json`, `ctx.json`, `seg.json`) incluyen las fuentes léxicas no derivadas del diccionario MOE (台華線頂對照典, iTaigi, Common Voice nan-tw y filas G3b de Guā-hâng) junto con el lector de contexto y el agrupador de palabras del proyecto original. El diccionario MOE de Taiwan (教育部《臺灣台語常用詞辭典》, CC BY-ND 3.0 TW) no se distribuye: el SDK descarga `kautian.ods` sin modificar y construye el léxico en el dispositivo del usuario. No se dispone de información sobre el número de tokens de entrenamiento, la composición completa del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Síntesis de voz (texto a audio) en taigi, con una única voz (王秀容 Ông Siù-iông).
- Aplicación de sandhi tonal aprendido en el checkpoint c2.
- Ejecución íntegra en el navegador con onnxruntime-web, sin servidor backend.
- Procesamiento de texto frontend en cliente: lector de contexto y agrupador de palabras incluidos en `ctx.json` y `seg.json`.
- Construcción dinámica del léxico de pronunciación en el dispositivo del usuario a partir del diccionario MOE sin redistribución.
- Inferencia con ONNX Runtime en otros entornos (escritorio, servidor) si se replican los grafos y el pipeline de frontend.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Aplicaciones web de lectura en voz alta en taigi: el SDK taigi-tts-web integra los grafos ONNX en la página y sintetiza en cliente sin enviar texto a un servidor, lo que reduce latencia y coste de infraestructura.
- Accesibilidad para hablantes de hokkien taiwanés: integración en navegadores o aplicaciones de lectura que conviertan artículos y avisos escritos en audio en taigi.
- Preservación y divulgación lingüística: generación de material sonoro para cursos, diccionarios o archivos etnográficos con pronunciación controlada por el léxico construido a partir del diccionario MOE.
- Prototipado de asistentes de voz regionales: uso como componente TTS en pipelines experimentales de diálogo en taigi, combinado con ASR y un LLM externo.
- Contenido educativo y multimedia: locuciones para vídeos o presentaciones con voz consistente, ejecutables desde el propio navegador del creador.
- Sistemas offline o de baja conectividad: al ejecutarse en cliente con ONNX Runtime, permite entornos donde no se puede depender de servicios TTS en la nube.
- Espejo de respaldo en producción: TTSFree4U sirve los ficheros desde este repositorio para mantener la disponibilidad de las voces si el origen cambia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta la fidelidad de la exportación: diferencia máxima absoluta entre la salida ONNX y la de torch inferior a 1e-4.

## Requisitos de hardware

- VRAM estimada: el total de pesos en fp16 suma aproximadamente 64 MB (encoder 14,7 MB, flow 22,4 MB, vocos 27,1 MB); en fp32 los grafos ocupan el doble. El consumo real depende del runtime y de las activaciones, normalmente por debajo de 0,5 GB.
- GPU: no requiere GPU dedicada; funciona en CPU y en WebAssembly en el navegador vía onnxruntime-web.
- Cabe en cualquier GPU de consumo (incluso integradas) y en móviles modernos con WebAssembly/SIMD.
- Opciones de despliegue: onnxruntime-web (caso de uso principal), ONNX Runtime para Python/Node/C++, y cualquier runtime compatible con ONNX como soporte alternativo. No hay pesos GGUF ni integración con llama.cpp u Ollama, porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. El decodificador ejecuta 10 pasos Euler por cada síntesis; el coste dominante en navegador es la iSTFT y el cómputo del vocoder.

## Comparativa con modelos similares

No se dispone de datos cuantitativos de benchmarks de este modelo ni de alternativas evaluadas en la información proporcionada, por lo que no se puede ofrecer una comparativa numérica fiable. A nivel cualitativo, los modelos TTS multilingües de gran tamaño (tipo XTTS o MMS) cubren más idiomas pero requieren infraestructura de servidor o GPU, mientras que este paquete está especializado en taigi y está optimizado para ejecución en navegador; no hay datos disponibles para comparar calidad de audio, MOS ni latencia.

## Limitaciones y advertencias

- Voce única y restringida: solo se ha entrenado con la voz de 王秀容 Ông Siù-iông; no hay control de prosodia por hablante ni clonación de voz. La model card prohíbe expresamente usarla para suplantar a la hablante o a terceros.
- Licencia CC BY-SA 4.0: exige atribución y compartir derivados bajo la misma licencia en cualquier uso comercial o no comercial.
- Uso ético de los datos de frontend: `ctx.json` y `seg.json` se ajustaron parcialmente con transcripciones de Suí-siann licenciadas solo para síntesis de voz; deben usarse exclusivamente para síntesis de voz.
- Diccionario MOE (CC BY-ND 3.0 TW): no se puede redistribuir ni derivar; el SDK lo descarga sin modificar y construye el léxico en cliente. Cualquier despliegue propio debe respetar esa restricción.
- Cobertura lingüística limitada a taigi; no hay soporte multilingüe ni cambio de idioma.
- Al ser un espejo sin modificaciones, no incorpora correcciones ni mejoras sobre el repositorio original; cualquier actualización debe venir de `wcamon/gua-hang-taigi-tts-onnx`.
- Riesgo de errores en la lectura de palabras fuera del léxico o con variantes ortográficas no cubiertas; no se han publicado tasas de error de pronunciación.
- El repositorio tiene 0 descargas y 0 likes y es de creación reciente (diciembre de 2026), por lo que no existe evidencia pública de uso en producción más allá de TTSFree4U.

## Enlaces

- Repositorio espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-wcamon-gua-hang-taigi-tts-onnx
- Repositorio origen (ONNX): https://huggingface.co/wcamon/gua-hang-taigi-tts-onnx
- Modelo base Guā-hâng TTS: https://huggingface.co/Ryanjelly/gua-hang-taigi-tts
- SDK taigi-tts-web: https://github.com/wcAmon/taigi-tts-web
- Licencias y créditos del proyecto origen: https://huggingface.co/Ryanjelly/gua-hang-taigi-tts/blob/main/LICENCES.md
- Aplicación TTSFree4U: https://ttsfree4u.vercel.app

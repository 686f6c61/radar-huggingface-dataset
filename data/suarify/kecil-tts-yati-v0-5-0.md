# Suarify/kecil-tts-yati-v0.5.0

## Resumen

Kecil-TTS Yati v0.5.0 es un modelo de síntesis de voz (text-to-speech) en bahasa melayu (malasio) con voz femenina, desarrollado por Suarify. Se trata de un modelo extremadamente pequeno: 7,9 millones de parametros y un unico archivo ONNX de 8,47 MB con pesos en int8. Su proposito es ofrecer TTS offline de bajo coste computacional, capaz de ejecutarse en una pestana de navegador mediante transformers.js (WebGPU o WASM) o en un solo hilo de CPU en Python, sin enviar datos a ningun servidor.

El modelo es un estudiante destilado a partir de voz sintetica generada con Chatterbox Multilingual (Resemble AI, licencia MIT) usando una voz de referencia sintetica de Kokoro. La version 0.5.0 introduce un decodificador afinado de forma adversarial (warm-up de discriminador mas etapa GAN en fp32) respecto a la version 0.4.1; el resto de la arquitectura, el recetario de exportacion y el tamano del archivo se mantienen sin cambios.

Es relevante por su perfil de despliegue: inferencia a coste cero en infraestructura, funcionamiento completamente offline en un unico archivo, y soporte de code-switching con palabras inglesas comunes en el habla malasia. La mejora medida respecto a v0.4.1 es de +0,12 UTMOS, un avance pequeno y no claramente perceptible segun las propias pruebas del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo TTS destilado; decodificador afinado adversarialmente en v0.5) |
| Parametros totales | 7,9 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos int8 (archivo `onnx/model_quantized.onnx`) |
| Idiomas soportados | Bahasa Melayu (Malasia), con palabras inglesas comunes en el habla malasia |
| Licencia | CC BY 4.0 (los lexicos `lexicon_e.json` derivan de Wiktionary y son CC BY-SA 4.0) |
| Formato de pesos | ONNX (un unico archivo de 8,47 MB) |

Datos adicionales: salida de audio a 24 kHz mono; entradas `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`); modelo base sahilmahendrakar/Paradee-8M-v1.3.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna completa del modelo (capas, atencion, tipo de decoder acustico). Lo que si se especifica es que se trata de un modelo estudiante pequeno destilado a partir de voz sintetica: frases en malayo (procedentes de Tatoeba, Wikipedia en malayo y plantillas propias, usadas solo como prompts de texto) fueron leidas en voz alta por Chatterbox Multilingual (Resemble AI, MIT) con una voz de referencia sintetica de Kokoro, y para algunas voces se convirtieron a una segunda voz sintetica mediante conversion de voz de Chatterbox. No se usaron grabaciones de personas reales.

La innovacion de la version 0.5.0 es el decodificador afinado de forma adversarial: un warm-up de discriminador seguido de una etapa GAN en fp32 (fase 3 de REVIEW.md). El lado del texto, el recetario de exportacion FIX H, la arquitectura del decodificador y el tamano del archivo no cambian respecto a v0.4.1. Se probaron y no se publicaron una variante con cabeza de texto log-F0 + voiced/unvoiced (fase 1) y un fine-tune del decodificador GTA (fase 2), por no mejorar las metricas ni el resultado de escucha del autor. Un intento de expansion de datos (fase 4) fue descartado: sobre 50 frases nuevas, los clips del profesor general (2,2 %) y conversacional (1,9 %) pasaron la puerta de CER del 2,5 %, pero numeros (43,8 %) y code-switch (10,8 %) no, por lo que no se uso el dato ruidoso. El modulo de watermark Perth de Resemble AI fue desactivado en el entorno de generacion, por lo que el audio de entrenamiento puede no llevar marca de agua.

## Capacidades

- Sintesis de voz a partir de texto en bahasa melayu (Malasia) con voz femenina.
- Salida de audio a 24 kHz mono.
- Control de velocidad de habla mediante la entrada `speed`.
- Code-switching: maneja palabras inglesas comunes en el habla malasia.
- Inferencia en navegador via transformers.js con WebGPU o WASM.
- Inferencia en Python en un solo hilo de CPU con onnxruntime.
- Funcionamiento completamente offline con un unico archivo ONNX.
- Sin dependencia de servidor ni API (coste de inferencia cero en infraestructura).
- No se documentan capacidades de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lector de pantalla web offline: el modelo se carga en una pestana mediante transformers.js y convierte texto en voz sin enviar el contenido a ningun servidor, adecuado para privacidad y para entornos con conectividad limitada.
- Asistentes de voz en dispositivos de borde: con 8,47 MB y 7,9 M de parametros, cabe en dispositivos con recursos minimos y puede ejecutarse en un solo hilo de CPU para dar respuestas habladas en malayo.
- Accesibilidad en aplicaciones malasias: lectura en voz alta de contenido en bahasa melayu para usuarios con discapacidad visual, con soporte de palabras inglesas frecuentes en el habla local.
- Avisos y notificaciones habladas en kioscos o sistemas embebidos: generacion de mensajes cortos en malayo sin conexion, con control de velocidad para distintos contextos.
- Prototipado rapido de interfaces de voz: integracion en demos web con WebGPU sin necesidad de infraestructura de inferencia ni costes de API.
- Generacion de audio sintetico para pruebas de pipelines de ASR: el propio autor advierte que es voz sintetica y debe declararse; util para crear datasets de prueba controlados en malayo.
- Educacion de idiomas: reproduccion de frases en malayo con velocidad ajustable para practicas de escucha.

## Benchmarks y rendimiento

Resultados medidos con UTMOS22-strong a 16 kHz sobre un conjunto fijo de 80 frases (40 generales, 20 code-switch, 20 numeros), media y percentil 10:

| Modelo | UTMOS media | UTMOS p10 |
|---|---|---|
| Clips del profesor Chatterbox (techo) | 3,553 | 3,162 |
| Yati v0.5 (este modelo) | 2,275 | 1,793 |
| Yati v0.4.1 | 2,158 | 1,738 |
| Michael v0.3.1 | 1,813 | 1,445 |

Tabla de desarrollo completa (mismo conjunto de 80 frases):

| Candidato | UTMOS media | UTMOS p10 | Publicado |
|---|---|---|---|
| Chatterbox profesor (techo) | 3,553 | 3,162 | — |
| P3 a v0.5 (decodificador adversarial) | 2,275 | 1,793 | Si (este modelo) |
| P1 (log-F0 + cabeza voiced/unvoiced) | 2,180 | 1,765 | No |
| Yati v0.4.1 (base) | 2,158 | 1,738 | Si (version anterior) |
| P2 (fine-tune decodificador GTA) | 2,010 | 1,540 | No |

El techo del profesor esta aproximadamente 1,28 UTMOS por encima de este modelo. La mejora sobre v0.4.1 es de +0,12 UTMOS; en la prueba de escucha ciega con igualacion de sonoridad del autor, la diferencia no fue claramente perceptible.

## Requisitos de hardware

- VRAM estimada: no aplica en la practica; el modelo es de 8,47 MB en int8 y puede ejecutarse en CPU.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ruta de navegador; en Python, onnxruntime en CPU es suficiente.
- Cabe en GPU de consumo: si, en cualquier GPU moderna; tambien en CPU y en navegador.
- Opciones de despliegue: onnxruntime (Python), transformers.js (WebGPU o WASM en navegador), paquete Python `kecil_tts` 0.5.0.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor indica inferencia en un solo hilo de CPU y en una pestana de navegador, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | UTMOS media (80 frases) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kecil-TTS Yati v0.5.0 | 7,9 M | No disponible | 2,275 | CC BY 4.0 | Hugging Face, ONNX |
| Yati v0.4.1 | 7,9 M | No disponible | 2,158 | CC BY 4.0 | Hugging Face |
| Michael v0.3.1 | No disponible | No disponible | 1,813 | No disponible | Hugging Face |
| Chatterbox Multilingual (profesor) | No disponible | No disponible | 3,553 (techo) | MIT | Disponible |

No se dispone de datos de otros modelos TTS en malayo comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora sobre v0.4.1 es de +0,12 UTMOS y, segun el autor, no claramente perceptible en escucha ciega con igualacion de sonoridad.
- Persiste una brecha grande (~1,28 UTMOS) respecto al profesor Chatterbox.
- El problema de voicing F0 identificado en REVIEW.md (aproximadamente 18 % de caidas de voiced) no se corrige en esta version, porque no se modifico el lado del texto.
- El rendimiento en numeros y code-switch es debil: en la evaluacion de expansion de datos, el CER fue del 43,8 % en numeros y del 10,8 % en code-switch, frente a la puerta del 2,5 %.
- Es voz sintetica: el autor pide declararlo explicitamente a los oyentes.
- El modulo de watermark Perth de Resemble AI se desactivo en la generacion del audio de entrenamiento, por lo que este puede no llevar marca de agua.
- Ambito linguistico limitado a bahasa melayu (Malasia) con palabras inglesas comunes; no se documenta soporte de otros idiomas.
- Licencia CC BY 4.0 permite uso comercial con atribucion; los lexicos `lexicon_e.json` derivan de Wiktionary y son CC BY-SA 4.0, lo que impone condiciones adicionales de compartir igual sobre esos archivos.
- No se documentan sesgos especificos, riesgo de alucinacion (en TTS el riesgo se traduce en artefactos o pronunciacion incorrecta) ni limites de contexto.
- Solo una voz (femenina); no hay seleccion de hablante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Paquete Python: https://huggingface.co/Suarify/kecil-tts-yati-v0.5.0/resolve/main/dist/kecil_tts-0.5.0-py3-none-any.whl
- Repositorio de entrenamiento (referenciado como `STATUS.md` y `REVIEW.md`): no disponible como URL en la informacion proporcionada.

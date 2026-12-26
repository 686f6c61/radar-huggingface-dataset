# Suarify/kuih-tts-yana-rojak-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yana v0.1 es un modelo de síntesis de voz (text-to-speech) publicado por Suarify, orientado a producir voz con acento malasio a partir de texto en inglés, malayo y mandarín, incluyendo frases mixtas propias del Singlish y el Manglish. El paquete se distribuye como un único fichero ONNX de 986.120 bytes que genera audio mono a 24 kHz, acompañado de un frontend de pronunciación y un runtime en Python que no forman parte de ese tamaño.

La propuesta resuelve un caso concreto poco cubierto: TTS compacto para habla code-switched (inglés-malayo-mandarín) con una huella de apenas 1 MB en pesos, lo que permite embeber el decodificador en entornos con memoria muy restringida. No se trata de un transformer de gran tamaño, sino de una arquitectura ligera con encoder de texto, predictor de tiempos y decoder residual de 144 canales entrenado destilando características de un profesor alineado.

Es relevante ahora por su licencia Apache-2.0 y su carácter abierto, aunque el propio autor la califica como release experimental y advierte de que las validaciones realizadas —60 entradas con salida finita y no silenciosa— no acreditan inteligibilidad ni naturalidad. El repositorio tenía 0 descargas y 0 likes en el momento de la consulta y un tamaño de repositorio de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder residual de 144 canales con encoder de texto y predictor de tiempos; exponido en ONNX |
| Parametros totales | no disponible (el fichero ONNX pesa 986.120 bytes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en ONNX; no se detallan esquemas de cuantizacion) |
| Idiomas soportados | en, ms, zh (incluye Singlish y Manglish) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (kuih-tts-1mb-yana-v0.1.onnx) |

Datos adicionales: pipeline `text-to-speech`, librería `onnx`, audio de salida a 24 kHz mono, repo creado el 2026-12-22 y actualizado el 2026-12-26.

## Arquitectura y entrenamiento

La versión de 1 MB conserva el encoder de texto y el predictor de tiempos de la familia de 2 MB. Sobre esa base añade un decoder residual de 144 canales que aprende a partir de características de profesor alineadas (destilación). El postprocesado incluye calibración de salida, una corrección de sonoridad sensible a la energía y limitación de picos local. La inferencia se ejecuta mediante ONNX, con un frontend de pronunciación en Python que requiere `spacy` y el modelo `en_core_web_sm`.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detallan mecanismos de decodificación especulativa ni atención lineal. El control prosódico se expone mediante parámetros de inferencia: velocidad (valores superiores a 1 acortan la lectura), tono en semitonos y rango de movimiento melódico.

## Capacidades

- Síntesis de voz a 24 kHz en mono a partir de texto.
- Soporte de inglés (en), malayo (ms) y mandarín (zh) en un mismo sistema.
- Manejo de frases mixtas y code-switching, con variantes Singlish y Manglish (por ejemplo, marcadores como "meh", "lah" o "kalau boleh").
- Control de prosodia por parámetros: velocidad, tono (semitonos) y rango.
- Frontend de pronunciación propio mediante `spacy` (`en_core_web_sm`).
- No se ha documentado soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.

## Casos de uso

- Síntesis de voz para asistentes locales en Malasia y Singapur: el modelo cubre inglés, malayo y mandarín con code-switching nativo, de modo que un mismo asistente puede leer respuestas en la mezcla de idiomas que el usuario emplea sin cambiar de motor.
- Integración en dispositivos con memoria muy limitada: los 986.120 bytes del ONNX permiten alojar el decodificador en microcontroladores, routers o aplicaciones móviles donde un TTS de cientos de MB no cabe, aceptando las limitaciones de calidad que el autor reconoce.
- Generación de avisos y notificaciones en aplicaciones offline: con el runtime ONNX y el frontend de pronunciación instalados, se puede sintetizar audio en cliente sin depender de servicios en la nube ni de claves de acceso.
- Prototipado rápido de contenido multilingüe: el control de velocidad, tono y rango permite ajustar la locución de guiones cortos que mezclan inglés, malayo y mandarín, útil para estudios de voz en preproducción.
- Investigación en destilación de TTS: la familia 2 MB frente a la 1 MB, con muestras A/B publicadas, sirve como referencia reproducible para medir cuánta calidad se pierde al comprimir un decoder de 144 canales.
- Pruebas de pronunciación y evaluación de code-switching: el modelo acepta entradas con conmutación de idioma dentro de la misma frase (por ejemplo, "我帮你check一下"), lo que permite construir bancos de pruebas para evaluar modelos de TTS multilingües.
- Generación de locuciones para demos y documentación interna: la licencia Apache-2.0 sin login ni token facilita su uso en material interno sin trámite de acceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única validación descrita es que las 60 entradas de validación produjeron salida finita, no silenciosa y por debajo del nivel de saturación; el autor indica explícitamente que estas comprobaciones no establecen inteligibilidad ni naturalidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible cuantificada; los pesos ONNX ocupan 986.120 bytes, por lo que la memoria del modelo es mínima y el consumo dominante proviene del runtime Python, `spacy` y `en_core_web_sm`.
- GPU recomendadas: no se especifican; por tamaño, el modelo cabe en CPU y en cualquier GPU consumer, incluida una RTX 4090, sin necesidad de VRAM dedicada relevante.
- Cabe en GPU consumer: sí, en cualquiera; también es viable sobre CPU.
- Opciones de despliegue: ONNX Runtime (vía Python con `requirements.txt`), con `synth.py` como script de síntesis. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suarify kuih-tts-yana-rojak-1mb-v0.1 | ONNX de 986.120 bytes (parámetros no disponibles) | no aplica | en, ms, zh + Singlish, Manglish | Apache-2.0 | Pública en Hugging Face, sin token |
| Suarify familia 2 MB (referencia A/B del propio autor) | no disponible | no aplica | en, ms, zh + Singlish, Manglish | Apache-2.0 | Es la familia de la que deriva la 1 MB |
| Otros modelos TTS compactos | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de terceros en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El propio autor la califica como release experimental: las validaciones (60 entradas, salida finita y no silenciosa) no acreditan inteligibilidad ni naturalidad.
- Se recomienda escuchar específicamente las consonantes finales, los tonos del mandarín y los cambios de idioma, donde el autor anticipa que aparecen las diferencias respecto a la versión de 2 MB.
- El tamaño de 1 MB corresponde solo al ONNX; el frontend de pronunciación, el runtime y las dependencias Python ocupan espacio adicional, incluido `en_core_web_sm` de `spacy`.
- Riesgo de alucinación y sesgos: no hay informes públicos sobre sesgos de voz, género o religión en los datos de entrenamiento.
- Restricciones de licencia: el código y los pesos están bajo Apache-2.0, pero el autor advierte de licencias upstream declaradas (por ejemplo CC BY-SA 4.0 para Wiktionary o léxicos de hōkkien, y CC BY 4.0 para fuentes de cantonés), cuyos términos completos están en `LICENSE` y `NOTICE` del repositorio `suarify/kuih-tts`. Es necesario revisarlos antes de un uso comercial.
- No hay datos publicados de entrenamiento (tokens, composición del dataset) ni de benchmarking, lo que impide validar el rendimiento de forma independiente.
- Para usar el modelo localmente hay que descargar el repositorio completo (se indica explícitamente que incluya los pesos ONNX) y ejecutarlo desde la raíz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yana-rojak-1mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra de audio 1 MB: samples/Yana_1M.wav (en el repositorio del modelo)
- Comparativa A/B 2 MB frente a 1 MB: samples/Yana_AB.wav (en el repositorio del modelo)
- Validación y SHA-256: validation.json (en el repositorio del modelo)

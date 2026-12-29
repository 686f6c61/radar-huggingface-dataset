# Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yashini v0.1 es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify, orientado a la generacion de audio en ingles, malayo, mandarin y tamil con soporte para Singlish y Manglish (variantes coloquiales del ingles y el malayo habladas en Malasia y Singapur). El modelo esta disenado para producir voz femenina ("Yashini") con frases mixtas entre idiomas, un caso de uso habitual en el sudeste asiatico.

El peso ONNX principal ocupa exactamente 986.120 bytes (aproximadamente 1 MB), lo que lo conviierte en una alternativa extremadamente ligera para despliegue en dispositivos con pocos recursos. Genera audio mono a 24 kHz. Se distribuye con licencia Apache-2.0, sin necesidad de token de Hugging Face ni autenticacion para su descarga y ejecucion.

Es relevante ahora porque los modelos TTS habituales suelen superar ampliamente los cientos de MB. Una huella de menos de 1 MB en un unico archivo ONNX facilita la integracion en entornos embebidos, navegadores y aplicaciones moviles donde el tamano del binario es un requisito critico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador residual de 144 canales con encoder de texto y predictor de timing (familia Kuih TTS 1 MB); no se detalla el tipo de red subyacente |
| Parametros totales | no disponible (peso ONNX de 986.120 bytes) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo TTS; el contexto se limita a la frase de entrada) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se especifican variantes cuantizadas) |
| Idiomas soportados | Ingles (en), malayo (ms), mandarin (zh), tamil (ta, experimental) |
| Licencia | Apache-2.0 (excepto donde se declara licencia upstream: CC BY-SA 4.0 de Wiktionary y lexicos Hokkien, CC BY 4.0 de fuentes cantonesas) |
| Formato de pesos | ONNX (`kuih-tts-1mb-yashini-v0.1.onnx`) |

## Arquitectura y entrenamiento

La arquitectura de la familia Kuih TTS 1 MB mantiene el encoder de texto y el predictor de timing del modelo de 2 MB, y anade un decodificador residual de 144 canales que aprende a partir de caracteristicas de un modelo maestro alineadas. El postprocesado incluye calibracion de salida, una correccion de sonoridad (voicing) consciente de la energia y limitacion local de picos.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. El autor indica que se realizo una validacion de timing sobre 60 entradas, todas con salida finita, no silenciosa y por debajo del fondo de escala, pero advierte que dichas comprobaciones no demuestran inteligibilidad ni naturalidad. El tamil se trata de forma experimental: la entrada se romaniza y se aplica pronunciacion malaya, y el conjunto de validacion de timing no cubre tamil.

## Capacidades

- Sintesis de voz (TTS) a partir de texto con salida de audio mono a 24 kHz.
- Soporte de frases mixtas entre idiomas (code-switching), en particular Singlish y Manglish, con mezcla de ingles, malayo y mandarin en una misma frase.
- Control de velocidad (`--speed`), tono en semitonos (`--pitch`) y rango de movimiento de tono (`--range`).
- Compatibilidad con caracteres CJK (mandarin) ademas de alfabeto latino y romanizacion de tamil.
- Distribucion ligera en un unico archivo ONNX con frontend de pronunciacion y runtime en Python.
- No se reportan capacidades de tool calling, agentes, razonamiento multi-paso ni vision; se trata exclusivamente de un modelo TTS.

## Casos de uso

- Atencion al cliente en Malasia y Singapur: el modelo puede leer respuestas automaticas combinando ingles, malayo y mandarin en una misma frase ("我帮你check一下, kalau boleh, I call you back later lah"), lo que encaja con el habla real de los clientes en esos mercados.
- Asistentes de voz embebidos en moviles o IoT: el peso ONNX de menos de 1 MB permite incluir la voz en aplicaciones donde el tamano del binario es un limite estricto.
- Sintesis de avisos dinamicos en transporte publico: anuncios de paradas y retrasos en malayo e ingles con speed y pitch ajustables para adaptarse al ruido del entorno.
- Prototipado de experiencias conversacionales Singlish/Manglish: generacion rapida de locuciones para pruebas de producto y demos en entornos de desarrollo.
- Sistema de lectura de notificaciones en aplicaciones de comercio electronico del sudeste asiatico, con soporte de frases mixtas para mensajes concretos.
- Aplicaciones de aprendizaje de idiomas o veteranias de pronunciacion: produccion controlada de frases en malayo, mandarin y tamil (tamil experimental y romanizado) para ejercicios de escucha.
- Generacion de audio sin autenticacion ni servicios externos: al no requerir token de HF ni configuracion adicional, puede ejecutarse en pipelines locales o CI para pruebas de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor aporta unicamente una validacion de timing (60 entradas con salida finita, no silenciosa y por debajo del fondo de escala) sin metricas objetivas de inteligibilidad o naturalidad. No se deben asumir resultados tipo MOS, WER ni comparativas numericas con otros sistemas TTS.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; dado que el peso ONNX ocupa 986.120 bytes y el runtime es Python + ONNX, el requisito de memoria en GPU es minimo (del orden de decenas de MB una vez cargado el modelo y sus dependencias, aunque no se cuantifica oficialmente).
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime; no se especifican modelos concretos, y por el tamano del modelo es viable la ejecucion en CPU.
- Cabe en GPU consumer: si, con amplio margen, incluidas NVIDIA RTX 4090 y GPUs de gama baja; tambien es viable en CPU.
- Opciones de despliegue: ONNX Runtime (runtime oficial en Python); no se mencionan vLLM, llama.cpp, TGI, Ollama ni conversiones GGUF.
- Latencia y throughput: no disponibles. El autor no publica medidas de RTF (real-time factor) ni de tiempo de sintesis.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kuih TTS 1MB · Yashini v0.1 | 0,986 MB en ONNX | Frase de entrada (no disponible) | en, ms, zh, ta (experimental) | Apache-2.0 | Hugging Face + GitHub |
| Kuih TTS 2 MB (familia suarify) | ~2 MB (referencia del autor para comparacion A/B) | No disponible | No disponible en detalle | Apache-2.0 | GitHub suarify/kuih-tts |
| Otros TTS ligeros | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de otros modelos comparables evaluados con los mismos datos en la informacion proporcionada. La unica comparacion disponible es la referencia del propio autor al modelo de 2 MB de la misma familia, con muestras A/B en el repositorio.

## Limitaciones y advertencias

- El tamil es experimental: requiere romanizacion y aplica reglas de pronunciacion malaya; el conjunto de validacion de timing no cubre tamil.
- La validacion oficial se limita a comprobar salida finita y no silenciosa en 60 entradas; no demuestra inteligibilidad ni naturalidad. El autor recomienda escuchar cambios en consonantes finales, tonos del mandarin y cambios de idioma.
- Puede haber artefactos en consonantes finales, tonos del mandarin y puntos de cambio de idioma; es una version compacta y experimental.
- Riesgo de alucinacion o pronunciacion incorrecta en palabras fuera del lexico cubierto; el frontend de pronunciacion depende de reglas y lexicos externos.
- Restricciones de licencia: el modelo y el runtime son Apache-2.0 salvo donde exista licencia upstream declarada (CC BY-SA 4.0 para Wiktionary y lexicos Hokkien, CC BY 4.0 para fuentes cantonesas), que debe respetarse en la redistribucion y en los creditos.
- No se garantiza soporte para caracteres o frases fuera del alcance de los idiomas declarados (en, ms, zh, ta).
- El modelo se entrega "AS IS", sin garantia de ningun tipo ni cobertura de responsabilidad por parte de Suarify.
- En produccion, conviene validar la calidad percibida con escucha humana antes de usar el modelo en aplicaciones orientadas al cliente.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yashini-rojak-tamil-1mb-v0.1
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- Muestra de audio 1 MB: `samples/Yashini_1M.wav` (relativa al repositorio de Hugging Face)
- Comparativa A/B 2 MB vs 1 MB: `samples/Yashini_AB.wav`
- Validacion y SHA-256: `validation.json`
- Peso ONNX: `kuih-tts-1mb-yashini-v0.1.onnx`

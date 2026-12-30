# Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.1

## Resumen

Kuih TTS Yiklung Hokkien 1MB Fast 0.1 es un modelo de síntesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, especializado exclusivamente en hokkien (variantes de Malasia y Singapur). El grafo ocupa 987.449 bytes, lo que lo convierte en una pieza extremadamente compacta pensada para despliegue en entornos con recursos muy limitados. Genera audio mono a 24 kHz a partir de texto en hokkien.

El modelo deriva de `Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1` y forma parte del proyecto abierto kuih-tts. La versión "Fast" no es un reentrenamiento: mantiene los pesos del hablante y sustituye el banco armónico explícito por una suma de forma cerrada, precalcula la normalización de solapamiento y simplifica la interpolación del limitador. El número de versión Fast es independiente de la versión de entrenamiento.

Su relevancia radica en que combina un tamaño de sub-megabyte con licencia Apache-2.0 para pesos y código, lo que permite integrar TTS en hokkien en dispositivos embebidos o navegadores. No obstante, el pipeline completo requiere recursos adicionales: los diccionarios compartidos añaden unos 10,53 MB y el frontend de pronunciación (Paradee-Hokkien) tiene términos no comerciales heredados de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal en formato ONNX; síntesis con banco armónico sustituido por suma de forma cerrada (no se detalla la topología interna) |
| Parametros totales | No disponible (peso del grafo ONNX: 987.449 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de texto a voz) |
| Tipos de cuantizacion | No disponible (se distribuye un único grafo ONNX) |
| Idiomas soportados | Hokkien (malayo y singapurense); etiqueta de idioma `nan` |
| Licencia | Apache-2.0 para pesos y código; frontend Paradee-Hokkien con términos no comerciales de origen |
| Formato de pesos | ONNX (24 kHz, mono) |

## Arquitectura y entrenamiento

El modelo se distribuye como un grafo ONNX de 987.449 bytes que genera audio mono a 24 kHz. Respecto al modelo base (1mb-v0.1), la variante Fast conserva los pesos del hablante y aplica tres optimizaciones de inferencia: reemplazo del banco armónico explícito por una suma de forma cerrada, precálculo de la normalización de solapamiento y simplificación de la interpolación del limitador. No se detalla en la información disponible el número de parámetros, la topología exacta de la red ni los datos de entrenamiento (tokens, composición del corpus, uso de RLHF/DPO).

La voz es un trabajo derivado entrenado con audio de profesor generado mediante MERaLiON-OmniVoice-Hokkien-TTS (A*STAR I2R), modificado respecto al pipeline original. El frontend de pronunciación incorpora Paradee-Hokkien, de Sivasubramanian Ramanathan. El repositorio incluye un script `synth.py` con parámetros de tono (semitonos), rango (escala del movimiento de tono) y velocidad. La validación publicada cubre 60 comprobaciones de síntesis que produjeron salida finita y no silenciosa por debajo del fondo de escala; el autor advierte explícitamente que estas comprobaciones no establecen precisión de pronunciación, equivalencia perceptiva ni velocidad por dispositivo.

## Capacidades

- Síntesis de voz (text-to-speech) en hokkien, con variantes de Malasia y Singapur.
- Control de prosodia mediante parámetros de tono (pitch en semitonos), rango de entonación y velocidad.
- Salida de audio mono a 24 kHz.
- Ejecución en inferencia local mediante ONNX Runtime, sin necesidad de token de Hugging Face ni acceso privado.
- El demo de navegador gestiona streaming por separado del flujo local.
- No dispone de soporte declarado de tool calling, razonamiento, visión, audio de entrada ni otras capacidades multimodales.

## Casos de uso

- Locución embebida en dispositivos con muy poca memoria: el grafo de ~987 KB permite incluir TTS en microcontroladores, routers o dispositivos IoT, siempre que se añada el almacenamiento de los diccionarios (~10,53 MB) y del frontend.
- Aplicaciones web de streaming en navegador: el modelo incluye una ruta de streaming separada en el demo de navegador, adecuada para interfaces donde el audio se reproduce a medida que se genera.
- Herramientas de accesibilidad para comunidades de habla hokkien en Malasia y Singapur: lectura en voz alta de textos en hokkien, una variante lingüística con escaso soporte TTS comercial.
- Prototipado rápido de asistentes de voz regionales: el tamaño reducido y la licencia Apache-2.0 permiten iterar en local sin costes de API.
- Locución de contenido educativo y cultural: generación de audios de pronunciación o narraciones en hokkien con control de velocidad y entonación.
- Integración en pipelines de CI: la salida determinista y los hashes de validación publicados (`validation.json`) permiten verificar que el grafo produce audio finito y no silencioso en cada compilación.
- Investigación en TTS de bajos recursos: la cadena modelo base → Fast documentada sirve como referencia para estudiar optimizaciones de grafos ONNX sobre voces derivadas de modelos de profesor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única validación reportada es interna: 60 comprobaciones de síntesis con salida finita, no silenciosa y por debajo del fondo de escala, y coincidencia de duración en los demos respecto al modelo compacto de origen. El autor advierte que estas cifras no demuestran precisión de pronunciación, equivalencia perceptiva ni velocidad específica por dispositivo.

## Requisitos de hardware

- VRAM: no disponible de forma explícita; el grafo ONNX ocupa ~987 KB, por lo que la carga en memoria es mínima y el cuello de botella es el almacenamiento de los diccionarios (~10,53 MB).
- CPU: viable para inferencia local en CPU mediante ONNX Runtime, dado el tamaño del grafo.
- GPU: no se especifican GPU recomendadas. Por tamaño, cualquier GPU consumer (incluso integradas) sería suficiente; no hay datos de latencia ni throughput por dispositivo.
- Opciones de despliegue: ONNX Runtime en local con `synth.py`; el repo indica gestión de streaming separada en el demo de navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este formato de TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.1 | TTS, ONNX | 987.449 bytes (grafo) + ~10,53 MB de diccionarios | Hokkien (Malasia/Singapur) | Apache-2.0 (pesos y código); frontend con términos no comerciales | Hugging Face, descarga libre |
| Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1 | TTS, ONNX (modelo base) | ~1 MB (referencia "1mb") | Hokkien (Malasia/Singapur) | Apache-2.0 | Hugging Face |
| MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS (A*STAR) | TTS (modelo profesor) | No disponible | Hokkien | MERaLiON Public Licence v3 | Hugging Face |

La variante Fast mantiene los pesos del modelo base y aplica optimizaciones de grafo, por lo que la comparación con v0.1 se centra en el formato del banco armónico y la normalización. Frente al modelo profesor de MERaLiON, kuih-tts es un derivado mucho más compacto pero con la limitación de su dependencia de los términos no comerciales del frontend Paradee-Hokkien.

## Limitaciones y advertencias

- Solo hokkien: no soporta otros idiomas ni traducciones; la etiqueta de idioma es `nan`.
- El frontend Paradee-Hokkien incluye términos no comerciales heredados de terceros (ver `frontend/vendor/paradee_hokkien/NOTICE` y `LICENSE`), por lo que la licencia Apache-2.0 del modelo no cubre automáticamente todo el pipeline para uso comercial.
- La cadena de origen incluye MERaLiON-OmniVoice-Hokkien-TTS bajo MERaLiON Public Licence v3, con cláusulas de exención de garantía.
- Los diccionarios de fuentes externas pueden tener licencias propias (CC BY-SA 4.0 para Wiktionary o lexicones de hokkien; CC BY 4.0 para fuentes de cantonés).
- Riesgo de alucinación no aplica como en modelos de lenguaje, pero el autor advierte que la validación publicada no establece precisión de pronunciación ni equivalencia perceptiva.
- Requiere almacenar los diccionarios (~10,53 MB) además del grafo, por lo que el despliegue real supera ampliamente el tamaño nominal de 1 MB.
- Sin datos de latencia, throughput ni soporte GPU declarado; no hay benchmarks públicos.
- Repositorio sin descargas ni likes en el momento de redactar la ficha; comunidad y soporte mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yiklung-hokkien-1mb-v0.1
- Modelo profesor (MERaLiON): https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Licencia MERaLiON Public Licence v3: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS/resolve/main/MERaLiON-Public-Licence-v3.pdf
- Repositorio de código: https://github.com/suarify/kuih-tts
- Grafo ONNX: kuih-tts-yiklung-hokkien-1mb-fast-0.1.onnx (en el repositorio del modelo)
- Muestras de audio: `samples/preview.wav` y `samples/comparison.wav` (en el repositorio del modelo)
- Validación: `validation.json` (en el repositorio del modelo)
- Avisos de terceros de Paradee-Hokkien: `frontend/vendor/paradee_hokkien/NOTICE` y `frontend/vendor/paradee_hokkien/LICENSE` (en el repositorio del modelo)

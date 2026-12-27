# Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.1

## Resumen

Yeelian · Hokkien · Kuih TTS 1MB Fast 0.1 es un modelo de sintesis de voz (text-to-speech) en formato ONNX desarrollado por Suarify, centrado exclusivamente en el hokkien (variantes de Malasia y Singapur). El grafico ONNX ocupa 987.449 bytes (aproximadamente 0,94 MB) y genera audio mono a 24 kHz. Es una version optimizada de Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1, en la que se sustituye el banco armonico explicito por una suma en forma cerrada, se precalcula la normalizacion de solapamiento y se simplifica la interpolacion del limitador.

Su relevancia radica en que demuestra que es posible empaquetar una voz TTS en menos de 1 MB de pesos ONNX, lo que permite despliegues en entornos con recursos muy limitados (navegador, dispositivos embebidos o edge). No obstante, el runtime y los recursos de pronunciacion (diccionarios compartidos de unos 10,53 MB) requieren almacenamiento adicional, por lo que el tamano real de despliegue es mayor que el del propio grafico.

El modelo esta publicado bajo licencia Apache-2.0 en lo relativo a pesos y codigo de runtime, con la salvedad de ciertos componentes de terceros con terminos no comerciales o de atribucion (por ejemplo, Paradee-Hokkien y MERaLiON-OmniVoice-Hokkien-TTS). A fecha de la informacion disponible, el repositorio registra 0 descargas y 0 likes, y fue creado el 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de sintesis de voz (TTS) exportada a ONNX; sintetizador compacto (1 MB) con banco armonico sustituido por suma en forma cerrada, normalizacion de solapamiento precalculada y limitador interpolado |
| Parametros totales | No disponible (el fichero ONNX pesa 987.449 bytes; no se indica el numero de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo TTS; el limite practico es la longitud del texto de entrada, no especificado) |
| Tipos de cuantizacion | No disponible (unico grafico ONNX de 987.449 bytes; no se enumeran variantes cuantizadas) |
| Idiomas soportados | Hokkien (variantes de Malasia y Singapur); el campo de idioma del frontmatter aparece como "nan" |
| Licencia | Apache-2.0 (pesos y runtime), con componentes de terceros sujetos a terminos adicionales no comerciales (Paradee-Hokkien, MERaLiON) |
| Formato de pesos | ONNX (`kuih-tts-yeelian-hokkien-1mb-fast-0.1.onnx`); audio de salida WAV mono a 24 kHz |

## Arquitectura y entrenamiento

La arquitectura es un sintetizador TTS neuronal exportado a ONNX. Respecto al modelo base `kuih-tts-yeelian-hokkien-1mb-v0.1`, la variante Fast conserva los pesos del hablante y aplica tres optimizaciones de calculo: reemplaza el banco armonico explicito por una suma en forma cerrada, precalcula la normalizacion de solapamiento y simplifica la interpolacion del limitador. El resultado es un grafico de 987.449 bytes que produce audio mono a 24 kHz.

El frontend de pronunciacion integra Paradee-Hokkien (de Sivasubramanian Ramanathan), que requiere alrededor de 10,53 MB de diccionarios compartidos. La canalizacion original de voz reconoce el uso de MERaLiON-OmniVoice-Hokkien-TTS (A*STAR I2R) como referencia. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; tampoco se detalla la funcion de perdida ni las tecnicas de decodificacion.

## Capacidades

- Sintesis de voz a partir de texto en hokkien (variantes de Malasia y Singapur), con salida WAV mono a 24 kHz.
- Control de prosodia en tiempo de sintesis: tono en semitonos (`--pitch`), amplitud del movimiento tonal (`--range`) y velocidad de lectura (`--speed`).
- Despliegue compacto: el grafico ONNX pesa menos de 1 MB, apto para entornos con restricciones de memoria.
- Ejecucion local mediante Python (`synth.py`) y soporte de demo en navegador con gestion de streaming separada.
- Sin capacidades de generacion de texto, razonamiento, codigo, vision, tool calling ni agentes: es estrictamente un modelo TTS.
- No se declara soporte multilingue; el modelo esta limitado al hokkien.

## Casos de uso

- **Avisos publicos en hokkien para comunidades de Malasia y Singapur**: sintesis de anuncios breves (transporte, comercios, servicios locales) desde texto en hokkien, aprovechando el peso reducido del grafico para integrarlo en aplicaciones moviles o quioscos con memoria limitada.
- **Inclusion de voz en aplicaciones web**: despliegue del grafico ONNX en el navegador para leer menus, botones o mensajes de interfaz en hokkien, con el demo de navegador del proyecto como referencia para el manejo de streaming.
- **Dispositivos embebidos y edge**: incorporacion de una voz hokkien en altavoces o terminales con poca RAM, dado que el modelo de 1 MB deja margen para el runtime mientras los diccionarios (10,53 MB) se cargan en almacenamiento.
- **Aprendizaje y preservacion linguistica**: generacion de material de escucha en hokkien para aulas o aplicaciones de aprendizaje de lengua, con control de velocidad y tono para ajustar la dificultad de pronunciacion.
- **Prototipado rapido de interfaces conversacionales**: pruebas de concepto de asistentes por voz en hokkien donde el coste de inferencia y el tamano de despliegue son criticos, usando la CLI `synth.py` para validar frases de ejemplo.
- **Accesibilidad para hablantes de hokkien**: lectura en voz alta de noticias, mensajes o documentos para usuarios con discapacidad visual, mediante la sintesis local sin dependencia de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica validacion reportada consiste en 60 comprobaciones de sintesis que produjeron salida finita, no silenciosa y por debajo del nivel maximo; las longitudes de las demos coincidieron con las del modelo compacto de origen. El propio autor advierte que estas comprobaciones no establecen precision de pronunciacion, equivalencia perceptiva ni velocidad especifica por dispositivo.

## Requisitos de hardware

- **VRAM/RAM para inferencia**: no se especifica; el grafico ONNX ocupa 987.449 bytes y debe sumarse el runtime de ONNX y alrededor de 10,53 MB de diccionarios compartidos.
- **GPU recomendadas**: no disponible (no se indican GPU objetivo; el modelo esta disenado para despliegue ligero).
- **Compatibilidad con GPU de consumo**: previsiblemente apto para cualquier GPU o incluso CPU, dado el tamano del grafico, aunque no hay datos publicados de rendimiento por dispositivo.
- **Opciones de despliegue**: runtime ONNX (Python con `requirements.txt` y `synth.py`), demo en navegador con streaming; no se mencionan vLLM, llama.cpp ni TGI (no aplican a un TTS ONNX).
- **Latencia y throughput**: no disponibles; las 60 comprobaciones de validacion no midieron velocidad por dispositivo.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.1 | TTS ONNX | 987.449 bytes (grafico) + ~10,53 MB diccionarios | Hokkien (Malasia, Singapur) | Apache-2.0 (con terminos de terceros) | Version optimizada del siguiente |
| Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1 | TTS ONNX | No disponible | Hokkien | No disponible | Modelo base compacto; usa banco armonico explicito |
| MERaLiON-OmniVoice-Hokkien-TTS (A*STAR I2R) | TTS | No disponible | Hokkien | No disponible | Usado en la canalizacion original de voz |

No se dispone de datos de contexto, benchmarks ni rendimiento comparado para estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo cubre hokkien; no se ha verificado soporte para otras lenguas o variantes fuera de Malasia y Singapur.
- Las 60 comprobaciones de validacion no demuestran precision de pronunciacion ni equivalencia perceptiva frente al modelo compacto original.
- El frontend Paradee-Hokkien incluye terminos upstream no comerciales, por lo que la licencia Apache-2.0 no se aplica sin restricciones a todos los componentes; revisar `LICENSE` y `NOTICE` en el repositorio GitHub antes de uso comercial.
- Los diccionarios compartidos (~10,53 MB) y los diccionarios de lexico hokkien (CC BY-SA 4.0) y fuentes en cantonés (CC BY 4.0) anaden obligaciones de atribucion.
- El campo de idioma del frontmatter aparece como "nan", lo que puede dificultar el filtrado automatico por idioma en plataformas.
- No hay datos publicados sobre sesgos, riesgo de alucinacion acustica, calidad en textos largos o comportamiento en produccion.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de adopcion ni validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-fast-0.1
- Modelo base: https://huggingface.co/Suarify/kuih-tts-yeelian-hokkien-1mb-v0.1/tree/d6b7fa25821636d1add18abd3bfd740dc5439ae9
- Repositorio GitHub: https://github.com/suarify/kuih-tts
- MERaLiON-OmniVoice-Hokkien-TTS: https://huggingface.co/MERaLiON/MERaLiON-OmniVoice-Hokkien-TTS
- Aviso de terceros Paradee-Hokkien: frontend/vendor/paradee_hokkien/NOTICE (en el repositorio)
- Licencia Paradee-Hokkien: frontend/vendor/paradee_hokkien/LICENSE (en el repositorio)
- Muestras de audio: samples/preview.wav y samples/comparison.wav (en el repositorio)
- Validacion: validation.json (en el repositorio)

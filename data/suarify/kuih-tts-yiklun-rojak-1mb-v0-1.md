# Suarify/kuih-tts-yiklun-rojak-1mb-v0.1

## Resumen

Kuih TTS 1MB · Yiklun v0.1 es un modelo de sintesis de voz (text-to-speech) compacto publicado por Suarify, disenado para generar audio mono a 24 kHz con voces de Malasia y Singapur. Su rasgo mas distintivo es el tamano: los pesos ONNX ocupan exactamente 986.248 bytes (menos de 1 MB), lo que lo convierte en una propuesta extrema de eficiencia para despliegue embebido. El frontend de pronunciacion, el runtime y las dependencias de Python anaden espacio adicional.

El modelo esta orientado al codigo mezclado de habla cotidiana: Singlish, Manglish, malayo, mandarin y frases que alternan idiomas dentro de una misma oracion, un escenario habitual en Malasia y Singapur que la mayoria de los TTS multilingues genericos no cubren bien. La model card ofrece ejemplos concretos como "Already close meh? Can wait lah." o frases que combinan chino, ingles y malayo.

Se trata de una version experimental y temprana (v0.1, publicada el 22 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta). El autor advierte explicitamente de que las comprobaciones de validacion solo verifican que las 60 entradas de validacion producen audio finito, no silencioso y por debajo de escala completa, lo que **no** demuestra inteligibilidad ni naturalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador residual de 144 canales sobre un codificador de texto y un predictor de timing heredados de la familia de 2 MB; arquitectura base no detallada |
| Parametros totales | No disponible (pesos ONNX de 986.248 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en), malayo (ms), mandarin (zh); variantes Singlish y Manglish |
| Licencia | Apache-2.0 (salvo fuentes upstream con licencias propias: CC BY-SA 4.0, CC BY 4.0) |
| Formato de pesos | ONNX (`kuih-tts-1mb-yiklun-v0.1.onnx`) |

Datos adicionales: frecuencia de muestreo de salida 24 kHz, audio mono, libreria `onnx`, pipeline `text-to-speech`, tamano de repositorio 0.0 GB.

## Arquitectura y entrenamiento

La v0.1 de 1 MB reutiliza el codificador de texto y el predictor de timing de la familia de modelos de 2 MB. Sobre esa base incorpora un decodificador residual de 144 canales que aprende a partir de caracteristicas de un modelo maestro alineadas. La salida incluye calibracion, una correccion de sonoridad (*voicing correction*) consciente de la energia y limitacion de picos local.

No se especifican en la model card el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni el detalle de la arquitectura interna (transformer, difusion o hibrida). Si se menciona que el frontend de pronunciacion emplea recursos linguisticos externos: Wiktionary (CC BY-SA 4.0), lexicos de hokkien y fuentes de cantonés (CC BY 4.0), cuyos terminos y creditos se recogen en el repositorio de GitHub `suarify/kuih-tts` (ficheros `LICENSE` y `NOTICE`).

## Capacidades

- Sintesis de voz (text-to-speech) a 24 kHz mono.
- Manejo de codigo mezclado: Singlish, Manglish, malayo, mandarin y frases que alternan idiomas dentro de la misma oracion.
- Control de prosodia basico: velocidad, tono en semitonos (`--pitch`) y rango de movimiento tonal (`--range`).
- Frontend de pronunciacion basado en spaCy (`en_core_web_sm`) para el procesamiento linguistico previo.
- Generacion de audio local, sin necesidad de token de Hugging Face ni acceso privado.
- Ejecucion via ONNX Runtime en Python.

## Casos de uso

- **Aplicaciones de voz para Malasia y Singapur:** generacion de avisos, menus telefonicos y respuestas de voz en Singlish y Manglish, con mezcla natural de malayo, mandarin e ingles, escenario que la mayoria de TTS genericos no cubre.
- **Sistemas embebidos y dispositivos de bajo consumo:** el peso de 986 KB permite integrar sintesis de voz en microcontroladores, dispositivos IoT o terminales con memoria muy limitada donde otros TTS no caben.
- **Prototipado rapido de experiencias conversacionales:** demos y pruebas de concepto de asistentes de voz multilingues sin depender de APIs en la nube, usando el script `synth.py` del repositorio.
- **Audiolibros y contenido educativo multilingue:** lectura de textos con frases mezcladas en ingles, malayo y mandarin, ajustando velocidad y tono con los parametros `--speed`, `--pitch` y `--range`.
- **Aplicaciones de accesibilidad:** lectura en voz alta de interfaces y contenidos para usuarios de habla mixta en el sudeste asiatico, ejecutable en local.
- **Evaluacion experimental de TTS ultracompacto:** uso como referencia en investigacion sobre modelos de voz sub-megabyte, comparando la version de 1 MB con la de 2 MB mediante los ficheros de comparacion A/B incluidos en el repositorio.
- **Integracion en pipelines offline:** generacion de clips de audio por lotes en entornos sin conectividad, al no requerir autenticacion ni servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La unica validacion reportada es tecnica y binaria: las 60 entradas de validacion producen salida finita, no silenciosa y por debajo de la escala completa. El autor indica expresamente que estas comprobaciones no establecen inteligibilidad ni naturalidad. El fichero `validation.json` contiene los resultados de validacion y los hashes SHA-256.

## Requisitos de hardware

- **VRAM estimada:** minima. Los pesos ONNX ocupan 0,99 MB; el consumo dominara por el runtime ONNX Runtime, spaCy (`en_core_web_sm`) y las dependencias de Python, no por el modelo.
- **GPU recomendadas:** no es un modelo orientado a GPU; se ejecuta en CPU de forma viable. Cualquier GPU consumer (RTX 3060, RTX 4090, etc.) funciona, pero no es necesaria.
- **Consumer GPU:** cabe en cualquier GPU y en la mayoria de dispositivos embebidos.
- **Opciones de despliegue:** ONNX Runtime (libreria declarada), script `synth.py` incluido en el repositorio, y cualquier framework compatible con ONNX.
- **Latencia y throughput:** no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Kuih TTS 1MB · Yiklun v0.1 | 986.248 bytes (ONNX) | en, ms, zh (Singlish, Manglish) | Apache-2.0 (con fuentes CC BY-SA 4.0 / CC BY 4.0) | Experimental, v0.1; sin benchmarks publicados |
| Kuih TTS 2MB (familia Suarify) | ~2 MB | en, ms, zh (Singlish, Manglish) | Apache-2.0 (segun el repositorio) | Version de mayor tamano de la misma familia; usada como referencia A/B |
| Otros TTS multilingues open source | Habitualmente decenas o cientos de millones de parametros | Variable | Variable | No se dispone de una comparativa oficial en la informacion proporcionada |

Los datos de comparativa con alternativas externas no estan disponibles en la informacion proporcionada. La comparacion mas directa documentada es la del propio autor entre la version de 1 MB y la de 2 MB, con audios A/B en `samples/Yiklun_AB.wav`.

## Limitaciones y advertencias

- **Modelo experimental:** el autor lo describe explicitamente como una release compacta experimental (v0.1); no hay garantia de inteligibilidad ni de naturalidad.
- **Validacion insuficiente para produccion:** las 60 entradas de validacion solo comprueban que la salida es finita y no silenciosa; no hay metricas de calidad percibida ni evaluaciones objetivas.
- **Puntos de riesgo indicados por el autor:** consonantes finales, tonos del mandarin y cambios de idioma dentro de la frase.
- **Sesgos:** no disponibles.
- **Alucinacion:** no aplica en el sentido de generacion de texto, pero un TTS puede producir pronunciaciones erroneas o artefactos audibles; no hay datos al respecto.
- **Limitaciones de idioma:** solo en, ms y zh, con variantes Singlish y Manglish; no se documenta cobertura de otros idiomas o acentos.
- **Licencia:** Apache-2.0 permite uso comercial y no comercial, pero las fuentes upstream (Wiktionary CC BY-SA 4.0, lexicos de hokkien, fuentes de cantonés CC BY 4.0) imponen atribucion y, en el caso de CC BY-SA, posiblemente condiciones de compartir igual; revisar `LICENSE` y `NOTICE` en el repositorio de GitHub antes de un uso en produccion.
- **Madurez del proyecto:** 0 descargas y 0 likes en el momento de la consulta, creado el 22 de diciembre de 2026; sin comunidad ni soporte documentado.
- **Dependencias:** requiere spaCy (`en_core_web_sm`) y el runtime ONNX en Python, lo que anade peso mas alla de los 986 KB de los pesos.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.1)
- [Repositorio GitHub suarify/kuih-tts](https://github.com/suarify/kuih-tts)
- [Repositorio de pesos ONNX](https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.1/blob/main/kuih-tts-1mb-yiklun-v0.1.onnx)
- [Audio de previsualizacion 1 MB](https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.1/blob/main/samples/Yiklun_1M.wav)
- [Comparativa A/B 2 MB vs 1 MB](https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.1/blob/main/samples/Yiklun_AB.wav)
- [Validacion y SHA-256](https://huggingface.co/Suarify/kuih-tts-yiklun-rojak-1mb-v0.1/blob/main/validation.json)

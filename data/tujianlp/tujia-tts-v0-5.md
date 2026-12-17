# TujiaNLP/tujia-tts-v0.5

## Resumen

`tujia-tts v0.5` es un modelo de síntesis de voz (text-to-speech) de un solo hablante desarrollado por TujiaNLP para la lengua tujia, una lengua minoritaria en peligro de desaparición. El modelo recibe como entrada pinyin Ye (la transcripción de Ye De-shu, con letras de tono `x / f / r / v`) o IPA con tonos, y produce audio mono a 16 kHz con una única voz: `badou`. No acepta caracteres chinos como entrada.

Técnicamente se trata de un VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) exportado a ONNX (opset 15, IR 8), con hop 256 y factores de sobremuestreo 8/8/4. El checkpoint corresponde a la época 387 de un entrenamiento desde cero de 400 épocas, con una pérdida de mel de validación de 0.4413. El repositorio ocupa 0.2 GB y el archivo de pesos pesa 63.354.317 bytes.

Su relevancia radica en que aborda un caso de baja disponibilidad de datos (4,655 horas y 9.757 clips) para una lengua con pocos recursos, y lo hace mediante conversión de voz de 17 hablantes originales hacia la voz consentida `badou`, de modo que el modelo nunca ve los timbres originales. La licencia es de tipo research-preview: los pesos son solo para investigación y el código es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (texto a mel + vocoder integrado), hop 256, upsample 8/8/4 |
| Parametros totales | no disponible (peso ONNX de 63.354.317 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada estable hasta ~8 s (≈30 sílabas) por llamada |
| Tipos de cuantizacion | no disponible (distribución en ONNX, sin variantes cuantizadas publicadas) |
| Idiomas soportados | zh (tujia, con notación pinyin Ye o IPA con tonos) |
| Licencia | research-preview (pesos solo para investigación; código MIT) |
| Formato de pesos | ONNX (opset 15, IR 8) + `.onnx.json` |

Datos adicionales de la model card: 40 símbolos (34 fonemas + `T0`–`T4` + 4 tokens de control), un solo hablante (`badou`), frecuencia de muestreo 16.000 Hz mono, SHA256 `cfd6b4ede4af9bd9a9281aa173949068c983de672702cd264516aad51d9d6bf9`.

## Arquitectura y entrenamiento

El modelo es un VITS de un solo hablante. El grafo ONNX de `SynthesizerTrn` tiene exactamente tres entradas (`input`, `input_lengths`, `scales`) y carece de canal `emb_g` / `sid`, por lo que no hay condicionamiento por hablante: cambiar de voz exige cambiar de archivo de modelo. La salida es audio mono a 16 kHz.

El entrenamiento se realizó desde cero durante 400 épocas; el checkpoint publicado es la época 387 (pérdida de mel de validación 0.4413), y las 13 épocas restantes no mejoraron ese valor. El corpus consta de 9.757 clips con una duración total de 4,655 horas, procedentes de 17 hablantes originales, todos convertidos al timbre `badou` mediante conversión de voz y ecualizados antes del entrenamiento. Los clips están recortados en enunciados más cortos (mediana de 1,35 s, p90 de 2,93 s, rango 0,65–7,96 s). El modelo nunca ve los timbres originales de los otros hablantes y no puede reproducirlos. Los clips no se distribuyen.

En el lado del texto, el preprocesado delega la división silábica, el análisis de iniciales/finales y la normalización de tonos en el paquete `tujia-nlp` (`tujia_nlp.corpus`, `tujia_nlp.tones`). La tabla de 40 símbolos incluye finales `-ng` como `aŋ/eŋ/iŋ/oŋ` y la regla `z/c/s/r + i → ɿ`. Los símbolos ausentes de la tabla (por ejemplo la oclusiva retrofleja `ʈ`, presente en v0.4 y ausente en v0.5) se descartan y se contabilizan en `n_unknown` en lugar de lanzar un error. En el lado de la onda, `postprocess()` recorta silencios iniciales y finales (−40 dBFS respecto al pico, margen de 30 ms), normaliza el pico a −1 dBFS y aplica fundidos de 10 ms de entrada y salida.

## Capacidades

- Síntesis de voz mono a 16 kHz a partir de pinyin Ye con letras de tono o de IPA con tonos.
- Voz única (`badou`), sin condicionamiento por hablante ni cambio de voz en tiempo de inferencia.
- Control de velocidad mediante el parámetro `length_scale` (único control disponible).
- Troceado automático de texto en puntuación mediante `tujia_tts.split_text()`, con costura de fragmentos con una pausa de 180 ms en el Space.
- Descarte controlado de símbolos desconocidos con contador `n_unknown`.
- No soporta caracteres chinos como entrada.
- No dispone de control de prosodia (sin SSML, pausas ni énfasis).
- No dispone de tool calling, razonamiento, visión ni capacidades de agente: es un modelo puramente de TTS.

## Casos de uso

- Investigación en TTS de bajos recursos: el modelo sirve como línea base reproducible para experimentar con VITS sobre una lengua con menos de 5 horas de audio, comparando configuraciones de entrenamiento y tablas fonéticas.
- Material de demostración comunitaria: generar muestras de audio en tujia para que hablantes nativos las revisen y validen antes de difundirlas en contextos culturales.
- Prototipado de interfaces de voz en tujia: integrar el modelo en un prototipo de asistente o lector que convierta texto en pinyin Ye a audio, usando el troceado automático para frases largas.
- Accesibilidad y preservación lingüística: producir locuciones de apoyo para materiales de documentación de la lengua, siempre con revisión de hablantes nativos.
- Evaluación de tuberías de conversión de voz: el modelo permite estudiar cómo afecta la conversión de timbre previa al entrenamiento a la calidad final, dado que todo el corpus se pasó por VC hacia `badou`.
- Pruebas de integración ONNX: al ser un grafo ONNX de tres entradas, es adecuado para validar despliegues con `onnxruntime` en entornos sin GPU y medir latencia de un modelo de 63 MB.
- Generación de audiolibros o canciones de prueba: la model card menciona un test fijo de 53 líneas de letra, útil para medir deriva de duración en fragmentos largos antes de un despliegue real.

## Benchmarks y rendimiento

| Metrica | v0.4 | v0.5.0 |
|---|---|---|
| Clips / horas | 3.881 / 6,47 h | 9.757 / 4,66 h |
| Simbolos | 41 | 40 |
| Validation mel loss | 0.4195 | 0.4413 (epoca 387) |
| Round-trip ASR probe | 0.972 | no ejecutado todavia |
| Duracion mediana de silaba vs humano | 221 ms (humano 222 ms) | ver problemas conocidos |

La model card advierte explicitamente de que los valores de `val_mel` de v0.4 y v0.5 no son comparables: v0.4 se ajusto sobre una particion de validacion distinta y con un inventario de 41 simbolos. La sonda round-trip y las estadisticas de duracion no se han vuelto a ejecutar para v0.5. En el test fijo de 53 lineas de letra, este checkpoint tarda 124,7 s frente a 111,7 s de la epoca 362 del mismo entrenamiento (+11,6 %), pese a tener menor perdida de validacion (0.4413 frente a 0.4415).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el peso ONNX ocupa 63.354.317 bytes (≈60 MB), por lo que la huella en memoria es muy reducida y cabe en CPU.
- GPU recomendadas: no se especifican; al ser un modelo ONNX de ~60 MB, cualquier GPU consumer moderna es suficiente y probablemente innecesaria.
- Cabe en GPU consumer: si, en cualquier GPU con unos cientos de MB libres; tambien en CPU via `onnxruntime`.
- Opciones de despliegue: `onnxruntime` (libreria declarada), y el Space asociado que aplica `postprocess()` y la costura de fragmentos con pausa de 180 ms.
- Latencia y throughput estimados: no disponibles. La model card solo reporta tiempos agregados del test de 53 lineas (124,7 s para el checkpoint v0.5).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tujia-tts v0.5 | no disponible (ONNX de 63,35 MB) | hasta ~8 s por llamada (≈30 silabas) | val_mel 0.4413; round-trip ASR no ejecutado | research-preview (pesos), MIT (codigo) | Hugging Face, ONNX |
| tujia-tts v0.4 | no disponible | no disponible | val_mel 0.4195 (no comparable); round-trip ASR 0.972 | research-preview | version anterior del mismo proyecto |
| tujia-tts v0.1 | no disponible | no disponible | fallo en la sonda de inteligibilidad; no publicado | no aplica | no disponible |

No se dispone de datos de otros modelos TTS de tujia en la informacion proporcionada para establecer una comparativa externa.

## Limitaciones y advertencias

- Deriva de duracion a nivel de frase: en el test fijo de 53 lineas de letra, el modelo tarda 124,7 s frente a 111,7 s de la epoca 362 (+11,6 %), aunque su perdida de validacion sea menor. El predictor de duracion funciona mejor en enunciados cortos de validacion que en lineas largas; conviene escuchar antes de desplegar y usar `length_scale` ligeramente por debajo de 1.0 si una linea suena arrastrada.
- Tono aproximado: los tokens de tono se entrenan con la anotacion del corpus; no se modelan sandhi ni alargamientos enfaticos.
- Timbre vocal convertido, no grabado: todo el audio de entrenamiento es salida de conversion de voz en el timbre `badou`; voces de origen muy susurradas o muy jovenes pueden dejar artefactos que sobrevivieron a la conversion.
- Las palabras monosilabicas siguen siendo el punto mas debil, por su sensibilidad a la prosodia y a la tasa de 16 ms por trama.
- Sin control de prosodia: no hay SSML, pausas ni enfasis; `length_scale` es el unico parametro ajustable.
- Tabla de fonemas cambiada: los `.onnx.json` de v0.4 no son intercambiables con este modelo (41 → 40 simbolos).
- Longitud de entrada: los clips de entrenamiento van de 0,65 a 7,96 s (mediana 1,35 s, p90 2,93 s). Una llamada es estable hasta ~8 s (≈30 silabas); mas alla, el predictor de duracion deriva. `tujia_tts.split_text()` trocea en puntuacion y el Space cose los fragmentos con 180 ms de pausa; los cortes caen en fronteras de palabra separadas por espacios, nunca dentro de una palabra, por lo que la entrada debe estar tokenizada con espacios: una cadena sin espacios se considera una sola palabra y no se corta.
- No soporta caracteres chinos como entrada.
- Licencia: los pesos son solo para uso en investigacion segun `NOTICE`; el codigo es MIT. El uso comercial o la redistribucion requieren una revision de derechos.
- Etica: el tujia esta en peligro de desaparicion; las salidas deben ser revisadas por hablantes nativos antes de uso comunitario o educativo. No debe afirmarse que la salida es la grabacion de una persona real.
- Sesgos conocidos: no disponibles de forma explicita en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TujiaNLP/tujia-tts-v0.5
- Repositorio del proyecto (aviso de licencia): https://github.com/ibaibing/tujia-tts/blob/main/NOTICE

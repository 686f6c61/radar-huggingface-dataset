# Suarify/kecil-tts-firdaus-v0.1

## Resumen

Kecil-TTS Firdaus v0.1 es un modelo text-to-speech (TTS) en bahasa melayu (Malasia) con voz masculina, desarrollado por Suarify y publicado bajo licencia CC BY 4.0. Se deriva del modelo base sahilmahendrakar/Paradee-8M-v1.3 y se distribuye como un unico archivo ONNX cuantizado en int8 de 8,47 MB, disenado para ejecutarse en el navegador mediante transformers.js (WebGPU o WASM) o en una unica hebra de CPU en Python.

Con 7,9 millones de parametros y salida mono a 24 kHz, el modelo esta pensado para inferencia completamente local y offline, sin coste de servidor ni dependencia de API. Es una version temprana y el propio autor advierte de que la calidad es tosca: la voz suena robotica y las metricas de calidad estan por debajo de otras voces de la misma familia.

Su relevancia radica en el despliegue: un TTS de 8,5 MB que cabe en cualquier dispositivo y se ejecuta en el navegador es utili para prototipos, aplicaciones sin conexion y casos donde la privacidad impide enviar texto a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS derivado de Paradee-8M-v1.3) |
| Parametros totales | 7,9 M |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 (archivo ONNX cuantizado de 8,47 MB) |
| Idiomas soportados | ms (bahasa melayu, Malasia) |
| Licencia | CC BY 4.0 (codigo y pesos); ficheros de lexico derivados de Wiktionary bajo CC BY-SA 4.0 |
| Formato de pesos | ONNX (model_quantized.onnx), integracion con transformers.js |

## Arquitectura y entrenamiento

El modelo base es sahilmahendrakar/Paradee-8M-v1.3, de 8 millones de parametros aproximados, reajustado o adaptado por Suarify para bahasa melayu con voz masculina. La model card no detalla la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Los datos disponibles indican que la salida es audio mono a 24 kHz, que la entrada consiste en `input_ids` (int64 `[1,T]`) y `speed` (float32 `[1]`), y que el modelo incluye un modulo de G2P con ficheros de lexico (`kecil_tts/lexicon_e.json` y `js/g2p/lexicon_e.json`) derivados de Wiktionary. El modelo incorpora un head de log-F0 que reubico correctamente el tono en el rango masculino (~122 Hz frente a ~200 Hz de Yati), senal de que el comportamiento es del propio modelo y no un error de configuracion.

## Capacidades

- Sintesis de voz a partir de texto en bahasa melayu (Malasia).
- Voz masculina (firdaus), salida mono a 24 kHz.
- Control de velocidad mediante el parametro `speed`.
- Ejecucion en navegador con transformers.js (WebGPU o WASM), sin servidor.
- Ejecucion en Python con onnxruntime en una unica hebra de CPU.
- Funcionamiento totalmente offline: nada sale del dispositivo.
- Paquete Python instalable (`kecil_tts-0.1.0-py3-none-any.whl`).
- Salida via API `KecilTTS.from_pretrained` y `soundfile`.
- No se documenta soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- **Prototipos web sin servidor**: cargar el ONNX de 8,47 MB en una pestana del navegador con transformers.js y reproducir avisos o confirmaciones en bahasa melayu sin backend ni coste de API.
- **Aplicaciones offline en kioscos o tablets**: integrar la sintesis local en dispositivos sin conexion estable, usando ONNX Runtime sobre movil o escritorio, ya que el fichero es pequeno y cabe en el paquete de la app.
- **Avisos de voz en sistemas embebidos**: ejecutar la inferencia en una unica hebra de CPU para leer mensajes cortos (confirmaciones, alarmas, turnos) en dispositivos con recursos muy limitados.
- **Pruebas de concepto de accesibilidad**: generar lecturas de texto en bahasa melayu para validar un flujo de TTS antes de invertir en un modelo de mayor tamano, aceptando que la calidad actual suena robotica.
- **Generacion sintetica de datos de voz**: crear clips de entrenamiento o evaluacion en bahasa melayu para pipelines propios, indicando siempre que el audio es sintetico.
- **Integracion con el paquete Python distribuido**: usar `KecilTTS.from_pretrained` en un script que lee frases desde CSV y escribe WAV mono a 24 kHz con `soundfile`, como paso de postproduccion automatizado.

## Benchmarks y rendimiento

La model card publica unicamente evaluaciones subjetivas y metricas de inteligibilidad/calidad de voz. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) porque no aplican a un modelo TTS.

| Modelo | UTMOS medio / p10 |
|---|---|
| Yati v0.5 | 2,275 / 1,793 |
| Nicole v0.1 | 2,180 / 1,765 |
| Michael v0.3.1 | 1,813 / 1,445 |
| Firdaus v0.1 (este modelo) | 1,843 / 1,465 |

Metricas F0 en filas reservadas: voicing dropout 33 %, error V/UV 36 %, ratio V/UV de 10 a 90 de 2,35 (frente a 18 % / 28 % / 3,35 de Yati). No hay CER publicado. El propio autor indica que la voz suena robotica en pruebas de escucha.

## Requisitos de hardware

- VRAM estimada: sin requisito de GPU; el modelo cabe en memoria de CPU con 8,47 MB de pesos int8.
- GPU recomendadas: no aplica. WebGPU permite aceleracion en el navegador cuando esta disponible; en su defecto, WASM o CPU.
- Cabe en cualquier GPU de consumo e incluso en dispositivos sin GPU dedicada; ejecuta en una unica hebra de CPU en Python.
- Opciones de despliegue: transformers.js (WebGPU / WASM) en el navegador, onnxruntime en Python y paquete `kecil_tts` (wheel `kecil_tts-0.1.0-py3-none-any.whl`).
- Latencia y throughput: no disponibles. La model card solo indica que funciona en una hebra de CPU y en una pestana del navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad UTMOS medio / p10 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Firdaus v0.1 (este) | 7,9 M | no disponible | 1,843 / 1,465 | CC BY 4.0 (lexico CC BY-SA 4.0) | ONNX en HF, transformers.js y Python |
| Yati v0.5 | no disponible | no disponible | 2,275 / 1,793 | no disponible | familia kecil-tts de Suarify |
| Nicole v0.1 | no disponible | no disponible | 2,180 / 1,765 | no disponible | familia kecil-tts de Suarify |
| Michael v0.3.1 | no disponible | no disponible | 1,813 / 1,445 | no disponible | familia kecil-tts de Suarify |

Los tres modelos comparables provienen del mismo autor y la model card solo aporta sus UTMOS; no hay datos publicados de contexto, licencia especifica ni otros benchmarks para ellos.

## Limitaciones y advertencias

- Version temprana con calidad tosca: el autor indica que la voz suena robotica y que las metricas estan por debajo de Yati y Nicole.
- Riesgo de errores en nombres propios, numeros y cambios de idioma: hay que revisarlos de oido.
- F0 problematico: voicing dropout del 33 % y error V/UV del 36 % en filas reservadas.
- No hay CER publicado, por lo que no se conoce la tasa de error de caracteres.
- Solo bahasa melayu (Malasia): sin soporte documentado de otros idiomas.
- Licencia CC BY 4.0 para codigo y pesos, pero los ficheros de lexico derivados de Wiktionary son CC BY-SA 4.0; revisar el fichero NOTICE y cumplir la atribucion.
- Es voz sintetica: el autor pide declararlo explicitamente al usarla.
- Sin garantia: el modelo y su salida se entregan "AS IS", sin responsabilidad de Suarify.
- No se documentan sesgos demograficos ni de otro tipo; tampoco detalles de entrenamiento para evaluarlos.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kecil-tts-firdaus-v0.1
- Modelo base: https://huggingface.co/sahilmahendrakar/Paradee-8M-v1.3
- Paquete Python: https://huggingface.co/Suarify/kecil-tts-firdaus-v0.1/resolve/main/dist/kecil_tts-0.1.0-py3-none-any.whl
- Otros modelos de la familia: etiquetas `Yati v0.5`, `Nicole v0.1` y `Michael v0.3.1` citadas en la model card (enlaces no disponibles).

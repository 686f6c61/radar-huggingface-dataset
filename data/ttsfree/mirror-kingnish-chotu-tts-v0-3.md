# ttsfree/mirror-kingnish-chotu-tts-v0.3

## Resumen
Chotu-TTS v0.3 es un modelo de síntesis de voz (text-to-speech) ultraligero cuya versión espejo publica `ttsfree/mirror-kingnish-chotu-tts-v0.3` todavia en Hugging Face. El repositorio espejo lo mantiene el proyecto TTSFree4U (ttsfree4u.vercel.app) para conservar las voces operativas si el repositorio original cambiase de ubicación; los derechos permanecen en los autores originales, KingNish.

El modelo original destaca por su tamano: 792K parametros y un archivo ONNX en INT8 de apenas 0,95 MB (991.390 bytes en este espejo), con soporte de streaming en CPU y WASM, y una latencia de tiempo hasta el primer audio (TTFA) declarada de 5 ms. Incorpora 8 voces integradas de 896 bytes cada una, con calidad reportada mediante UTMOS medio de 4,35.

Resulta relevante ahora porque demuestra que un TTS usable puede desplegarse en el navegador o en dispositivos de borde sin GPU, con un consumo de recursos despreciable y con la promesa de hasta 125x tiempo real en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TTS en streaming, destilado de Kokoro; red neuronal de 792K parametros (detalles internos no disponibles) |
| Parametros totales | 792K |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo basado en contexto textual; emite audio en streaming) |
| Tipos de cuantizacion | INT8 (archivo ONNX `chotu_tts_v0_3_int8_all.onnx`) |
| Idiomas soportados | Ingles (`en`); variantes US y UK en las voces |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (INT8); embeddings de voz como ficheros `.bin` de 224 x float32 |

## Arquitectura y entrenamiento
La informacion disponible indica que el modelo original fue destilado a partir de Kokoro, con una arquitectura de red neuronal de 792K parametros que opera en ONNX y cuantizada a INT8. El modelo soporta streaming bidireccional (duplex) y esta disenado para ejecucion en CPU y WebAssembly, con un TTFA de 5 ms y hasta 125x tiempo real en CPU segun la model card original.

No se dispone de datos detallados sobre la composicion del corpus de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. En el espejo no se modifican los pesos: los archivos se verifican contra el SHA-256 de la revision fijada `cb381cebf3b28d32156789dd3f43fe87f6c2c764` del repositorio origen. La reproduccion de voz se realiza mediante embeddings de 224 valores float32 (896 bytes) blendables entre si.

## Capacidades
- Sintesis de voz a partir de texto en ingles, con salida de audio a 24 kHz.
- 8 voces integradas blendables (femeninas y masculinas, acentos US y UK): `af_heart`, `am_fenrir`, `am_michael`, `af_bella`, `am_adam`, `bf_emma`, `bm_lewis`, `af_nicole`.
- Streaming en tiempo real y modo duplex, con TTFA de 5 ms.
- Ejecucion en CPU y en WebAssembly, sin necesidad de GPU.
- Distintas variantes de cuantizacion y opciones de integracion en el ecosistema TTSFree4U (herramienta `chotu-tts` en PyPI).
- No se dispone de informacion sobre tool calling, agentes o capacidades multilingues mas alla del ingles.

## Casos de uso
- Lectura asistida en navegador: mediante ONNX y WASM se puede generar voz en el cliente a partir de texto seleccionado, sin enviar datos al servidor, gracias al tamano de 0,95 MB del modelo.
- Interfaces de voz embebidas en dispositivos de borde (Raspberry Pi, microcontroladores con CPU) donde no hay GPU: el modelo ocupa menos de 1 MB y funciona a multiples apliaciones de tiempo real en CPU.
- Avisos y alertas locales en aplicaciones de escritorio o moviles: la generacion instantanea (TTFA de 5 ms) permite leer notificaciones o estados en tiempo real.
- Pruebas rapidas de accesibilidad en prototipos web: integracion sencilla del runtime via `pip install chotu-tts` o mediante la demo en Spaces.
- Locuciones cortas para contenidos generados automaticamente (resumenes, reportes, notificaciones IoT): el bajo coste de inferencia permite generar miles de frases sin carga significativa.
- Reserva de disponibilidad de voces: al ser un espejo verificado por SHA-256, sirve a aplicaciones como TTSFree4U para garantizar la continuidad de las voces si el repositorio origen deja de estar disponible.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Parametros | 792K |
| Tamano del modelo (INT8) | 0,95 MB |
| TTFA | 5 ms |
| Velocidad en CPU | Hasta 125x tiempo real |
| UTMOS medio | 4,35 |
| UTMOS por voz | af_heart 4.469; am_fenrir 4.469; am_michael 4.438; af_bella 4.406; am_adam 4.375; bf_emma 4.312; bm_lewis 4.312; af_nicole 4.000 |

No se han publicado en la informacion disponible resultados de benchmarks comparativos adicionales (por ejemplo MMLU, HumanEval o GSM8K, que no aplican a un modelo TTS).

## Requisitos de hardware
- VRAM estimada: no requiere GPU; con CPU es suficiente (modelo de menos de 1 MB).
- GPU recomendadas: no aplica; puede ejecutarse en cualquier CPU moderno y en navegadores con WebAssembly.
- Cabe en cualquier dispositivo consumer, incluidos moviles y dispositivos de borde; no se necesita GPU dedicada.
- Opciones de despliegue: runtime ONNX (Python) via `chotu-tts`, WebAssembly en navegador, y despliegue web en Hugging Face Spaces.
- Latencia y throughput: TTFA de 5 ms y hasta 125x tiempo real en CPU (5 ms por el primer fragmento de audio).
- Almacenamiento: aproximadamente 0,95 MB para el modelo y 896 bytes por voz.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Chotu-TTS v0.3 | 792K | 0,95 MB INT8 | Ingles | Apache 2.0 | Destilado de Kokoro; TTFA 5 ms; UTMOS 4,35 |
| Kokoro-82M | 82M | Decenas de MB | Ingles y otros (segun card) | Apache 2.0 | Modelo origen; mayor calidad y tamano |
| Phonon 40M (Gradium) | 40M | No disponible | Ingles | CC BY-NC 4.0 | Uso no comercial; citado en el README del espejo |
| Kokoro-82M ONNX (onnx-community) | 82M | No disponible | Ingles | Apache 2.0 | Variante ONNX de Kokoro |

## Limitaciones y advertencias
- Solo soporta ingles (`language: en`); no se ofrecen idiomas adicionales.
- El repositorio es un espejo, no un modelo nuevo: cualquier correccion o actualizacion depende del repositorio origen KingNish/Chotu-TTS-v0.3.
- El espejo fija una revision concreta (`cb381ceb...`) y no incorpora cambios posteriores.
- El modelo es pequeno (792K), por lo que la calidad sera inferior a la de modelos TTS de decenas de millones de parametros; la propia card ofrece UTMOS de 4,000 en una de sus voces.
- La licencia Apache 2.0 cubre los pesos del modelo, pero el frontend fonemizador de referencia (`phonemizer`/eSpeak-NG) tiene licencia GPL-3.0-or-later, lo que puede afectar a la redistribucion si se integra en productos derivados.
- Otros componentes del ecosistema TTSFree4U (por ejemplo Phonon 40M) son de uso no comercial; no confundir sus terminos con los de este espejo.
- Espacio disponible en la informacion: no se detallan condiciones de seguridad, sesgos ni riesgos de uso malicioso (cloning o deepfakes); se recomienda revisar la documentacion del proyecto origen.

## Enlaces
- Repositorio espejo: https://huggingface.co/ttsfree/mirror-kingnish-chotu-tts-v0.3
- Repositorio origen: https://huggingface.co/KingNish/Chotu-TTS-v0.3
- Revision fijada en el espejo: https://huggingface.co/KingNish/Chotu-TTS-v0.3/tree/cb381cebf3b28d32156789dd3f43fe87f6c2c764
- Demo en línea: https://huggingface.co/spaces/KingNish/Chotu-TTS
- Codigo y entrenamiento: https://github.com/KingNish24/chotu-tts
- Paquete PyPI: https://pypi.org/project/chotu-tts/
- Proyecto TTSFree4U: https://ttsfree4u.vercel.app
- Coldbenchmark UTMOS: no disponible (no se enlaza paper)

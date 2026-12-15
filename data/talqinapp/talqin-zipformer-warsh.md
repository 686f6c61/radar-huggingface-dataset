# TalqinApp/talqin-zipformer-warsh

## Resumen

Talqin Zipformer (Warsh) es un modelo de reconocimiento automatico del habla (ASR) en streaming desarrollado por TalqinApp, disenado especificamente para transcribir recitaciones del Coran segun la riwaya de Warsh 'an Nafi'. Se trata de un modelo Zipformer causal con CTC de 22,3 millones de parametros, cuantizado a 8 bits (26 MB), que emite 60 unidades de sonido (fonemas/simbolos en `tokens.txt`) cada 40 ms con una latencia aproximada de 0,4 segundos. Su proposito no es transcribir palabras, sino producir la secuencia de sonidos que la aplicacion Talqin busca despues en el texto coranico para seguir la recitacion palabra por palabra y localizar el aleya correspondiente.

El modelo esta pensado para ejecutarse integramente en el dispositivo del recitador (telefono Android, iPhone, ordenador o navegador via WebAssembly) mediante sherpa-onnx, sin necesidad de servidor. Se entreno con 1.511 horas de audio de 59 recitadores, aplicando aumentos de datos que simulan condiciones reales de recitacion en casa: reverberacion, ruido, voces superpuestas, tonos mas agudos (para mujeres y ninos), velocidad hasta 1,3x y microfonos saturados.

Su relevancia radica en que demuestra que un modelo ASR de menos de 30 MB puede lograr tasas de error de sonido inferiores al 1% en audio limpio y del 3-4% en condiciones simuladas de sala, suficiente para que la busqueda de frases acierte en el 98,3% de los casos. Es un ejemplo de ASR especializado, ultraligero y offline para un dominio muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer causal (streaming) con cabeza CTC |
| Parametros totales | 22,3 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa en ventanas de 0,32 s en streaming) |
| Tipos de cuantizacion | int8 (8 bits) |
| Idiomas soportados | arabe (ar), restringido a recitacion coranica en la riwaya de Warsh |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (`model.int8.onnx`), optimizado con onnxruntime |

## Arquitectura y entrenamiento

El modelo es un Zipformer causal (streaming) con decodificacion CTC, disenado para inferencia incremental en tiempo real. Procesa el audio en fragmentos de 0,32 segundos y emite una unidad de sonido cada 40 ms, con un retardo de aproximadamente 0,4 segundos respecto al habla. El vocabulario de salida consta de 60 simbolos definidos en `tokens.txt`, que representan los sonidos de la recitacion y no palabras completas. El modelo se exporta a ONNX y se optimiza previamente con onnxruntime para acelerar su carga en dispositivos moviles.

El entrenamiento utilizo 1.511 horas de audio procedentes de 59 recitadores. Se aplicaron aumentos de datos orientados a condiciones domesticas reales: eco de sala, ruido ambiental, una segunda voz de fondo, elevacion de tono para simular voces femeninas e infantiles, aceleracion de la lectura hasta 1,3x, saturacion de microfono y concatenacion de frases con pausas breves. No se documenta en la informacion disponible el uso de RLHF, DPO ni un numero exacto de tokens de entrenamiento (al tratarse de un modelo de audio, la metrica relevante son las horas de audio).

## Capacidades

- Reconocimiento automatico del habla en streaming para recitacion coranica en la riwaya de Warsh 'an Nafi.
- Emision de 60 unidades de sonido (fonemas/simbolos) cada 40 ms, no de palabras.
- Inferencia causal con baja latencia (aproximadamente 0,4 s) apta para seguimiento en tiempo real.
- Ejecucion offline en Android, iPhone, ordenadores y navegador (WebAssembly) via sherpa-onnx.
- Rendimiento en dispositivos moviles de 2 a 15 veces mas rapido que el tiempo real.
- Integracion con la aplicacion Talqin para localizar el aleya y seguir la recitacion palabra por palabra.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo ASR puro).
- No dispone de capacidades de vision, audio generativo ni modo de razonamiento.

## Casos de uso

- Seguimiento de la recitacion en tiempo real: la aplicacion Talqin usa la secuencia de sonidos emitida cada 40 ms para alinear la recitacion del usuario con el texto coranico y resaltar la palabra que se esta pronunciando, gracias a la baja latencia de 0,4 s y al procesamiento en ventanas de 0,32 s.
- Localizacion automatica de aleyas: a partir de la secuencia de sonidos reconocida, la busqueda interna de la aplicacion identifica el fragmento del Coran correspondiente, con una tasa de acierto del 98,3% segun la model card.
- Aplicaciones moviles offline sin servidor: al pesar 26 MB en int8 y ejecutarse con sherpa-onnx, el modelo cabe en cualquier telefono y funciona sin conexion, lo que lo hace adecuado para apps de apoyo a la memorizacion (hifz) en entornos sin red.
- Apoyo a la memorizacion y practica de la recitacion: el modelo sigue la recitacion del estudiante y permite verificar que se esta recitando el texto correcto en la riwaya de Warsh, aunque la deteccion de errores concretos se delega en un modelo mayor.
- Transcripcion de audio coranico para indexacion y busqueda: permite convertir grabaciones de recitacion en secuencias de sonidos indexables para buscar pasajes dentro de un archivo de audio.
- Demos en navegador con WebAssembly: la compilacion a Wasm permite ofrecer una demostracion de reconocimiento de recitacion directamente en el navegador sin instalacion ni backend.
- Integracion en pipelines de audio para investigacion: sirve como modelo base ligero para experimentos de ASR especializado en arabe coranico y para comparar estrategias de aumentacion de datos en condiciones ruidosas.

## Benchmarks y rendimiento

Tasas de error de sonido sobre 200 clips de recitadores no vistos en entrenamiento:

| Condicion | Tasa de error |
|---|---|
| Tal como se grabo | 0,81% |
| En una sala (eco y ruido) | 3,64% |
| Rapido (1,25x) | 0,94% |
| Voz mas aguda | 1,14% |

Sobre 3.656 clips de 7 recitadores no vistos (8,45 horas): 0,8% tal como se grabo y 4,3% en sala simulada (eco, ruido y microfono de telefono). Con este modelo, la busqueda de la aplicacion encuentra la ubicacion correcta para el 98,3% de las frases.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo pesa 26 MB en int8, por lo que la huella de memoria es minima (del orden de decenas de MB incluyendo buffers de inferencia).
- GPU recomendadas: no requiere GPU; esta disenado para CPU en dispositivos moviles y navegador. Puede ejecutarse en cualquier CPU moderna.
- Cabe en GPU de consumo: si, en cualquier GPU consumer, aunque no es su escenario objetivo.
- Opciones de despliegue: sherpa-onnx (Android, iOS, escritorio y WebAssembly). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo ASR ONNX).
- Latencia y throughput: retardo de aproximadamente 0,4 s respecto al habla; en telefonos, de 2 a 15 veces mas rapido que el tiempo real.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de ASR coranico en streaming con la misma riwaya y formato. Como referencia estructural, se trata de un modelo Zipformer-CTC de 22,3 M de parametros en ONNX, comparable en categoria a otros modelos Zipformer de sherpa-onnx, pero no se aportan cifras de rendimiento de esos alternativas en la documentacion disponible.

| Modelo | Parametros | Contexto/streaming | Licencia | Disponibilidad |
|---|---|---|---|---|
| Talqin Zipformer (Warsh) | 22,3 M | Streaming, ventanas de 0,32 s | AGPL-3.0 | Hugging Face (sherpa-onnx) |
| Alternativas Zipformer de sherpa-onnx | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo sigue la recitacion pero no juzga errores: al haber escuchado el mismo texto coranico muchas veces durante el entrenamiento, en parte lo conoce de memoria. La deteccion de errores en Talqin se realiza con otro modelo mayor.
- Las salas y voces agudas de las pruebas se generaron con los mismos metodos que en el entrenamiento, por lo que en salas reales y con mujeres o ninos el rendimiento puede ser peor que el indicado en la tabla.
- Es un sistema de IA y puede equivocarse; esta pensado solo como asistencia y no sustituye a un maestro cualificado y autorizado.
- La licencia AGPL-3.0 obliga a compartir bajo la misma licencia cualquier version modificada que se ofrezca a terceros, incluso como servicio en red; el nombre "Talqin" y su logotipo no estan incluidos en la licencia.
- El modelo esta restringido al arabe coranico en la riwaya de Warsh; no es un ASR general de arabe ni de otros idiomas.
- No emite palabras sino 60 unidades de sonido; cualquier uso que requiera transcripcion textual necesita un paso posterior de alineacion o busqueda.
- No hay datos publicados de sesgos, alucinacion textual ni comportamiento fuera del dominio coranico.

## Enlaces

- Hugging Face: https://huggingface.co/TalqinApp/talqin-zipformer-warsh
- Repositorio de la aplicacion Talqin: https://github.com/TalqinApp
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx

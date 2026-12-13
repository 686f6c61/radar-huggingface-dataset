# nico-martin/tiny-cohere-ast-v2-test

## Resumen

`nico-martin/tiny-cohere-ast-v2-test` es un artefacto sintetico y determinista publicado en Hugging Face, no un modelo de reconocimiento de voz entrenado. Segun su propia model card, se trata de un *fixture* de regresion creado para el PR #1995 de Transformers.js, con pesos fp32 generados de forma artificial y sin ningun tipo de entrenamiento supervisado. Su decodificador emite literalmente la secuencia `word word` seguida de EOS en funcion de la longitud de la cache, y sus salidas de temporizacion sirven para ejercitar la ruta de alineamiento de palabras del pipeline.

El repositorio tiene 0 descargas y 0 likes, un tamano de 0.0 GB y fue creado el 13 de diciembre de 2026. La etiqueta `cohere_asr_v2` hace referencia a la arquitectura de destino del fixture (Cohere ASR v2), pero el autor aclara explicitamente que el artefacto "does not recognize speech or contain trained Cohere weights". Los diez activos de runtime se copian byte a byte del fixture fijado en el repositorio de Transformers.js (commit `a1b5a3de`).

Por tanto, este modelo no es utilizable para transcripcion real ni para ninguna tarea de produccion. Su unico proposito es verificar que el pipeline de Transformers.js gestiona correctamente la conversion ONNX, la cache y el alineamiento temporal de un modelo ASR de tipo Cohere. Es relevante unicamente para desarrolladores que contribuyan a Transformers.js o que necesiten reproducir el comportamiento del PR #1995.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cohere ASR v2 (fixture sintetico, sin pesos entrenados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (fixture determinista) |
| Idiomas soportados | no disponible (no reconoce voz real) |
| Licencia | no disponible |
| Formato de pesos | ONNX (transformers.js) |

## Arquitectura y entrenamiento

El artefacto replica la estructura de un modelo Cohere ASR v2 en formato ONNX para su ejecucion con Transformers.js, pero sus pesos son sinteticos y deterministas, generados en fp32. No ha habido entrenamiento: el decodificador produce la secuencia fija `word word` seguida de EOS en funcion de la longitud de la cache, y las salidas de temporizacion se disenan para ejercitar la ruta de alineamiento de palabras del pipeline. Los diez activos de runtime se copian byte a byte del fixture fijado en el repositorio de Transformers.js en el commit `a1b5a3de8519e4a447d5202de10f8e8bd6afcfbb`.

El proceso de empaquetado se documenta en la model card: desde el directorio del modelo se ejecuta `python3 package.py /path/to/transformers.js`, y el archivo `SHA256SUMS` registra los hashes de los diez ficheros de origen, verificables con `(cd out && shasum -a 256 -c ../SHA256SUMS)`. No hay RLHF, DPO ni datos de entrenamiento asociados.

## Capacidades

- No reconoce voz real: el decodificador emite una secuencia fija (`word word` + EOS) independientemente de la entrada.
- Ejercita la ruta de alineamiento temporal de palabras del pipeline ASR de Transformers.js.
- Verifica la gestion de cache del decodificador en funcion de su longitud.
- Sirve como prueba de regresion determinista para el PR #1995 de Transformers.js.
- Soporte de tool calling: no.
- Soporte de agentes o razonamiento multi-paso: no.
- Capacidades multilingues: no.
- Capacidades especiales (vision, audio, thinking mode): no.

## Casos de uso

- Pruebas de regresion en Transformers.js: ejecutar el fixture en CI para comprobar que el pipeline ASR no rompe con cambios en la gestion de cache o en el alineamiento de palabras.
- Validacion del PR #1995: reproducir el comportamiento esperado del decodificador y de las salidas de temporizacion antes y despues del cambio.
- Verificacion de integridad de artefactos: comprobar con `SHA256SUMS` que los diez activos ONNX copiados coinciden byte a byte con el fixture de origen.
- Desarrollo de herramientas de conversion ONNX: usar el fixture como entrada controlada para probar scripts de empaquetado (`package.py`) sin depender de pesos reales.
- Depuracion de pipelines de audio en transformers.js: aislar problemas de cache o de alineamiento temporal sin la variabilidad de un modelo entrenado.
- Docencia o demostracion de testing de modelos: ilustrar como se construye un fixture determinista para validar infraestructura de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El artefacto no esta pensado para evaluacion de calidad ASR, ya que no reconoce voz.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (tamano de repo 0.0 GB, pesos fp32 sinteticos de un fixture).
- GPU recomendadas: no aplica; el fixture esta pensado para ejecutarse en CPU dentro de tests de Transformers.js.
- Cabe en GPU consumer: si, en cualquier GPU o incluso en CPU, dado su tamano minimo.
- Opciones de despliegue: Transformers.js (libreria declarada), con runtime ONNX.
- Latencia y throughput estimados: no disponibles; al ser determinista y minimo, la latencia es despreciable.

## Comparativa con modelos similares

No disponible. No existen modelos comparables en la misma categoria, ya que se trata de un fixture de testing y no de un modelo ASR funcional. Cualquier comparacion con modelos Cohere ASR reales, Whisper o Wav2Vec2 carece de sentido porque este artefacto no realiza reconocimiento de voz.

## Limitaciones y advertencias

- No reconoce voz: la salida es siempre `word word` + EOS, independientemente de la entrada de audio.
- No contiene pesos entrenados de Cohere; la etiqueta `cohere_asr_v2` solo indica la arquitectura de destino del fixture.
- No apto para produccion ni para evaluacion de calidad ASR.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Idiomas no disponibles: no aplica al no procesar voz real.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.
- Fecha de creacion futura (2026-12-13) en los metadatos, lo que sugiere que el repositorio es de prueba o que los metadatos no son fiables.

## Enlaces

- Hugging Face: https://huggingface.co/nico-martin/tiny-cohere-ast-v2-test
- PR de Transformers.js #1995: https://github.com/huggingface/transformers.js/pull/1995
- Fixture de origen en Transformers.js (commit `a1b5a3de`): https://github.com/huggingface/transformers.js/tree/a1b5a3de8519e4a447d5202de10f8e8bd6afcfbb/packages/transformers/tests/fixtures/cohere_asr_v2

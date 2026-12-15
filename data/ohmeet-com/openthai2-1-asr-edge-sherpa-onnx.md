# ohmeet-com/openthai2.1-asr-edge-sherpa-onnx

## Resumen

OpenThai2.1 ASR Edge en formato sherpa-onnx es una conversion del modelo de reconocimiento automatico del habla (ASR) en tailandes `iapp/OpenThai2.1-ASR-Edge-20261205`, publicado por el usuario OhMeet para su uso en su aplicacion de notas de reunion para macOS. Se trata de un transducer NeMo exportado a ONNX en precision fp32, sin reentrenamiento ni cuantizacion, pensado para ejecucion offline en el dispositivo.

El modelo resuelve la transcripcion de voz en tailandes en entornos sin conexion, con un peso total de aproximadamente 141 MB repartido entre encoder, decoder y joiner. Su relevancia radica en que ofrece una alternativa ligera y desplegable en local mediante sherpa-onnx (ONNX Runtime), adecuada para aplicaciones de escritorio y dispositivos con recursos limitados.

La arquitectura es un transducer NeMo (encoder-decoder con joiner) y el unico idioma soportado es el tailandes. La licencia es la OpenThai Community License 1.1, gratuita para individuos y organizaciones con ingresos anuales iguales o inferiores a 10 millones de USD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NeMo transducer (encoder, decoder y joiner) exportado a ONNX |
| Parametros totales | no disponible (pesos en fp32: encoder 115.281.841 bytes, decoder 18.374.527 bytes, joiner 7.567.031 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (sin cuantizacion; el modelo base es una version cuantizada segun los tags) |
| Idiomas soportados | tailandes (th) |
| Licencia | OpenThai Community License 1.1 |
| Formato de pesos | ONNX (encoder.onnx, decoder.onnx, joiner.onnx) y tokens.txt |

## Arquitectura y entrenamiento

El modelo es un transducer NeMo de reconocimiento automatico del habla, exportado desde el fichero `.nemo` original mediante el script de exportacion de sherpa-onnx. La exportacion conserva unicamente la cabeza transducer (encoder, decoder y joiner) en precision fp32, sin reentrenar ni cuantizar los pesos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales mas alla de la propia arquitectura transducer y su conversion a ONNX para inferencia offline con sherpa-onnx 1.13.8 sobre ONNX Runtime 1.28.2.

## Capacidades

- Reconocimiento automatico del habla en tailandes en modo offline.
- Ejecucion local mediante sherpa-onnx como transducer NeMo.
- Inferencia sobre ONNX Runtime 1.28.2.
- No se dispone de informacion sobre soporte de puntuacion, diarizacion de hablantes, marcas de tiempo o tool calling.
- No se dispone de informacion sobre capacidades multilingues mas alla del tailandes.

## Casos de uso

- Notas de reunion en macOS: la aplicacion OhMeet utiliza este modelo para transcribir reuniones en tailandes de forma local, sin enviar audio a la nube, gracias a su ejecucion offline con sherpa-onnx.
- Transcripcion de audio en dispositivos con recursos limitados: el tamano reducido (aproximadamente 141 MB en fp32) permite ejecutar el modelo en equipos de escritorio y portatiles sin GPU dedicada.
- Aplicaciones de privacidad estricta: al no requerir conexion a internet, es adecuado para entornos donde el audio no puede salir del dispositivo.
- Subtitulado o transcripcion de contenido en tailandes en tiempo diferido: el modelo puede procesar ficheros de audio pregrabados en pipelines locales.
- Integracion en herramientas de productividad para hablantes de tailandes: transcripcion de notas de voz o dictado dentro de aplicaciones de escritorio.
- Prototipado e investigacion en ASR tailandes: al estar en formato ONNX y con licencia comunitaria, sirve como base para experimentos de inferencia local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo pesa aproximadamente 141 MB en fp32, por lo que la huella en memoria es reducida.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: si, dado el tamano reducido del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: sherpa-onnx 1.13.8 con ONNX Runtime 1.28.2 (modo offline NeMo transducer).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta tailandes; no se ha documentado soporte para otros idiomas.
- No hay datos publicados de benchmarks, por lo que el rendimiento real no puede verificarse a partir de la informacion disponible.
- La licencia OpenThai Community License 1.1 es gratuita para individuos y organizaciones con ingresos anuales iguales o inferiores a 10 millones de USD; las organizaciones mayores necesitan una licencia Enterprise de iApp para uso comercial.
- El modelo se distribuye en fp32 sin cuantizacion; no se ofrecen variantes cuantizadas en este repositorio.
- La conversion solo incluye la cabeza transducer; no se documentan componentes adicionales como puntuacion o diarizacion.
- Al ser una copia modificada por OhMeet del modelo de iApp, conviene consultar la model card original para detalles de entrenamiento, evaluacion y uso previsto.
- Riesgo de alucinacion y sesgos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/ohmeet-com/openthai2.1-asr-edge-sherpa-onnx
- Modelo base: https://huggingface.co/iapp/OpenThai2.1-ASR-Edge-20261205
- Perfil del autor original: https://huggingface.co/iapp

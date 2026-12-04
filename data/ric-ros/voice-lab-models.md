# ric-ros/voice-lab-models

## Resumen

Voice Lab models es un repositorio espejo que empaqueta los pesos de dos sistemas de procesamiento de audio orientados a la restauracion y el aislamiento de voz: Inworld Voice Isolator (checkpoint offline) y Sidon v0.1. Lo mantiene el usuario ric-ros como copia fija de las revisiones upstream utilizadas por Voice Lab, una aplicacion de navegador que ejecuta estos modelos en el dispositivo mediante WebGPU y ONNX Runtime Web. No se ha reentrenado ni modificado ningun peso: cada fichero es una copia byte a byte de la revision indicada, con el objetivo de que la aplicacion siga funcionando si los repositorios originales se mueven o desaparecen.

El repositorio no contiene un modelo unico ni una arquitectura propia, sino un conjunto de artefactos heterogeneos: un binario de pesos en formato f16 acompanado de un manifiesto JSON para el aislador de voz de Inworld, y dos ficheros ONNX (un extractor de caracteristicas cuantizado a int8 y un decodificador) para Sidon. El tamano total del repo es de aproximadamente 0,5 GB, dominado por los 199,7 MB del extractor de Sidon, los 209,9 MB del decodificador y los 129,7 MB del binario de Inworld.

Su relevancia es practica mas que cientifica: sirve como fuente estable y verificable (con hashes SHA-256) para aplicaciones de restauracion de voz que corren integramente en el navegador sin enviar audio a un servidor. Es util para desarrolladores que quieran reproducir el pipeline de Voice Lab o integrar estos modelos en sus propias aplicaciones web con aceleracion por GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (dos sistemas independientes: Inworld Voice Isolator y Sidon v0.1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | f16 (Inworld), int8 (extractor de Sidon), sin cuantizar declarada (decodificador ONNX) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (Inworld) y MIT (Sidon); el repo declara apache-2.0-and-mit |
| Formato de pesos | binario f16 con manifiesto JSON (Inworld); ONNX (Sidon) |
| Tamano del repositorio | ~0,5 GB |
| Runtime objetivo | WebGPU / ONNX Runtime Web |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de ninguno de los dos sistemas; solo indica su procedencia. Inworld Voice Isolator es un checkpoint offline de Inworld AI, empaquetado originalmente para WebGPU por mrfakename y aqui copiado en su revision `1f1415f`. Se distribuye como un binario de pesos en f16 (129,7 MB) mas un manifiesto JSON de 22 KB que describe como cargarlo. Sidon v0.1 es un sistema de restauracion de voz de sarulab-speech, convertido a ONNX por TigreGotico/audiosronnx y dividido en un extractor de caracteristicas cuantizado a int8 (199,7 MB) y un decodificador (209,9 MB).

No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF/DPO) para ninguno de los dos modelos en la informacion proporcionada. Tampoco se documentan innovaciones tecnicas propias del repositorio: su aportacion es la fijacion de revisiones, la verificacion por SHA-256 y la inclusion de los textos de licencia y del NOTICE de Inworld.

## Capacidades

- Aislamiento de voz (speech enhancement): separacion de la voz humana del ruido de fondo y otras fuentes, mediante Inworld Voice Isolator.
- Restauracion de voz (speech restoration): recuperacion de calidad en audio degradado mediante Sidon v0.1 (extractor de caracteristicas mas decodificador).
- Ejecucion en el dispositivo: disenado para correr en el navegador con WebGPU y ONNX Runtime Web, sin envio de audio a servidores.
- Procesamiento de audio de entrada: los ejemplos incluidos son ficheros WAV (por ejemplo, `examples/sample_14.wav`, de 1,03 MB).
- No se declaran capacidades de generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni multilingues: el ambito es exclusivamente audio.

## Casos de uso

- Eliminacion de ruido en llamadas y videoconferencias en el navegador: el aislador de Inworld puede procesar la captura del microfono en tiempo real mediante WebGPU, sin subir el audio a un backend, lo que reduce latencia y mejora la privacidad.
- Restauracion de grabaciones historicas o de baja calidad: Sidon puede emplearse para recuperar inteligibilidad en entrevistas, podcasts o archivos con ruido de fondo antes de su publicacion.
- Edicion de video en herramientas web: integracion del aislador en un editor basado en navegador para limpiar la pista de voz de clips grabados en entornos ruidosos.
- Preprocesado para transcripcion: aplicar el aislamiento de voz antes de enviar el audio a un sistema ASR, mejorando la relacion senal-ruido y, previsiblemente, la precision de la transcripcion.
- Aplicaciones de accesibilidad: mejora de la claridad del audio en tiempo real para usuarios con dificultades auditivas, ejecutando el modelo localmente en el dispositivo.
- Prototipado e investigacion en procesamiento de audio: el repositorio ofrece pesos fijos y verificables con hashes, lo que facilita reproducir experimentos y comparar pipelines de enhancement y restoration sin depender de la disponibilidad de los repos upstream.
- Aplicaciones offline o de privacidad estricta: al ejecutarse en el cliente, encaja en escenarios donde el audio no puede salir del dispositivo (sanidad, legal, entornos regulados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Los pesos suman aproximadamente 540 MB en disco (129,7 MB f16 + 199,7 MB int8 + 209,9 MB), por lo que la huella en memoria es moderada, pero no se documenta el consumo real en ejecucion.
- GPU recomendadas: no disponible. El runtime objetivo es WebGPU, por lo que se requiere un navegador con soporte de WebGPU y una GPU compatible; no se especifican modelos concretos.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los pesos, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: WebGPU / ONNX Runtime Web (objetivo declarado); los ficheros ONNX de Sidon podrian ejecutarse con otros runtimes ONNX, aunque no se documenta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- El repositorio es un espejo, no un modelo original: no se ha reentrenado ni modificado ningun peso, y no hay garantia de mantenimiento o actualizacion por parte de ric-ros.
- La licencia es mixta: Apache-2.0 para los artefactos de Inworld y MIT para los de Sidon. El uso comercial debe respetar ambas licencias y el NOTICE de Inworld incluido en `inworld/NOTICE`.
- No se documentan idiomas soportados; el rendimiento puede variar segun el idioma y el tipo de ruido.
- No hay informacion sobre sesgos, tasas de alucinacion (en el sentido de artefactos de audio) ni limites de contexto; se desconoce el comportamiento en condiciones adversas.
- Dependencia de WebGPU: la ejecucion en navegador requiere soporte de WebGPU, lo que excluye navegadores o dispositivos antiguos.
- No se ofrecen benchmarks ni metricas objetivas de calidad (PESQ, STOI, SI-SDR u otras), por lo que la evaluacion en produccion requiere pruebas propias.
- El pipeline declarado en Hugging Face figura como no disponible y el repo no tiene descargas ni likes, lo que sugiere poca validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ric-ros/voice-lab-models
- Inworld Voice Isolator (upstream): https://huggingface.co/inworld/voice-isolator
- Repack WebGPU de mrfakename: https://huggingface.co/mrfakename/voice-isolator-wgsl/tree/1f1415ffe6d7070bdcd61ac9f353285bfa1f2bc4
- Sidon v0.1 (upstream): https://huggingface.co/sarulab-speech/sidon-v0.1
- Conversion ONNX de Sidon: https://huggingface.co/AudioSRonnx/sidon/tree/289a72a48d9e39c4efc3cf79fb3cd05178090292
- Repositorio audiosronnx: https://github.com/TigreGotico/audiosronnx
- Space de Voice Isolator WebGPU: https://huggingface.co/spaces/mrfakename/voice-isolator-webgpu/tree/6611d3a464892ec1b48ceb2661a2978ea21e811d/examples

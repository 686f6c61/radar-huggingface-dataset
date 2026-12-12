# onemira/nemotron-3.5-asr-streaming-0.6b-onnx

## Resumen

`onemira/nemotron-3.5-asr-streaming-0.6b-onnx` es un espejo byte a byte del archivo ONNX int8 publicado por el proyecto `k2-fsa/sherpa-onnx` para el modelo de reconocimiento automatico del habla (ASR) en streaming Nemotron 3.5 0.6B de NVIDIA. No se trata de un modelo nuevo ni de un fine-tuning: los pesos son identicos al export oficial de sherpa-onnx, empaquetados en un archivo `.tar.bz2` de 475 271 763 bytes con hash SHA-256 `c6bf5e0df765f9d5b43bc9e0536d4b4b3e7d40bdf5ecf13e45f134c51c05ae3a`. El autor del repositorio, onemira, lo publica como dependencia estable para su pipeline de transcripcion multilingue en directo y offline sobre Android.

El modelo resuelve el problema de la transcripcion de voz en tiempo real en dispositivos con recursos limitados. Con 0,6 mil millones de parametros, cuantizacion int8 y una latencia de chunk de 560 ms, esta pensado para ejecutarse en CPU o aceleradores modestos dentro de un telefono, sin depender de la nube. Soporta 13 idiomas (entre ellos espanol, ingles, chino, japones, coreano, aleman, frances, italiano, portugues, ruso, ucraniano, arabe y vietnamita) y emplea una arquitectura cache-aware streaming, lo que permite mantener contexto entre chunks sin recalcular todo el historial acustico.

La relevancia actual radica en que el ecosistema sherpa-onnx se ha consolidado como via practica para desplegar ASR en produccion sobre ONNX Runtime, y este espejo ofrece una version fijada y verificable del artefacto. La licencia del modelo base es OpenMDW-1.1, mientras que el empaquetado de sherpa-onnx es Apache-2.0, lo que facilita su integracion comercial con las debidas atribuciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cache-aware streaming ASR (familia Nemotron 3.5 de NVIDIA), exportada a ONNX |
| Parametros totales | 0,6 mil millones (0.6B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (streaming por chunks de 560 ms) |
| Tipos de cuantizacion | int8 (unica variante incluida en el archivo) |
| Idiomas soportados | multilingual, en, zh, ja, ko, de, fr, es, it, pt, ru, uk, ar, vi |
| Licencia | OpenMDW-1.1 (pesos base); empaquetado sherpa-onnx Apache-2.0 |
| Formato de pesos | ONNX (archivo `.tar.bz2` con el export de sherpa-onnx) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base de NVIDIA, mas alla de que se trata de un sistema ASR "cache-aware streaming" con un chunk de 560 ms. Este diseno implica que el modelo mantiene estados de cache entre fragmentos de audio, de modo que la inferencia en directo no necesita reprocesar la totalidad de la senal acumulada. El artefacto publicado es el export ONNX int8 generado por `k2-fsa/sherpa-onnx`, con fecha de archivo 2026-06-11, y no incluye informacion sobre el corpus de entrenamiento, el numero de horas de audio, la composicion del dataset ni si hubo etapas de ajuste supervisado o preferencias.

El repositorio de onemira es un espejo sin modificaciones: los bytes del archivo son identicos al upstream, y la autoria de los pesos corresponde a NVIDIA Corporation, mientras que el export y empaquetado ONNX corresponde a `k2-fsa/sherpa-onnx`. No se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal mas alla del propio esquema de cache streaming.

## Capacidades

- Reconocimiento automatico del habla en streaming con latencia de chunk de 560 ms, adecuado para transcripcion en vivo.
- Reconocimiento offline sobre audio pregrabado usando el mismo artefacto ONNX.
- Soporte multilingue para 13 idiomas: ingles, chino, japones, coreano, aleman, frances, espanol, italiano, portugues, ruso, ucraniano, arabe y vietnamita.
- Ejecucion on-device mediante sherpa-onnx y ONNX Runtime, sin dependencia de servicios en la nube.
- Cuantizacion int8 que reduce el peso del archivo a aproximadamente 0,5 GB, permitiendo su inclusion en aplicaciones moviles.
- Integracion con el ecosistema sherpa-onnx, que expone APIs para Android, iOS, Linux, Windows y WebAssembly.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del propio ASR.

## Casos de uso

- Transcripcion en directo en aplicaciones Android: el modelo se carga en el dispositivo y consume audio del microfono en chunks de 560 ms, generando subtitulos en tiempo real sin enviar voz a un servidor. Es adecuado por su tamano de 0,6B y su cuantizacion int8.
- Notas de voz y reuniones offline: la misma variante ONNX procesa archivos de audio pregrabados en lote, lo que permite transcribir grabaciones sin conexion y preservar la privacidad del contenido.
- Subtitulado multilingue de contenido audiovisual: al cubrir 13 idiomas, un pipeline puede detectar el idioma de origen y transcribir entrevistas o videos en espanol, ingles, arabe o japones con el mismo artefacto.
- Asistentes de voz embebidos: integrado en un flujo de comandos por voz, el ASR convierte la entrada hablada en texto que luego se envia a un modulo de NLU local o remoto.
- Accesibilidad para personas con discapacidad auditiva: la transcripcion en vivo sobre el telefono permite mostrar en pantalla lo que se dice en una conversacion presencial.
- Cumplimiento y auditoria en entornos regulados: al ejecutarse on-device, el audio no abandona el dispositivo, lo que simplifica el cumplimiento de normativas de proteccion de datos en sectores como sanidad o banca.
- Investigacion en ASR de bajo consumo: sirve como baseline reproducible para comparar latencia y precision de modelos streaming en hardware movil, gracias a que el artefacto esta fijado por hash.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de WER, CER ni comparativas de latencia o throughput mas alla del dato de chunk de 560 ms.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el archivo pesa aproximadamente 0,5 GB en int8; en ejecucion, ONNX Runtime necesita cargar los tensores y los estados de cache, por lo que se recomienda reservar al menos 1-1,5 GB de memoria del dispositivo.
- GPU recomendadas: no se especifican; el modelo esta orientado a CPU y a ejecucion on-device. En servidor puede ejecutarse en CPU moderna o en GPU con ONNX Runtime, sin requisitos documentados.
- Compatibilidad con GPU de consumo: si, en principio cabe en cualquier GPU de consumo con mas de 2 GB de memoria, aunque el caso de uso principal es CPU movil.
- Opciones de despliegue: sherpa-onnx (Android, iOS, Linux, Windows, WebAssembly) sobre ONNX Runtime; tambien es posible usar ONNX Runtime directamente en Python o C++.
- Latencia y throughput estimados: no disponibles; el unico dato documentado es la ventana de chunk de 560 ms del modo streaming.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/streaming | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| onemira/nemotron-3.5-asr-streaming-0.6b-onnx | 0,6B | streaming, chunk 560 ms | 13 | OpenMDW-1.1 + Apache-2.0 (empaquetado) | ONNX int8 |
| nvidia/nemotron-3.5-asr-streaming-0.6b | 0,6B | streaming, chunk 560 ms | 13 | OpenMDW-1.1 | pesos originales (no disponible el detalle) |
| Alternativas de ASR streaming comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- El repositorio es un espejo sin modificaciones; no debe citarse a onemira como autor de los pesos. La autoria corresponde a NVIDIA y el export a `k2-fsa/sherpa-onnx`.
- Solo se incluye la variante int8 con chunk de 560 ms; no hay versiones fp16, fp32 ni otros tamanos de chunk en este repositorio.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; el empaquetado sherpa-onnx es Apache-2.0, pero los pesos base tienen sus propios terminos.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en acentos o dominios especificos; el rendimiento por idioma puede variar y no hay cifras publicadas.
- El modelo es exclusivamente ASR: no realiza traduccion, diarizacion de hablantes ni comprension semantica.
- La ventana de contexto efectiva depende del mecanismo de cache streaming; no se especifica un limite maximo de audio continuo.
- El archivo se distribuye como `.tar.bz2`, lo que requiere descompresion antes de cargar los ficheros ONNX en el runtime.
- No hay datos de descargas ni de validacion comunitaria (0 descargas, 0 likes en el momento de la consulta), por lo que la fiabilidad del espejo debe verificarse contra el hash SHA-256 publicado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/onemira/nemotron-3.5-asr-streaming-0.6b-onnx
- Modelo base en Hugging Face: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Archivo ONNX upstream en sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-nemotron-3.5-asr-streaming-0.6b-560ms-int8-2026-06-11.tar.bz2
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Licencia OpenMDW-1.1: https://huggingface.co/onemira/nemotron-3.5-asr-streaming-0.6b-onnx/blob/main/LICENSE.html

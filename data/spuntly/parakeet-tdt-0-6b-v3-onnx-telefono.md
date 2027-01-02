# spuntly/parakeet-tdt-0.6b-v3-onnx-telefono

## Resumen
Parakeet TDT 0.6B v3 en ONNX para telefono es una conversion cuantizada del modelo de reconocimiento automatico del habla (ASR) `nvidia/parakeet-tdt-0.6b-v3`, publicada por el usuario `spuntly` para su aplicacion movil de dictado. El modelo original es un sistema de NVIDIA basado en arquitectura TDT (Token-and-Duration Transducer) con aproximadamente 0,6 mil millones de parametros, disenado para transcribir voz a texto con baja latencia.

Esta variante reduce el encoder de 32 a 4 bits mediante `MatMulNBits` con bloques de 64, reescribe las convoluciones de un solo sample como productos matriciales, divide los pesos en multiples ficheros y mantiene decoder y vocabulario identicos al original. El resultado es un paquete de unos 0,4 GB en formato ONNX, pensado para ejecutarse en telefonos y permitir dictado local sin depender de la nube.

Es relevante ahora porque demuestra una ruta practica de portar un modelo ASR de NVIDIA a dispositivos moviles con cuantizacion agresiva y verificacion de integridad por SHA-256 de cada fichero, una combinacion util para desarrolladores que quieran integrar transcripcion offline en aplicaciones de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TDT (Token-and-Duration Transducer) en ONNX |
| Parametros totales | ~0,6 mil millones (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | encoder en int4 (MatMulNBits, bloques de 64); decoder en int8 |
| Idiomas soportados | no disponible (la model card no los detalla) |
| Licencia | CC BY 4.0 |
| Formato de pesos | ONNX (encoder `.onnx` + ficheros `.dati`; decoder `.int8.onnx`; `vocab.txt`) |

## Arquitectura y entrenamiento
El modelo base `nvidia/parakeet-tdt-0.6b-v3` es un sistema ASR de tipo TDT, una variante de transducer que predice conjuntamente tokens y duraciones. La model card de esta conversion no detalla la composicion del dataset de entrenamiento, el numero de tokens, ni si hubo fases de RLHF/DPO; esos datos corresponden al modelo original de NVIDIA y no se reproducen aqui.

La innovacion de esta variante es la re-cuantizacion para movil: el encoder pasa de 32 bits a 4 bits con `MatMulNBits` en bloques de 64, las convoluciones de un sample se expresan como operaciones matriciales, y los pesos se reparten en varios ficheros `.dati` para facilitar su empaquetado en la app. El script de conversion se encuentra en `scripts/ci/pesi-telefono.py` del codigo de Spuntly. Cada fichero se verifica con un SHA-256 publicado, lo que permite comprobar la integridad antes de la inferencia.

## Capacidades
- Reconocimiento automatico del habla (voz a texto) de forma local en el dispositivo.
- Dictado continuo con baja latencia, adecuado para aplicaciones de notas y mensajeria.
- Inferencia offline sin conexion a la nube.
- Verificacion de integridad de pesos por SHA-256 antes de cargar el modelo.
- Cuantizacion agresiva (int4 en encoder, int8 en decoder) orientada a reducir huella en disco y memoria.
- No se documentan capacidades de traduccion, diarizacion, vision, audio clasificacion ni tool calling.
- No se documentan modos de razonamiento, etiquetas de pensamiento ni soporte de agentes.

## Casos de uso
- Dictado en aplicaciones moviles: transcripcion local de voz a texto sin enviar audio a un servidor, gracias a que los pesos ocupan unos 0,4 GB y se ejecutan en ONNX en el telefono.
- Notas de voz en zonas sin cobertura: al no depender de la nube, el modelo mantiene la funcion de dictado en modo avion o con conectividad intermitente.
- Aplicaciones de accesibilidad: entrada de texto por voz para usuarios con movilidad reducida, ejecutada en el propio dispositivo.
- Mensajeria personalizada: transcripcion rapida de mensajes cortos dentro de una app de chat, con la verificacion SHA-256 garantizando que los ficheros no han sido manipulados.
- Integracion en apps de terceros: desarrolladores que necesiten un ASR embarcado en Android o iOS pueden reutilizar los ficheros ONNX y el `vocab.txt` siempre que respeten la licencia CC BY 4.0.
- Prototipos de asistencia de voz sin coste de API: equipos que quieran investigar ASR local en movil pueden desplegar esta conversion en lugar de depender de servicios externos de transcripcion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Huella de pesos: aproximadamente 0,4 GB en disco (repartidos entre el decoder int8, el encoder int4 y el vocabulario).
- VRAM/RAM estimada para inferencia en movil: no disponible en la model card; depende del runtime ONNX y del backend. Con pesos int4 en encoder e int8 en decoder, la huella en memoria deberia ser inferior a la de los pesos en 32 bits del modelo base, pero no se publican cifras concretas.
- GPU recomendadas: no disponible. Por formato (ONNX) puede ejecutarse en CPU, GPU movil o aceleradores de dispositivo, pero la model card no especifica modelos.
- Cabe en consumer GPU: no disponible; no se documenta soporte en GPUs de escritorio.
- Opciones de despliegue: ONNX Runtime (en el telefono). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares
No se dispone de comparativas en la informacion proporcionada. Como referencia, el propio modelo base `nvidia/parakeet-tdt-0.6b-v3` y su version oficial ONNX de `istupakov/parakeet-tdt-0.6b-v3-onnx` son los terminos de comparacion naturales, pero no se incluyen datos numericos de benchmarks ni especificaciones detalladas mas alla de las citadas en la model card.

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| spuntly/parakeet-tdt-0.6b-v3-onnx-telefono | ~0,6 B | no disponible | CC BY 4.0 | Encoder int4, decoder int8, empaquetado movil |
| nvidia/parakeet-tdt-0.6b-v3 | ~0,6 B | no disponible | CC BY 4.0 | Modelo base original |
| istupakov/parakeet-tdt-0.6b-v3-onnx | ~0,6 B | no disponible | CC BY 4.0 | Conversion ONNX de referencia |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; la model card no los documenta.
- Riesgo de alucinacion: no disponible; es un modelo ASR, por lo que el riesgo tipico es la transcripcion erronea, pero no se documenta.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto en la model card.
- Restricciones de licencia: CC BY 4.0 exige atribucion a NVIDIA y al autor de la conversion (Ilya Stupakov / Spuntly); permite uso comercial con atribucion.
- Caveat para produccion: los pesos int4 en encoder pueden degradar la precision respecto al modelo en 32 bits; no se publican evaluaciones comparativas de calidad WER.
- Carga de ficheros: el encoder se reparte en multiples ficheros `encoder-model.int4.*.dati`; el runtime debe cargarlos todos y validar cada SHA-256 antes de la inferencia.
- La model card esta redactada en italiano y describe un uso especifico dentro de la app Spuntly; la integracion en otras aplicaciones puede requerir adaptaciones no documentadas.

## Enlaces
- Hugging Face (este modelo): https://huggingface.co/spuntly/parakeet-tdt-0.6b-v3-onnx-telefono
- Modelo base: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Conversion ONNX de referencia: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- Autor de la conversion ONNX: https://huggingface.co/istupakov
- Autor de la re-cuantizacion (Spuntly): https://huggingface.co/spuntly

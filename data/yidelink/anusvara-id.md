# yidelink/ANUSvara.iD

## Resumen
ANUSvara.iD es un modelo experimental de conversion de texto a voz (TTS) en bahasa indonesio, desarrollado por el usuario de Hugging Face yidelink. Su rasgo diferencial es que funciona integramente en el navegador del usuario mediante WebAssembly y WebGPU, sin servidor, con un paquete principal de apenas 129 MB y un modulo opcional de clonacion de voz de 39 MB.

El modelo se distribuye bajo licencia CC-BY-NC-4.0 y se presenta explicitamente como una demo tecnica no comercial. Incluye sintesis de voz a 24 kHz optimizada para la fonetica del indonesio y capacidad de voice cloning, cuyos perfiles ocupan entre 155 y 307 KB. El proyecto esta en una fase temprana (version 0.1) y acumula un uso muy reducido en el Hub.

Su relevancia radica en proponer un enfoque de inferencia local en el borde (edge) para TTS y clonacion de voz, con implicaciones claras de privacidad: ni el audio ni el texto se envian a ningun servidor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (biblioteca pocket-tts; inferencia via WASM/WebGPU) |
| Parametros totales | No disponible (la model card indica "0.1B" en el titulo, pero no se especifica ni verifica el recuento) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Indonesio (id) |
| Licencia | CC-BY-NC-4.0 (solo uso no comercial) |
| Formato de pesos | No disponible (repo de 0,2 GB; paquete de assets ~129 MB y encoder ~39 MB) |

## Arquitectura y entrenamiento
No se ha publicado informacion sobre la arquitectura interna, los datos de entrenamiento, el numero de tokens procesados ni el uso de tecnicas como RLHF o DPO. La unica referencia tecnica disponible es la libreria indicada en el Hub (pocket-tts) y el modo de ejecucion: inferencia en cliente mediante WebAssembly y WebGPU, con un paquete principal de aproximadamente 129 MB, un encoder de aproximadamente 39 MB que solo se carga para clonacion de voz y perfiles de voz derivados de 155 a 307 KB. El perfil del sistema se almacena en la Cache API del navegador para futuras visitas.

## Capacidades
- Conversion de texto a voz en bahasa indonesia a 24 kHz.
- Clonacion de voz mediante un modulo encoder cargado bajo demanda.
- Ejecucion 100% local en el navegador del usuario (WASM / WebGPU), sin peticiones a servidor.
- Persistencia de assets y perfiles en la Cache API del navegador.
- Preservacion de privacidad: ni audio, ni texto, ni ficheros de voz salen del dispositivo.
- Orientado a entornos ligeros (edge): paquete principal de unos 129 MB.
- Soporte de multi-turno o tool calling: no disponible; se trata de un modelo TTS, no de un LLM.

## Casos de uso
- Narracion offline de articulos o documentos en indonesio: el modelo sintetiza texto a voz en el propio navegador del usuario, lo que resulta adecuado para lectores web o aplicaciones de accesibilidad que no pueden depender de un servicio en la nube.
- Prototipos de asistentes de voz en bahasa indonesia: un desarrollador puede integrat el modelo en una aplicacion web para explorar respuestas habladas sin desplegar infraestructura de inferencia.
- Clonacion de voz para pruebas internas: el modulo encoder de unos 39 MB permite generar perfiles de voz de 155-307 KB, util para validar productos de personalizacion vocal en fase de demo.
- Aplicaciones de privacidad estricta: sectores con requisitos normativos que prohen enviar datos de audio a terceros encontraran util una sintesis que se ejecuta al completo en el cliente.
- Educacion y aprendizaje de la fonetica del indonesio: la salida a 24 kHz optimizada para bahasa indonesia puede emplearse en materiales didacticos y ejercicios de pronunciacion.
- Demos e investigacion en TTS ligero: el modelo se presenta como demo experimental apta para reproducir y auditar sintesis y clonacion de voz sobre WebAssembly/WebGPU.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- No se dispone de cifras de VRAM publicadas por el autor; el modelo no indica tamano verificado de pesos. El recuento de parametros no esta verificado y no debe inferirse a partir de el.
- Ejecucion en navegador: requiere soporte de WebGPU o WebAssembly en el cliente; el video y la memoria del dispositivo son los recursos determinantes.
- Paquete principal de aproximadamente 129 MB; el encoder de clonacion anade unos 39 MB, y los perfiles de voz ocupan 155-307 KB.
- No se dispone de datos sobre GPU recomendadas (A100, H100, RTX 4090, etc.) ni sobre si cabe en GPU consumer, por falta de informacion.
- Opciones de despliegue: integracion web via WASM/WebGPU usando la libreria pocket-tts; no se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible: no hay informacion sobre modelos comparables en los datos proporcionados.

## Limitaciones y advertencias
- Uso estrictamente no comercial: la licencia CC-BY-NC-4.0 prohibe el uso comercial sin autorizacion adicional.
- El autor declara que el modelo es una demo experimental (version 0.1) y no ofrece garantias sobre su calidad o robustez.
- Solo soporta bahasa indonesia; no se documenta multiidioma.
- Riesgo derivado del voice cloning: el propio autor prohibe el uso para fraude, suplantacion de identidad sin permiso, desinformacion o actividades ilegales.
- La ausencia de benchmarks impide valorar objetivamente la calidad de la sintesis frente a alternativas.
- La ejecucion en navegador depende de la disponibilidad de WebGPU/WebAssembly, con variacion de rendimiento segun hardware y navegador.
- El autor no asume responsabilidad por el uso indebido del modelo ni por los contenidos generados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/yidelink/ANUSvara.iD
- Demo en navegador: https://huggingface.co/spaces/yidelink/ANUSvara

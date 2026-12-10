# voicetwin/engine

## Resumen

VoiceTwin engine es un paquete de pesos ONNX publicado por voicetwin que implementa un sistema de síntesis de voz (text-to-speech) con clonación de voz a partir de aproximadamente 10 segundos de audio. No es un modelo entrenado desde cero: todos los pesos proceden de Chatterbox-Turbo ONNX de Resemble AI (licencia MIT, revisión `d21799bd0354adb85e348b8a0442a8405110a2cf`), y el autor declara explícitamente que no se ha reentrenado ni alterado el valor de ningún peso.

La particularidad del repositorio es la adaptación de los grafos ONNX para que puedan ejecutarse íntegramente en el navegador mediante ONNX Runtime Web: el modelo de lenguaje se ejecuta en la GPU del visitante vía WebGPU, mientras que el resto de componentes lo hace en WebAssembly. Para ello se sustituyó la operación `GatherBlockQuantized` (no disponible en WebAssembly) por una tabla fp16 con `Gather` + `Cast`, y se ajustó `MatMulNBits` con `accuracy_level=4`.

El resultado es un motor de TTS con clonación de voz de despliegue puramente cliente, sin servidor de inferencia, orientado a la aplicación web VoiceTwin. El repositorio ocupa 1.0 GB y está pensado para inglés exclusivamente. Su relevancia radica en demostrar que un pipeline de clonación de voz puede ejecutarse en el dispositivo del usuario, lo que simplifica el cumplimiento de privacidad al no enviar audio a servidores externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline TTS basado en Chatterbox-Turbo (modelo de lenguaje + speech encoder + conditional decoder + embeddings), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4f16 (modelo de lenguaje para GPU), q4 (speech encoder, conditional decoder y modelo de lenguaje para WebAssembly), fp16 (embeddings de tokens) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT (obra original de Resemble AI) |
| Formato de pesos | ONNX (onnxruntime / onnxruntime-web), tokenizer.json |
| Tamano del repositorio | 1.0 GB |
| Duracion de audio de referencia para clonacion | aproximadamente 10 segundos de habla |
| Backends de ejecucion | WebGPU (modelo de lenguaje) y WebAssembly (resto de componentes) |
| Modelo base | ResembleAI/chatterbox-turbo-ONNX |

## Arquitectura y entrenamiento

El repositorio no contiene entrenamiento propio: es una redistribución adaptada de Chatterbox-Turbo ONNX de Resemble AI. El pipeline se compone de varios grafos ONNX diferenciados: un modelo de lenguaje (`language_model`), un codificador de voz (`speech_encoder`), un decodificador condicional (`conditional_decoder`) y una tabla de embeddings de tokens (`embed_tokens`), acompañados del `tokenizer.json`. Esta descomposición es típica de los sistemas TTS neuronales modernos, donde un modelo autorregresivo o semiautorregresivo genera tokens de habla que después se convierten en forma de onda mediante el decodificador.

La innovación técnica del repositorio no está en el modelo sino en la portabilidad: para que los grafos funcionen en WebAssembly se reemplazó `GatherBlockQuantized` por una tabla fp16 combinada con `Gather` + `Cast`, y se fijó `accuracy_level=4` en `MatMulNBits`. El autor afirma haber verificado las tablas sustituidas contra las originales, obteniendo los mismos tokens de habla y la misma transcripción (vía Whisper) para la misma entrada. El modelo de lenguaje cuantizado q4f16 se reserva para WebGPU, mientras que las variantes q4 se usan en la ruta WebAssembly. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto en inglés.
- Clonación de voz zero-shot a partir de aproximadamente 10 segundos de audio de referencia.
- Ejecución íntegra en el navegador del cliente mediante ONNX Runtime Web, sin backend de inferencia.
- Aceleración por GPU del visitante con WebGPU para el modelo de lenguaje, con fallback a WebAssembly para el resto del pipeline.
- Generación de tokens de habla y decodificación a audio mediante el decodificador condicional.
- Tokenización mediante `tokenizer.json` incluido en el repositorio.
- No se documentan en la información disponible capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio de entrada más allá de la referencia de clonación, ni modo thinking.

## Casos de uso

- Clonación de voz en aplicaciones web sin servidor: la app carga los grafos ONNX en el navegador y ejecuta el pipeline en WebGPU/WASM, de modo que el audio de referencia del usuario nunca sale de su dispositivo.
- Lectura de contenido accesible con voz personalizada: un usuario con discapacidad visual puede clonar su propia voz y usarla para leer textos en la web, manteniendo la coherencia de su identidad vocal.
- Prototipado rápido de interfaces de voz: desarrolladores que necesitan evaluar un pipeline TTS con clonación sin montar infraestructura de GPU pueden desplegar los archivos ONNX en una página estática.
- Demos y pruebas de concepto de privacidad por diseño: sirve para ilustrar arquitecturas donde el dato biométrico (la voz) no se transmite, útil en entornos con requisitos estrictos de protección de datos.
- Generación de audiolibros o narraciones personales en inglés: el modelo sintetiza texto largo con una voz clonada del propio autor, siempre que se respete la licencia y el consentimiento.
- Investigación sobre inferencia en el borde (edge inference): permite medir latencia y consumo de un pipeline TTS cuantizado en hardware de consumo, comparando rutas WebGPU frente a WebAssembly.
- Integración en herramientas de creación de contenido: editores web que generan locuciones con la voz del creador para vídeos o podcasts, ejecutando todo en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio está diseñado para ejecutarse en el navegador, por lo que el requisito principal es un navegador con soporte de WebGPU (para la ruta acelerada) y WebAssembly.
- VRAM estimada: no disponible. El repositorio pesa 1.0 GB y las variantes q4/q4f16 reducen la huella, pero no se documentan cifras de memoria en ejecución.
- GPU recomendadas: no disponible. Al ejecutarse en el cliente, depende de la GPU integrada o dedicada del visitante; no se especifican modelos concretos como A100, H100 o RTX 4090.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; la viabilidad depende del soporte WebGPU del navegador y del dispositivo del usuario.
- Opciones de despliegue: ONNX Runtime Web (WebGPU y WebAssembly). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| VoiceTwin engine (este) | no disponible | no disponible | en | MIT | ONNX, ONNX Runtime Web (WebGPU/WASM) |
| ResembleAI/chatterbox-turbo-ONNX (modelo base) | no disponible | no disponible | en | MIT | ONNX |
| Alternativas TTS con clonacion de voz | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos que permitan una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Solo soporta inglés; no se documenta cobertura multilingüe.
- Riesgo de uso indebido de la clonación de voz: el propio autor advierte que solo debe clonarse la propia voz o una voz para la que se tenga permiso explícito.
- Al derivar de un modelo TTS generativo, puede producir artefactos, prosodia imperfecta o alucinaciones acústicas en entradas atípicas; no se documentan tasas de error.
- La ejecución depende de WebGPU y WebAssembly del navegador; en dispositivos sin soporte de WebGPU la ruta se degrada a WebAssembly, con latencia potencialmente mayor (no cuantificada).
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el consentimiento de las voces clonadas recae en el usuario.
- No se documentan sesgos específicos del modelo ni evaluaciones de robustez.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación comunitaria.
- Es una redistribución de pesos ajenos: las actualizaciones del modelo base no se propagan automáticamente a este repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voicetwin/engine
- Aplicación web VoiceTwin: https://huggingface.co/spaces/voicetwin/app
- Modelo base Chatterbox-Turbo ONNX: https://huggingface.co/ResembleAI/chatterbox-turbo-ONNX

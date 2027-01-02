# tamperproofai/cohere-transcribe-2.0-nano-seal

## Resumen
`tamperproofai/cohere-transcribe-2.0-nano-seal` es un paquete de reconocimiento automatico del habla (ASR) publicado por Tamper Proof AI que empaqueta el checkpoint base `CohereLabs/cohere-transcribe-2.0-nano` en el formato propietario `SEALPKG1`. El modelo subyacente es un Conformer de 450 millones de parametros orientado a transcripcion de voz, y el valor diferencial del paquete no es la arquitectura sino la proteccion criptografica de los pesos: los 294 tensores se almacenan cifrados con ChaCha8 y reparto de secretos, con una entropia declarada de al menos 7,99 bits por byte.

La propuesta resuelve un problema de despliegue en produccion: distribuir un modelo ASR propietario o sensible sin exponer checkpoints en texto plano en disco ni en memoria masiva, evaluando los pesos directamente desde kernels nativos C++17/Metal/SIMD a traves de `libseal_plugin`. La integridad es fail-closed: cualquier modificacion de un bit en `model.sealpkg` aborta la carga antes de ejecutar inferencia.

Es relevante ahora porque combina un modelo ASR compacto (450M, viable en Apple Silicon) con una capa de proteccion de artefactos que no es habitual en el ecosistema Hugging Face. No obstante, la informacion publicada es escasa en lo relativo a prestaciones, idiomas y benchmarks, y la licencia es una demo publica con restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (speech ASR) |
| Parametros totales | 450M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; el paquete se distribuye en formato propietario `SEALPKG1` (503 MB) |
| Idiomas soportados | no disponible |
| Licencia | `other` / `tamperproof-public-demo` |
| Formato de pesos | `SEALPKG1` (`model.sealpkg`, 294 tensores cifrados con ChaCha8 split-share); el checkpoint base es `CohereLabs/cohere-transcribe-2.0-nano` |

Datos adicionales del paquete: version `0.4.0`, SHA-256 del artefacto `5bed7985e7b8a3c99b7bc028188a89f9f22aba9c0760ba2896eb26469db576d7`, tamano del repositorio 1,3 GB, libreria declarada `mlx`.

## Arquitectura y entrenamiento
El modelo base es un Conformer de 450 millones de parametros, una arquitectura que combina bloques convolucionales y mecanismos de auto-atencion, habitual en reconocimiento de voz por su capacidad de modelar dependencias locales y globales en la señal de audio. El paquete `SEALPKG1` no modifica la arquitectura: envuelve los 294 tensores del checkpoint en un esquema de cifrado autenticado con reparto de secretos y los evalua mediante `libseal_plugin` en kernels nativos, sin materializar los pesos en texto plano ni en disco ni en RAM de forma masiva.

No se dispone de informacion sobre volumen de datos de entrenamiento, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas del checkpoint base en la informacion proporcionada. La innovacion destacable del paquete publicado es exclusivamente la capa de proteccion e integridad: verificacion AEAD fail-closed (`SEAL-E203`), aborto con `exit_code = 3` ante alteracion de un bit y evaluacion en registro desde kernels C++17/Metal/SIMD.

## Capacidades
- Reconocimiento automatico del habla (pipeline `automatic-speech-recognition`).
- Transcripcion de audio mediante un Conformer de 450M parametros.
- Verificacion criptografica de integridad del artefacto antes de la carga (`seal verify`, `seal.verify()`).
- Carga y ejecucion mediante runtime propietario `seal` y `libseal_plugin`.
- Evaluacion de pesos cifrados sin checkpoint en texto plano en disco ni en RAM masiva.
- No se documentan capacidades de tool calling, function calling, agentes, modo thinking, vision, audio generativo ni multilingueismo; no disponible.

## Casos de uso
- Transcripcion de reuniones en local en Apple Silicon: el modelo de 450M y el runtime MLX permiten ejecutar ASR en un portatil con chip de la serie M sin depender de la nube, manteniendo el audio y los pesos protegidos en el dispositivo.
- Distribucion de un ASR propietario a clientes: el paquete `SEALPKG1` permite entregar un modelo entrenado o ajustado sin exponer el checkpoint en texto plano, con verificacion de integridad en el arranque del cliente.
- Cumplimiento y cadena de custodia en entornos regulados: la verificacion AEAD fail-closed y el SHA-256 publico del artefacto permiten demostrar que el binario de inferencia no ha sido alterado antes de procesar datos sensibles.
- Integracion en pipelines de transcripcion por lotes: el pipeline `automatic-speech-recognition` y la API `seal.verify()`/`seal.load()` permiten automatizar la carga verificada dentro de un job de procesamiento de audio.
- Prototipado de ASR en macOS: la instalacion en dos lineas (wheel `tamperproof-0.4.0-cp310-abi3-macosx_15_0_arm64.whl` mas `huggingface_hub`) reduce la friccion para evaluar el modelo en un entorno de desarrollo.
- Evaluacion de esquemas de proteccion de modelos: el paquete sirve como referencia tecnica para equipos que quieran comparar el coste de evaluar pesos cifrados en registro frente a un checkpoint convencional.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Carga del paquete: 503 MB de artefacto `model.sealpkg`; el repositorio completo ocupa 1,3 GB.
- Plataforma soportada explicitamente: macOS sobre Apple Silicon (wheel `macosx_15_0_arm64`, Python 3.10 ABI3) con aceleracion Metal.
- VRAM estimada: no disponible de forma explicita; un Conformer de 450M en precision estandar se situa en el orden de 1-2 GB, pero el esquema de evaluacion en registro con pesos cifrados puede requerir memoria adicional no cuantificada en la documentacion.
- GPU recomendadas: no disponible. No se documenta soporte para A100, H100 ni RTX 4090; el runtime publicado es exclusivamente para macOS ARM64.
- Cabe en GPU de consumo: si, en equipos Apple Silicon; no hay informacion sobre GPU NVIDIA de consumo.
- Opciones de despliegue: runtime propietario `seal` 0.4.0 con `libseal_plugin` y libreria `mlx`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tamperproofai/cohere-transcribe-2.0-nano-seal` | 450M | no disponible | `SEALPKG1` cifrado | `tamperproof-public-demo` | Hugging Face, runtime propietario macOS ARM64 |
| `CohereLabs/cohere-transcribe-2.0-nano` | 450M | no disponible | no disponible | no disponible | Hugging Face (checkpoint base) |
| Otras alternativas ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con modelos de terceros no esta disponible en la informacion proporcionada. El unico contraste documentado es frente a su checkpoint base, del que se diferencia por la capa de cifrado e integridad y por requerir el runtime `seal` en lugar de una carga estandar.

## Limitaciones y advertencias
- La licencia es `tamperproof-public-demo`, una licencia `other` de demo publica: no se detallan los terminos de uso comercial y deben revisarse antes de cualquier despliegue en produccion.
- El runtime publicado es un wheel para macOS Apple Silicon (`macosx_15_0_arm64`, Python 3.10 ABI3): no hay soporte documentado para Linux, Windows ni GPU NVIDIA.
- Dependencia de un plugin propietario (`libseal_plugin`) y de un SDK de publicacion de pago para empaquetar checkpoints propios; riesgo de dependencia de proveedor.
- No se documentan idiomas soportados, lo que impide evaluar cobertura multilingue o el tratamiento de acentos y dialectos.
- No hay benchmarks publicados: el rendimiento en WER y la latencia son desconocidos y deben medirse antes de adoptar el modelo.
- Riesgo de alucinacion en transcripcion: no documentado; en ASR conviene validar con audios representativos del dominio real.
- El cifrado en registro puede incrementar el coste computacional frente a una evaluacion convencional; no se cuantifica en la documentacion.
- El repositorio tiene 0 descargas y 1 like: el ecosistema y la validacion comunitaria son minimos.
- El SHA-256 y el recuento de tensores deben verificarse en el momento de la integracion, ya que cualquier desviacion provoca el aborto de la carga por diseño fail-closed.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/tamperproofai/cohere-transcribe-2.0-nano-seal
- Checkpoint base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Sitio del proveedor: https://tamperproof.io
- Contacto para el SDK de publicacion: https://tamperproof.io/contact/
- Descarga del runtime `seal` 0.4.0 (macOS ARM64): https://tamperproof.io/downloads/tamperproof-0.4.0-cp310-abi3-macosx_15_0_arm64.whl

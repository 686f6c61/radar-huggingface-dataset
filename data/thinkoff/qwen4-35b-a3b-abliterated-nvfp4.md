# ThinkOff/Qwen4-35B-A3B-Abliterated-NVFP4

## Resumen

ThinkOff/Qwen4-35B-A3B-Abliterated-NVFP4 es una redistribucion de un modelo de lenguaje de tipo mixture-of-experts (MoE) derivado de Qwen4-35B-A3B, desarrollado originalmente por Qwen y cuantizado en NVFP4 (4 bits) por RadixArk. Sobre esa version cuantizada, el usuario Nu0p aplico una tecnica de "abliteration", que modifica los pesos para reducir la tasa de rechazos del modelo ante peticiones que normalmente bloquearia. ThinkOff publica una copia sin cambios de esos ficheros para su uso dentro de la aplicacion LocalFrontier, orientada a ejecucion en dispositivos moviles.

El modelo pertenece a la familia Qwen4 y sigue una arquitectura MoE con 35B parametros totales y aproximadamente 3B activos por token (segun la nomenclatura 35B-A3B), lo que lo hace adecuado para inferencia en local con requisitos de computo reducidos por token generado. El repositorio ocupa 46,9 GB, coherente con pesos en formato NVFP4 mas ficheros auxiliares. La licencia es Apache 2.0, igual que el modelo original.

Su relevancia actual radica en que combina tres tendencias: cuantizacion agresiva a 4 bits para despliegue on-device, arquitecturas MoE eficientes en computo y variantes "abliterated" que buscan eliminar comportamientos de rechazo. ThinkOff advierte explicitamente de que no ha ejecutado benchmarks y de que solo lo ha probado con el motor TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), familia Qwen4 |
| Parametros totales | 35B (segun nomenclatura del modelo; no verificado en la ficha) |
| Parametros activos | ~3B (segun nomenclatura A3B; no verificado en la ficha) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato de punto flotante de NVIDIA), etiquetado tambien como 8-bit/modelopt en los tags |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 46,9 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer con arquitectura mixture-of-experts en el que solo una fraccion de los parametros totales se activa por token (aproximadamente 3B de 35B). Esta configuracion permite un coste computacional por token cercano al de un modelo denso de ~3B, manteniendo la capacidad representacional de un modelo mucho mayor. La version distribuida aqui pasa por dos transformaciones adicionales: primero una cuantizacion NVFP4 realizada por RadixArk (formato de 4 bits de NVIDIA orientado a aceleracion en GPU y dispositivos compatibles), y despues una abliteration aplicada por Nu0p que modifica los pesos para reducir la probabilidad de respuestas de rechazo.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones tecnicas especificas de la variante abliterated mas alla de la propia modificacion de pesos. ThinkOff indica que no ha modificado los pesos y que la unica diferencia respecto al original de Nu0p es la redistribucion de los ficheros, con verificacion SHA-256 de cada archivo.

## Capacidades

- Generacion de texto en modo conversacional y de completado.
- Razonamiento y resolucion de tareas de varios pasos (capacidad inferida de la familia Qwen4; no verificada en la ficha).
- Generacion de codigo y matematicas (capacidad inferida de la familia Qwen4; no verificada en la ficha).
- Reduccion de rechazos ante peticiones que el modelo original bloquearia, gracias a la abliteration.
- Ejecucion en dispositivos moviles mediante el motor TensorFold y la aplicacion LocalFrontier.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Asistente conversacional en movil: el modelo esta empaquetado en NVFP4 y distribuido a traves de LocalFrontier con un listado de modelos descargable, pensado para ejecutarse en telefonos Android con un peso de descarga de unos 47 GB. Es adecuado porque la cuantizacion a 4 bits reduce el espacio y el coste de inferencia respecto a los pesos originales.
- Prototipado de agentes locales sin conexion: al ejecutarse on-device con TensorFold, permite construir asistentes que no dependen de APIs externas ni envian datos a la nube, util en entornos con requisitos de privacidad.
- Experimentacion con modelos abliterated: investigadores interesados en estudiar el efecto de la abliteration sobre la tasa de rechazos y la calidad factual pueden usar esta copia como referencia reproducible, dado que ThinkOff verifico los SHA-256 frente al original de Nu0p.
- Evaluacion de cuantizacion NVFP4: el modelo sirve para medir el impacto de la cuantizacion a 4 bits en un MoE de 35B con ~3B activos, comparando calidad y latencia frente a versiones en BF16 o GGUF.
- Generacion de texto en aplicaciones de escritorio con GPU consumer: al tener solo ~3B parametros activos, la inferencia por token es mas ligera que en un denso de 35B, lo que facilita su uso en equipos con VRAM limitada.
- Base para fine-tuning ligero o adaptadores: al estar bajo Apache 2.0, puede servir como punto de partida para ajustes especificos de dominio, aunque la cuantizacion NVFP4 complica el entrenamiento directo y requeriria partir del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. ThinkOff indica explicitamente que no ha ejecutado benchmarks sobre esta copia y que solo la ha probado con el motor TensorFold.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 46,9 GB, lo que da una referencia del espacio en disco necesario; el consumo en VRAM dependera del motor y del offloading.
- GPU recomendadas: no disponible. El formato NVFP4 esta orientado a hardware NVIDIA con soporte para ese tipo de dato, pero la ficha no especifica modelos concretos.
- Ejecucion en GPU consumer: no confirmada. El tamano del repo (46,9 GB) supera la VRAM de la mayoria de tarjetas consumer, por lo que probablemente requiera offloading o hardware de gama alta.
- Despliegue en movil: si, mediante la aplicacion LocalFrontier y el motor TensorFold, segun la model card.
- Opciones de despliegue: TensorFold (unico motor probado por el autor); para otros motores, la model card remite a la pagina de RadixArk, ya que los ficheros auxiliares de Python no se incluyen en esta copia.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ThinkOff/Qwen4-35B-A3B-Abliterated-NVFP4 | 35B totales, ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face (copia de Nu0p) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales, ~3B activos (MoE) | no disponible | Apache 2.0 | Hugging Face |

La diferencia principal entre las tres variantes es el grado de modificacion: el modelo de Qwen es el original, el de RadixArk anade la cuantizacion NVFP4 y el de ThinkOff (copia del de Nu0p) anade la abliteration sobre la version cuantizada. No se dispone de datos de rendimiento comparativo entre ellas.

## Limitaciones y advertencias

- La abliteration reduce los rechazos pero no mejora la precision: ThinkOff advierte de que en sus propias pruebas el modelo siguio cometiendo errores factuales y recomienda verificar cualquier dato relevante.
- Riesgo de alucinacion: al ser un modelo de lenguaje sin benchmarks publicados en esta variante, no hay garantia de calidad factual; la modificacion de pesos por abliteration puede afectar a la coherencia en dominios sensibles.
- Sin benchmarks: no existen resultados publicados de MMLU, HumanEval, GSM8K ni similares para esta copia.
- Contexto e idiomas no documentados: se desconoce la longitud de contexto efectiva y el conjunto de idiomas soportados.
- Pruebas limitadas a un motor: el autor solo lo ha probado con TensorFold; el comportamiento en vLLM, llama.cpp, Ollama u otros motores no esta verificado, y los ficheros auxiliares de Python no se incluyen en esta copia.
- Licencia Apache 2.0: permite uso comercial, pero el usuario es responsable del uso que haga del modelo, especialmente dado su caracter abliterated.
- Copia de terceros: el repositorio original de Nu0p dejo de ser accesible el 22 de diciembre de 2026; esta copia se mantiene para usuarios de LocalFrontier y podria no recibir actualizaciones.
- Tamano de descarga elevado (unos 47 GB) para un dispositivo movil, lo que limita su uso a telefonos con almacenamiento suficiente.

## Enlaces

- Hugging Face: https://huggingface.co/ThinkOff/Qwen4-35B-A3B-Abliterated-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Autor de la abliteration: https://huggingface.co/Nu0p
- Listado de modelos de LocalFrontier: https://models.localfrontier.app/free.json
- Guia para Android: https://localfrontier.app/news/abliterated-models.html
- Web de LocalFrontier: https://localfrontier.app

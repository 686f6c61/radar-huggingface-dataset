# sterlbuck/ez-ear-models

## Resumen

EZ Ear models es un repositorio de modelos de separacion de fuentes de audio publicados por el desarrollador sterlbuck bajo licencia MIT. No se trata de un modelo de lenguaje ni de un modelo fundacional: el repositorio agrupa tres artefactos ONNX basados en HTDemucs, la arquitectura de separacion de fuentes musicales desarrollada originalmente por Simon Rouard, Francisco Massa y Alexandre Defossez en Meta AI Research (facebookresearch/demucs). El proposito es servir de backend a EZ Ear, una aplicacion web que ejecuta la separacion de pistas directamente en el navegador del usuario.

El repositorio incluye una exportacion de HTDemucs de 4 pistas (voces, bateria, bajo y otros), una exportacion de HTDemucs 6s de 6 pistas (anade guitarra y piano) con pesos en fp16, y una variante de esta ultima adaptada para funcionar en onnxruntime-web eliminando los nodos de calculo en float64 que el runtime web no puede ejecutar. El modelo de 6 pistas procesa entradas de audio de forma fija con un tensor de mezcla de dimensiones [1, 2, 343980] y devuelve un tensor de pistas [1, 6, 2, 343980].

La relevancia actual del repositorio es practica: demuestra como portar un modelo de separacion de fuentes de escritorio a inferencia en navegador sin perdida de fidelidad numerica (diferencia maxima absoluta de 0.0 frente al original en entrada aleatoria). El tamano total del repositorio es de 0.4 GB y no registra descargas ni interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HTDemucs (transformer hibrido con encoder/decoder convolucional y atencion) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (audio; entrada fija de 343980 muestras por canal) |
| Tipos de cuantizacion | fp16 en los pesos del modelo 6s; el modelo 4 pistas se distribuye tal cual desde el repositorio de origen |
| Idiomas soportados | no aplica (procesamiento de audio, independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | ONNX (tres ficheros: `htdemucs_embedded.onnx`, `htdemucs_6s_fp16weights.onnx`, `htdemucs_6s_web.onnx`) |

## Arquitectura y entrenamiento

HTDemucs es un modelo hibrido que combina un front-end convolucional con un backbone de tipo transformer para la separacion de fuentes musicales en el dominio de la forma de onda. El modelo original fue desarrollado y entrenado por el equipo de facebookresearch/demucs; este repositorio no entrena ningun modelo nuevo, sino que redistribuye exportaciones ONNX ya existentes. El modelo de 4 pistas es una copia sin modificar de `timcsy/demucs-web-onnx` en el commit `92e33df61cfc9eb820272aaa62d2ef6dcf4d950d`, y el de 6 pistas es una copia sin modificar de `StemSplitio/htdemucs-6s-onnx` en el commit `49df9b6989cf2150840ea65b0bef77a2e471b678`.

La unica innovacion tecnica aportada por el autor es la variante `htdemucs_6s_web.onnx`: el modelo original calcula la envolvente de ventana de la STFT inversa en float64 (unos 3400 nodos), para la que onnxruntime-web no tiene kernels. Como esa parte solo depende del tamano de entrada fijo y no del audio, el script `make_web_model.py` la precalcula y elimina esos nodos, manteniendo los pesos intactos y una salida identica. El resultado ocupa 124 MB. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el numero de tokens o horas de audio empleadas, ya que esa informacion pertenece a los repositorios de origen y no se detalla en la model card.

## Capacidades

- Separacion de fuentes musicales en 4 pistas (voces, bateria, bajo, otros) mediante `htdemucs_embedded.onnx`.
- Separacion de fuentes musicales en 6 pistas (bateria, bajo, otros, voces, guitarra, piano) mediante las variantes 6s.
- Inferencia en navegador a traves de onnxruntime-web con la variante `htdemucs_6s_web.onnx`.
- Procesamiento de audio estereo con entrada de forma fija `mix [1, 2, 343980]` y salida `stems [1, 6, 2, 343980]`.
- Ejecucion local sin dependencia de servidor, adecuada para aplicaciones web de procesamiento de audio en el cliente.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agente; es un modelo puramente de audio.

## Casos de uso

- Aplicacion web de separacion de pistas en el navegador: EZ Ear carga `htdemucs_6s_web.onnx` con onnxruntime-web para que el usuario separe una cancion en seis pistas sin enviar el audio a un servidor, lo que reduce costes de infraestructura y mejora la privacidad.
- Karaoke y eliminacion de voces: usando la pista de voces generada por el modelo de 4 o 6 pistas, una aplicacion puede generar versiones instrumentales de una cancion de forma local en el cliente.
- Remezcla y produccion musical asistida: un editor de audio puede aislar bateria, bajo o guitarra para que el usuario ajuste niveles o aplique efectos por pista antes de volver a mezclar.
- Extraccion de samples para productores: la separacion en seis pistas permite obtener fragmentos de guitarra o piano limpios para su reutilizacion en nuevas composiciones.
- Educacion musical y analisis: separar una grabacion en sus componentes permite estudiar lineas de bajo, patrones de bateria o armonias de guitarra de forma aislada.
- Procesamiento por lotes en pipelines de audio: al ser ONNX, el modelo puede integrarse en servicios backend con onnxruntime para separar grandes volumenes de pistas de forma automatizada.
- Transcripcion asistida: separar la pista de voces antes de pasarla a un sistema de reconocimiento de voz o de alineacion lirica mejora la relacion senal-ruido del material de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta una comprobacion de fidelidad de la variante web frente al modelo original: diferencia maxima absoluta de 0.0 sobre entrada aleatoria. No se proporcionan metricas SDR, SIR ni SAR para ninguna de las variantes.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio completo ocupa 0.4 GB y la variante web pesa 124 MB, por lo que la huella en memoria es moderada y compatible con equipos de consumo.
- GPU recomendadas: no se especifican; al ejecutarse en navegador mediante onnxruntime-web, puede funcionar con aceleracion WebGPU o WebAssembly segun el navegador y el dispositivo del usuario.
- Cabe en GPU de consumo: si, dado el tamano reducido de los ficheros (124 MB la variante web), es viable en GPUs de gama media y en muchos casos en CPU.
- Opciones de despliegue: onnxruntime-web en navegador (caso principal), onnxruntime en Python o C++ para backend, y cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles; dependen del hardware del cliente y del backend de ejecucion (WebGPU frente a WASM).

## Comparativa con modelos similares

| Modelo | Pistas | Formato | Licencia | Ejecucion en navegador | Parametros |
|---|---|---|---|---|---|
| EZ Ear models (este repo) | 4 y 6 | ONNX | MIT | Si (variante web) | no disponible |
| facebookresearch/demucs (HTDemucs original) | 4 y 6 | PyTorch | MIT | No de forma nativa | no disponible |
| timcsy/demucs-web-onnx | 4 | ONNX | no disponible en la informacion | Si | no disponible |
| StemSplitio/htdemucs-6s-onnx | 6 | ONNX (fp16) | MIT | Parcial (requiere adaptacion) | no disponible |

## Limitaciones y advertencias

- El repositorio no entrena modelos propios: es una redistribucion de exportaciones de terceros, por lo que las limitaciones de calidad son las de HTDemucs original.
- La entrada de audio tiene forma fija (`343980` muestras por canal); los fragmentos mas largos deben trocearse y recomponerse, lo que puede introducir artefactos en las uniones si no se aplica solapamiento.
- La variante web elimina nodos de calculo en float64; aunque la model card reporta salida identica, cualquier cambio en el tamano de entrada invalidaria ese precalculo.
- No se dispone de informacion sobre sesgos, alucinacion o comportamiento en generos musicales concretos; la evaluacion cualitativa de la separacion no esta documentada.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los repositorios de origen (`timcsy/demucs-web-onnx` y `StemSplitio/htdemucs-6s-onnx`) antes de redistribuir en produccion.
- El repositorio no registra descargas ni interacciones, lo que sugiere ausencia de validacion por parte de la comunidad; no debe asumirse mantenimiento activo.
- No apto para tareas de lenguaje, vision ni agentes: es exclusivamente un modelo de separacion de fuentes de audio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sterlbuck/ez-ear-models
- Aplicacion EZ Ear: https://ezear.williambuck.dev
- Repositorio demucs-web: https://github.com/timcsy/demucs-web
- Modelo de origen 4 pistas: https://huggingface.co/timcsy/demucs-web-onnx
- Modelo de origen 6 pistas: https://huggingface.co/StemSplitio/htdemucs-6s-onnx
- Repositorio original de Demucs: https://github.com/facebookresearch/demucs

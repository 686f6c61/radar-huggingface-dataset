# Xylolabs/openpilot-driver-monitoring-MLX

## Resumen

openpilot-driver-monitoring-MLX es un port a MLX de los modelos de monitorizacion de conductor de commaai/openpilot, publicados originalmente en ONNX. El repositorio lo mantiene Xylolabs y agrupa 26 checkpoints: el mas reciente, denominado Super Leicht 2 (commit `f14f4ca608`, correspondiente a openpilot v1.0 / master), en la raiz, y 25 checkpoints ONNX anteriores en subcarpetas. No es un modelo de lenguaje generativo, sino una red de vision de proposito especifico que estima el estado del conductor a partir de fotogramas de camara interior.

La relevancia del paquete es practica: permite ejecutar la monitorizacion de conductor de openpilot en Apple Silicon (y en CPU Linux) sin depender de ONNX Runtime, con una paridad numerica verificada frente a la referencia FP32 de comma.ai. El checkpoint raiz en FP16 ocupa 7.258.320 bytes y presenta un error absoluto maximo de 1,57e-05 en todas las cabezas de salida sobre 48 fotogramas (4 semillas x 12 fotogramas).

El modelo se distribuye con licencia MIT (pesos y arquitectura originales de Comma.ai, Inc.), lo que facilita su integracion en proyectos derivados. No se publican datos de parametros, contexto, idiomas ni benchmarks de tareas de lenguaje, por lo que esas filas quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de vision para monitorizacion de conductor (arquitectura exacta no disponible; pesos portados desde ONNX de openpilot) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo por fotograma, no secuencial) |
| Tipos de cuantizacion | FP16 en el checkpoint raiz; FP32 en la referencia ONNX; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); los checkpoints historicos se distribuyen como ONNX |
| Tamano del repo | 1,7 GB (26 checkpoints) |
| Tamano del checkpoint raiz | 7.258.320 bytes (FP16) |
| Libreria | mlx (requiere mlx >= 0.32.5 y Python 3.14) |
| Requisitos de memoria | menos de 8 GB de RAM en Apple Silicon o CPU Linux |

## Arquitectura y entrenamiento

El repositorio es un port de inferencia, no un entrenamiento nuevo. Los pesos y la arquitectura proceden de commaai/openpilot y se han convertido a MLX para su ejecucion en el framework de Apple. El checkpoint por defecto, Super Leicht 2, corresponde al commit `f14f4ca608` de openpilot y se publica en FP16; los 25 checkpoints adicionales corresponden a versiones anteriores del modelo en ONNX, organizados por carpetas segun la release de openpilot (Super Leicht, Sleep Shadow Mode, v0.11.1, Lancia Delta HF Integrale, Le Mans GT3, entre otras).

No se documenta en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento, ni si hubo etapas de RLHF o DPO (no aplica en un modelo de vision de este tipo). La innovacion tecnica destacable es la verificacion de paridad: cada carpeta incluye una referencia de paridad de 48 fotogramas y el checkpoint raiz coincide con la referencia FP32 de ONNX Runtime con un error absoluto maximo de 1,57e-05 en todas las cabezas de salida. El repositorio incluye un script `parity.py` para reproducir esa comprobacion.

## Capacidades

- Monitorizacion del estado del conductor a partir de imagenes de camara interior, con multiples cabezas de salida (el detalle de cada cabeza no esta disponible en la informacion proporcionada).
- Inferencia por fotograma en MLX, sin dependencia de ONNX Runtime.
- Ejecucion en Apple Silicon y en CPU Linux (instalando `mlx[cpu]`).
- Paquete de scripts de ejemplo (`example.py`) y de paridad (`parity.py`) listos para ejecutar.
- Versionado historico: 26 checkpoints que permiten comparar el comportamiento entre releases de openpilot.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo de vision especializado.

## Casos de uso

- Integracion en openpilot sobre hardware Apple: ejecutar la monitorizacion de conductor en un Mac con Apple Silicon para desarrollo, depuracion o simulacion, aprovechando MLX en lugar de ONNX Runtime.
- Validacion de paridad en pipelines de CI: usar `parity.py` y las referencias de 48 fotogramas para comprobar que una conversion o un cambio de version no altera las salidas mas alla de 1,57e-05.
- Prototipado de sistemas de atencion al conductor en investigacion: alimentar el modelo con fotogramas de camara interior para obtener estimaciones del estado del conductor sin montar la pila completa de openpilot.
- Comparativa entre versiones del modelo: los 26 checkpoints permiten evaluar como evoluciona la salida entre releases (v0.11.0, v0.11.1, v0.11.2, v1.0) sobre el mismo conjunto de fotogramas.
- Despliegue en entornos sin GPU dedicada: al funcionar en CPU Linux con menos de 8 GB de RAM, sirve para laboratorios o equipos de bajo coste.
- Base para ports a otros frameworks: el checkpoint raiz en safetensors FP16 y el script de paridad facilitan validar conversiones a otros runtimes.
- Educacion y documentacion: el repositorio incluye un indice completo de versiones y paridad por salida en `BENCHMARKS.md`, util para estudiar el ciclo de vida de un modelo embebido en un sistema real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo es la paridad numerica del checkpoint raiz frente a la referencia ONNX Runtime FP32: error absoluto maximo de 1,57e-05 en todas las cabezas sobre 48 fotogramas (4 semillas x 12 fotogramas). El repositorio remite a `BENCHMARKS.md` para el indice completo de 26 modelos y la paridad por salida, pero esos valores no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada: menos de 8 GB de RAM para ejecutar el ejemplo, segun la model card; el checkpoint raiz pesa 7.258.320 bytes en FP16, por lo que el grueso del consumo proviene del runtime y de los datos de entrada.
- GPU recomendadas: no se especifican; el caso principal es Apple Silicon (GPU integrada via MLX).
- CPU: soportado en Linux instalando `mlx[cpu]`.
- Cabe en GPU consumer: si, en equipos Apple Silicon; no se documentan requisitos para GPU NVIDIA o AMD.
- Opciones de despliegue: MLX (`mlx-lm` y el paquete `mlx`), con scripts `example.py` y `parity.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.
- Entorno: Python 3.14 y `mlx >= 0.32.5`.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openpilot-driver-monitoring-MLX (este) | Vision para monitorizacion de conductor | Checkpoint raiz 7.258.320 bytes (FP16); 26 checkpoints en 1,7 GB | safetensors (MLX) + ONNX historicos | MIT | Hugging Face (Xylolabs) |
| commaai/openpilot (modelos originales) | Vision para monitorizacion de conductor | no disponible | ONNX | MIT | GitHub commaai/openpilot |
| Alternativas de monitorizacion de conductor | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de parametros, contexto ni rendimiento de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a formato, licencia y procedencia.

## Limitaciones y advertencias

- Es un modelo de vision especializado en monitorizacion de conductor: no genera texto ni mantiene conversaciones, y no debe evaluarse con benchmarks de lenguaje.
- No se documentan sesgos conocidos, pero al tratarse de un modelo entrenado por comma.ai sobre datos de conduccion, hereda las limitaciones de dominio y de poblacion de ese dataset.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de estimaciones erroneas del estado del conductor en condiciones de iluminacion, oclusion o angulos no representados en entrenamiento.
- No se documentan idiomas ni requisitos de contexto porque el modelo procesa fotogramas individuales.
- La licencia MIT cubre pesos y arquitectura originales (Copyright (c) 2018, Comma.ai, Inc.) y el port y empaquetado (Copyright (c) 2026 Jiyong Youn (hletrd), Xylolabs Inc.); permite uso comercial con atribucion, pero conviene revisar la licencia de openpilot para el uso conjunto del sistema completo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por terceros.
- Requiere Python 3.14 y `mlx >= 0.32.5`, versiones muy recientes que pueden no estar disponibles en todos los entornos.
- El checkpoint raiz se ha verificado solo frente a 48 fotogramas; la paridad fuera de ese conjunto no esta garantizada por la documentacion.
- El alcance del recuento de parametros no esta verificado y no debe inferirse el tamano del modelo ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-driver-monitoring-MLX
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-driver-monitoring-mlx/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- commaai/openpilot: https://github.com/commaai/openpilot
- Commit Super Leicht 2: https://github.com/commaai/openpilot/commit/f14f4ca60869cbef5cc3717e0055738917f0d6e9
- Commit openpilot v1.0: https://github.com/commaai/openpilot/commit/8773a6b3f74d44d8f29e69745d14b211a847b9cc
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

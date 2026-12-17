# Xylolabs/openpilot-driver-monitoring-MLX

## Resumen

Xylolabs/openpilot-driver-monitoring-MLX es un port a MLX del modelo de monitorizacion de conductor (driver monitoring) "Super Leicht" que comma.ai incluye en openpilot v0.11.2. No es un modelo de lenguaje: es una red neuronal de vision compacta que procesa fotogramas de camara interior para estimar el estado del conductor, y este repositorio redistribuye los pesos en FP16 junto con codigo de inferencia y archivos de paridad.

El modelo original se desarrollo en comma.ai y se distribuye bajo licencia MIT con copyright de Comma.ai, Inc. El port mantiene paridad numerica con la referencia ONNX Runtime en FP32 de comma.ai: error absoluto maximo de 2,53e-5 en 48 fotogramas y 20 salidas/features. La relevancia practica es que permite ejecutar este componente de openpilot fuera del stack ONNX, en Apple Silicon o CPU Linux, con menos de 8 GB de RAM.

El repositorio incluye ademas versiones historicas del modelo (v0.11.1 y v0.11.0, esta ultima con nombre en clave Le Mans GT3), cada una con su propia referencia de paridad de 48 fotogramas. El tamano total del repo es de 1,0 GB, aunque el archivo de pesos principal `model.safetensors` ocupa 7.258.320 bytes en FP16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | red neuronal de vision para driver monitoring (detalles de capas no disponibles) |
| Parametros totales | no disponible (el recuento no esta verificado; no debe inferirse del tamano de los pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por fotograma; ventana de 48 fotogramas en las pruebas de paridad) |
| Tipos de cuantizacion | FP16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (Copyright (c) 2018, Comma.ai, Inc.) |
| Formato de pesos | safetensors (MLX); el original de comma.ai se distribuye en ONNX, omitido en este port |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni el proceso de entrenamiento. Se sabe que el modelo procede de comma.ai/openpilot v0.11.2 (commit 6939d172e85e3b91f16d90cc8de72e8f938cc196) y que en el stack original se ejecuta mediante ONNX Runtime en FP32. Este repositorio lo porta a MLX, una libreria de Apple para computacion en GPU de Apple Silicon (y CPU), manteniendo los pesos en FP16.

La innovacion tecnica destacable del repositorio es la verificacion de paridad: incluye scripts (`parity.py`) y archivos de referencia de 48 fotogramas (4 semillas x 12 fotogramas) que comparan las salidas del port MLX con la referencia ONNX Runtime de comma.ai. El error absoluto maximo reportado es de 2,53e-5 en las 20 salidas/features LHD/RHD. El repositorio tambien conserva versiones de releases anteriores (v0.11.1 y v0.11.0) con sus propias referencias de paridad, y BENCHMARKS.md documenta 28 releases historicos con tablas de paridad por salida.

## Capacidades

- Monitorizacion de conductor a partir de fotogramas de camara: el modelo produce 20 salidas/features (LHD/RHD) relacionadas con el estado del conductor en openpilot.
- Inferencia por fotograma: procesa imagenes individuales; la evaluacion de paridad usa secuencias de 48 fotogramas.
- Compatibilidad con el pipeline de openpilot: las salidas corresponden a las del modelo Super Leicht de openpilot v0.11.2.
- Ejecucion en MLX: funciona en Apple Silicon y en CPU Linux con menos de 8 GB de RAM.
- No es un modelo de lenguaje: no tiene generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Validacion de paridad en desarrollo: usar `parity.py` y los archivos de referencia de 48 fotogramas para comprobar que un port o una modificacion del modelo reproduce las salidas de la referencia ONNX Runtime de comma.ai con error <= 2,53e-5.
- Prototipado de sistemas de monitorizacion de conductor en Apple Silicon: ejecutar el modelo en un Mac con MLX para experimentar con pipelines de vision interior sin depender de ONNX Runtime, con requisitos de menos de 8 GB de RAM.
- Investigacion academica sobre driver monitoring: disponer de pesos FP16 con licencia MIT y referencias numericas verificables para reproducir resultados de openpilot en entornos de investigacion.
- Integracion en aplicaciones de flota o telematica: incorporar la estimacion del estado del conductor en un pipeline propio en Linux CPU, usando el port MLX como componente de inferencia.
- Comparacion de releases historicas: aprovechar las carpetas v0-11-1-3e7b31df y le-mans-gt3 para evaluar diferencias entre versiones del modelo (v0.11.1, v0.11.0) con sus referencias de paridad.
- Educacion y formacion tecnica: estudiar como se porta un modelo de vision de produccion de ONNX a MLX y como se verifica la equivalencia numerica con errores medidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la informacion disponible. El unico dato de rendimiento numerico es la paridad con la referencia ONNX Runtime FP32 de comma.ai: error absoluto maximo <= 2,53e-5 en 48 fotogramas (4 semillas x 12 fotogramas) sobre las 20 salidas/features LHD/RHD. BENCHMARKS.md del repositorio contiene tablas de paridad por salida para 28 releases historicos, pero sus valores no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- RAM: menos de 8 GB en Apple Silicon o CPU Linux, segun la model card.
- Pesos: `model.safetensors` de 7.258.320 bytes en FP16; el repositorio completo ocupa 1,0 GB por incluir versiones historicas y archivos de paridad.
- GPU: no se especifican GPU recomendadas; el objetivo declarado es Apple Silicon (via MLX) y CPU Linux.
- GPU consumer: no hay datos de compatibilidad con GPU NVIDIA; el port es de MLX, orientado a Apple Silicon.
- Despliegue: MLX >= 0.32.5 con Python 3.14; scripts `example.py` y `parity.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/openpilot-driver-monitoring-MLX | Driver monitoring (vision) | MLX safetensors FP16 | MIT | Hugging Face (este repo) |
| comma.ai openpilot Super Leicht (v0.11.2) | Driver monitoring (vision) | ONNX (FP32) | MIT | Repositorio commaai/openpilot |
| Versiones historicas del mismo modelo (v0.11.1, v0.11.0) | Driver monitoring (vision) | MLX safetensors | MIT | Carpetas dentro de este repo |

No se dispone de datos de parametros, contexto ni rendimiento de tareas para establecer una comparativa cuantitativa con otros modelos de driver monitoring. Las alternativas listadas son el modelo original de comma.ai y las versiones previas incluidas en el propio repositorio.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite prompts, generacion de texto, tool calling ni razonamiento multi-turno.
- La arquitectura interna, el numero de parametros y los datos de entrenamiento no estan documentados en la informacion disponible.
- El repositorio omite los archivos ONNX del modelo original; para usar el stack ONNX hay que acudir a commaai/openpilot.
- Requiere MLX >= 0.32.5 y Python 3.14, lo que limita su uso a entornos con esas versiones.
- La licencia MIT incluye el copyright de Comma.ai, Inc.; cualquier redistribucion debe conservar el aviso de licencia.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos.
- No hay informacion sobre sesgos, tasas de alucinacion (no aplica a un modelo de vision) ni rendimiento en condiciones de conduccion real fuera de la paridad numerica reportada.
- El modelo esta disenado para el pipeline de openpilot; usarlo en produccion fuera de ese contexto requiere validacion propia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-driver-monitoring-MLX
- Repositorio de assets y utilidades de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- openpilot v0.11.2 (commit): https://github.com/commaai/openpilot/commit/6939d172e85e3b91f16d90cc8de72e8f938cc196
- openpilot Super Leicht (commit): https://github.com/commaai/openpilot/commit/5ae0da0e465a21cb32b07eac0a987c24b2b7945e
- openpilot v0.11.1 (commit): https://github.com/commaai/openpilot/commit/4df40d2c1946a57242230186edd073c4073060a6
- openpilot v0.11.0 (commit): https://github.com/commaai/openpilot/commit/3469d9aadbc16eb854bad3d851bd580d2b8f132e
- openpilot Le Mans GT3 (commit): https://github.com/commaai/openpilot/commit/04dcdf46bc7c3d84f8a20f6e81cfb5b38dab8689
- openpilot version 8a4d3664 (commit): https://github.com/commaai/openpilot/commit/2ed88a1dff26c96076f1226ff1fa364ea68a7134
- Codigo fuente de openpilot en el commit de referencia: https://github.com/commaai/openpilot/tree/6939d172e85e3b91f16d90cc8de72e8f938cc196
- Aviso de licencia de openpilot: https://github.com/commaai/openpilot/blob/6939d172e85e3b91f16d90cc8de72e8f938cc196/LICENSE

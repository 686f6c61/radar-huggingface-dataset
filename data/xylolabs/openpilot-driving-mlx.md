# Xylolabs/openpilot-driving-MLX

## Resumen

`Xylolabs/openpilot-driving-MLX` es un port a MLX del modelo de conduccion de openpilot, el sistema de asistencia a la conduccion de codigo abierto desarrollado por comma.ai. Se corresponde con el checkpoint CD210 derivado de la release v0.11.2 de openpilot y contiene los pesos originales en FP16 junto con el codigo de inferencia y archivos de paridad, omitiendo los ficheros ONNX.

No es un modelo de lenguaje generativo, sino una red neuronal de percepcion y planificacion de conduccion que procesa fotogramas de camara y estados recurrentes para producir salidas de trayectoria, deseo y features. Su relevancia radica en que permite ejecutar el modelo de conduccion de openpilot en Apple Silicon o CPU Linux mediante MLX, sin necesidad de ONNX Runtime, con una huella de memoria inferior a 8 GB.

El peso principal (`model.safetensors`) ocupa 60.050.883 bytes en FP16, lo que lo situa en la categoria de modelos pequenos y desplegables en hardware de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conduccion con estado recurrente (checkpoint CD210 de openpilot) |
| Parametros totales | no disponible (el recuento del Hub no esta verificado y no se infiere del tamano) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de percepcion por fotograma con colas recurrentes; ventana de paridad de 48 fotogramas) |
| Tipos de cuantizacion | FP16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (Copyright (c) 2018, Comma.ai, Inc.) |
| Formato de pesos | safetensors (MLX); se omiten los ficheros ONNX originales |

## Arquitectura y entrenamiento

El modelo procede del checkpoint CD210 de openpilot v0.11.2 (commit `6939d172e85e3b91f16d90cc8de72e8f938cc196`), identificado en el repositorio como `6a7d09ad-bcc9-43bc-916d-29287e60cee2/200/a27b3122-733e-4a65-938b-acfebebbe5e8/100`. La arquitectura combina procesamiento de imagen por fotograma con colas recurrentes que mantienen estado entre pasos, tal como evidencian los tensores `next_state_img_q`, `next_state_desire_q` y `next_state_feat_q`, que la model card indica como bitwise-exactos frente a la referencia.

No se dispone de informacion sobre el numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF/DPO) empleadas por comma.ai en el entrenamiento original. La innovacion destacable de este port es la paridad numerica con la referencia ONNX Runtime FP32: sobre 48 fotogramas (4 semillas x 12 fotogramas) el error absoluto maximo es `<= 2.91e-4` en todas las cabezas de salida, con colas recurrentes identicas bit a bit. Requiere `mlx >= 0.32.5` y Python 3.14.

## Capacidades

- Inferencia de conduccion a partir de secuencias de fotogramas de camara con estado recurrente entre pasos.
- Produccion de multiples cabezas de salida (trayectoria, deseo y features) verificadas contra la referencia FP32.
- Ejecucion en Apple Silicon y en CPU Linux con menos de 8 GB de RAM.
- No es un modelo de lenguaje: no genera texto, codigo ni matematicas.
- Sin soporte documentado de tool calling, function calling, agentes ni razonamiento multi-paso.
- Sin capacidades multilingues, de vision general, audio ni modo de razonamiento.

## Casos de uso

- Validacion de paridad numerica: usar `parity.py` para comparar las salidas del port MLX con la referencia ONNX Runtime FP32 sobre los 48 fotogramas de referencia y detectar regresiones en el port.
- Prototipado en macOS: desarrollar y depurar el pipeline de conduccion en un Mac con Apple Silicon sin depender de ONNX Runtime ni de GPU dedicada.
- Investigacion academica en conduccion autonoma: analizar el comportamiento de las cabezas de trayectoria y deseo del modelo CD210 en entornos controlados con datos de camara.
- Integracion en pipelines de simulacion: ejecutar el modelo sobre secuencias de fotogramas sinteticos o grabados para evaluar respuestas de conduccion antes de desplegar en hardware de vehiculo.
- Benchmarking de portabilidad: medir latencia y consumo de memoria de MLX frente a ONNX Runtime en CPU Linux para decidir la plataforma de despliegue.
- Educacion y divulgacion: estudiar la estructura de un modelo de conduccion real de codigo abierto con pesos FP16 de solo 60 MB y codigo de inferencia incluido.
- Verificacion de versiones historicas: el repositorio incluye carpetas para CD210 (v0.11.0) y Dark Souls 2 (v0.10.3), utiles para comparar comportamiento entre releases de openpilot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la paridad numerica frente a la referencia ONNX Runtime FP32: error absoluto maximo `<= 2.91e-4` en todas las cabezas sobre 48 fotogramas (4 semillas x 12 fotogramas), con colas recurrentes bitwise-exactas. El repositorio referencia `BENCHMARKS.md` con tablas de paridad por salida para las 38 releases historicas, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- RAM: menos de 8 GB en Apple Silicon o CPU Linux, segun la model card.
- Pesos: `model.safetensors` de 60.050.883 bytes en FP16; el repositorio completo ocupa 2,7 GB.
- GPU recomendadas: no se especifican; el port esta pensado para Apple Silicon (MLX) y CPU Linux.
- Cabe en hardware de consumo: si, en equipos Apple Silicon y en CPUs Linux con menos de 8 GB de RAM.
- Opciones de despliegue: MLX (`mlx >= 0.32.5`) con Python 3.14; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/openpilot-driving-MLX | Modelo de conduccion (port MLX) | no disponible (peso FP16 de 60 MB) | no aplica (recurrente por fotograma) | MIT | Hugging Face, MLX |
| openpilot v0.11.2 (comma.ai) | Modelo de conduccion original | no disponible | no aplica | MIT | GitHub commaai/openpilot, ONNX |
| CD210 (carpeta `cd210/`) | Version anterior del mismo modelo | no disponible | no aplica | MIT | Incluida en el mismo repo |
| Dark Souls 2 (carpeta `dark-souls-2/`) | Version v0.10.3 del mismo modelo | no disponible | no aplica | MIT | Incluida en el mismo repo |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks tipo MMLU, HumanEval o GSM8K ni usarse para tareas de texto.
- Modelo especifico de conduccion: sus salidas solo tienen sentido en el contexto del pipeline de openpilot y con el formato de entrada esperado.
- Sin datos de sesgos, alucinacion o cobertura idiomatica; no aplican en el sentido habitual, pero tampoco se documentan evaluaciones de robustez en condiciones de conduccion adversas.
- Licencia MIT con copyright de Comma.ai, Inc.: permite uso comercial, pero debe conservarse el aviso de copyright y la licencia.
- El port omite los ficheros ONNX originales; quien necesite la referencia ONNX Runtime debe obtenerla de openpilot.
- Requiere versiones concretas: `mlx >= 0.32.5` y Python 3.14, lo que puede limitar entornos de produccion con versiones anteriores.
- El recuento de parametros del Hub no esta verificado y no debe inferirse del tamano del repositorio (2,7 GB incluye archivos de paridad y codigo, no solo pesos).
- Uso en vehiculo real: no se documentan garantias de seguridad ni certificaciones; el modelo es una pieza de investigacion y no sustituye la validacion de openpilot.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-driving-MLX
- openpilot v0.11.2 (commit): https://github.com/commaai/openpilot/commit/6939d172e85e3b91f16d90cc8de72e8f938cc196
- openpilot CD210 (commit): https://github.com/commaai/openpilot/commit/5b6436a90cf6902b8aaa71c2b6f3d7164d8ae391
- openpilot v0.11.0 (commit): https://github.com/commaai/openpilot/commit/3469d9aadbc16eb854bad3d851bd580d2b8f132e
- openpilot Dark Souls 2 (commit): https://github.com/commaai/openpilot/commit/9421e1cbfebdb2970afd777cf4642bc5af5795cf
- openpilot v0.10.3 (commit): https://github.com/commaai/openpilot/commit/dfd7a8c8d74b822a15738a2afedc8159990cd042
- openpilot fuente: https://github.com/commaai/openpilot/tree/6939d172e85e3b91f16d90cc8de72e8f938cc196
- openpilot licencia: https://github.com/commaai/openpilot/blob/6939d172e85e3b91f16d90cc8de72e8f938cc196/LICENSE
- Assets de Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg

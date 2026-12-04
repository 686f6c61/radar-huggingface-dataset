# Xylolabs/openpilot-driving-MLX

## Resumen

openpilot Driving MLX es un port a MLX del modelo de conduccion de openpilot desarrollado por comma.ai, publicado por Xylolabs. El modelo original forma parte del stack de conduccion asistida de openpilot y se distribuye en el repositorio oficial como ficheros ONNX; este port los convierte a formato MLX (safetensors) para su ejecucion en hardware Apple Silicon. El repositorio incluye los pesos FP16 liberados, codigo de inferencia y archivos de paridad, y omite los modelos ONNX originales.

El modelo no es un modelo de lenguaje: es una red neuronal de percepcion y politica de conduccion que procesa imagenes de camara y estado del vehiculo para producir predicciones de trayectoria, carril y comportamiento. El dato de parametros reportado por safetensors es de 30.003.334 parametros (aproximadamente 30 millones), lo que situa al modelo en el rango de redes de vision compactas optimizadas para inferencia en tiempo real en dispositivos embebidos.

La relevancia de este repositorio es principalmente practica: permite ejecutar el modelo de conduccion de openpilot en Macs con chip Apple Silicon usando MLX, sin depender de ONNX Runtime, y ofrece verificacion de paridad numerica contra los pesos originales. La licencia MIT facilita su uso y modificacion. La informacion disponible no detalla la arquitectura interna, los datos de entrenamiento ni benchmarks de conduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de percepcion y politica de conduccion; pesos originales en ONNX, port a MLX) |
| Parametros totales | 30.003.334 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | FP16 (pesos liberados en FP16); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision para conduccion, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); originales en ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Por el contexto de openpilot, se trata de una red de vision y politica que consume imagenes de camara y estado del vehiculo para producir salidas de conduccion (trayectoria, carriles, predicciones de politica). El repositorio documenta que el port incluye los pesos FP16 liberados y codigo de inferencia, y que se omiten los ficheros ONNX del modelo original.

El repositorio organiza varias versiones del modelo correspondientes a distintas releases de openpilot, cada una con sus propios ficheros y checksums SHA-256: CD210-derived combined export (v0.11.2), CD210 (v0.11.0), Dark Souls 2 (v0.10.3), The Cool People's Model (v0.10.1), Space Lab 2 (v0.10.0 Tici), Steam Powered (v0.10.0), Filet o Fish (v0.9.8), North Dakota (v0.9.7) y Certified Herbalist (v0.9.6). No se documentan el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Inferencia de conduccion: procesa entradas de camara y estado del vehiculo para generar salidas de politica de conduccion, segun el modelo original de openpilot.
- Vision por computador para percepcion de escena de conduccion (carriles, trayectoria), segun la naturaleza del modelo original.
- Ejecucion en Apple Silicon mediante MLX, con requisito minimo de MLX 0.32.5 y Python 3.14.
- Verificacion de paridad numerica contra los pesos originales mediante el script `parity.py`.
- Multiples versiones del modelo empaquetadas en subdirectorios con checksums independientes.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No se documentan modos especiales como thinking mode, vision conversacional, audio ni otras capacidades de proposito general.

## Casos de uso

- Investigacion y experimentacion en conduccion asistida: el modelo permite reproducir el comportamiento del modelo de openpilot en un Mac con Apple Silicon, útil para estudiar las salidas de politica y percepcion sin hardware de vehiculo.
- Desarrollo y depuracion de ports: el codigo de inferencia y los archivos de paridad permiten validar que el port MLX reproduce numericamente los pesos originales, lo que sirve como base para otros ports o para verificar cambios.
- Prototipado en local sin GPU dedicada: al ejecutarse en MLX sobre Apple Silicon, permite iterar en un portatil Mac sin depender de CUDA ni de ONNX Runtime.
- Comparacion entre versiones del modelo: el repositorio incluye varias releases de openpilot con checksums propios, lo que facilita comparar el comportamiento entre versiones (CD210, Dark Souls 2, etc.).
- Educacion y divulgacion: el ejemplo `example.py` y la estructura del repositorio permiten explicar como se integra un modelo de conduccion en un pipeline de inferencia real.
- Integracion en herramientas de analisis offline: los pesos en safetensors MLX pueden cargarse en scripts de analisis de trayectorias o percepcion para procesar datos de conduccion grabados.
- Verificacion de integridad de pesos: los checksums SHA-256 documentados por version permiten auditar la procedencia y consistencia de los pesos en pipelines de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 2,7 GB y los pesos son FP16, por lo que la huella en memoria es del orden de gigabytes, no de decenas de gigabytes.
- GPU recomendadas: hardware Apple Silicon con soporte MLX (el repositorio esta orientado a MLX, no a CUDA).
- Cabe en consumer GPU: si, en el sentido de que esta pensado para Apple Silicon de consumo; no se documenta soporte para GPUs NVIDIA.
- Opciones de despliegue: MLX (version minima 0.32.5) con Python 3.14; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| openpilot Driving MLX (este) | 30.003.334 | no aplica | MIT | Hugging Face, MLX |
| Modelo original openpilot (ONNX) | no disponible | no aplica | MIT (segun openpilot) | GitHub comma.ai |
| Otros ports de openpilot | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse con benchmarks de texto (MMLU, HumanEval, GSM8K) ni usarse para generacion de texto, codigo o conversacion.
- La informacion disponible no documenta sesgos, tasas de alucinacion ni limitaciones de contexto o idioma, porque no aplican al tipo de modelo.
- El repositorio omite los ficheros ONNX originales; quien necesite el formato ONNX debe acudir al repositorio de comma.ai.
- Requiere MLX 0.32.5 o superior y Python 3.14; versiones anteriores pueden no funcionar.
- La licencia MIT permite uso comercial, pero el modelo original de openpilot tiene sus propias condiciones que conviene revisar en el repositorio de comma.ai antes de un uso en produccion.
- El modelo esta pensado para investigacion y experimentacion; no se documenta su validacion para conduccion real ni su idoneidad para produccion en vehiculos.
- Solo se documentan pesos FP16; no se ofrecen variantes cuantizadas de menor precision.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-driving-MLX
- Repositorio openpilot (comma.ai): https://github.com/commaai/openpilot
- Commit v0.11.2: https://github.com/commaai/openpilot/commit/6939d172e85e3b91f16d90cc8de72e8f938cc196
- Commit v0.11.0: https://github.com/commaai/openpilot/commit/3469d9aadbc16eb854bad3d851bd580d2b8f132e
- Commit v0.10.3: https://github.com/commaai/openpilot/commit/dfd7a8c8d74b822a15738a2afedc8159990cd042
- Commit v0.10.1: https://github.com/commaai/openpilot/commit/ef9683ee7945986bc90260e07865247b84e19ca7
- Commit v0.10.0 Tici: https://github.com/commaai/openpilot/commit/551d088497144425feb14299c6d725b63f1b942e
- Commit v0.10.0: https://github.com/commaai/openpilot/commit/c085b8af19438956c15592828bd082803f43dfaf
- Commit v0.9.8: https://github.com/commaai/openpilot/commit/fb7b9c0f9420d228f03362970ebcfb7237095cf3
- Commit v0.9.7: https://github.com/commaai/openpilot/commit/50dd024081496cc5f036a99c8f62d2887112dbb7
- Modelo ONNX driving_supercombo (v0.11.2): https://github.com/commaai/openpilot/blob/6939d172e85e3b91f16d90cc8de72e8f938cc196/openpilot/selfdrive/modeld/models/driving_supercombo.onnx
- MLX: https://github.com/ml-explore/mlx

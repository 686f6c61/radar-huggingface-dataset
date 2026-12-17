# Xylolabs/openpilot-Chestnut-MLX

## Resumen

openpilot-Chestnut-MLX es un port a MLX del modelo de conduccion Mountain Dew de comma.ai, utilizado en openpilot v0.11.2 para el dispositivo Chestnut. No es un modelo de lenguaje: se trata de un modelo de vision y prediccion de trayectoria pensado para asistencia a la conduccion, que procesa secuencias de fotogramas de camara y produce salidas de control y prediccion de movimiento. Lo publica el usuario Xylolabs como port comunitario, no como lanzamiento oficial de comma.ai.

El repositorio incluye los pesos FP16 liberados, el codigo de inferencia y archivos de paridad, y omite los ficheros ONNX originales. Con 395.302.078 parametros y un tamano de repo de 1,2 GB, el modelo esta disenado para ejecutarse en menos de 8 GB de RAM tanto en Apple Silicon como en CPU Linux, lo que facilita su uso en equipos sin GPU dedicada.

Su relevancia radica en que permite ejecutar el modelo de conduccion de openpilot fuera del stack ONNX Runtime habitual, con una paridad numerica verificada frente a la referencia FP32 de comma.ai: error absoluto maximo de 4,96e-4 en 48 fotogramas y colas recurrentes identicas bit a bit. La licencia declarada es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de conduccion con estado recurrente; detalles de capas no publicados) |
| Parametros totales | 395.302.078 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa ventanas de 48 fotogramas en las pruebas de paridad) |
| Tipos de cuantizacion | FP16 (pesos liberados); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); el original de comma.ai se distribuye tambien en ONNX, omitido en este repo |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo: se describe como el modelo de conduccion Mountain Dew de comma.ai para Chestnut en openpilot v0.11.2, con pesos FP16 y codigo de inferencia en MLX. La referencia a "colas recurrentes" en las pruebas de paridad indica que el modelo mantiene estado recurrente entre fotogramas, pero no se especifican el tipo de capas, el mecanismo de atencion ni la composicion del dataset de entrenamiento.

Tampoco se documentan el numero de tokens o fotogramas de entrenamiento, el proceso de ajuste (RLHF, DPO u otros) ni innovaciones tecnicas concretas mas alla del propio port a MLX. El repositorio incluye archivos de paridad de 48 fotogramas (4 semillas x 12 fotogramas) que permiten verificar la equivalencia numerica con la referencia ONNX Runtime FP32 de comma.ai, con un error absoluto maximo de 4,96e-4 en todas las salidas.

## Capacidades

- Prediccion de trayectoria y salidas de control para asistencia a la conduccion, a partir de secuencias de fotogramas de camara.
- Procesamiento de video con estado recurrente entre fotogramas (colas recurrentes verificadas bit a bit frente a la referencia).
- Inferencia en MLX sobre Apple Silicon y CPU Linux con menos de 8 GB de RAM.
- Verificacion de paridad numerica mediante el script `parity.py` incluido.
- No dispone de generacion de texto, razonamiento linguistico, codigo, matematicas, tool calling, soporte de agentes ni capacidades multilingues: es un modelo de vision para conduccion, no un LLM.

## Casos de uso

- Validacion de ports y reimplementaciones: el script `parity.py` y los archivos de paridad de 48 fotogramas permiten comprobar que una reimplementacion reproduce las salidas de la referencia ONNX Runtime FP32 con error maximo de 4,96e-4, util en pipelines de CI para detectar regresiones numericas.
- Investigacion en conduccion autonoma sobre Apple Silicon: ejecutar el modelo de openpilot en un Mac con MLX sin necesidad de GPU NVIDIA ni del stack ONNX Runtime, con menos de 8 GB de RAM.
- Prototipado en CPU Linux: el modelo cabe en menos de 8 GB de RAM en CPU, lo que permite experimentar con las salidas del modelo en entornos sin acelerador dedicado.
- Analisis offline de grabaciones de camara: procesar secuencias de fotogramas almacenadas para estudiar las predicciones de trayectoria del modelo en escenarios concretos.
- Docencia y formacion: usar un modelo de conduccion real de openpilot con pesos abiertos y licencia MIT como ejemplo practico de inferencia de vision con estado recurrente.
- Comparacion de backends de inferencia: medir diferencias numericas y de rendimiento entre MLX y ONNX Runtime sobre el mismo modelo compilado, dado que la release Chestnut y la prebuilt Mountain Dew son el mismo modelo compilado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la paridad numerica frente a la referencia ONNX Runtime FP32 de comma.ai: error absoluto maximo de 4,96e-4 en 48 fotogramas (4 semillas x 12 fotogramas) y colas recurrentes identicas bit a bit. El repositorio remite a `BENCHMARKS.md` para la tabla completa de paridad por salida, pero su contenido no esta incluido en la informacion proporcionada.

## Requisitos de hardware

- RAM: menos de 8 GB en Apple Silicon o CPU Linux, segun la model card.
- Pesos: `model.safetensors` de 789.684.452 bytes en FP16; el repo completo ocupa 1,2 GB.
- GPU recomendadas: no se especifican; el modelo esta pensado para MLX en Apple Silicon y para CPU Linux.
- Cabe en hardware de consumo: si, en cualquier Mac con Apple Silicon y en equipos Linux con menos de 8 GB de RAM disponible.
- Despliegue: libreria MLX (requiere `mlx >= 0.32.5` y Python 3.14); scripts `example.py` y `parity.py` incluidos. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openpilot-Chestnut-MLX (este) | 395.302.078 | no disponible | Paridad con referencia FP32: error max. 4,96e-4 en 48 fotogramas | MIT | Hugging Face, formato MLX safetensors |
| commaai/openpilot_driving_models (original) | no disponible en la informacion | no disponible | Referencia ONNX Runtime FP32 | MIT declarada solo en el front matter de la model card en la revision citada | Hugging Face, incluye ONNX |
| openpilot v0.11.1 (egpu-v0-11-1) | no disponible | no disponible | Incluye referencia de paridad de 48 fotogramas | MIT | Incluido en este mismo repositorio |

No se dispone de datos de otros modelos comparables de conduccion en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de conduccion, no un modelo de lenguaje: no sirve para generacion de texto, codigo, razonamiento ni tareas linguisticas.
- La model card no documenta sesgos, tasas de alucinacion ni limitaciones de dominio; al tratarse de un modelo de control para conduccion, sus errores tienen implicaciones de seguridad y no debe usarse como unica fuente de decision en vehiculos reales.
- La licencia MIT se declara en el front matter de la model card de `commaai/openpilot_driving_models` en la revision citada, pero esa revision no incluye fichero `LICENSE` ni `NOTICE`; el `LICENSE` incluido reproduce el aviso MIT y el copyright de `commaai/openpilot` v0.11.2. Conviene revisar la situacion legal antes de uso comercial.
- Requiere `mlx >= 0.32.5` y Python 3.14, versiones muy recientes que pueden no estar disponibles en todos los entornos.
- El repositorio omite los ficheros ONNX del modelo original; quien necesite esa ruta debe acudir al repositorio de comma.ai.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y procede de un autor comunitario (Xylolabs), no de comma.ai; no hay garantia de mantenimiento.
- No se documentan idiomas ni contexto: cualquier expectativa de uso conversacional o multilingue queda fuera del alcance del modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/openpilot-Chestnut-MLX
- Modelo original de comma.ai: https://huggingface.co/commaai/openpilot_driving_models
- Revision citada del modelo original: https://huggingface.co/commaai/openpilot_driving_models/tree/ea306f534159ac9a3caab0ac3bd4a5f82f9cd805
- Model card original: https://huggingface.co/commaai/openpilot_driving_models/raw/ea306f534159ac9a3caab0ac3bd4a5f82f9cd805/README.md
- Commit de openpilot (Mountain Dew): https://github.com/commaai/openpilot/commit/6f4c0faf1f85132734e94aa39c67143f823b9324
- Commit de openpilot (v0.11.2 prebuilt): https://github.com/commaai/openpilot/commit/3273b97113edfb8272ee34390f562d0a71900d9d
- Commit de openpilot (v0.11.1): https://github.com/commaai/openpilot/commit/52e182611d3f150ec620a7b9d08ddcb4322ab17b
- Commit de openpilot (v0.11.1 source tag): https://github.com/commaai/openpilot/commit/4df40d2c1946a57242230186edd073c4073060a6
- Commit de openpilot (release Chestnut): https://github.com/commaai/openpilot/commit/68400059d4389d12137fb25bb63126fe3f52fac3
- Aviso de licencia de openpilot: https://github.com/commaai/openpilot/blob/6939d172e85e3b91f16d90cc8de72e8f938cc196/LICENSE
- Repositorio tensix-bfp-gptq (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/openpilot-Chestnut-MLX

## Resumen

openpilot-Chestnut-MLX es una coleccion de conversiones a MLX en FP16 de los 19 checkpoints oficiales de modelos de conduccion autonomia "big driving" (codename Chestnut) del proyecto openpilot de Comma.ai, desde la version v0.11.1 hasta Impala (commit 0468a55e, 2026-12-17). El repositorio lo publica Xylolabs y su raiz contiene el checkpoint mas reciente (Impala), mientras que los 18 anteriores se distribuyen en subcarpetas con nombre propio.

El modelo no es un LLM generativo, sino un modelo de conduccion que procesa 48 fotogramas de entrada y produce salidas de trayectoria y comportamiento. Tiene 380.752.935 parametros (aproximadamente 381 millones) en pesos completos, con archivos safetensors de unos 761-765 MB por checkpoint. Su relevancia actual es que permite ejecutar los modelos oficiales de openpilot en Apple Silicon o en CPU Linux mediante MLX, sin necesidad de GPU NVIDIA.

La licencia es MIT y el runtime esta escrito en Python 3.12 con MLX >= 0.32.5, consumiendo menos de 8 GB de RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo de conduccion de openpilot; no se describe la arquitectura interna) |
| Parametros totales | 380.752.935 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el modelo procesa ventanas de 48 fotogramas segun las metricas de paridad |
| Tipos de cuantizacion | FP16 (MLX); no se indican otras cuantizaciones |
| Idiomas soportados | No aplica (modelo de conduccion, no linguistico) |
| Licencia | MIT |
| Formato de pesos | MLX con safetensors (model.safetensors); 16,1 GB de tamano total del repo por incluir 19 checkpoints |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base `commaai/openpilot_driving_models` mas alla de identificarlo como modelo de conduccion "big driving" (Chestnut). Lo que si se documenta es el proceso de portado: Xylolabs ha convertido los 19 checkpoints oficiales a MLX en FP16, verificando la fidelidad numerica frente a las salidas originales mediante metricas de paridad sobre 48 fotogramas.

Los resultados de paridad reportados son muy altos: el coeficiente de correlacion Pearson minimo (Min PCC a 48 fotogramas) oscila entre 0,999999999 y 1,000000000, con un error absoluto maximo de entre 0,000641 y 0,000877 segun el checkpoint. Esto indica que la conversión a MLX preserva practicamente la salida del modelo original. No se dispone de informacion sobre datos de entrenamiento, tokens, composicion del dataset ni tecnicas de RLHF/DPO, ya que el modelo no es linguistico.

## Capacidades

- Modelo de conduccion autonomia: inferencia sobre secuencias de 48 fotogramas para generar predicciones de trayectoria y comportamiento del vehiculo.
- Compatible con el ecosistema openpilot de Comma.ai, incluida la variante "Behavior Conditioning" que incorpora condicionamiento de comportamiento.
- Ejecucion en Apple Silicon (Metal via MLX) y en CPU Linux (instalando `mlx[cpu]`).
- Consumo inferior a 8 GB de RAM durante la inferencia.
- 19 checkpoints disponibles (v0.11.1 hasta Impala, 2026-12-17), seleccionables por subcarpeta.
- No dispone de capacidades de generacion de texto, codigo, matematicas, vision general, tool calling, agentes ni multilingues, al no ser un LLM.

## Casos de uso

- Prototipado en Mac: desarrolladores que quieran evaluar los checkpoints de openpilot en un portatil Apple Silicon sin GPU NVIDIA, usando MLX y el script `example.py` incluido.
- Validacion de paridad numerica: el script `parity.py` permite verificar que la salida del modelo en MLX coincide con la del modelo original en 48 fotogramas, util en pipelines de integracion.
- Investigacion academica en conduccion autonomia: acceso reproducible a 19 versiones historicas del modelo para estudiar la evolucion del comportamiento entre releases.
- Comparacion entre checkpoints: la tabla de 19 checkpoints con metricas de paridad permite elegir la version adecuada segun fecha o codename (Impala, Warthog, Springbock, Fairy Tale, Behavior Conditioning).
- Despliegue en entornos Linux sin GPU: gracias al soporte `mlx[cpu]` y al consumo inferior a 8 GB de RAM, se puede ejecutar en servidores CPU para pruebas offline.
- Integracion en herramientas de agentes de codigo: la model card incluye un prompt de "Quickstart with agents" para que un agente ejecute el flujo automaticamente.
- Benchmarking de eficiencia MLX frente a otros runtimes: util para evaluar el rendimiento de MLX en modelos de vision y control no generativos.

## Benchmarks y rendimiento

Unicamente se reportan metricas de paridad numerica frente a los checkpoints originales, no benchmarks de conduccion (como latencia de control, desviacion de carril o distancia de seguridad).

| Checkpoint | Fecha | Bytes de pesos | Min PCC (48f) | Error absoluto maximo |
|---|---|---:|---:|---:|
| Impala (0468a55e, por defecto) | 2026-12-17 | 761.418.796 | 0,999999999 | 0,000641 |
| Impala v2 (3b61cf0d) | 2026-12-15 | 763.916.024 | 1,000000000 | 0,000732 |
| Behavior Conditioning | 2026-12-09 | 764.967.208 | 0,999999999 | 0,000877 |
| Warthog | 2026-12-09 | 763.916.024 | 1,000000000 | 0,000732 |
| Springbock | 2026-12-09 | 763.916.024 | 1,000000000 | 0,000732 |
| Fairy Tale | 2026-11-21 | 763.916.024 | 1,000000000 | 0,000732 |

No se han publicado resultados de benchmarks de conduccion en la informacion disponible.

## Requisitos de hardware

- RAM estimada: menos de 8 GB para inferencia, segun la model card (requisito explicito).
- Almacenamiento: 16,1 GB para el repositorio completo (19 checkpoints); un solo checkpoint en FP16 ronda los 761-765 MB.
- Plataformas soportadas: Apple Silicon (Metal) y CPU Linux. No requiere GPU NVIDIA.
- Software: Python 3.12+ y `mlx >= 0.32.5`; en Linux es necesario `pip install "mlx[cpu]"`.
- Dependencias Python: instaladas via `requirements.txt` del repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openpilot-Chestnut-MLX (Xylolabs) | 380,75 M | 48 fotogramas | Paridad Min PCC 0,999999999-1,0 | MIT | Hugging Face, runtime MLX |
| commaai/openpilot_driving_models (original) | No especificado en la ficha | No disponible | Referencia de paridad | No disponible en la ficha | Hugging Face, runtime original de openpilot |
| commaai/openpilot (repo de codigo) | No disponible | No disponible | No disponible | No disponible en la ficha | GitHub, ecosistema openpilot |

No se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un LLM: no genera texto, no responde a prompts linguisticos y no ofrece capacidades de razonamiento o agentes conversacionales.
- Modelo de conduccion con fines probablemente experimentales; la model card no documenta evaluaciones de seguridad viaria ni autorizacion de uso en vehiculos reales.
- Las metricas publicadas solo miden paridad numerica frente al checkpoint original, no calidad de conduccion ni robustez ante condiciones adversas.
- El repositorio pesa 16,1 GB; la descarga debe filtrarse con `--include` para obtener solo lo necesario.
- Dependencia de `mlx >= 0.32.5` y Python 3.12+; no funciona en versiones anteriores.
- No se documentan sesgos, idiomas ni riesgos de alucinacion, al no ser un modelo generativo linguistico.
- El checkpoint por defecto cambio el 2026-12-20 a Impala (0468a55e), por lo que el comportamiento puede variar respecto a versiones anteriores.
- La licencia MIT permite uso comercial, pero los checkpoints upstream pertenecen a Comma.ai (Copyright 2018) y se recomienda revisar los terminos del proyecto openpilot original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-Chestnut-MLX
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/openpilot-chestnut-mlx/
- Repositorio MLX: https://github.com/ml-explore/mlx
- Modelo base upstream: https://huggingface.co/commaai/openpilot_driving_models
- Repositorio openpilot: https://github.com/commaai/openpilot
- Logo/marca Xylolabs: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg

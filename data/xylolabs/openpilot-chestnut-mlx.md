# Xylolabs/openpilot-Chestnut-MLX

## Resumen
Xylolabs/openpilot-Chestnut-MLX es un port a FP16 para el framework MLX de los checkpoints de conduccion autonoma "big driving" (nombre en clave Chestnut) de commaai/openpilot. Lo publica Xylolabs (Jiyong Youn / Xylolabs Inc.) y toma como base el repositorio official commaai/openpilot_driving_models. No es un modelo de lenguaje generativo: es una red de politica de conduccion que consume secuencias de camaras y telemetria del vehiculo para predecir comportamiento de conduccion en openpilot.

El repositorio empaqueta 19 checkpoints oficiales de commaai desde la version v0.11.1 hasta Impala (commit 0468a55e, 17 de diciembre de 2026). El checkpoint por defecto en la raiz es Impala. Cada checkpoint ronda los 761-765 MB en pesos FP16, con 380.752.935 parametros totales segun los metadatos del Hub. El repo completo ocupa 16,1 GB.

Su relevancia es de infraestructura: permite ejecutar los modelos oficiales de commaai fuera de su stack habitual, en Apple Silicon (MLX) o CPU Linux, con requisitos de menos de 8 GB de RAM y errores de paridad muy bajos frente a las salidas de referencia (max abs error entre 0,0006 y 0,0009; min PCC de 0,999999999-1,000000000 en ventanas de 48 frames).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de politica de conduccion de openpilot; no es LLM) |
| Parametros totales | 380.752.935 |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (secuencia de inferencia evaluada en ventanas de 48 frames) |
| Tipos de cuantizacion | FP16 (safetensors); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo de conduccion, sin salida de texto) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |
| Tamano por checkpoint | ~761-765 MB en pesos FP16 |
| Numero de checkpoints | 19 (v0.11.1 a Impala, 0468a55e) |
| Libreria | MLX (>= 0.32.5), Python 3.12+ |
| Modelo base | commaai/openpilot_driving_models |

## Arquitectura y entrenamiento
La model card no detalla la arquitectura interna de los checkpoints Chestnut; indica que son ports FP16 de los modelos oficiales de commaai/openpilot_driving_models para ejecutarse con MLX. Los datos de entrenamiento, la composicion del dataset y el uso de tecnicas como RLHF/DPO no estan documentados en la informacion disponible: este es un artefacto de reempaquetado, no un modelo entrenado desde cero por Xylolabs.

La innovacion tecnica del repositorio es la fidelidad numerica del port: se reportan metricas de paridad frente a la implementacion de referencia en ventanas de 48 frames, con un error absoluto maximo inferior a 0,001 y una correlacion (PCC) practicamente unitaria. Se incluyen scripts `example.py` y `parity.py` para ejecutar la inferencia y verificar la paridad. El repo raiz contiene Impala (0468a55e) y cada uno de los 18 checkpoints anteriores se distribuye en una subcarpeta con nombre propio (impala-v2-3b61cf0d, behavior-conditioning, warthog, springbock, fairy-tale, etc.).

## Capacidades
- Inferencia de politica de conduccion autonoma: reproduce las salidas de los checkpoints oficiales de openpilot (big driving, Chestnut).
- Portabilidad a Apple Silicon via MLX y a CPU Linux (requiere menos de 8 GB de RAM).
- Verificacion de paridad numerica frente a la referencia (script `parity.py`, ventanas de 48 frames).
- Acceso a 19 versiones historicas de checkpoints oficiales, seleccionables por subcarpeta.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general ni tool calling: es un modelo especializado de conduccion, no un LLM.
- No se documentan capacidades multilingues ni modos de pensamiento.

## Casos de uso
- Simulacion y reproduccion de policies de openpilot en macOS/Apple Silicon: permite ejecutar los checkpoints oficiales de commaai sin depender de GPUs NVIDIA, usando MLX como backend y comparando salidas con `parity.py`.
- Investigacion academica sobre conduccion autonoma: facilita cargar cualquiera de los 19 checkpoints historicos (desde v0.11.1 hasta Impala) para estudiar la evolucion de la politica sin infraestructura de commaai.
- Evaluacion de regresiones entre versiones: la tabla de checkpoints con metricas de paridad (min PCC y max abs error) permite auditar cambios entre releases (Impala, Warthog, Springbock, Fairy Tale, etc.).
- Integracion en pipelines de pruebas offline: el modelo ocupa menos de 8 GB de RAM y puede ejecutarse en CPU Linux, lo que lo hace adecuado para jobs de CI que verifiquen consistencia numerica entre versiones.
- Prototipado de sistemas ADAS ligeros: como base de referencia para proyectos que necesitan un modelo de conduccion ya entrenado y con licencia MIT, sin entrenar desde cero.
- Auditoria de licencias y trazabilidad: al estar empaquetado como safetensors con licencia MIT y creditos explicitos a comma.ai, facilita su uso en entornos que exigen licencias permisivas.
- Comparacion con modelos de conduccion alternativos: el pipeline de paridad sirve como banco de pruebas para medir desviaciones al evaluar otros ports o implementaciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K, etc.) porque el modelo no es un LLM. La model card si publica metricas de paridad numerica frente a la implementacion de referencia:

| Checkpoint | Fecha | Tamano pesos (bytes) | Min PCC (48f) | Max abs error |
|---|---|---:|---:|---:|
| Impala (0468a55e, por defecto) | 2026-12-17 | 761.418.796 | 0,999999999 | 0,000641 |
| Impala v2 (3b61cf0d) | 2026-12-15 | 763.916.024 | 1,000000000 | 0,000732 |
| Behavior Conditioning | 2026-12-09 | 764.967.208 | 0,999999999 | 0,000877 |
| Warthog | 2026-12-09 | 763.916.024 | 1,000000000 | 0,000732 |
| Springbock | 2026-12-09 | 763.916.024 | 1,000000000 | 0,000732 |
| Fairy Tale | 2026-11-21 | 763.916.024 | 1,000000000 | 0,000732 |

El indice completo de los 19 checkpoints y las metricas de paridad a 48 frames estan en BENCHMARKS.md del repositorio.

## Requisitos de hardware
- RAM estimada: menos de 8 GB para inferencia, segun la model card; los pesos FP16 de cada checkpoint rondan 761-765 MB.
- GPU recomendadas: no se especifican; el port esta pensado para Apple Silicon (MLX) y CPU Linux.
- Compatibilidad con GPU consumer: si, en Apple Silicon; no se documenta soporte CUDA.
- Opciones de despliegue: MLX (>= 0.32.5) y CPU Linux; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de conduccion).
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Espacio en disco: 16,1 GB para el repositorio completo con los 19 checkpoints; ~762 MB si solo se descarga el checkpoint raiz (Impala).

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Backend | Paridad/benchmarks |
|---|---|---|---|---|---|
| Xylolabs/openpilot-Chestnut-MLX | 380,75 M | safetensors (MLX, FP16) | MIT | MLX, CPU | Min PCC >= 0,999999999; max abs error <= 0,000877 |
| commaai/openpilot_driving_models (oficial) | no disponible en la informacion | no disponible | MIT (segun repo openpilot) | PyTorch (stack openpilot) | Referencia de paridad |
| commaai/openpilot (repo con checkpoints) | no disponible | no disponible | MIT | PyTorch | no disponible |
| Otros ports MLX de openpilot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada otros modelos comparables de conduccion autonoma con port oficial a MLX.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, codigo ni razonamiento; cualquier uso fuera de conduccion autonoma o inferencia de politica de openpilot no esta soportado.
- La arquitectura interna, el dataset de entrenamiento y los sesgos del modelo no estan documentados en este repositorio; dependen del upstream commaai/openpilot_driving_models.
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de comportamiento incorrecto de conduccion si se usa fuera de las condiciones de entrenamiento; este port esta orientado a investigacion y pruebas, no a conduccion real sin validacion.
- La licencia MIT cubre el empaquetado MLX de Xylolabs; el uso de los checkpoints upstream queda sujeto a los terminos de comma.ai (MIT en los repositorios citados, pero conviene verificar la licencia de los pesos originales antes de uso comercial).
- Solo se documentan pesos FP16; no hay cuantizaciones de menor precision publicadas.
- No se documentan idiomas ni capacidades multilingues.
- No hay datos publicados de latencia, throughput ni requisitos de GPU CUDA.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion por parte de la comunidad.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/openpilot-Chestnut-MLX
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/openpilot-chestnut-mlx/
- MLX (ml-explore): https://github.com/ml-explore/mlx
- Upstream checkpoints (commaai): https://huggingface.co/commaai/openpilot_driving_models
- Upstream repo (commaai/openpilot): https://github.com/commaai/openpilot
- Repositorio Xylolabs (assets referenciados): https://github.com/XylolabsInc/tensix-bfp-gptq

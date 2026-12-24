# Xylolabs/openpilot-driving-MLX

## Resumen
openpilot Driving MLX es un port a MLX de los modelos de conduccion de commaai/openpilot, empaquetado por Xylolabs. El checkpoint principal, denominado Scarab (commit 64dce15d25, rama master / 1.0.1), se encuentra en la raiz del repositorio junto a 28 checkpoints ONNX anteriores distribuidos en subcarpetas, sumando 29 modelos en total.

No es un modelo de lenguaje generativo: se trata de una red neuronal de conduccion autonoma que consume 48 fotogramas de entrada y produce salidas de prediccion (trayectoria, deseo, estado recurrente) con cabeceras multiples. Su relevancia actual radica en que permite ejecutar los modelos de openpilot en Apple Silicon y en CPU Linux sin depender de ONNX Runtime, con requisitos de memoria inferiores a 8 GB de RAM y una fidelidad numerica verificada frente a la referencia FP32 de comma.ai.

El repositorio ocupa 3,2 GB y los pesos principales en `model.safetensors` son FP16 con 68.639.877 bytes. La licencia es MIT tanto en los pesos y arquitectura originales de comma.ai como en el port y empaquetado de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conduccion de openpilot (arquitectura upstream de comma.ai); no disponible el detalle de capas en la informacion proporcionada |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada de 48 fotogramas de imagen y estado recurrente) |
| Tipos de cuantizacion | FP16 (pesos principales); no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (port MLX); checkpoints upstream en ONNX |
| Libreria | mlx |
| Tamano del checkpoint principal | 68.639.877 bytes (FP16) |
| Tamano del repositorio | 3,2 GB (29 modelos) |
| Requisitos de entorno | mlx >= 0.32.5, Python 3.14 |

## Arquitectura y entrenamiento
El modelo corresponde a los modelos de conduccion de openpilot (comma.ai), portados a MLX. La arquitectura exacta no se detalla en la informacion proporcionada, pero el checkpoint mantiene estado recurrente entre fotogramas: el autor verifica que las colas recurrentes `next_state_img_q`, `next_state_desire_q` y `next_state_feat_q` son identicas bit a bit respecto a la referencia ONNX Runtime FP32 de comma.ai. La entrada se procesa en ventanas de 48 fotogramas con multiples cabeceras de salida.

No se dispone de datos sobre el dataset de entrenamiento, numero de tokens o imagenes, composicion del conjunto de datos ni uso de tecnicas de RLHF o DPO. Tampoco se documentan innovaciones de entrenamiento; la contribucion tecnica del repositorio es la conversion de pesos a MLX y el empaquetado con scripts de paridad (`example.py`, `parity.py`) para validar la fidelidad numerica. La paridad reportada frente a la referencia FP32 es de error absoluto maximo 2.44e-04 en todas las cabeceras a lo largo de 48 fotogramas (4 semillas x 12 fotogramas).

## Capacidades
- Prediccion de conduccion a partir de secuencias de 48 fotogramas de imagen, con cabeceras multiples de salida.
- Mantenimiento de estado recurrente entre fotogramas (colas de estado de imagen, deseo y caracteristicas).
- Portabilidad a MLX: ejecucion en Apple Silicon y en CPU Linux.
- Ejecucion con menos de 8 GB de RAM.
- Verificacion de paridad numerica frente al modelo ONNX Runtime FP32 de referencia.
- Acceso a 29 versiones de checkpoints (Scarab, Crumbly Cheddar, Cheddar, v0.11.2, Rebellious Hope, CD210 y anteriores) con referencias de paridad de 48 fotogramas por carpeta.
- No dispone de generacion de texto, tool calling, capacidades de agente ni soporte multilingue documentado.

## Casos de uso
- Validacion de paridad en desarrollo: ejecutar `parity.py` para confirmar que el port MLX reproduce las salidas del modelo ONNX Runtime FP32 de comma.ai con error maximo 2.44e-04, util en pipelines de integracion continua antes de desplegar cambios en un fork de openpilot.
- Investigacion en conduccion autonoma en Apple Silicon: ejecutar los checkpoints de openpilot en un Mac sin GPU NVIDIA, con menos de 8 GB de RAM, para experimentar con entradas y analizar las salidas de las cabeceras.
- Comparativa entre versiones de openpilot: el indice de 29 modelos (Scarab, Crumbly Cheddar, Cheddar, v0.11.2, Rebellious Hope, CD210 y anteriores) permite evaluar el comportamiento de distintas releases sobre las mismas 48 secuencias de referencia.
- Portabilidad en CPU Linux: desplegar inferencia de los modelos de conduccion en entornos Linux sin aceleracion dedicada, usando MLX como backend alternativo a ONNX Runtime.
- Reproduccion de experimentos: los scripts `example.py` y `parity.py` junto a las referencias de paridad por carpeta permiten reproducir resultados de forma determinista (4 semillas x 12 fotogramas).
- Prototipado de sistemas de asistencia a la conduccion: integrar las predicciones del modelo en prototipos de simulacion o analisis offline de trayectorias y estados de deseo.
- Evaluacion de fidelidad de conversiones: servir como caso de prueba para validar herramientas de conversion ONNX a MLX comparando colas recurrentes bit a bit.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible de tipo MMLU, HumanEval o GSM8K, ya que no es un modelo de lenguaje. La unica metrica reportada es la paridad numerica frente a la referencia ONNX Runtime FP32 de comma.ai:

| Metrica | Valor |
|---|---|
| Error absoluto maximo (todas las cabeceras) | 2.44e-04 |
| Colas recurrentes (`next_state_img_q`, `next_state_desire_q`, `next_state_feat_q`) | identicas bit a bit |
| Ventana de evaluacion | 48 fotogramas (4 semillas x 12 fotogramas) |
| Memoria de ejecucion | menos de 8 GB de RAM |

## Requisitos de hardware
- RAM: menos de 8 GB para ejecutar el checkpoint principal, segun el autor.
- GPU: no se especifican GPU concretas; el port esta orientado a Apple Silicon mediante MLX y a CPU Linux.
- Cabe en equipos consumer: si, en Mac con Apple Silicon y en Linux CPU; no se documenta compatibilidad con GPU NVIDIA.
- Opciones de despliegue: MLX (libreria `mlx`, version >= 0.32.5) con Python 3.14; scripts `example.py` y `parity.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Licencia | Notas |
|---|---|---|---|---|
| openpilot Driving MLX (Scarab) | Modelo de conduccion de openpilot | safetensors (MLX) | MIT | 29 versiones empaquetadas, paridad verificada con ONNX FP32 |
| openpilot ONNX (upstream comma.ai) | Modelo de conduccion de openpilot | ONNX | MIT | Referencia FP32 original; requiere ONNX Runtime |
| Versiones anteriores del propio repositorio (Crumbly Cheddar, Cheddar, v0.11.2, Rebellious Hope, CD210) | Modelos de conduccion de openpilot | safetensors (MLX) | MIT | Incluidas en subcarpetas con referencias de paridad |
| Otros modelos de conduccion autonoma | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias
- No es un modelo de proposito general: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues documentadas.
- Uso en conduccion real: el propio upstream de openpilot es un sistema de asistencia; este port es una conversion de inferencia y no debe considerarse validado para control vehicular en produccion sin las salvaguardas del sistema original.
- Fidelidad numerica: la paridad se ha medido sobre 48 fotogramas; no hay garantia documentada fuera de esa ventana ni en otras precisiones.
- Dependencias estrictas: requiere `mlx >= 0.32.5` y Python 3.14, lo que puede limitar entornos de despliegue.
- Parametros y arquitectura no verificados: el recuento de parametros no esta disponible y no debe inferirse del tamano del repositorio (3,2 GB incluye 29 modelos).
- Sin datos de sesgo, alucinacion o evaluacion fuera de la paridad numerica; no se han publicado metricas de comportamiento en escenarios de conduccion.
- Licencia MIT: permisiva para uso comercial, pero el copyright incluye tanto a Comma.ai, Inc. (2018) como a Jiyong Youn (hletrd) y Xylolabs Inc. (2026); conviene conservar ambos avisos.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema de uso muy reducido, sin soporte comunitario documentado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/openpilot-driving-MLX
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-driving-mlx/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio commaai/openpilot: https://github.com/commaai/openpilot
- Commit de Scarab: https://github.com/commaai/openpilot/commit/64dce15d2592b306701995c1ab32ed09e2802be0
- Commit de la release master asociada: https://github.com/commaai/openpilot/commit/1b90e806774cb4e1e00b6621da6e5e890a5c3748
- Commit de Crumbly Cheddar: https://github.com/commaai/openpilot/commit/c162fdcc02927c17610716ef47fbd57fc9db0e10
- Commit de v1.0: https://github.com/commaai/openpilot/commit/8773a6b3f74d44d8f29e69745d14b211a847b9cc
- Commit de Cheddar: https://github.com/commaai/openpilot/commit/b3ab22efe1be5d6c0ad46503f0985b26f8b7a36f
- Commit de v0.11.2 (modelo): https://github.com/commaai/openpilot/commit/64f9b47b6ea7b622967acd7042148e7a92f0ccc4
- Commit de v0.11.2 (release): https://github.com/commaai/openpilot/commit/6939d172e85e3b91f16d90cc8de72e8f938cc196
- Commit de Rebellious Hope: https://github.com/commaai/openpilot/commit/93f5aa469a72b7621aef7da7901c100e0113e4d9
- Commit de CD210: https://github.com/commaai/openpilot/commit/5b6436a90cf6902b8aaa71c2b6f3d7164d8ae391
- Commit de v0.11.0: https://github.com/commaai/openpilot/commit/3469d9aadbc16eb854bad3d851bd580d2b8f132e
- Repositorio de assets y referencia tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks del repositorio: BENCHMARKS.md (incluido en el repositorio de Hugging Face)

# Xylolabs/openpilot-driving-MLX

## Resumen

openpilot-driving-MLX es un port a MLX de los modelos de conduccion de comma.ai/openpilot, empaquetado por Xylolabs. El repositorio contiene 29 checkpoints: el modelo Scarab en la raiz (correspondiente a openpilot master / 1.0.1, commit 64dce15d25) y 28 checkpoints ONNX anteriores organizados en subcarpetas (Crumbly Cheddar, Cheddar, v0.11.2, Rebellious Hope, CD210 y versiones previas).

No se trata de un modelo de lenguaje generativo sino de una red neuronal de conduccion que produce salidas de control y percepcion para el sistema de asistencia a la conduccion openpilot: predicciones de trayectoria, estado recurrente, imagenes de salida y varios heads de prediccion. El objetivo del port es permitir la ejecucion de estos modelos en Apple Silicon (y CPU Linux) mediante MLX, sin necesidad de ONNX Runtime, con una paridad numerica verificada frente a la referencia FP32 de comma.ai.

Es relevante por su licencia MIT, su baja huella (el checkpoint principal ocupa 68,6 MB en FP16 y el repo completo 3,2 GB) y por incluir scripts de ejemplo y de comprobacion de paridad, lo que facilita la investigacion y experimentacion sobre los modelos de openpilot en plataformas locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de conduccion de comma.ai/openpilot (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo con estado recurrente; ventana temporal de 48 frames en las pruebas de paridad) |
| Tipos de cuantizacion | FP16 en el checkpoint principal; el repo empaqueta 28 checkpoints ONNX previos sin cuantizacion documentada |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); checkpoints ONNX en subcarpetas |
| Tamano del checkpoint principal | 68.639.877 bytes (FP16) |
| Tamano del repositorio | 3,2 GB |
| Libreria | mlx (requiere mlx >= 0.32.5 y Python 3.14) |

## Arquitectura y entrenamiento

La model card indica que el checkpoint raiz es un port de los modelos de conduccion de comma.ai/openpilot, con el codename Scarab (commit 64dce15d25, openpilot master / 1.0.1, fecha 2026-12-14). La arquitectura interna (capas, atencion, estado recurrente) no se detalla en la informacion disponible, pero la descripcion de paridad menciona heads de prediccion y colas recurrentes (`next_state_img_q`, `next_state_desire_q`, `next_state_feat_q`), lo que confirma que el modelo mantiene estado recurrente entre frames.

El port a MLX reproduce la referencia ONNX Runtime FP32 de comma.ai. La comprobacion de paridad se realiza sobre 48 frames (4 semillas x 12 frames) y reporta un error absoluto maximo de 2,44e-04 en todos los heads, con colas recurrentes identicas bit a bit. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo tecnicas de RLHF/DPO; estos modelos no se entrenan con ese tipo de tecnicas.

El repo incluye 29 modelos en total: Scarab en la raiz y 28 checkpoints ONNX anteriores en subcarpetas, cada uno con referencias de paridad de 48 frames. El changelog del 2026-12-20 anade Crumbly Cheddar, Cheddar y Rebellious Hope, y hace de Scarab el checkpoint por defecto.

## Capacidades

- Inferencia de modelos de conduccion de openpilot en MLX (Apple Silicon y CPU Linux mediante `mlx[cpu]`).
- Produccion de salidas por heads de prediccion: trayectoria, deseo y caracteristicas, con estado recurrente a traves de frames.
- Script de ejemplo (`example.py`) y script de comprobacion de paridad (`parity.py`) para comparar contra la referencia.
- Ejecucion en menos de 8 GB de RAM en Apple Silicon o CPU Linux.
- Compatibilidad con 29 checkpoints, cubriendo versiones de openpilot desde master (Scarab) hasta versiones anteriores (Rebellious Hope, CD210, etc.).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene capacidades multilingues ni modo de razonamiento o vision general.

## Casos de uso

- Investigacion sobre los modelos de openpilot en Apple Silicon: ejecutar Scarab y versiones anteriores localmente con MLX sin depender de ONNX Runtime, usando `parity.py` para validar la reproduccion numerica frente a la referencia FP32.
- Evaluacion de versiones historicas: el indice de 29 checkpoints permite comparar codenames (Scarab, Crumbly Cheddar, Cheddar, v0.11.2, Rebellious Hope, CD210) y sus salidas por head, util para analizar cambios entre releases de openpilot.
- Prototipado de pipelines de conduccion asistida: integrar el modelo en un entorno de simulacion o de adquisicion de datos donde se necesite inferencia local con estado recurrente y bajo consumo de memoria (< 8 GB).
- Desarrollo en equipos macOS: un desarrollador puede ejecutar y depurar el modelo directamente en un Mac con MLX, acelerando el ciclo de iteracion frente a configuraciones con ONNX Runtime.
- Generacion de referencias de paridad para otros ports: las referencias de 48 frames incluidas en cada carpeta sirven como base para validar portes a otros runtimes (TensorRT, CoreML, etc.).
- Docencia y formacion: el repo, con scripts minimos y requerimientos sencillos (Python 3.14, `mlx`, `huggingface_hub`), sirve para ilustrar el despliegue de redes de conduccion y la verificacion de portes numericos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada es la paridad numerica del port: error absoluto maximo de 2,44e-04 frente a ONNX Runtime FP32 en 48 frames (4 semillas x 12 frames), con colas recurrentes identicas bit a bit.

## Requisitos de hardware

- Memoria: menos de 8 GB de RAM en Apple Silicon o CPU Linux (dato de la model card).
- GPU: no se especifican GPU recomendadas; el despliegue esta orientado a Apple Silicon (Metal) y CPU Linux mediante `mlx[cpu]`.
- Consumer GPU: no disponible; el checkpoint principal de 68,6 MB en FP16 es pequeno, pero no se documenta soporte CUDA ni GPU de consumo.
- Despliegue: MLX (`mlx >= 0.32.5`, Python 3.14); se recomienda instalar `requirements.txt` y ejecutar `example.py` y `parity.py`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables fuera del propio conjunto de checkpoints empaquetados en el repo (29 versiones de openpilot) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no debe evaluarse ni usarse como tal (sin generacion de texto, tool calling, agentes ni capacidades multilingues).
- La arquitectura y el entrenamiento original no se documentan en la ficha; cualquier analisis tecnico profundo requiere consultar el repositorio de comma.ai/openpilot.
- La paridad verificada es numerica frente a la referencia ONNX Runtime FP32, no frente a un ground truth de conduccion real; el error de 2,44e-04 es un indicador de fidelidad del port, no de calidad de conduccion.
- Requiere versiones muy concretas de entorno (`mlx >= 0.32.5` y Python 3.14), lo que puede limitar la integracion en entornos con Python mas antiguo.
- El modelo de conduccion de openpilot esta sujeto a las limitaciones y avisos de seguridad del proyecto original; no se proporcionan garantias de seguridad para uso en vehiculos reales.
- La licencia MIT cubre los pesos y la arquitectura upstream (Copyright 2018 Comma.ai) y el port/empaquetado (Copyright 2026 Jiyong Youn, Xylolabs Inc.), pero el uso en produccion sobre vehiculos requiere ademas cumplir los terminos del proyecto openpilot.
- El recuento de parametros no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir del tamano del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/openpilot-driving-MLX
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-driving-mlx/
- Repositorio ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio commaai/openpilot: https://github.com/commaai/openpilot
- Commit Scarab: https://github.com/commaai/openpilot/commit/64dce15d2592b306701995c1ab32ed09e2802be0
- Commit release master: https://github.com/commaai/openpilot/commit/1b90e806774cb4e1e00b6621da6e5e890a5c3748
- Commit Crumbly Cheddar: https://github.com/commaai/openpilot/commit/c162fdcc02927c17610716ef47fbd57fc9db0e10
- Commit v1.0: https://github.com/commaai/openpilot/commit/8773a6b3f74d44d8f29e69745d14b211a847b9cc
- Commit Cheddar: https://github.com/commaai/openpilot/commit/b3ab22efe1be5d6c0ad46503f0985b26f8b7a36f
- Commit v0.11.2: https://github.com/commaai/openpilot/commit/64f9b47b6ea7b622967acd7042148e7a92f0ccc4
- Commit release v0.11.2: https://github.com/commaai/openpilot/commit/6939d172e85e3b91f16d90cc8de72e8f938cc196
- Commit Rebellious Hope: https://github.com/commaai/openpilot/commit/93f5aa469a72b7621aef7da7901c100e0113e4d9
- Commit CD210: https://github.com/commaai/openpilot/commit/5b6436a90cf6902b8aaa71c2b6f3d7164d8ae391
- Commit release v0.11.0: https://github.com/commaai/openpilot/commit/3469d9aadbc16eb854bad3d851bd580d2b8f132e

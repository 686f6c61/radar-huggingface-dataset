# Xylolabs/Qwen4-35B-A3B-MLX-6bit

## Resumen
Qwen4-35B-A3B-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo Qwen4-35B-A3B, desarrollada por Xylolabs para ejecutarse en Apple Silicon con la libreria `mlx-lm` y el servidor `oMLX`. El modelo base procede de la familia Qwen4 de Qwen y emplea una arquitectura MoE de 35.000 millones de parametros totales con 3.000 millones activos por token, disenada para inferencia eficiente en local. La cuantizacion reduce el peso a 47,1 GB y mantiene un alto grado de fidelidad respecto al modelo en BF16: 0,029675 de divergencia KL en WikiText-2 y un 93,21 % de coincidencia top-1, segun las mediciones del propio autor. Incluye un drafter MTP de 8 bits (`model-mtp.safetensors`, 913 MB) para decodificacion especulativa en `oMLX`. Su interes practico radica en que permite desplegar un modelo de la familia Qwen4 con ventana de contexto de hasta 256.000 tokens en un Mac Studio o un MacBook Pro de 128 GB de memoria unificada, sin GPU dedicada. El modelo base integra una arquitectura hibrida de atencion lineal y atencion dispersa, pensada para escenarios de agentes de largo alcance.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (hibrida de atencion lineal y atencion dispersa), segun la model card del modelo base |
| Parametros totales | 35B (nombre del modelo; recuento no verificado en la informacion disponible) |
| Parametros activos | 3B (nombre del modelo; recuento no verificado en la informacion disponible) |
| Longitud de contexto | Hasta 256K en Mac Studio M5 Ultra con 256 GB; 128K en Mac Studio M5 Max con 128 GB; en el modelo base se cita una ventana nativa de 1.000.000 de tokens. Contexto de entrenamiento no disponible |
| Tipos de cuantizacion | 6 bits (esta variante); la familia Xylolabs ofrece tambien 8, 4 y 3 bits; drafter MTP en 8 bits |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX `safetensors` (`model-mtp.safetensors` adicional, 913 MB) |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea la arquitectura Qwen4, definida en la model card como una hibrida de atencion lineal y atencion dispersa que reduce el coste de inferencia y la huella de la cache KV en secuencias largas, y que incorpora n-gram embeddings para mejorar la calidad sin coste adicional de computo o memoria. La variante cuantizada conserva el modelo de mezcla de expertos (MoE) del modelo base, con 35.000 millones de parametros totales y 3.000 millones activos por token. La cuantizacion se aplica a los pesos en texto tras la conversion a MLX, tal como indica el autor. El repositorio publicado por Xylolabs ocupa 47,1 GB e incluye un drafter de 8 bits para decodificacion especulativa (MTP) con 76 tensores `mtp.*` extraidos de la revision `e45bb9529f`. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades
- Generacion de texto conversacional en el pipeline `text-generation`.
- Especializacion en tareas de agente de largo alcance: el modelo base se presenta orientado a flujos de trabajo de conocimiento y productividad.
- Ventana de contexto de hasta 256.000 tokens en hardware con 256 GB de memoria unificada (hasta 1.000.000 en el modelo base segun la model card).
- Decodificacion especulativa mediante drafter MTP de 8 bits en `oMLX`.
- Cuantizacion en 6 bits con precision alta: 93,21 % de coincidencia top-1 en WikiText-2 y 93,65 % en el conjunto de evaluacion de coreano, codigo y prosa.
- Soporte de ejecucion local en Apple Silicon mediante `mlx-lm` (requiere `mlx >= 0.32.5` y `mlx-lm` con la PR #2140) y `oMLX >= 0.8.6rc1`.
- No se detallan capacidades de vision, audio, tool calling o multilingues en la informacion disponible.

## Casos de uso
- Asistentes de codigo locales en Apple Silicon: con 47,1 GB de pesos y soporte de `mlx-lm`, se puede ejecutar un asistente de programacion en un MacBook Pro o Mac Studio sin depender de servicios en la nube.
- Analisis de documentos largos: la ventana de hasta 256.000 tokens en configuraciones de 256 GB permite procesar libros, informes o expedientes completos en una sola llamada sin trocear el contexto.
- Agentes autonomos de varios pasos: el enfoque del modelo base en flujos de trabajo agenticos de largo alcance encaja con tareas que requieren mantener estado y memoria a lo largo de muchas iteraciones.
- Entornos con requisitos de privacidad: la ejecucion totalmente local evita el envio de datos a terceros, util en entornos sanitarios, legales o financieros.
- Evaluacion y prototipado de investigacion: para grupos que estudian cuantizacion cuantizacion y divergencia KL en Apple Silicon, la familia de variantes 8/6/4/3 bits de Xylolabs ofrece una referencia para medir el impacto de la precision.
- Despliegue de servidor ligero en equipo de escritorio: `oMLX serve` sobre un Mac Studio con 128 GB puede servir un modelo de 35B en 6 bits con contexto de 128K sin coste de GPUs en cloud.
- Pruebas con decodificacion especulativa: el drafter MTP incluido permite experimentar con mejoras de latencia en `oMLX` con `mtp_enabled = true`.

## Benchmarks y rendimiento
Las mediciones publicadas por el autor son de fidelidad de cuantizacion frente al modelo en BF16, realizadas en `mlx-lm` sobre WikiText-2 (80 chunks), un conjunto de chat (40 chunks) y un conjunto reservado de coreano, codigo y prosa (40 chunks). No se han publicado resultados de benchmarks en la informacion disponible sobre MMLU, HumanEval, GSM8K ni otros conjuntos estandar.

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | Held-out KL | top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 60,26 GB | 0,026875 | 93,37 % | 0,012320 | 0,027814 | 94,05 % | 7/7 |
| **Xylolabs MLX-6bit** | 47,09 GB | 0,029675 | 93,21 % | 0,015203 | 0,033112 | 93,65 % | 7/7 |
| Xylolabs MLX-4bit | 35,73 GB | 0,053613 | 90,36 % | 0,031849 | 0,063852 | 91,72 % | 6/7 |
| Xylolabs MLX-3bit | 28,67 GB | 0,116015 | 86,54 % | 0,066542 | 0,156930 | 86,83 % | 7/7 |

## Requisitos de hardware
- Memoria unificada: el repositorio pesa 47,1 GB; las pruebas del autor indican que no cabe en un MacBook Pro M4/M5 Max con 48 GB y requiere 64 GB con el limite de memoria GPU de macOS elevado.
- Contexto practico: 128K en Mac Studio M5 Max con 128 GB; 256K en Mac Studio M5 Ultra con 256 GB.
- GPU dedicadas: no aplica en la informacion disponible; esta variante esta orientada a Apple Silicon mediante MLX.
- Opciones de despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y la PR #2140) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true`; el modelo base es compatible con Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Precisión medida |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MLX-6bit (esta ficha) | 35B totales / 3B activos (no verificado) | Hasta 256K segun hardware | 47,1 GB | Apache-2.0 | KL 0,0297 en WikiText-2; 93,21 % top-1 |
| Xylolabs MLX-8bit | 35B totales / 3B activos (no verificado) | Hasta 256K segun hardware | 60,3 GB | Apache-2.0 | KL 0,0269; 93,37 % top-1 |
| Xylolabs MLX-4bit | 35B totales / 3B activos (no verificado) | No disponible | 35,7 GB | Apache-2.0 | KL 0,0536; 90,36 % top-1 |
| Xylolabs MLX-3bit | 35B totales / 3B activos (no verificado) | No disponible | 28,7 GB | Apache-2.0 | KL 0,1160; 86,54 % top-1 |

No se dispone de datos de modelos comparables de otras familias en la informacion proporcionada.

## Limitaciones y advertencias
- El recuento de parametros de 35B/3B procede del nombre del modelo y no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- No se declara la cobertura de idiomas y la model card no incluye la lista de idiomas soportados.
- La ventana de contexto real esta limitada por el hardware: 48 GB no permite cargar el modelo, y 64 GB requiere ajustar el limite de memoria GPU de macOS.
- La cuantizacion a 6 bits introduce una divergencia medible frente al BF16 (KL 0,0297 en WikiText-2); para tareas sensibles a la precision conviene validar la variante de 8 bits o el modelo base.
- El repositorio depende de `mlx >= 0.32.5` y de una PR de `mlx-lm` no fusionada (#2140), lo que implica riesgo de cambios de API en actualizaciones.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen4-35B-A3B por si impusiera requisitos adicionales no recogidos en la model card.
- No se proporcionan evaluaciones de sesgo ni de alucinacion.
- Los datos de rendimiento publicados son de fidelidad de cuantizacion, no de calidad de tareas (reasoning, codigo, matematicas).

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-6bit/
- `mlx-lm`: https://github.com/ml-explore/mlx-lm
- PR de `mlx-lm` para Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo `qwen4-35b-a3b`: https://www.qwencloud.com/models/qwen4-35b-a3b
- Repositorio de herramientas de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Evaluaciones de precision: `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio de Hugging Face

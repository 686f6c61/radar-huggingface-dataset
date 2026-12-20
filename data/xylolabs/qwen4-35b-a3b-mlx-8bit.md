# Xylolabs/Qwen4-35B-A3B-MLX-8bit

## Resumen
Qwen4-35B-A3B-MLX-8bit es una cuantizacion en 8 bits del modelo Qwen4-35B-A3B de Qwen, preparada por Xylolabs para su ejecucion con MLX, la libreria de Apple Silicon. El artefacto esta pensado para `mlx-lm` y `oMLX`, e incluye un drafter MTP de 8 bits (`model-mtp.safetensors`, 913 MB) que habilita decodificacion especulativa nativa en el ecosistema MLX. El modelo base es un MoE (Mixture of Experts) de 35.000 millones de parametros totales con 3.000 millones activos, orientado a inferencia eficiente y despliegue local.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de la familia Qwen4 de 35B en hardware Apple Silicon con 60,26 GB de pesos en 8 bits, manteniendo una fidelidad al modelo BF16 de referencia muy alta: KL de 0,026875 en WikiText-2 y 93,37% de acuerdo top-1, segun las metricas publicadas. El modelo base Qwen4 destaca por su arquitectura hibrida de atencion lineal y atencion dispersa, con una ventana de contexto nativa de 1.000.000 de tokens, y por sus capacidades de agente de largo horizonte.

El repo ocupa 60,3 GB y se distribuye bajo licencia Apache 2.0. Se trata de una cuantizacion solo texto, aunque el pipeline declarado en el repo es `image-text-to-text` por herencia del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con atencion hibrida lineal + dispersa, segun el modelo base Qwen4 |
| Parametros totales | 35B (segun denominacion del modelo base; recuento sin verificar) |
| Parametros activos | 3B (segun denominacion del modelo base; recuento sin verificar) |
| Longitud de contexto | 1.000.000 de tokens nativa en el modelo base; en esta cuantizacion, 128K con 128 GB de memoria unificada y 256K con 256 GB |
| Tipos de cuantizacion | 8-bit (MLX), con drafter MTP de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) + `model-mtp.safetensors` para el drafter MTP |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B emplea una arquitectura MoE sobre un transformer hibrido que combina atencion lineal y atencion dispersa (sparse attention). Esta combinacion reduce drasticamente la huella de cache KV y acelera la inferencia en secuencias largas, lo que permite una ventana de contexto nativa de 1.000.000 de tokens. El modelo base incorpora ademas n-gram embeddings, que mejoran la calidad sin anadir computo ni memoria extra de acelerador.

La cuantizacion de Xylolabs convierte los pesos de texto a formato MLX y los cuantiza a 8 bits. El proceso se valida frente a la referencia BF16 en tres conjuntos: WikiText-2 (80 chunks), Chat (40 chunks) y un conjunto held-out de coreano, codigo y prosa (40 chunks). El drafter MTP anadido el 2026-12-20 contiene 76 tensores `mtp.*` extraidos del checkpoint `e45bb9529f` del modelo base y permite decodificacion especulativa en `oMLX`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto conversacional multi-turno, gracias a la ventana de contexto extendida del modelo base.
- Razonamiento de largo horizonte y tareas agente multi-paso, segun las mejoras declaradas para la familia Qwen4.
- Generacion de codigo, incluyendo codigo para entregables visuales y creativos, segun la model card del modelo base.
- Capacidades multilingues: la evaluacion held-out incluye coreano, aunque no se detalla la lista completa de idiomas soportados.
- Tool calling y function calling: el modelo base se sirve en Qwen Cloud con herramientas integradas oficiales; no se detalla el soporte en esta cuantizacion MLX.
- Decodificacion especulativa mediante el drafter MTP de 8 bits incluido en el repo.
- Capacidad de vision: el pipeline del repo es `image-text-to-text` por herencia del modelo base, pero esta cuantizacion se describe explicitamente como "text-only".

## Casos de uso
- Asistente de codigo local en Mac: con 128 GB de memoria unificada se puede cargar el modelo en 8 bits con 128K de contexto y usarlo con `mlx-lm` para autocompletado y generacion de codigo sin salir del equipo, aprovechando la fidelidad de 93,37% top-1 frente al BF16.
- Agente de largo horizonte en escritorio: la ventana nativa de 1M tokens del modelo base y el drafter MTP permiten mantener sesiones agente prolongadas con historial extenso en un Mac Studio M5 Ultra (256 GB), con 256K de contexto efectivo.
- Analisis de documentos largos: procesar contratos, informes o bases de codigo de cientos de miles de tokens en local, aprovechando la atencion lineal que reduce el coste de cache KV en secuencias largas.
- Prototipado de aplicaciones conversacionales con `oMLX`: levantar un servidor local con `omlx serve --model-dir ./models` y exponer el modelo a una interfaz de chat o a un pipeline interno, activando `mtp_enabled = true` para acelerar la generacion.
- Evaluacion de cuantizaciones para investigacion: el repo publica metricas KL y top-1 frente a BF16 en cuatro niveles de cuantizacion (8, 6, 4 y 3 bits), lo que lo convierte en una referencia para estudiar el impacto de la cuantizacion en modelos MoE.
- Generacion de codigo en pipelines de CI/CD locales: integrar `mlx_lm.generate` en scripts de revision o generacion de tests sobre maquinas Apple Silicon, sin depender de servicios en la nube.
- Atencion al cliente automatizada en entornos con requisitos de privacidad: al ejecutarse en local, el modelo puede gestionar conversaciones multi-turno sin enviar datos a terceros.

## Benchmarks y rendimiento
Metricas de fidelidad frente al modelo BF16 de referencia, medidas en `mlx-lm`:

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 | 7-Q check |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX-8bit | 60,26 GB | 0,026875 | 93,37% | 0,012320 | 0,027814 | 94,05% | 7/7 |
| Xylolabs MLX-6bit | 47,09 GB | 0,029675 | 93,21% | 0,015203 | 0,033112 | 93,65% | 7/7 |
| Xylolabs MLX-4bit | 35,73 GB | 0,053613 | 90,36% | 0,031849 | 0,063852 | 91,72% | 6/7 |
| Xylolabs MLX-3bit | 28,67 GB | 0,116015 | 86,54% | 0,066542 | 0,156930 | 86,83% | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria unificada: 60,3 GB para los pesos en 8 bits, mas overhead de cache KV y runtime.
- MacBook Pro / Mac mini con M4 o M5 Max y 48 GB unificados: el modelo no cabe.
- MacBook Pro / Mac Studio con M4 o M5 Max y 64 GB unificados: el modelo no cabe.
- Mac Studio M5 Max con 128 GB unificados: cabe con 128K de contexto.
- Mac Studio M5 Ultra con 256 GB unificados: cabe con 256K de contexto.
- GPU NVIDIA: no aplica; el formato MLX esta orientado a Apple Silicon. Para CUDA se deberia usar el modelo base en formato Transformers con vLLM, SGLang o TokenSpeed.
- Opciones de despliegue: `mlx-lm` (requiere `mlx >= 0.32.5` y el PR #2140 de mlx-lm para soporte de Qwen4) y `oMLX >= 0.8.6rc1` con `mtp_enabled = true` para el drafter MTP.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen4-35B-A3B-MLX-8bit | 35B totales / 3B activos | 1M nativo (128K-256K en practica segun RAM) | KL WikiText-2 0,026875; top-1 93,37% vs BF16 | Apache 2.0 | Hugging Face, MLX |
| Xylolabs Qwen4-35B-A3B-MLX-4bit | 35B totales / 3B activos | 1M nativo | KL WikiText-2 0,053613; top-1 90,36% | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M nativo | Referencia BF16 | Apache 2.0 | Hugging Face, Transformers, vLLM, SGLang |

No se dispone de datos de benchmarks de tareas para comparar con modelos de otras familias (por ejemplo, Llama o Mistral) en la informacion proporcionada.

## Limitaciones y advertencias
- Cuantizacion solo texto: aunque el pipeline declarado es `image-text-to-text`, la model card indica explicitamente que es una cuantizacion text-only; no debe asumirse soporte de vision.
- El modelo solo funciona en Apple Silicon con MLX; no es directamente utilizable en GPUs NVIDIA ni en entornos CUDA sin reconvertir al modelo base.
- Requiere versiones especificas de software: `mlx >= 0.32.5` y una build de `mlx-lm` con el PR #2140, o `oMLX >= 0.8.6rc1`.
- La ventana de contexto efectiva depende de la memoria disponible: 128K con 128 GB y 256K con 256 GB, muy por debajo del 1M nativo del modelo base.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Riesgo de alucinacion y sesgos: no se han publicado analisis especificos para esta cuantizacion; la cuantizacion a 8 bits introduce una divergencia medible frente a BF16 (KL 0,026875 en WikiText-2).
- La lista de idiomas soportados no esta disponible; la evaluacion held-out incluye coreano, pero no se detalla la cobertura completa.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las notas de licencia del modelo base Qwen4-35B-A3B y las condiciones de Qwen Cloud si se usa el servicio gestionado.
- El repo ocupa 60,3 GB, lo que implica tiempos de descarga y almacenamiento considerables.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/qwen4-35b-a3b-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- PR #2140 de mlx-lm (soporte Qwen4): https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud, modelo qwen4-35b-a3b: https://www.qwencloud.com/models/qwen4-35b-a3b
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen4-35B-A3B-MLX-8bit/blob/main/accuracy-by-size.csv

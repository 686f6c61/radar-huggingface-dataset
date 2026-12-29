# Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit es una cuantizacion en 6 bits para el framework MLX del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicado por Xylolabs el 23 de diciembre de 2026. Se trata de una version de 3,4 GB de un modelo de lenguaje de 4.000 millones de parametros pensado para ejecutarse en Apple Silicon mediante mlx-lm, sin necesidad de GPU de NVIDIA. El modelo base lo desarrollo NVIDIA como parte de su familia Nemotron Labs y esta enfocado en razonamiento general con una huella de memoria reducida.

La principal peculiaridad arquitectonica es que Dory2.0 es un modelo "looped": un mismo bloque de 24 capas se aplica entre una y cuatro veces por token, de modo que el coste de inferencia se puede escalar en tiempo de ejecucion sin anadir parametros. El checkpoint 6-bit ocupa 3,37 GB frente a los 4,32 GB de la variante 8-bit de Xylolabs y los 2,38 GB de la 4-bit, y alcanza un 97,14 % de coincidencia top-1 y una divergencia KL de 0,0040 respecto al BF16 original con dos iteraciones.

Su relevancia practica reside en la combinacion de tres factores: una ventana de contexto declarada de hasta 256K tokens, un coste de memoria de 3,4 GB (compatible con Mac de gama media) y la licencia OpenMDW-1.1. Este lanzamiento no incluye informacion sobre benchmarks de razonamiento del modelo base, por lo que la evaluacion disponible se limita a las metricas de fidelidad frente al BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion; bloque compartido de 24 capas aplicado de 1 a 4 veces por token |
| Parametros totales | 4B (segun la model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | 6-bit MLX (esta version); existen tambien 8-bit y 4-bit publicadas por el mismo autor |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW-1.1 (pesos); `dory2.py` bajo Apache-2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx`) |
| Tamano del repositorio | 3,4 GB (3,37 GB declarados en la tabla de exactitud) |
| Modelo base | nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (revision `d6a003a079`) |
| Libreria de inferencia | mlx-lm 0.32.2 con `--trust-remote-code` |
| Fecha de lanzamiento del modelo base | 22 de diciembre de 2026 |

## Arquitectura y entrenamiento

El modelo base combina atencion con una arquitectura hibrida de Gated DeltaProduct (GDP), un mecanismo de estado recurrente como el usado en los modelos de atencion lineal. Sobre esa base se aplica la idea de "loop": el bloque de 24 capas se ejecuta entre una y cuatro veces por cada token generado. Durante el desarrollo de NVIDIA se empleo una tecnica denominada Elastic Latent Recurrence, que permite que el checkpoint sea flexible respecto al presupuesto computacional. En la practica, `n_recurrent_loops` se configura en `config.json` o en tiempo de carga desde Python; NVIDIA recomienda el valor por defecto de dos iteraciones. Mas iteraciones aumentan la exactitud en tareas de razonamiento segun las evaluaciones del autor del modelo base, a cambio de latencia.

No se dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, las tecnicas de ajuste (RLHF, DPO u otras) ni las fechas de corte del preentrenamiento y del postentrenamiento: la model card del modelo base deja los campos de "Data Freshness" sin cumplimentar. Tampoco se describe el proceso de cuantizacion posterior mas alla de la comparativa de divergencia KL que acompana al checkpoint. El modelo es solo de texto y esta orientado a generacion conversacional y razonamiento; no cuenta con vision ni audio.

## Capacidades

- Generacion de texto y razonamiento general, con la finalidad declarada de "general-purpose reasoning on a small footprint".
- Modo de razonamiento con etiquetas think, segun la etiqueta `reasoning` de la model card.
- Cuantizacion por defecto en 6-bit, con reduccion declarada de la fidelidad relativamente pequeña: 97,14 % de coincidencia top-1 con el BF16 a dos loops.
- Control del presupuesto de computo en inferencia ajustando el numero de loops recurrentes (1 a 4) sin descargar otro checkpoint.
- Salida conversacional orientada a chat, con parametros recomendados de muestreo `--temp 1.0 --top-p 0.95`.
- Servidor compatible con la API de OpenAI mediante `mlx_lm.server` en el puerto 8080.
- Contexto de hasta 256K tokens, util para documentos largos, aunque la model card no detalla evaluaciones especificas de recuperacion en esa longitud.
- No se documenta soporte de tool calling, function calling, agentes multipaso, ni capacidades multimodales.
- Idiomas: exclusivamente ingles segun la model card, aunque en la evaluacion de exactitud se incluyo texto coreano y de codigo como parte de la mezcla de calibracion, lo que no implica capacidad multilingue acreditada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con mlx-lm 0.32.2 y `--trust-remote-code`, por lo que un Mac con memoria unificada de 16 GB puede servir un chat de 3,4 GB de pesos sin GPU dedicada. Adecuado cuando la privacidad exige no enviar datos a una API en la nube.
- Analisis de documentos extensos: con hasta 256K tokens de contexto puede procesar informes, contratos o codigo de proyecto en una sola pasada para tareas de resumen, extraccion o preguntas y respuestas, siempre que el contenido este en ingles.
- Servidor local compatible con OpenAI: `mlx_lm.server` expone endpoints de la API de OpenAI en el puerto 8080, lo que permite conectar herramientas existentes (clientes de SDK, interfaces de chat, scripts) sin modificar el codigo que ya las usa.
- Prototipado rapido de aplicaciones de razonamiento: el control de `n_recurrent_loops` entre 1 y 4 permite ajustar coste y calidad en un mismo checkpoint para experimentar con presupuestos de computo en tiempo de ejecucion.
- Evaluacion de cuantizacion en pipelines de investigacion: la disponibilidad de versiones 8-bit, 6-bit y 4-bit del mismo modelo, con ficheros `BENCHMARKS.md` y `accuracy-by-size.csv`, facilita estudios reproducibles sobre el impacto de la precision en tareas downstream.
- Generacion de codigo en entornos aislados: la model card cita texto de codigo en su mezcla de evaluacion de exactitud, por lo que puede emplearse en asistentes de autocompletado o revision en entornos sin conexion, aunque no se documenta tool calling ni integracion con herramientas.
- Clasificacion y anotacion de texto en ingles: gracias a su tamano reducido frente a modelos de 7B o 13B, puede ejecutarse en paralelo en varias instancias para procesar lotes de documentos.

## Benchmarks y rendimiento

La unica evaluacion publicada por el autor corresponde a la fidelidad de la cuantizacion frente al modelo BF16, medida como divergencia KL media sobre WikiText-2, chat y texto coreano y de codigo reservado, y como tasa de coincidencia top-1. No se han publicado resultados de benchmarks de razonamiento (MMLU, GSM8K, HumanEval y similares) en la informacion disponible.

| Cuantizacion | Tamano | KL, 1 loop | KL, 2 loops | KL, 4 loops | Top-1, 2 loops |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,32 GB | 0,0009 | 0,0009 | 0,0009 | 98,40 % |
| Xylolabs MLX 6-bit | 3,37 GB | 0,0042 | 0,0040 | 0,0039 | 97,14 % |
| Xylolabs MLX 4-bit | 2,38 GB | 0,0374 | 0,0348 | 0,0330 | 91,80 % |

## Requisitos de hardware

- VRAM equivalente: los pesos 6-bit ocupan 3,37 GB (repositorio de 3,4 GB); a eso hay que anadir la KV cache y el overhead de mlx-lm. En un Mac con memoria unificada de 16 GB hay margen amplio; con 8 GB queda justo para contexto corto.
- Plataforma: MLX esta disenado para Apple Silicon (M1 en adelante). No funciona en GPU de NVIDIA ni en CUDA.
- Cabe en GPU de consumo Apple: Mac con chip M1 o superior, al menos 8 GB de memoria unificada; rendimiento sensiblemente mayor con M2 Pro, M3 o M4.
- Despliegue: `mlx_lm.generate` para CLI y `mlx_lm.server` para un servidor compatible con OpenAI; tambien carga desde Python con `mlx_lm.load(..., trust_remote_code=True)`.
- Torch/vLLM/llama.cpp/Ollama: la model card no documenta soporte de estas herramientas para este checkpoint; solo se menciona mlx-lm.
- Latencia y throughput: no disponibles; la model card no publica cifras de tokens por segundo ni comparativas de velocidad segun el numero de loops.
- Dependencias: `mlx-lm==0.32.2` y `--trust-remote-code`, ya que la definicion del modelo esta en `dory2.py` del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---:|---:|---|---|---|---|
| Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit | 4B | 256K | Ingles | OpenMDW-1.1 | MLX 6-bit | Objetivo de esta ficha; 3,37 GB |
| Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-8bit | 4B | 256K | Ingles | OpenMDW-1.1 | MLX 8-bit | 4,32 GB; KL 0,0009 y top-1 98,40 % a 2 loops |
| Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-4bit | 4B | 256K | Ingles | OpenMDW-1.1 | MLX 4-bit | 2,38 GB; KL 0,0348 y top-1 91,80 % a 2 loops |
| nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | 256K | Ingles | OpenMDW-1.1 | BF16 safetensors | Modelo base; maximo de fidelidad, mayor tamano |

No hay otros modelos comparables documentados en la informacion proporcionada: los unicos puntos de referencia son las otras cuantizaciones del mismo autor y el BF16 original.

## Limitaciones y advertencias

- Solo se declara ingles. El texto no ingles (por ejemplo, castellano) puede degradar la calidad, aunque en la mezcla de calibracion de la cuantizacion se incluyera coreano.
- No hay benchmarks de razonamiento, codigo o matematicas del modelo base en la informacion disponible; la exactitud mostrada mide fidelidad respecto al BF16, no calidad absoluta.
- Riesgo de alucinacion habitual en modelos de 4B: sin datos revertidos ni evaluaciones de seguridad, cualquier uso en produccion debe acompanarse de validacion.
- La cuantizacion 6-bit introduce una divergencia KL de 0,0040 a dos loops, por encima de la 8-bit (0,0009); si la exactitud es critica, la 8-bit o el BF16 son preferibles.
- La variante MLX solo se ejecuta en Apple Silicon; requiere `--trust-remote-code`, lo que implica ejecutar codigo del repositorio (`dory2.py`, bajo Apache-2.0).
- La licencia OpenMDW-1.1 es una licencia "other"; hay que revisar sus condiciones antes de uso comercial o redistribucion.
- Los campos de frescura de datos (fecha de corte de preentrenamiento y postentrenamiento) aparecen sin cumplimentar en la model card original.
- Las puntuaciones de "4-bit" en las etiquetas del ID no coinciden con el sufijo "6bit" del nombre; la informacion disponible indica que el checkpoint es 6-bit.
- No se documenta soporte de tool calling, agentes, vision ni audio, por lo que no debe asumirse en pipelines que dependan de esas capacidades.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-4bit
- Definicion del modelo: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit/blob/main/dory2.py
- Informe de benchmarks: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit/blob/main/BENCHMARKS.md
- Accuracy by size: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit/blob/main/accuracy-by-size.csv
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/nvidia-nemotron-labs-dory2.0-4b-mlx-6bit/
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de licencia: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Pagina de desarrolladores de Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI Developer: https://discord.gg/9xpKQtVvrk
- Paper de referencia (segunda fuente del modelo base): https://arxiv.org/abs/2610.12582

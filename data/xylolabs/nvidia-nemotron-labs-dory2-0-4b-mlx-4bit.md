# Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-4bit

## Resumen

NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-4bit es la cuantizacion a 4 bits en formato MLX del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, un modelo de lenguaje de 4.000 millones de parametros desarrollado por NVIDIA y publicado el 22 de diciembre de 2026. El modelo base emplea una arquitectura hibrida de Gated Delta Product (GDP) y atencion con "looping": un bloque compartido de 24 capas que se aplica entre una y cuatro veces por token, de modo que la misma matriz de pesos permite intercambiar velocidad por precision durante la inferencia.

La version cuantizada la publica Xylolabs usando MLX, el framework de Apple Silicon, e incluye un archivo de modelo propio (`dory2.py`) porque `mlx-lm` no soporta de forma nativa la arquitectura looped. Segun los datos del modelo, la cuantizacion a 4 bits produce una divergencia KL media de 0,0348 frente al modelo BF16 con 2 bucles y una concordancia top-1 del 91,80%, con un tamano de 2,38 GB.

Su relevancia practica reside en la combinacion de ventana de contexto de hasta 256.000 tokens, licencia permisiva para uso comercial (OpenMDW-1.1) y un peso reducido que cabe en portatiles Apple Silicon. El repositorio lleva 2 descargas y 0 likes en el momento de redactar esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped hybrid gated delta product (GDP) + atencion |
| Parametros totales | 4B (segun model card del modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 256K tokens |
| Tipos de cuantizacion | 4 bits (en MLX); el autor publica tambien 8 y 6 bits |
| Idiomas soportados | Ingles |
| Licencia | OpenMDW-1.1 para los pesos; `dory2.py` bajo Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (4-bit), con codigo auxiliar `dory2.py` |
| Tamano del repo | 2,4 GB (peso 4-bit: 2,38 GB) |
| Biblioteca | `mlx-lm` (requiere `trust_remote_code`) |
| Revision del modelo base | `d6a003a079` |

## Arquitectura y entrenamiento

Dory2.0 se basa en una arquitectura hibrida que combina capas de Gated Delta Product (GDP) con capas de atencion, segun la model card del modelo base. La innovacion principal es el mecanismo de "elastic latent recurrence": el mismo bloque compartido de 24 capas se reaplica entre una y cuatro veces por token, lo que incrementa el computo por token sin anadir parametros nuevos. El numero de bucles se configura en `config.json` (campo `n_recurrent_loops`, con rango de 1 a 4) o mediante el parametro `model_config` en Python.

En las evaluaciones publicadas por Xylolabs sobre la version MLX, un mayor numero de bucles reduce ligeramente la divergencia KL respecto al modelo BF16 (0,0374 con 1 bucle, 0,0348 con 2 y 0,0330 con 4 en la cuantizacion 4-bit). La model card del base afirma que bucles adicionales mejoran la precision de razonamiento reduciendo el numero de tokens generados, aunque no se detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se uso RLHF o DPO; tampoco se indican las fechas de corte de los datos de preentrenamiento y postentrenamiento (aparecen como TODO en la plantilla). El valor de la cuantizacion fue medido sobre WikiText-2, texto de chat y texto retenido en coreano y codigo, segun la model card.

## Capacidades

- Generacion de texto conversacional y de razonamiento con modo "thinking" (etiquetas think mencionadas en el ecosistema del modelo base, no confirmadas explicitamente en esta variante).
- Razonamiento multi-paso: el numero de bucles ajustable permite dedicar mas computo por token al razonamiento.
- Generacion de codigo y procesamiento de contexto largo (hasta 256.000 tokens).
- Ajuste del equilibrio entre precision y latencia en tiempo de inferencia cambiando `n_recurrent_loops` entre 1 y 4.
- Servidor compatible con OpenAI mediante `mlx_lm.server` en el puerto 8080.
- Uso solo en ingles; no se declaran capacidades multilingues.
- No se declara soporte de tool calling, agentes ni vision en la informacion disponible.

## Casos de uso

- Asistente local en Mac con Apple Silicon: el modelo cabe en memoria con 2,38 GB de pesos y se sirve con `mlx_lm.server` como API compatible con OpenAI, evitando enviar datos a la nube.
- Razonamiento largo con presupuesto de computo variable: para tareas complejas se puede fijar `n_recurrent_loops: 4` y para tareas sencillas `1`, gestionando la latencia segun el caso.
- Resumen y analisis de documentos extensos: la ventana de 256K tokens permite procesar libros o expedientes completos en una sola pasada.
- Prototipado de aplicaciones conversacionales en portatil: el flujo de carga con `mlx_lm.generate` y `--trust-remote-code` permite iterar rapidamente sin GPU dedicada.
- Generacion de codigo asistida en local: el modelo se entreno y evaluo tambien sobre texto de codigo segun los datos de la cuantizacion (texto retenido de codigo y coreano).
- Evaluacion de tecnicas de "looping" en investigacion: sirve como banco de pruebas para estudiar como afecta el numero de repeticiones del bloque compartido a la precision.
- Despliegue multiusuario ligero en un Mac Studio: el servidor OpenAI-compatible permite servir a varios clientes dentro de una red local con pesos de 4 bits.

## Benchmarks y rendimiento

La model card no publica MMLU ni HumanEval, pero si una comparativa de fidelidad de la cuantizacion frente al modelo BF16 en MLX:

| Cuantizacion | Tamano | KL, 1 bucle | KL, 2 bucles | KL, 4 bucles | Top-1, 2 bucles | Respuestas |
|---|---:|---:|---:|---:|---:|---:|
| 8-bit | 4,32 GB | 0,0009 | 0,0009 | 0,0009 | 98,40% | 35/35 |
| 6-bit | 3,37 GB | 0,0042 | 0,0040 | 0,0039 | 97,14% | 35/35 |
| 4-bit | 2,38 GB | 0,0374 | 0,0348 | 0,0330 | 91,80% | 35/35 |

La metrica KL mide la divergencia entre las probabilidades del siguiente token de la cuantizacion y del BF16 con el mismo numero de bucles; Top-1 indica la frecuencia con que coinciden ambos modelos en el token elegido. Los datos de "Answers" corresponden a siete preguntas cortas con cinco repeticiones cada una en 2 bucles. Las model cards indican que Dory2.0 compite con modelos sustancialmente mas grandes, pero no se facilitan numeros concretos de benchmark.

No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Peso en memoria: 2,38 GB de pesos en 4-bit; hay que sumar el estado de clave-valor y los buffers de ejecucion, por lo que se recomienda al menos 6-8 GB de memoria unificada.
- Entorno de ejecucion: MLX (Apple Silicon, M1 y posteriores); no esta pensado para NVIDIA ni CPU generica.
- Compatible con portatiles Mac de 8 GB; flujo ideal en Mac con 16 GB o mas.
- Despliegue: `mlx-lm==0.32.2` con `--trust-remote-code` para generar, o `mlx_lm.server` para una API compatible con OpenAI en el puerto 8080.
- Alternativas de cuantizacion: el mismo autor publica 8-bit (4,32 GB) y 6-bit (3,37 GB) para Mac con mas memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato/distribucion | Notas |
|---|---|---|---|---|---|
| NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-4bit | 4B | 256K | OpenMDW-1.1 | MLX 4-bit, 2,38 GB | Cuantizacion de Xylolabs |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit | 4B | 256K | OpenMDW-1.1 | MLX 6-bit, 3,37 GB | KL 0,0040 (2 bucles), Top-1 97,14% |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-8bit | 4B | 256K | OpenMDW-1.1 | MLX 8-bit, 4,32 GB | KL 0,0009, Top-1 98,40% |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4B | 256K | OpenMDW-1.1 | BF16 | Modelo base original |

No se dispone de datos de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una divergencia KL media de 0,0374 (1 bucle) y una concordancia top-1 de 91,80% frente al BF16; puede degradar mas que la version 6 u 8 bits en tareas sensibles.
- El modelo solo declara soporte de ingles; el texto coreano aparece en la evaluacion de cuantizacion pero no en la lista de idiomas oficialmente soportados.
- Es necesario `--trust-remote-code` y el archivo `dory2.py`, lo que implica ejecutar codigo no incrustado en la libreria estandar de MLX; revision del codigo antes de uso en produccion.
- La model card del modelo base no detalla los datos de entrenamiento ni las fechas de corte (aparecen como TODO), lo que dificulta evaluar sesgos y frescura.
- Posible riesgo de alucinacion no cuantificado en la informacion disponible.
- La licencia OpenMDW-1.1 permite uso comercial segun la model card, pero conviene revisar el texto completo del acuerdo; el codigo auxiliar `dory2.py` esta bajo Apache-2.0.
- El repositorio tiene 0 likes y 2 descargas al redactar la ficha; es un artefacto muy reciente y poco validado por la comunidad.
- No se declara soporte de tool calling ni de agentes; no asumir estas capacidades sin verificacion previa.
- No esta disponible el throughput ni la latencia para dimensionar despliegues en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- Cuantizacion 8-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-8bit
- Cuantizacion 6-bit: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-Labs-Dory2.0-4B-MLX-6bit
- Pagina de licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- Texto de la licencia OpenMDW-1.1: https://raw.githubusercontent.com/OpenMDW/OpenMDW/refs/heads/main/1.1/LICENSE.OpenMDW-1.1
- Pagina de desarrolladores de NVIDIA Nemotron: https://developer.nvidia.com/nemotron
- Discord de NVIDIA AI: https://discord.gg/9xpKQtVvrk
- Repositorio del autor (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencia arXiv citada en los tags: arxiv:2610.12582

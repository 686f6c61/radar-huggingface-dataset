# Xylolabs/gemma-4-E2B-MLX-6bit

## Resumen

Xylolabs/gemma-4-E2B-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo google/gemma-4-E2B, publicada por Xylolabs para su uso con la libreria mlx-lm en hardware Apple Silicon. El modelo base pertenece a la familia Gemma 4 de Google, en su variante "E2B" (etiqueta del modelo base), y esta pensado para generacion de texto en local sobre ordenadores Mac con memoria unificada.

La relevancia practica de esta ficha es concreta: la cuantizacion emplea OBS/GPTQ con cuantizacion afin de 6 bits (escalas float16, group size 64/32, embeddings y cabeza a 8 bits) y el autor publica metricas de fidelidad frente a la referencia MLX BF16 (divergencia KL media de 0.004587 y 96.39 % de acuerdo top-1 en WikiText-2), lo que permite evaluar la perdida de calidad frente a las versiones de 8, 4 y 3 bits. El repositorio ocupa 3.886 GB, cabe en un Mac con 8 GB de memoria unificada y ha acumulado 1.186 descargas desde el 8 de diciembre de 2026.

No se dispone de informacion sobre arquitectura interna, numero de parametros, contexto o idiomas del modelo base en los datos proporcionados. La indicacion de la plataforma sobre el recuento de parametros sin verificar impide inferir tamano de pesos o VRAM adicionales a partir de la etiqueta "E2B".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de la familia Gemma 4 de Google) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits afines en MLX: escalas float16, group size 64/32, embeddings y cabeza a 8 bits (OBS/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria mlx-lm) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura del modelo base google/gemma-4-E2B en los datos proporcionados: no constan tipo de red, numero de capas, atencion o esquema MoE/SSM, ni detalles del entrenamiento (tokens, composicion del dataset, RLHF/DPO o cualquier innovacion tecnica).

Lo unico documentado es el proceso de cuantizacion aplicado por Xylolabs: cuantizacion afin MLX con escalas float16, group size 64/32 y embeddings y cabeza a 8 bits, realizada mediante OBS/GPTQ, que combina observacion y corregimiento de pesos con cuantizacion post-entrenamiento. El autor incluye una tabla comparativa de fidelidad frente a la referencia exacta MLX BF16 medida en mlx-lm (bos=2, fragmentos de 512 tokens: 40 fragmentos de WikiText-2, 20 de Chat y 20 de held-out). Para la variante de 6 bits los resultados son: KL media 0.004587, WikiText-2 KL 0.004603 con 96.39 % de top-1, Chat KL 0.004071 con 97.02 % de top-1 y held-out KL 0.005087 con 95.94 % de top-1.

## Capacidades

- Generacion de texto en modelos de lenguaje de la familia Gemma 4, segun la etiqueta `text-generation` del repositorio.
- Uso con la libreria `mlx-lm` (comando `mlx_lm.generate`), con instalacion fijada en la version 0.32.2.
- Variante solo texto: el autor la describe expresamente como "text-only MLX weights" de google/gemma-4-E2B.
- Compatibilidad con flujos de agente para codificacion: la model card propone un prompt de arranque para agentes que ejecutan el modelo en mlx-lm.
- No hay evidencia en los datos disponibles de soporte de tool calling, vision, audio, modo thinking ni capacidades multilingues especificas.

## Casos de uso

- Inferencia local en Mac con 8 GB de memoria unificada: es el caso principal que documenta el autor; el repositorio pesa 3.886 GB y la tabla de hardware recomienda esta variante de 6 bits para MacBook Air y Mac mini con 8 GB.
- Prototipado de pipelines de generacion de texto en Apple Silicon sin GPU dedicada, usando `mlx_lm.generate` como punto de entrada y la interfaz de libreria de mlx-lm.
- Integracion en un agente de codificacion: la model card incluye un prompt especifico para que un agente instale y ejecute el modelo, lo que permite automatizar la puesta en marcha en entornos de desarrollo.
- Ahorro de memoria y disco frente a la cuantizacion de 8 bits: la tabla de precision muestra que la version de 6 bits reduce el tamano de 4.918 GB a 3.886 GB manteniendo un 96.39 % de acuerdo top-1 en WikiText-2 y una KL media de 0.004587.
- Evaluacion comparativa de cuantizaciones: el repositorio publica BENCHMARKS.md y accuracy-by-size.csv junto con las variantes de 8, 4 y 3 bits, utiles para decidir el punto de equilibrio entre tamano y fidelidad (la caida se dispara en 3 bits, con KL de 0.176556 y 80.97 % de top-1).
- Generacion de texto offline en equipos de sobremesa con memoria unificada de 16 GB o mas, donde el autor remite a la variante de 8 bits (4.918 GB) por mayor fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo publica metricas de fidelidad de la cuantizacion frente a la referencia MLX BF16, que se incluyen a continuacion.

| Cuantizacion | Tamano | KL media | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4.918 GB | 0.002538 | 0.002460 | 97.44 % | 0.002426 | 98.08 % | 0.002728 | 97.18 % |
| Xylolabs MLX 6-bit | 3.886 GB | 0.004587 | 0.004603 | 96.39 % | 0.004071 | 97.02 % | 0.005087 | 95.94 % |
| Xylolabs MLX 4-bit | 3.160 GB | 0.027182 | 0.026901 | 92.80 % | 0.026750 | 93.04 % | 0.027896 | 92.06 % |
| Xylolabs MLX 3-bit | 2.542 GB | 0.176556 | 0.189982 | 80.97 % | 0.166531 | 82.80 % | 0.173156 | 79.23 % |

Mediciones frente a la referencia exacta MLX BF16 en `mlx-lm` (bos=2, fragmentos de 512 tokens: 40 de WikiText-2, 20 de Chat y 20 de held-out).

## Requisitos de hardware

- Memoria: 3.886 GB de pesos en disco y en memoria unificada para la variante de 6 bits.
- Equipos recomendados por el autor: MacBook Air y Mac mini con 8 GB de memoria unificada (esta variante de 6 bits); MacBook Pro y Mac Studio con 16 GB o mas para la variante de 8 bits (4.918 GB).
- GPU dedicada (A100, H100, RTX 4090): no aplica, el formato MLX y la libreria mlx-lm estan orientados a Apple Silicon; no hay informacion sobre ejecucion en GPU de NVIDIA.
- Opciones de despliegue: `mlx-lm` version 0.32.2, invocando `mlx_lm.generate --model Xylolabs/gemma-4-E2B-MLX-6bit --prompt "..."`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamano | KL media | Top-1 WikiText-2 | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Xylolabs MLX 6-bit | 3.886 GB | 0.004587 | 96.39 % | Apache 2.0 | safetensors MLX |
| Xylolabs MLX 8-bit | 4.918 GB | 0.002538 | 97.44 % | Apache 2.0 | safetensors MLX |
| Xylolabs MLX 4-bit | 3.160 GB | 0.027182 | 92.80 % | Apache 2.0 | safetensors MLX |
| Xylolabs MLX 3-bit | 2.542 GB | 0.176556 | 80.97 % | Apache 2.0 | safetensors MLX |

Comparativa dentro de la misma familia de cuantizaciones del autor. No se dispone de datos de modelos comparables de otros proveedores en la informacion proporcionada.

## Limitaciones y advertencias

- Solo texto: la model card describe los pesos como "text-only", por lo que no debe asumirse vision, audio ni otras modalidades del posible modelo base.
- Perdida de fidelidad frente a BF16: la variante de 6 bits pasa de un 97.44 % de acuerdo top-1 (8 bits) a un 96.39 %, con KL media que se situa entre 1.0x y 1.8x la de 8 bits; para tareas sensibles a la precision conviene evaluar la variante de 8 bits.
- La degradacion es no lineal a partir de 4 bits: la de 3 bits cae a 80.97 % de top-1 con KL 0.176556, por lo que no es recomendable frente a la de 6 bits.
- Atado a Apple Silicon: el formato MLX y `mlx-lm` no son la via estandar para servidores con GPU de NVIDIA; no hay documentacion de ese soporte.
- Version de la libreria restringida: la guia fija `mlx-lm==0.32.2`; no se documenta compatibilidad con otras versiones.
- Datos no disponibles en la fuente: arquitectura, parametros, contexto, idiomas y comportamiento de seguridad; cualquier evaluacion de sesgos, alucinacion o cobertura multilingue requerira probar el modelo base google/gemma-4-E2B por separado.
- Licencia Apache 2.0 del repositorio de cuantizacion; el aviso NOTICE enumera los cambios sobre el modelo base. No se detallan en los datos proporcionados condiciones adicionales del modelo base google/gemma-4-E2B, que conviene revisar en su propia ficha.
- Valoraciones sociales del repositorio: 1 like y 1.186 descargas en el momento de la consulta, lo que indica un uso limitado y poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-6bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Variante 8-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/gemma-4-E2B-MLX-3bit
- Metricas completas: BENCHMARKS.md y accuracy-by-size.csv (en el mismo repositorio)
- Guia del autor: https://modelzoo.xylolabs.com/m/gemma-4-e2b-mlx-6bit/
- Libreria mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio del metodo de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq

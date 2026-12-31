# sh0wie/NemoChonk-Nano-95B-A7B-Preview-Thinkingless-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Thinkingless-MLX es un checkpoint en formato MLX derivado de Mistral 5 Nano Preview, publicado por el usuario sh0wie. Se trata de una variante "Thinkingless" en la que se ha aplicado una edicion de rango 1, sin entrenamiento (weight-space programming), directamente sobre los pesos, de modo que el modelo funcione en MLX, oMLX y chonkmetal sin necesidad de un adaptador separado ni de compuertas de fase en tiempo de ejecucion.

El modelo parte del checkpoint base Q4-MXFP4-MTP-MLX y modifica exclusivamente seis matrices `shared_experts.w2` de capas LatentMoE (19, 22, 23, 24, 27 y 28), que se almacenan en 8 bits (Q8_G64) mediante overrides por capa en `config.json`. El resto de tensores y shards son copias sin tocar del checkpoint base. La relevancia radica en que reduce el consumo de tokens de razonamiento sin perder aciertos en las pruebas del autor: en 28 sondas de codigo, matematicas y logica mantiene 28/28 aciertos con un 31,5 % menos de tokens de razonamiento y un 26,3 % menos de tokens totales.

El nombre indica una arquitectura Mixture-of-Experts con 95B de parametros totales y A7B (aproximadamente 7B activos), aunque el recuento de parametros no esta verificado y la model card no detalla la arquitectura interna ni los datos de entrenamiento. Es un checkpoint en estado Preview, con licencia Apache 2.0 y orientado a Apple Silicon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (LatentMoE, segun la model card); detalles completos no disponibles |
| Parametros totales | 95B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | A7B, aproximadamente 7B (segun el nombre del modelo; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (base Q4-MXFP4-MTP) con 6 matrices `shared_experts.w2` en 8-bit Q8_G64 |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 73,9 GB) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura de Mistral 5 Nano Preview, descrita en la model card como Mixture-of-Experts con capas LatentMoE que incluyen `mlp.shared_experts.w2`. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO en el modelo original.

La innovacion tecnica de esta variante es una edicion de espacio de pesos de rango 1 denominada "Thinkingless", calculada en forma cerrada y ponderada por AUC sobre las capas 19, 22, 23, 24, 27 y 28. La edicion se aplica de forma permanente a los pesos, por lo que actua sobre todos los tokens y no solo dentro del bloque de razonamiento (etiquetas think). Las seis matrices modificadas se mantienen en Q8_G64 porque re-cuantizarlas a 4 bits destruye la direccion de rango 1 (coseno de 0,039 a 0,150), mientras que Q8_G64 la preserva (coseno de 0,868 a 0,963). El coste adicional es de aproximadamente 38 MB sobre los 49 GiB del checkpoint base.

## Capacidades

- Generacion de texto y razonamiento en modo "thinkingless", con reduccion del uso de tokens de razonamiento.
- Resolucion de tareas de codigo, matematicas y logica (28/28 aciertos en las sondas del autor).
- Ejecucion en Apple Silicon mediante MLX, oMLX y chonkmetal.
- Edicion de pesos de rango 1 aplicada en tiempo de carga del modelo, sin adaptadores externos.
- Compatibilidad con el checkpooint base Q4-MXFP4-MTP, del que solo difieren seis matrices.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo se distribuye en formato MLX y puede ejecutarse directamente en MLX, oMLX o chonkmetal sin adaptadores adicionales, lo que simplifica el despliegue en entornos de desarrollo sobre equipos M-series.
- Evaluacion de tecnicas de weight-space programming: permite reproducir y comparar una edicion de rango 1 aplicada a los pesos frente al checkpoint base, con los mismos 28 aciertos y menor coste de tokens.
- Optimizacion de costes de inferencia en tareas de razonamiento: la reduccion del 31,5 % en tokens de razonamiento y del 26,3 % en tokens totales permite procesar mas consultas con el mismo presupuesto de computo en cargas de codigo y matematicas.
- Investigacion sobre modos de razonamiento: sirve como referencia para estudiar el efecto de eliminar fases de pensamiento explicitas sobre la calidad final de la respuesta.
- Pruebas de agentes con presupuesto de tokens acotado: la menor generacion de tokens de razonamiento reduce el consumo total en flujos multi-paso, aunque el autor reporta una caida de 5/6 a 3/6 en Terminal-Bench 2.1 con el adaptador con compuerta.
- Validacion de cuantizacion mixta: el checkpoint sirve como caso de estudio de cuantizacion selectiva (4-bit general y 8-bit en seis matrices criticas) para evaluar el impacto en la fidelidad de la direccion de edicion.

## Benchmarks y rendimiento

Resultados publicados por el autor en Apple M4 Max de 128 GB, con `temperature=0.0` y `reasoning_effort=low`, sobre 28 sondas fuera de muestra de codigo, matematicas y logica, comparando el modelo base con la variante Thinkingless sin compuerta (equivalente a este checkpoint):

| Rama | Repo 20 | Hard 8 | Total 28 | Tokens de razonamiento | Tokens totales | Tiempo de pared |
|---|---:|---:|---:|---:|---:|---:|
| Base | 20/20 | 8/8 | 28/28 | 12.995 (1,00x) | 16.153 (1,00x) | 204,1 s |
| Thinkingless (sin compuerta) | 20/20 | 8/8 | 28/28 | 8.898 (-31,5 %, 1,46x) | 11.897 (-26,3 %, 1,36x) | 149,4 s (1,37x) |

En una comprobacion adicional de Terminal-Bench 2.1 con 6 tareas y el adaptador con compuerta, el uso de tokens cayo un 54,1 % (de 103.741 a 47.633), con 3/6 aciertos frente a 5/6 del baseline (dos timeouts de Docker/agente). No hay resultados publicados de MMLU, HumanEval, GSM8K ni de otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM unificada estimada: el autor indica un download de 49 GiB para el checkpoint base y el repo ocupa 73,9 GB; la model card cita ejecucion en Apple M4 Max de 128 GB. No se proporcionan cifras de VRAM para GPU dedicadas.
- GPU recomendadas: Apple Silicon (M4 Max de 128 GB es la configuracion citada en los benchmarks). No disponible para NVIDIA.
- GPU de consumo: no disponible; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: MLX, oMLX y chonkmetal (segun la model card). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en los 28 probes del autor, 149,4 s de tiempo de pared para la variante Thinkingless frente a 204,1 s del base (1,37x), con 8.898 tokens de razonamiento y 11.897 tokens totales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en sondas del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Thinkingless-MLX | 95B totales, A7B (segun nombre) | no disponible | 28/28, 8.898 tokens de razonamiento, 149,4 s | Apache 2.0 | MLX (este repo) |
| NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX (base) | 95B totales, A7B (segun nombre) | no disponible | 28/28, 12.995 tokens de razonamiento, 204,1 s | Apache 2.0 | MLX |
| NemoChonk-Nano-95B-A7B-Preview-Thinkingless (adaptador) | 95B totales, A7B (segun nombre) | no disponible | Mismo comportamiento con compuerta; adapter de 85,8 KiB | Apache 2.0 | chonkmetal |

No se dispone de comparativas con otros modelos de la misma categoria fuera de la familia NemoChonk/Mistral 5 Nano Preview.

## Limitaciones y advertencias

- Es un checkpoint en estado Preview, segun el propio autor.
- La edicion Thinkingless esta integrada en los pesos, por lo que se aplica a todos los tokens y no solo dentro del bloque de razonamiento (etiquetas think). Quien necesite pesos base intactos fuera de ese bloque debe usar el repo de adaptador con chonkmetal.
- La re-cuantizacion de las seis matrices `shared_experts.w2` a 4 bits destruye la direccion de edicion (coseno de 0,039 a 0,150); deben mantenerse en Q8_G64.
- En Terminal-Bench 2.1 con el adaptador con compuerta, la tasa de acierto cae de 5/6 a 3/6 por dos timeouts de Docker/agente.
- Los benchmarks son muy limitados (28 sondas) y proceden unicamente del autor, sin evaluacion independiente.
- El recuento de parametros (95B y A7B) no esta verificado y no se debe inferir tamano de pesos ni VRAM a partir de el.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni longitud de contexto.
- Licencia Apache 2.0, permisiva para uso comercial, pero sin garantia de disponibilidad ni mantenimiento del repositorio (0 descargas y 0 likes en el momento de la consulta).

## Enlaces

- Repo Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Thinkingless-MLX
- Checkpoint base: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Q4-MXFP4-MTP-MLX
- Variante con adaptador para chonkmetal: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-Thinkingless
- Paper, blog, repositorio de codigo o demo: no disponibles en la informacion proporcionada.

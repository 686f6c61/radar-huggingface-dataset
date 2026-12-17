# robrrrrt/flint-oQ3.5h

## Resumen

flint-oQ3.5h es un checkpoint cuantizado del modelo base RecursiveSI/flint, publicado por el usuario robrrrrt en Hugging Face. Se trata de una cuantizacion mixta de precision en formato oQh v2 trellis, generada con la herramienta oQ de oMLX, que reduce el peso del modelo a una media efectiva de 4,005 bits por peso y un tamano de repositorio de 19,9 GB. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 39,785 mil millones de parametros logicos, de los cuales los expertos enrutados representan el 91,0% del almacenamiento.

La relevancia de este checkpoint radica en que demuestra el uso del formato oQh trellis, que almacena la mayoria de los pesos como codigos trellis en lugar de niveles uniformemente espaciados, consiguiendo mas calidad por bit que el formato oQe estandar de MLX. El checkpoint fue producido en Linux con CUDA sobre una NVIDIA H200, pero esta pensado para ejecutarse en Apple silicon mediante oMLX 0.8.6rc2 o superior. No se han publicado resultados de benchmarks de calidad; las unicas pruebas realizadas son de carga y generacion en un Apple M5 Max de 48 GB.

Es un modelo solo de texto, sin torre de vision ni audio, y no incluye la cabeza MTP del modelo base. Su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), formato oQh v2 trellis |
| Parametros totales | 39,785 mil millones (pesos logicos) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (limite del modelo); en oMLX depende de la memoria del Mac |
| Tipos de cuantizacion | oQh v2 trellis 3-bit, 3,5-bit y 4-bit; affine 6-bit (grupo 64), affine 8-bit (grupo 128 y grupo 64), BF16; media efectiva 4,005 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh v2 trellis, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint es un transformer MoE con 39,785 mil millones de parametros logicos en bfloat16, segun la tabla de distribucion de bits del checkpoint. Los expertos enrutados concentran el 91,0% del almacenamiento (18,122 GB), mientras que la atencion, los expertos compartidos y otras capas ocupan el 6,1% (1,219 GB) y los embeddings y la cabeza de salida el 2,9% (0,577 GB). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La innovacion tecnica destacable es el formato de cuantizacion oQh v2 trellis. A diferencia de oQe, que usa niveles uniformemente espaciados, oQh almacena la mayoria de los pesos como codigos trellis, lo que conserva mas calidad por bit; el planificador oQ sigue eligiendo los bits por tensor, de modo que el archivo ocupa aproximadamente lo mismo que oQe al mismo nivel. La decodificacion es unos pocos por ciento mas lenta que oQe. El checkpoint se genero con el escritor oQh v2 de oMLX en Linux con CUDA (MLX 0.32.5.dev, NVIDIA H200 de 140 GiB, driver 580.196.07), con calibracion de 128 muestras de 512 tokens y matmul en float32 completo (`MLX_ENABLE_TF32=0`). Los expertos enrutados se almacenan como codigos trellis v2 (`tq_words`, signos de rotacion y escalas de fila por experto), y la carga requiere una version de oMLX que lea oQh v2; mlx-lm y mlx-vlm estandar no pueden cargarlo.

## Capacidades

- Generacion de texto conversacional y continuacion de texto (pipeline text-generation).
- Razonamiento y generacion de codigo: en la prueba de carga en Apple M5 Max escribio un parser de duraciones ISO-8601 funcional cuyas cinco pruebas pasaron con muestreo recomendado (temperatura 1.0).
- Soporte de contexto largo: el modelo admite hasta 256K tokens, con una cache KV de aproximadamente 3,5 GiB por cada 128K tokens en fp16.
- Compatibilidad con el servidor oMLX: streaming coherente con no-streaming, reutilizacion de cache de prefijo y offload de expertos (0.5) con la misma salida que con todos los expertos residentes.
- Solo texto: no incluye torre de vision ni de audio.
- No incluye la cabeza MTP del modelo base.
- No se dispone de informacion sobre tool calling, function calling, agentes o capacidades multilingues.

## Casos de uso

- Asistente conversacional local en Apple silicon: el checkpoint cabe completo en un Mac de 48 GB o mas (256K de contexto) y permite conversaciones multi-turno con contexto muy largo gracias a la ventana de 256K tokens y la cache de prefijo de oMLX.
- Generacion de codigo en local: el modelo produce codigo funcional (se verifico un parser ISO-8601 con pruebas propias) y puede integrarse en flujos de desarrollo en equipos Mac sin depender de la nube.
- Procesamiento de documentos largos: con 256K tokens de contexto en Macs de 48 GB o superiores, es adecuado para resumir, extraer informacion o responder preguntas sobre documentos extensos en una sola pasada.
- Despliegue con servidor oMLX: el servidor oMLX permite atender peticiones concurrentes con streaming y reutilizacion de cache de prefijo, util para prototipos de API interna.
- Evaluacion de cuantizacion trellis: sirve como caso de estudio para investigadores que quieran comparar la calidad de oQh v2 frente a oQe u otras cuantizaciones a bits bajos.
- Ejecucion con offload de expertos en equipos con menos memoria: la opcion de offload a 0.5 produce la misma salida que con todos los expertos residentes, lo que permite probar el modelo en configuraciones mas ajustadas.
- Generacion de texto por lotes en una sola maquina: el rendimiento de decodificacion medido (150-155 tokens/s en M5 Max, batch 1) lo hace viable para tareas de generacion masiva en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no hay benchmarks de calidad y que la prueba en Apple M5 Max es solo de carga y generacion. Los unicos datos de rendimiento disponibles son:

| Metrica | Valor |
|---|---|
| Tamano cargado en M5 Max (48 GB) | 18,75 GB |
| Velocidad de decodificacion (M5 Max, batch 1) | 150-155 tokens/s |
| Cache KV (fp16) | ~3,5 GiB por 128K tokens |
| Tamano del repositorio | 19,9 GB |
| Bits efectivos por peso | 4,005 |

## Requisitos de hardware

- VRAM/almacenamiento: el archivo pesa 19,9 GB; el modelo cargado ocupa 18,75 GB en el M5 Max probado. oMLX cuenta los pesos a 1,05x el tamano de archivo.
- Memoria en Apple silicon (guardia de memoria equilibrada de oMLX, contexto maximo): 24 GB no cabe; 36 GB permite 75K tokens (limite 2/3) o 176K tokens (limite 75%); 48 GB, 64 GB, 96 GB y 128 GB permiten los 256K completos. Las cifras son tokens totales entre peticiones concurrentes.
- GPU recomendadas: el checkpoint se genero en una NVIDIA H200, pero la ejecucion verificada es en Apple M5 Max (48 GB). No hay datos de ejecucion en GPU NVIDIA para este checkpoint.
- GPU de consumo: no hay informacion sobre ejecucion en RTX 4090 u otras GPU de consumo; el formato oQh v2 requiere oMLX y no es compatible con mlx-lm o mlx-vlm estandar.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (imprescindible para leer oQh v2), con servidor oMLX para streaming y cache de prefijo. En la prueba se uso la rama `feat/standalone-cuda-oqh` de robrrrrt/omlx; el oMLX upstream todavia no carga checkpoints oQh de Flint.
- Latencia y throughput: decodificacion de aproximadamente 150-155 tokens/s en Apple M5 Max (48 GB, batch 1).

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia interna del propio ecosistema oMLX, el autor menciona el formato oQe como alternativa de cuantizacion: oQe ofrece alta calidad y es el ajuste recomendado en oMLX, usa el formato MLX estandar (compatible con cualquier motor MLX que soporte el modelo) y decodifica unos pocos por ciento mas rapido que oQh; oQh busca mas calidad a bits bajos a costa de requerir oMLX y una decodificacion ligeramente mas lenta.

## Limitaciones y advertencias

- Version beta: construido con el conversor independiente Linux/CUDA de oMLX, que no es una release de oMLX; solo se probo carga y generacion en Apple silicon y no hay benchmarks de calidad.
- Requiere oMLX 0.8.6rc2 o superior; versiones anteriores no pueden cargarlo. mlx-lm y mlx-vlm estandar no pueden cargarlo.
- El oMLX upstream no carga checkpoints oQh de Flint todavia; se necesita la rama `feat/standalone-cuda-oqh` de robrrrrt/omlx.
- El checkpoint no es byte-identico a una conversion en Mac: las matmuls en CUDA se ejecutaron en float32 completo, mientras que en GPU M5-class usan TF32.
- Solo texto: sin torre de vision ni audio; tampoco incluye la cabeza MTP del modelo base.
- Riesgo de alucinacion y sesgos: no hay informacion disponible sobre sesgos conocidos ni evaluaciones de alucinacion.
- Idiomas soportados: no disponibles en la informacion.
- En decodificacion greedy (temperatura 0) el modelo no entro en bucle, pero el codigo generado en esa prueba tenia un bug de parseo (rechazaba `P1DT1H`) y fallo su propia prueba; se recomienda usar el muestreo de `generation_config.json`.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de la licencia (atribucion y aviso de cambios).
- En Macs de 24 GB no cabe; en 36 GB el contexto maximo depende del limite de GPU de macOS y puede requerir ajustar `iogpu.wired_limit_mb`.
- El recuento de parametros no esta verificado; no se debe inferir el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/robrrrrt/flint-oQ3.5h
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Repositorio oQ/oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Ultima release de oMLX: https://github.com/jundot/omlx/releases/latest
- Rama de cuantizacion CUDA: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0 (rama `feat/standalone-cuda-oqh`)
- Imagen del helper CUDA: `jundot/omlx-cuda-helper@sha256:512b97ed88b56b5e58881e329330e1184e3ec863059622b61d181bdbb4637599`
- Revision del modelo base: `2a247be0c0aec895ccb0ac7ca92229ec6df37288`

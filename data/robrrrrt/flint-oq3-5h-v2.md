# robrrrrt/flint-oQ3.5h-v2

## Resumen

flint-oQ3.5h-v2 es un checkpoint cuantizado del modelo base RecursiveSI/flint, publicado por el usuario robrrrrt. No es un modelo nuevo entrenado desde cero, sino una conversión de precisión mixta en formato oQh trellis v2, una variante propietaria del ecosistema oMLX (proyecto de jundot) que almacena la mayoría de los pesos como códigos trellis en lugar de niveles uniformes para conservar más calidad por bit.

El checkpoint ocupa 19,9 GB en disco y almacena 39,785 mil millones de pesos lógicos con una media efectiva de 4,005 bits por peso. La mayor parte de la masa (91,0 % del almacenamiento) corresponde a expertos enrutados, lo que indica que el modelo base tiene arquitectura MoE. Fue generado en Linux con CUDA sobre una NVIDIA H200 a partir de los pesos bfloat16 del modelo original, y se ha probado su carga y generación en Apple silicon con oMLX (M5 Max de 48 GB, unos 150-155 tokens/s en decodificación).

Su relevancia es acotada pero técnica: sirve como ejemplo de cuantización trellis de bajo bit para MoE y como alternativa de despliegue en Mac con ventanas de contexto muy largas (hasta 256K tokens en equipos de 48 GB o más). Es un checkpoint en estado beta, sin benchmarks de calidad publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según la distribución de pesos del checkpoint; detalles del modelo base no disponibles) |
| Parametros totales | 39,785B lógicos (según la tabla de distribución de bits del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (límite del modelo; 75K-176K en Mac de 36 GB, 256K completo en 48 GB o más) |
| Tipos de cuantizacion | oQh v2 trellis 3-bit, 3.5-bit y 4-bit; afín 6-bit (grupo 64), afín 8-bit (grupo 128 y 64), BF16; media efectiva 4,005 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato oQh v2 trellis, librería mlx (no cargable con mlx-lm ni mlx-vlm estándar) |

## Arquitectura y entrenamiento

El checkpoint deriva de RecursiveSI/flint en revisión `2a247be0c0aec895ccb0ac7ca92229ec6df37288` (pesos bfloat16). La distribución de almacenamiento muestra que el 91,0 % del espacio corresponde a expertos enrutados (18,122 GB), lo que confirma una arquitectura de mezcla de expertos; el resto se reparte entre atención, expertos compartidos y otras capas (1,219 GB) y embeddings con cabeza de salida (0,577 GB). No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

La innovación técnica está en la cuantización: el planificador oQ elige los bits por tensor y la mayoría de los pesos se guardan como códigos trellis (oQh v2: `tq_words`, signos de rotación y escalas por fila para cada experto), lo que conserva más calidad por bit que niveles uniformes a igual tamaño de archivo, a costa de una decodificación unos pocos por ciento más lenta que el formato oQe. El proceso se ejecutó con el conversor CUDA independiente de oMLX (22 commits sobre el upstream `8460f8d2`), con 128 muestras de calibración de 512 tokens y matmul en float32 completo (`MLX_ENABLE_TF32=0`). No se incluye la cabeza MTP y el checkpoint es solo texto, sin torre de visión ni audio.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Generación de código: en la prueba del autor con muestreo recomendado (temperatura 1.0) escribió un parser de duraciones ISO-8601 funcional con cinco tests superados.
- Contexto largo de hasta 256K tokens, con caché KV de aproximadamente 3,5 GiB por cada 128K tokens en fp16.
- Razonamiento multi-turno y conversación, según el pipeline declarado; no hay datos específicos sobre tool calling o function calling.
- Capacidades multilingües: no disponible.
- Sin visión ni audio en este checkpoint.
- Compatible con el servidor de oMLX: streaming coherente con no streaming, reutilización de caché de prefijo y offload de expertos (0.5) con salida idéntica a residente completo.

## Casos de uso

- Procesamiento de documentos largos en Mac: con 256K tokens de contexto en equipos de 48 GB o más, el modelo puede resumir o analizar contratos, libros técnicos o bases de código completas en una sola pasada sin trocear el texto.
- Asistente de programación local en Apple silicon: el checkpoint rinde a 150-155 tokens/s en un M5 Max de 48 GB, suficiente para autocompletado y generación de funciones en un flujo de desarrollo sin depender de la nube.
- Servidor de inferencia con oMLX: la integración con el servidor de oMLX (streaming, caché de prefijo, offload de expertos) permite atender peticiones concurrentes compartiendo un presupuesto de contexto total de 256K tokens.
- Prototipado de cuantización trellis: investigadores que estudien formatos de compresión de MoE pueden usar este checkpoint como referencia reproducible, con el detalle completo de la distribución de bits y los commits del conversor publicados.
- Evaluación de despliegue en memoria limitada: la tabla de ajuste de memoria del autor (75K-176K tokens en 36 GB, 256K en 48 GB) sirve para planificar el dimensionado de contexto según el hardware disponible.
- Generación de utilidades y scripts: el caso validado por el autor (parser ISO-8601 con tests) muestra que es apto para tareas de código autocontenidas con verificación por pruebas unitarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no hay benchmarks de calidad y que las pruebas en Apple silicon son de carga y generación, no de calidad.

Únicos datos de rendimiento publicados: decodificación de aproximadamente 150-155 tokens/s en un Apple M5 Max de 48 GB (oMLX, batch 1, guardia de memoria equilibrado); tamaño cargado de 18,75 GB; decodificación unos pocos por ciento más lenta que el formato oQe.

## Requisitos de hardware

- Tamaño en disco: 19,9 GB; tamaño cargado en memoria: 18,75 GB; la memoria cuenta los pesos a 1,05× el tamaño de archivo.
- Caché KV: aproximadamente 3,5 GiB por cada 128K tokens en fp16.
- Apple silicon (oMLX, guardia de memoria equilibrado): 24 GB no cabe; 36 GB admite 75K tokens (2/3 del límite) o 176K (75 % del límite); 48 GB, 64 GB, 96 GB y 128 GB admiten los 256K completos. Las cifras son de tokens totales entre peticiones concurrentes.
- GPU CUDA: no hay datos de inferencia publicados; el checkpoint se construyó en una NVIDIA H200 de 140 GiB con Linux x86_64 y MLX 0.32.5.dev, pero el autor solo ha probado la ejecución en Apple silicon.
- GPU de consumo: no disponible.
- Opciones de despliegue: oMLX 0.8.6rc2 o posterior (obligatorio: las versiones anteriores no cargan oQh v2); stock mlx-lm y mlx-vlm no pueden cargarlo; la rama `feat/standalone-cuda-oqh` de robrrrrt/omlx es necesaria en la prueba del autor, ya que el oMLX upstream todavía no carga checkpoints oQh de Flint.
- Ajuste de memoria: se puede ampliar el contexto subiendo `iogpu.wired_limit_mb` en macOS.

## Comparativa con modelos similares

No hay datos suficientes para comparar con alternativas concretas: no se dispone de benchmarks de calidad ni de especificaciones del modelo base (parámetros activos, entrenamiento). La única comparación interna documentada es con el formato oQe del mismo ecosistema:

| Aspecto | oQh v2 trellis (este checkpoint) | oQe |
|---|---|---|
| Formato | oQh v2 trellis, solo oMLX | MLX estándar, cualquier motor MLX compatible |
| Calidad por bit | Mayor (códigos trellis) | Alta (recomendado por oMLX) |
| Velocidad de decodificación | Unos pocos por ciento más lenta | Referencia |
| Tamaño de archivo | Aproximadamente igual a oQe al mismo nivel | Aproximadamente igual a oQh |

## Limitaciones y advertencias

- Estado beta: construido con el conversor CUDA independiente de oMLX, que no es una release oficial; solo se ha probado en Apple silicon y no hay benchmarks de calidad.
- Sin datos de sesgos, idiomas soportados ni composición del entrenamiento: no se puede evaluar su comportamiento fuera de inglés o en dominios sensibles.
- Riesgo de alucinación no medido; la decodificación greedy (temperatura 0) terminó sin bucles pero produjo código con un bug de parseo (rechazaba `P1DT1H`) que falló su propio test.
- Restricción de licencia: Apache 2.0 permite uso comercial, pero el formato oQh v2 solo se carga con oMLX 0.8.6rc2 o posterior (y en la práctica con la rama del autor, porque el upstream aún no lo soporta), lo que limita la portabilidad a otros motores.
- No incluye cabeza MTP ni torres de visión o audio; es exclusivamente texto.
- El contexto máximo real depende de la memoria del equipo: en Mac de 36 GB queda en 75K-176K tokens y en 24 GB no cabe.
- El recuento de parámetros del repo está sin verificar; las cifras de pesos lógicos provienen de la tabla del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrrrrt/flint-oQ3.5h-v2
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Proyecto oQ / oMLX: https://github.com/jundot/omlx
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- Rama del conversor CUDA: https://github.com/robrrrrt/omlx/commit/f7239fd05f872db3fd2fdc74cbbb104330be7fb0
- Detalle de compilación: `oq_build.json` en el repositorio del modelo

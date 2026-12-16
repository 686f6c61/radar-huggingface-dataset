# robrrrrt/flint-oQ2h-v2-tf32

## Resumen

flint-oQ2h-v2-tf32 es un checkpoint cuantizado del modelo base RecursiveSI/flint, publicado por el usuario robrrrrt. Se trata de una cuantizacion mixta de precision realizada con la herramienta oQ de oMLX en el formato oQh trellis v2, un esquema que almacena la mayoria de los pesos como codigos trellis en lugar de niveles uniformes para conservar mas calidad por bit. El checkpoint ocupa 13,9 GB en disco y contiene 39.785 millones de parametros logicos con un promedio efectivo de 2,785 bits por peso.

El modelo esta pensado para ejecutarse en oMLX 0.8.6rc2 o superior, una version que lee el formato oQh v2; ni mlx-lm ni mlx-vlm estandar pueden cargarlo. La distribucion de bits es mixta: los expertos enrutados del modelo MoE se almacenan en trellis de 2, 2,5 y 3 bits, mientras que atencion, expertos compartidos, embeddings y cabeza de salida usan cuantizacion afin de 8 bits o bfloat16. El autor advierte de que es una version beta construida en Linux con CUDA y no probada aun en Apple silicon, y que ha sido reemplazada por robrrrrt/flint-oQ2h, que corrige la precision de las matmuls (fp32 completo en lugar de TF32).

Su relevancia radica en que permite ejecutar un modelo MoE de casi 40.000 millones de parametros logicos en Macs de 24 a 36 GB de RAM con contextos de hasta 256K tokens, algo inviable con pesos en bfloat16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con expertos enrutados y expertos compartidos |
| Parametros totales | 39.785B (pesos logicos) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (limite del modelo) |
| Tipos de cuantizacion | oQh v2 trellis 2-bit, 2,5-bit y 3-bit; afin 8-bit grupo 128 y grupo 64; BF16; promedio efectivo 2,785 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato oQh v2, libreria mlx) |

## Arquitectura y entrenamiento

El modelo base RecursiveSI/flint es un transformer de mezcla de expertos con pesos en bfloat16. Segun el desglose de almacenamiento del checkpoint, los expertos enrutados concentran el 85,0% del espacio (10,971 GiB), mientras que atencion, expertos compartidos y otras capas ocupan el 10,2% (1,320 GiB) y embeddings y cabeza de salida el 4,7% (0,609 GiB). El checkpoint excluye la cabeza MTP (multi-token prediction) y cualquier torre no textual, por lo que es un modelo solo de texto.

La cuantizacion se realizo con el escritor oQh v2 de oMLX (`omlx_oqh` version 2) ejecutado sobre Linux con CUDA en una NVIDIA H200 de 140 GiB, usando MLX 0.32.5.dev20261126 y calibracion con 128 muestras de 512 tokens. Los expertos enrutados se almacenan como codigos trellis v2 (`tq_words`, signos de rotacion y escalas por fila y experto), no en el layout v1. El proceso de construccion sufrio un fallo al 92% (desbordamiento de `segmented_mm` en la capa 46, experto 36) que se reanudo con un commit posterior que solo cambia el recalculo de matrices de Gram no finitas. Las matmuls en float32 se ejecutaron con TF32 por defecto en CUDA, lo que motivo el reemplazo por la version fp32 completa.

## Capacidades

- Generacion de texto conversacional en un pipeline de text-generation.
- Razonamiento multi-paso y conversaciones multi-turno gracias a la ventana de contexto de hasta 256K tokens.
- Capacidad de mezcla de expertos: solo se activa una fraccion de los 39.785B parametros por token, lo que reduce el coste computacional frente a un modelo denso del mismo tamano.
- Capacidades multilingues: no disponible (no se declaran idiomas en la model card).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo thinking: no disponibles; el checkpoint es solo de texto.

## Casos de uso

- Asistente conversacional local en Mac: el checkpoint cabe en Macs de 24 GB (contexto de 23K con el limite por defecto del 2/3 de RAM, o 90K al 75%) y en Macs de 36 GB o superiores con los 256K completos, lo que permite ejecutar un MoE de 40B en hardware de consumo.
- Procesamiento de documentos largos: con 256K tokens de contexto se pueden analizar contratos, informes o bases de codigo extensas en una sola pasada sin trocear, usando el KV cache de unos 3,5 GiB por cada 128K tokens en fp16.
- Generacion de codigo asistida en local: el modelo puede integrarse en flujos de desarrollo sobre Apple silicon para autocompletado y refactorizacion, siempre que la aplicacion use oMLX 0.8.6rc2 o superior como runtime.
- Servicio de inferencia multiusuario en un Mac de 36 GB o mas: el presupuesto de contexto se reparte entre peticiones concurrentes (dos peticiones de 128K equivalen a una de 256K), lo que permite atender varias sesiones simultaneas.
- Evaluacion comparativa de cuantizacion: al ser una version temprana con TF32 y existir una version fp32 de reemplazo, sirve para medir el impacto de la precision de las matmuls en la calidad final del modelo cuantizado.
- Prototipado de agentes locales sin conexion: al ejecutarse con MLX en Apple silicon, permite experimentar con flujos de agente en entornos sin acceso a la nube, aunque no hay datos publicados sobre soporte de tool calling.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica explicitamente que no hay benchmarks de calidad todavia y que el checkpoint no ha sido probado en Apple silicon.

## Requisitos de hardware

- VRAM/RAM: el archivo pesa 13,9 GB y oMLX lo contabiliza a 1,05x (unos 14,6 GB). El KV cache consume aproximadamente 3,5 GiB por cada 128K tokens en fp16.
- Memoria de Mac y contexto maximo con el guard de memoria equilibrado de oMLX: 24 GB permite 23K tokens (limite 2/3) o 90K (limite 75%); 36, 48, 64, 96 y 128 GB permiten los 256K completos.
- GPU recomendadas: NVIDIA H200 (140 GiB) fue la usada para construir el checkpoint; para inferencia se documenta el soporte en Apple silicon mediante oMLX, aunque esta build concreta no se ha probado en Mac.
- Cabe en GPU de consumo: no hay datos especificos; el requisito minimo documentado es una Mac de 24 GB de RAM unificada.
- Opciones de despliegue: oMLX 0.8.6rc2 o superior (obligatorio para leer oQh v2). Stock mlx-lm y mlx-vlm no pueden cargarlo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card solo indica que la decodificacion oQh es unos pocos por ciento mas lenta que oQe.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| robrrrrt/flint-oQ2h-v2-tf32 | 39.785B logicos | 256K | oQh v2 trellis, 2,785 bits/peso promedio | Apache 2.0 | Beta, reemplazado |
| robrrrrt/flint-oQ2h | no disponible | no disponible | fp32 completo, imatrix fp32 | Apache 2.0 | Version recomendada por el autor |
| RecursiveSI/flint | no disponible | no disponible | bfloat16 | Apache 2.0 (heredada) | Modelo base |
| oQe (formato de oMLX) | no disponible | no disponible | MLX estandar, precision mixta | no disponible | Recomendado en oMLX, compatible con cualquier motor MLX |

La diferencia clave frente a oQe es el formato: oQe usa el formato MLX estandar y funciona en cualquier motor MLX, mientras que oQh v2 requiere oMLX y ofrece mas calidad por bit a cambio de una decodificacion algo mas lenta. Frente al modelo base en bfloat16, este checkpoint reduce el almacenamiento a 13,9 GB, a costa de la perdida propia de la cuantizacion a 2-3 bits.

## Limitaciones y advertencias

- Version beta: construida con el convertidor independiente de oMLX para Linux/CUDA, que no forma parte de una release oficial de oMLX, y sin probar en Apple silicon.
- Sin benchmarks de calidad: no hay evidencia publicada de la degradacion introducida por la cuantizacion a 2,785 bits/peso promedio.
- Reemplazada: el autor recomienda usar robrrrrt/flint-oQ2h, que corrige el uso de TF32 en las matmuls con fp32 completo y una imatrix fp32 nueva; este repositorio se conserva solo como referencia.
- Dependencia estricta de runtime: requiere oMLX 0.8.6rc2 o superior y no carga en mlx-lm ni mlx-vlm estandar.
- Solo texto: se excluyeron la cabeza MTP y cualquier torre no textual, por lo que no hay capacidades multimodales.
- Memoria en Macs pequenos: en un Mac de 24 GB el contexto queda limitado a 23K o 90K tokens segun el limite de GPU configurado; los 256K solo son alcanzables desde 36 GB.
- Riesgo de alucinacion y sesgos: no hay informacion publicada sobre sesgos ni evaluaciones de fiabilidad; al tratarse de un modelo de 2-3 bits, la probabilidad de artefactos de cuantizacion en tareas de precision (matematicas, codigo) es mayor que en el modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base RecursiveSI/flint y la ausencia de datos de entrenamiento documentados.
- Idiomas: no se declara el conjunto de idiomas soportados, por lo que el rendimiento en castellano no esta garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/robrrrrt/flint-oQ2h-v2-tf32
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Version recomendada: https://huggingface.co/robrrrrt/flint-oQ2h
- Repositorio oQ / oMLX: https://github.com/jundot/omlx
- Release de oMLX: https://github.com/jundot/omlx/releases/latest
- Pull request del formato oQh trellis: https://github.com/jundot/omlx/pull/6211
- Commit del builder: https://github.com/robrrrrt/omlx/commit/d2e1db5c6dd6b7b35ef8b4e8544eaafd11971aa1

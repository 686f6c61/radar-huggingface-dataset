# Xylolabs/Ling-3.3-flash-Strata

## Resumen

Ling-3.3-flash-Strata es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo base inclusionAI/Ling-3.3-flash —un transformer MoE de razonamiento con soporte para inglés y chino— en una única GPU NVIDIA de 24 GiB. No es un modelo nuevo ni un reentrenamiento: combina un binario de Strata v0.2.44 (un runtime alternativo a llama.cpp, extendido por Xylolabs para este modelo) con un archivo GGUF cuantizado en IQ1_M de 139,1 GB alojado en el repositorio hermano Xylolabs/Ling-3.3-flash-GGUF.

El problema que resuelve es de memoria y velocidad: el modelo original en FP8 ocupa decenas o cientos de gigabytes, y las alternativas disponibles (llama.cpp 13 con ese mismo archivo IQ1_M) rinden bastante por debajo. Según las mediciones del autor en una H200 con memoria limitada, Strata alcanza 320 tok/s de lectura y 30 tok/s de escritura con 24 GiB de VRAM, frente a 78 y 13 tok/s de llama.cpp. El repositorio pesa solo 0,5 GB porque el modelo (139,1 GB) se descarga aparte, y se distribuye bajo licencia MIT.

La relevancia es práctica: demuestra que un MoE de gran tamaño cuantizado agresivamente puede servirse desde hardware de gama consumer o profesional media (24 GiB) con decenas de tokens por segundo, a costa de exigir muchísima RAM del host (129 GiB libres para las cifras anunciadas) y de una pérdida de precisión inevitable con IQ1_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base inclusiónAI/Ling-3.3-flash); runtime Strata v0.2.44 extendido |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 8.192 tokens por defecto (configurable con `CTX`; ejemplo de 32.768) |
| Tipos de cuantizacion | IQ1_M (139,1 GB; la mas gruesa del repo GGUF) |
| Idiomas soportados | en, zh |
| Licencia | MIT (incluye librerias NVIDIA CUDA bajo sus propios terminos) |
| Formato de pesos | GGUF (cuantizacion IQ1_M), servido por Strata; llama.cpp compatible |

## Arquitectura y entrenamiento

Ling-3.3-flash-Strata no define un proceso de entrenamiento propio: es una cuantizacion y un runtime. Los pesos derivan de inclusionAI/Ling-3.3-flash, un MoE de razonamiento distribuido en inglés y chino, cuantizado a IQ1_M (1 bit efectivo por peso aproximadamente, con mezcla de escalas) para reducir el archivo a 139,1 GB. La model card no aporta datos sobre tokens de entrenamiento, composición del dataset ni técnicas de ajuste (RLHF, DPO) del modelo base; esos detalles pertenecen a la card de inclusiónAI.

La innovación del paquete está en Strata v0.2.44 y en el parche ling33-strata-v0.2.44.patch, que contiene "todos los cambios" del autor sobre esa versión. El runtime mantiene los expertos del MoE en memoria paginada (page-locked) —112,6 GiB cuando hay 24 o 48 GiB de VRAM— y solo mueve a la GPU los que se necesitan por token; de ahí los aumentos de throughput frente a llama.cpp sobre el mismo archivo. El servidor expone una interfaz compatible con la API de OpenAI en `http://127.0.0.1:8080/v1` y una UI de chat en la raíz, y atiende una petición cada vez (las demás esperan en cola). No implementa decodificación especulativa ni atención lineal; el foco está en el offloading de expertos y en el rendimiento del prefill.

## Capacidades

- Generación de texto y razonamiento (modelo base Ling-3.3-flash, orientado a reasoning).
- Multilingüe limitado a inglés y chino.
- Compatibilidad con llama.cpp para el mismo archivo GGUF (la card menciona explícitamente que para imágenes "usa el GGUF en llama.cpp", es decir, el soporte multimodal pertenece al modelo base y no a esta build de Strata, que es "text only").
- API compatible con OpenAI (`/v1`) para integrarse en clientes y agentes existentes.
- Ejecución local en una sola GPU NVIDIA de 24 GiB con offloading de expertos a RAM.
- No se documentan tool calling, function calling ni modo thinking explícito en la model card; estas capacidades dependerían del modelo base.

## Casos de uso

- Inferencia local de un MoE de razonamiento en una estación de trabajo con una RTX A5000/3090/4090 de 24 GiB: el servidor Strata permite lanzar un modelo de escala mucho mayor que la VRAM de la GPU, con 30 tok/s de escritura si el host tiene 129 GiB de RAM libres.
- Prototipado de aplicaciones en inglés y chino: la interfaz `/v1` compatible con OpenAI permite conectar clientes existentes (SDKs de Python, JavaScript) sin reescribir el código.
- Benchmarking y estudio de cuantizaciones extremas: con el mismo GGUF se puede comparar Strata contra llama.cpp 13 en KL y Top-1 (0,4167 / 78,8 % frente a 0,4246 / 78,8 %) y medir el impacto real de IQ1_M respecto a los pesos FP8 originales.
- Chat interactivo local para revisión humana de calidad de salida: el servidor incluye UI en `http://127.0.0.1:8080/` y atiende peticiones de una en una, apto para uso individual.
- Evaluación de runtimes alternativos (Strata frente a llama.cpp) en entornos de investigación que ya disponen de una H200 o A100 y quieren maximizar throughput con memoria de GPU limitada.
- Base para pruebas de regresión de calidad: el KL divergence frente a los pesos FP8 de inclusiónAI se puede recalcular para detectar degradaciones al cambiar de runtime o de cuantización.

## Benchmarks y rendimiento

Mediciones del autor en una H200 con memoria limitada, prompt de lectura de 8.192 tokens y 256 tokens generados tras un prompt de 512 tokens; llama.cpp con el mejor tamaño de batch probado:

| Memoria de GPU | Strata, lectura | llama.cpp, lectura | Strata, escritura | llama.cpp, escritura |
|---|---:|---:|---:|---:|
| 24 GiB | 320 tok/s | 78 tok/s | 30 tok/s | 13 tok/s |
| 48 GiB | 386 tok/s | 181 tok/s | 55 tok/s | 32 tok/s |
| tarjeta completa (141 GB) | 626 tok/s | 397 tok/s | 63 tok/s | 61 tok/s |

Sin suficiente RAM (menos de 129 GiB libres), los expertos se leen de fichero y la velocidad cae a 6-9 tok/s con 24 GiB y 21-23 tok/s con 48 GiB.

Precisión frente a los pesos FP8 de inclusiónAI:

| Programa | KL, chat | Top-1 |
|---|---:|---:|
| Strata | 0,4167 | 78,8 % |
| llama.cpp | 0,4246 | 78,8 % |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- GPU NVIDIA con 24 GiB de VRAM mínimo; el programa está compilado para Ampere, Ada y Blackwell pero solo se ha probado en una H200.
- Requisitos del sistema: Linux x86-64, glibc 2.38 o superior (Ubuntu 24.04) y driver NVIDIA 580.95.05 o superior.
- RAM: 129 GiB libres para las cifras anunciadas; con 24 o 48 GiB de VRAM Strata mantiene 112,6 GiB de expertos en memoria paginada.
- Inferencia en consumer GPU: sí, en tarjetas de 24 GiB (4090, 3090, A5000), aunque con fuerte dependencia de la RAM del sistema.
- Despliegue: Strata (binario de 0,5 GB más el GGUF de 139,1 GB) o llama.cpp 13 sobre el mismo archivo.
- Latencia/throughput: 30 tok/s de escritura y 320 tok/s de lectura a 24 GiB; 55 y 386 tok/s a 48 GiB.
- Una sola petición concurrente: las demás esperan en cola.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.3-flash-Strata (Xylolabs) | Cuantización IQ1_M + runtime Strata | 8.192 por defecto, configurable | 30 tok/s escritura en 24 GiB | MIT | HF, 0 descargas |
| Ling-3.3-flash (inclusionAI) | Pesos FP8 originales | no disponible | Referencia de precisión (KL 0) | MIT | HF |
| Ling-3.3-flash-GGUF (Xylolabs/llama.cpp) | Cuantizaciones GGUF, incluida IQ1_M | igual que el original | 13 tok/s escritura en 24 GiB con llama.cpp | MIT | HF |

Comparativa con familias distintas (Qwen, DeepSeek, Llama): no disponible en la información proporcionada.

## Limitaciones y advertencias

- IQ1_M es la cuantización más agresiva del modelo; la propia card advierte de que con 256 GB de RAM o más, una cuantización mayor en llama.cpp da mejores respuestas.
- Sin 129 GiB de RAM libres, el rendimiento cae de 30 a 6-9 tok/s con 24 GiB de VRAM.
- Solo texto: la model card remite a llama.cpp para tareas con imágenes; este paquete no las soporta.
- Idiomas limitados a inglés y chino; no se documenta soporte de castellano.
- Concurrencia nula: un servidor atiende una respuesta a la vez.
- Sesgos y riesgo de alucinación no documentados en la card; al tratarse de un modelo de razonamiento de gran escala con cuantización extremo, la probabilidad de errores factuales debe asumirse alta y verificarse en producción.
- Licencia MIT, permisiva para uso comercial, pero el paquete incluye bibliotecas NVIDIA CUDA sujetas a los términos de NVIDIA (ver NOTICE).
- El binario está compilado para Ampere, Ada y Blackwell pero nunca se ha ejecutado en esas arquitecturas; solo hay mediciones en H200.
- Nombre y metadatos del repo indican 0 descargas y 0 likes, creado el 27 de diciembre de 2026: es un artefacto reciente sin validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.3-flash
- Repositorio GGUF: https://huggingface.co/Xylolabs/Ling-3.3-flash-GGUF
- Strata (runtime): https://github.com/Niko1221/Strata
- Script de arranque: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata/resolve/main/serve.sh
- Parche de Strata: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata/resolve/main/ling33-strata-v0.2.44.patch
- Benchmarks completos: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata/resolve/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata/resolve/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Ling-3.3-flash-Strata/resolve/main/NOTICE

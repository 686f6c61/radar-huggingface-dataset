# TensorFold/Ergo-TFQ-Balanced-3.00bpw

## Resumen

Ergo-TFQ-Balanced-3.00bpw es una cuantizacion del modelo Amazon Ergo (1,1 billones de parametros totales, 55.000 millones activos) realizada por TensorFold mediante su metodo propietario TFQ V2. El checkpoint reduce el peso original en BF16 (2,2 TB) hasta 426,4 GiB aplicando 3,0 bits por peso exclusivamente a los expertos enrutados del MoE, manteniendo en BF16/F32 nativo todas las demas tensores (embeddings, atencion, normas, capa densa 0, routers, expertos compartidos y lm_head). El resultado es un modelo que cabe en una unica estacion de trabajo con 512 GB de memoria unificada, algo imposible tanto con el BF16 original como con la version oficial MXFP4 de Amazon (583,1 GiB).

La relevancia de esta ficha radica en que demuestra que es posible ejecutar un modelo de escala billon-en-parametros en hardware de escritorio con perdida de calidad medida y acotada. Segun la evaluacion del autor, el checkpoint supera a la version oficial MXFP4 en acuerdo Top-1 global (95,891% frente a 95,868%), en codigo, matematicas y chat, aunque queda por detras en prosa.

El modelo base Ergo es un transformer MoE con 64 capas, 256 expertos enrutados mas un experto compartido y una ventana de contexto de 1M tokens. La cuantizacion esta pensada para inferencia en Apple Silicon, CUDA y Vulkan, y se distribuye bajo la licencia open-weight de Amazon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (256 expertos enrutados + 1 experto compartido, 64 capas) |
| Parametros totales | 23.219.175.168 (dato real de safetensors del checkpoint); el modelo base declara 1,1 billones |
| Parametros activos | 55.000 millones (modelo base) |
| Longitud de contexto | 1.000.000 tokens (modelo base) |
| Tipos de cuantizacion | TFQ V2 a 3,0 bpw en expertos MoE enrutados; resto en BF16/F32 nativo |
| Idiomas soportados | Ingles (en) |
| Licencia | amazon-ergo-open-weight-license (other) |
| Formato de pesos | safetensors; shards TFQ (`.tffp5`) para expertos MoE |

## Arquitectura y entrenamiento

El modelo base Ergo es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados y un experto compartido, con 1,1 billones de parametros totales y 55.000 millones activos por token. La ventana de contexto alcanza 1M tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La cuantizacion TFQ V2 aplicada por TensorFold emplea calibracion secuencial por experto con Hessian-LDLQ-H, codificacion trellis Viterbi exacta de 65.536 estados, propagacion de segundo orden post-cuantizacion (H_down calculada a partir de las activaciones de up_proj ya cuantizadas en la etapa 1) y un pulido de coordenadas en dos pasadas ponderado por Hessian (--polish --polish-su). La calibracion uso 393.216 tokens (384 x 1024) de prosa, codigo, matematicas y chat, disjuntos del conjunto de evaluacion. Los 63 shards MoE (512 tensores enrutados cada uno) fueron verificados con XXH64 (63/63 OK).

## Capacidades

- Generacion de texto conversacional y continuacion de prosa en ingles.
- Generacion de codigo: el checkpoint obtiene 98,16% de acuerdo Top-1 en el dominio de codigo frente al BF16 de referencia.
- Razonamiento matematico: 96,68% de Top-1 en el dominio de matematicas (GSM8K).
- Dialogo multi-turno: 95,08% de Top-1 en el dominio de chat (UltraChat-200k).
- Ventana de contexto de 1M tokens en el modelo base, con margen de memoria para KV cache en configuraciones de 512 GB.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en estacion de trabajo unica: al caber en 512 GB de memoria unificada, permite desplegar un modelo de escala billon-en-parametros en un solo equipo Apple Silicon para autocompletado, revision y generacion de codigo, con 98,16% de Top-1 en el dominio de codigo.
- Razonamiento matematico asistido: el checkpoint mantiene 96,68% de Top-1 en GSM8K, adecuado para tutoria y resolucion de problemas paso a paso en entornos de investigacion.
- Chat conversacional de contexto largo: con 1M de tokens de ventana y ~85 GiB libres para KV cache en un equipo de 512 GB, permite mantener conversaciones o analisis de documentos extensos sin truncar.
- Servicio de inferencia en nodo multi-GPU: en 8x80 GB (H100/A100) ocupa ~53,3 GiB por GPU y deja ~213 GiB para KV cache, lo que permite servir lotes grandes con contexto largo en produccion.
- Investigacion sobre cuantizacion: sirve como referencia reproducible para estudiar el impacto de TFQ V2 a 3,0 bpw frente a MXFP4 y BF16, con metricas KL, Top-1 y PPL por dominio publicadas.
- Evaluacion comparativa de modelos MoE: util para equipos que necesitan comparar el comportamiento de un MoE de 1,1T en dominios de codigo, matematicas y chat sin disponer de un clúster de 2,2 TB.
- Despliegue en Apple Silicon y Vulkan: los tags del repositorio indican soporte para apple-silicon, cuda y vulkan, lo que facilita prototipado en hardware de escritorio antes de escalar a servidores.

## Benchmarks y rendimiento

Evaluacion del autor sobre 65.472 tokens de prediccion estrictamente reservados (64 x 1024), con log-probabilidades FP64 sobre el vocabulario completo de 262.144 tokens, comparando contra el BF16 de referencia y el MXFP4 oficial de Amazon.

| Modelo | Tamano en disco | Cabe en 512 GB | KL global | Top-1 global | Top-5 global | PPL global | Delta PPL vs BF16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Amazon-FMR/Ergo-bf16 (referencia) | 2.200 GiB | No | 0,000000 | 100,00% | 100,00% | 2,94176 | — |
| Amazon-FMR/Ergo (MXFP4 oficial) | 583,1 GiB | No | 0,027034 | 95,868% | 99,881% | 2,95855 | +0,571% |
| TensorFold/Ergo-TFQ-Balanced-3.00bpw | 426,4 GiB | Si | 0,030438 | 95,891% | 99,881% | 2,97439 | +1,109% |

Desglose por dominio frente al BF16 de referencia:

| Dominio | Metrica | TFQ-Balanced (426,4 GiB) | MXFP4 oficial (583,1 GiB) | BF16 referencia |
|---|---|---:|---:|---:|
| Codigo | KL / Top-1 / PPL | 0,008076 / 98,16% / 2,4785 | 0,008528 / 97,89% / 2,4791 | 2,4822 |
| Matematicas | KL / Top-1 / PPL | 0,021595 / 96,68% / 2,3321 | 0,025894 / 96,13% / 2,3418 | 2,3217 |
| Chat | KL / Top-1 / PPL | 0,029807 / 95,08% / 5,0602 | 0,036908 / 94,32% / 5,0424 | 5,0567 |
| Prosa | KL / Top-1 / PPL | 0,062273 / 93,65% / 2,6760 | 0,036808 / 95,13% / 2,6172 | 2,5699 |

## Requisitos de hardware

- VRAM estimada: 426,4 GiB totales (378,87 GiB de expertos MoE cuantizados + 47,50 GiB de tensores no MoE en BF16/F32).
- Estacion de trabajo unificada: cabe en un unico equipo Apple Silicon o workstation con 512 GB de memoria unificada, dejando ~85 GiB para KV cache.
- Nodo multi-GPU de 80 GB: 6x80 GB u 8x80 GB (H100/A100), con ~53,3 GiB por GPU en el caso de 8 GPUs y ~213 GiB totales libres para KV cache de contexto largo.
- Nodo multi-GPU de 192 GB: 3x192 GB o 4x192 GB (B200/MI300X), con ~107-142 GiB por GPU y margen amplio para lotes grandes y contexto de 1M.
- GPU de consumo: no cabe en ninguna GPU consumer individual (RTX 4090, 24 GB) por el tamano del checkpoint.
- Opciones de despliegue: el repositorio incluye shards TFQ (`.tffp5`) y herramientas del ecosistema TensorFold/TFQ; los tags indican soporte para apple-silicon, cuda y vulkan. Soporte explicito de vLLM, llama.cpp, Ollama o TGI: no disponible en la informacion proporcionada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano en disco | Top-1 global | Licencia | Cabe en 512 GB |
|---|---|---:|---:|---:|---|---|
| TensorFold/Ergo-TFQ-Balanced-3.00bpw | 1,1T totales / 55B activos | 1M | 426,4 GiB | 95,891% | amazon-ergo-open-weight-license | Si |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1T totales / 55B activos | 1M | 583,1 GiB | 95,868% | amazon-ergo-open-weight-license | No |
| Amazon-FMR/Ergo-bf16 | 1,1T totales / 55B activos | 1M | 2.200 GiB | 100,00% (referencia) | amazon-ergo-open-weight-license | No |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- La evaluacion de calidad es la publicada por el propio autor de la cuantizacion; no se dispone de validacion independiente.
- El dominio de prosa es el unico donde el checkpoint queda por detras del MXFP4 oficial (Top-1 93,65% frente a 95,13%, KL 0,062273 frente a 0,036808), por lo que tareas de generacion literaria o texto libre pueden degradarse mas.
- Modelo unicamente en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de factualidad en la informacion disponible.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia amazon-ergo-open-weight-license es de tipo "other"; es necesario revisar el archivo LICENSE.md del repositorio antes de cualquier uso comercial.
- El checkpoint depende de las herramientas del ecosistema TensorFold/TFQ para cargar los shards `.tffp5`; no se confirma compatibilidad con runtimes de inferencia estandar.
- El campo de parametros totales del checkpoint (23.219.175.168) no concuerda con el tamano declarado del modelo base (1,1T); conviene verificar la integridad de los safetensors antes de desplegar.
- El repositorio tiene 0 descargas y 1 like en el momento de la ficha, lo que indica ausencia de validacion por parte de la comunidad.
- No cabe en GPUs de consumo; el despliegue requiere hardware de gama alta o estaciones con memoria unificada.

## Enlaces

- Hugging Face: https://huggingface.co/TensorFold/Ergo-TFQ-Balanced-3.00bpw
- Modelo base BF16: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Version oficial MXFP4: https://huggingface.co/Amazon-FMR/Ergo
- Blog de lanzamiento de Amazon Ergo: https://www.aboutamazon.com/amazon-ergo
- Repositorio TensorFold: https://github.com/ashhart/TensorFold
- Repositorio TFQ: https://github.com/ashhart/TFQ
- Licencia: https://huggingface.co/TensorFold/Ergo-TFQ-Balanced-3.00bpw/blob/main/LICENSE.md

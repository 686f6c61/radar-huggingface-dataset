# Xylolabs/Muse-Glimmer-1.5-30B-GGUF

## Resumen

Muse-Glimmer-1.5-30B-GGUF es la distribucion cuantizada en formato GGUF del modelo multimodal Muse Glimmer 1.5 30B, desarrollado por Meta Superintelligence Labs y convertida por Xylolabs para su uso con llama.cpp. Se trata de un transformer causal denso de aproximadamente 29.600 millones de parametros (27.854.794.240 segun los metadatos del Hub), acompanado de un codificador de percepcion dedicado que permite entrada conjunta de texto, imagen y video. El modelo esta orientado a flujos de trabajo agenticos y generacion de codigo, con enfasis en despliegue local eficiente.

La relevancia de esta publicacion radica en que ofrece variantes cuantizadas desde IQ2_XXS hasta Q8_0, con metricas de degradacion (KL medio y Top-1 frente a BF16) medidas con `llama-perplexity`, lo que permite elegir el nivel de compresion segun la memoria disponible. Ademas, el repositorio incluye un proyector multimodal (`mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf`, 2.055 GB) y un borrador de decodificacion especulativa (`dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`, 1.697 GB) basado en DFlash-2 de Meta.

El modelo declara soporte de contexto de hasta 1 millon de tokens en la model card del modelo base (las builds GGUF documentan ventanas practicas de 32K, 64K y 256K segun memoria), licencia Apache-2.0 y capacidades de razonamiento mas conciso y secuencias de llamadas a herramientas mas breves que la version 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepcion (multimodal) |
| Parametros totales | 29.6B (27.854.794.240 segun metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | Hasta 1M+ tokens en el modelo base; builds GGUF documentadas para 32K, 64K y 256K segun memoria |
| Tipos de cuantizacion | IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (Q2_K retirada) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con proyector mmproj separado para imagen |

Datos adicionales del repositorio: tamano total del repo 196.3 GB, dimension oculta del modelo base 665 (segun la tabla de la model card, valor truncado en la informacion disponible), 59.221 descargas y 4 likes en el momento de la consulta.

## Arquitectura y entrenamiento

Muse Glimmer 1.5 se construye sobre la arquitectura de Muse Glimmer 1.0: un transformer causal denso con un codificador de percepcion dedicado que acepta entradas de imagen y video de forma nativa. La model card indica que la version 1.5 mantiene el mismo tamano (aproximadamente 29.6B parametros, incluido el codificador de vision) mientras mejora las capacidades agenticas y de codigo, la eficiencia del razonamiento, el manejo de contexto largo y la velocidad de inferencia local. La dimension oculta indicada es 665 (dato tal cual aparece en la informacion disponible, aparentemente truncado).

Entre las innovaciones tecnicas destacadas figuran el entrenamiento extendido en contexto para soportar mas de 1 millon de tokens, la destilacion con conciencia de cuantizacion (quantization-aware distillation) y la decodificacion especulativa mediante el borrador DFlash-2 de Meta. Este ultimo, empaquetado como `dflash-Muse-Glimmer-1.5-30B-Q4_K_M.gguf`, logra con longitud de borrador 7 una aceleracion de 1.30x en codigo y 1.55x en chat frente al objetivo GSQ-RCO Q3_K_XL. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `image-text-to-text`, tag `conversational`).
- Razonamiento y resolucion de tareas complejas con trazas de razonamiento mas concisas que en la version 1.0, segun la model card.
- Generacion y asistencia de codigo, con enfasis declarado en tareas de programacion complejas y flujos multi-paso.
- Uso de herramientas y function calling, con secuencias de llamadas a herramientas mas breves y menor sobrecoste computacional.
- Capacidades agenticas y razonamiento multi-paso para tareas encadenadas.
- Entrada multimodal nativa de imagen y video mediante el proyector `mmproj-Muse-Glimmer-1.5-30B-Q8_0.gguf` (2.055 GB).
- Manejo de contexto largo (hasta 1M+ tokens en el modelo base; ventanas practicas documentadas de 32K, 64K y 256K en las builds GGUF segun VRAM).
- Compatibilidad con decodificacion especulativa via DFlash-2 en llama.cpp.
- Compatibilidad con servidores de endpoints (`endpoints_compatible` segun tags del Hub).

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto extenso (hasta 256K tokens en builds GGUF de 32 GB o mas), lo que permite mantener el historial completo de una sesion sin truncar; la licencia Apache-2.0 facilita el despliegue comercial.
- Generacion de codigo en produccion: soporta tool calling y razonamiento agentico, por lo que puede integrarse en pipelines de CI/CD o entornos de asistencia al desarrollador donde el modelo invoque herramientas (ejecucion de tests, lectura de repositorios) y mantenga contexto de codigo extenso.
- Agentes autonomos de varios pasos: la combinacion de razonamiento conciso y secuencias de llamadas a herramientas mas breves reduce el coste por tarea en flujos agenticos desplegados en local.
- Analisis de documentos tecnicos con imagenes: gracias al proyector multimodal puede procesar capturas, diagramas o paginas escaneadas junto con texto para extraer informacion estructurada.
- Asistentes de investigacion sobre video e imagen: el soporte nativo de imagen y video permite construir herramientas de analisis de contenido visual junto con preguntas en lenguaje natural.
- Despliegue local en estacion de trabajo: con cuantizaciones IQ2_XXS (8.0 GB) o IQ3_XXS (11.1 GB) cabe en GPUs consumer de 12-16 GB, habilitando prototipado y uso offline sin dependencia de la nube.
- Servidor de inferencia autoalojado: mediante `llama-server` con `-fa on` y `--jinja` se expone una API compatible con OpenAI, adecuada para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

Metricas de cuantizacion publicadas por el autor (medidas con `llama-perplexity` frente a BF16 en WikiText-2, chat y texto reservado):

| Cuantizacion | Fichero (GB) | En la tarjeta (GB) | KL medio | Top-1 |
|---|---:|---:|---:|---:|
| IQ2_XXS | 7.955 | 7.43 | 0.480199 | 79.06% |
| IQ2_XS | 8.714 | 8.19 | 0.420845 | 81.36% |
| IQ2_S | 9.131 | 8.60 | 0.397351 | 82.36% |
| IQ2_M | 9.844 | 9.32 | 0.161240 | 87.63% |
| IQ3_XXS | 11.142 | 10.41 | 0.122332 | 89.63% |
| IQ3_S | 12.511 | 11.78 | 0.101049 | 91.65% |
| Q3_K_M | 13.680 | 12.95 | 0.077930 | 92.74% |
| IQ4_XS | 15.218 | 14.45 | 0.052114 | 94.35% |
| Q4_K_S | 15.686 | 14.75 | 0.084956 | 93.90% |
| Q4_K_M | 16.935 | 16.00 | 0.063996 | 94.48% |
| Q5_K_M | 19.194 | 18.26 | 0.035879 | 96.17% |
| Q6_K | 22.864 | 21.75 | 0.020462 | 97.51% |
| Q8_0 | 29.613 | 28.17 | 0.012813 | 98.30% |

Notas adicionales del autor: en doce tipos de texto fuera del entrenamiento, el KL cae en IQ2_M (36%), IQ3_XXS (31%), IQ3_S (25%), Q3_K_M (24%), IQ4_XS (14%) y Q4_K_S (11%). IQ4_XS supera a Q4_K_S y Q4_K_M en el texto de chat de la tabla. Aleman, ruso y coreano son los idiomas que menos ganan.

Rendimiento con decodificacion especulativa: con longitud de borrador 7, el objetivo GSQ-RCO Q3_K_XL corre 1.30x (codigo) a 1.55x (chat) mas rapido.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Segun la tabla del autor, seleccionando el fichero de menor KL medio que cabe junto con KV cache, proyector de imagen y 1 GB de buffers:
  - 12 GB de VRAM: IQ2_XXS (8.0 GB), contexto 32K.
  - 16 GB de VRAM: IQ3_XXS (11.1 GB), contexto 64K.
  - 24 GB de VRAM: Q5_K_M (19.2 GB), contexto 64K.
  - 32 GB de VRAM: Q6_K (22.9 GB), contexto 256K.
  - 48 GB o mas: Q8_0 (29.6 GB), contexto 256K.
- El proyector multimodal ocupa 2.055 GB adicionales (mmproj Q8_0).
- El borrador especulativo DFlash-2 Q4_K_M ocupa 1.697 GB adicionales.
- Cabe en GPUs consumer: si, con IQ2_XXS o IQ3_XXS en tarjetas de 12-16 GB; con Q5_K_M en tarjetas de 24 GB (RTX 4090, RTX 3090).
- Despliegue: llama.cpp (`llama-server` con `-hf`, `-ngl 99`, `-fa on`, `--jinja`). Otras opciones como vLLM, TGI u Ollama no se mencionan en la informacion disponible para este formato.
- Latencia y throughput: no disponibles en cifras absolutas; las unicas cifras publicadas son los factores de aceleracion por decodificacion especulativa (1.30x a 1.55x).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/Muse-Glimmer-1.5-30B-GGUF | 29.6B (dense) | Hasta 1M+ en base; 32K-256K en GGUF | Apache-2.0 | GGUF | Distribucion cuantizada del base multimodal |
| meta-models/Muse-Glimmer-1.5-30B | 29.6B (dense) | Hasta 1M+ | Apache-2.0 | BF16 | Checkpoint base original |
| Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF | 29.6B (dense) | no disponible | Apache-2.0 | GGUF | Objetivo usado en pruebas de decodificacion especulativa |
| meta-models/Muse-Glimmer-1.5-30B-assistant (DFlash-2) | no disponible | no disponible | no disponible | GGUF (draft) | Borrador especulativo, no un modelo autonomo |

No se dispone en la informacion proporcionada de datos sobre modelos comparables de otros proveedores (por ejemplo, familias de 30B contemporaneas) ni de sus resultados de benchmarks, por lo que la comparativa se limita a variantes de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; la evaluacion de sesgos queda a cargo del usuario.
- Riesgo de alucinacion: no cuantificado; el modelo es generativo y no se ofrecen tasas de alucinacion medida.
- Rendimiento en idiomas: la model card indica que aleman, ruso y coreano son los idiomas con menor ganancia tras cuantizacion; los idiomas soportados no estan listados en los metadatos del Hub.
- Cuantizacion: las variantes por debajo de 4.5 bpw (marcadas con asterisco) presentan degradacion notable; por ejemplo IQ2_XXS alcanza solo 79.06% de Top-1. El autor recomienda elegir el fichero de menor KL que quepa en memoria.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el repositorio advierte de ficheros adicionales `USAGE_POLICY.md` y `NOTICE` que deben revisarse antes de desplegar.
- Soporte en motores: la informacion del repositorio menciona una guia temporal de inicio hasta que llegue soporte nativo de Muse Glimmer 1.5 a los motores upstream, lo que implica riesgo de incompatibilidades en herramientas distintas de llama.cpp.
- Ficheros actualizados: existen reconstrucciones recientes (29-12-2026) de IQ2_M, IQ3_XXS, IQ3_S, Q3_K_M, IQ4_XS y Q4_K_S; las descargas antiguas deben repetirse.
- Entrada multimodal: el proyector mmproj debe descargarse aparte; sin el, el modelo solo funciona como text-only.
- Decodificacion especulativa: requiere `--no-mmproj` en el ejemplo del autor, lo que sugiere incompatibilidad entre el borrador DFlash-2 y el proyector multimodal en esa configuracion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de inicio del modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Coleccion Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Borrador DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Variante GSQ-RCO: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-GSQ-RCO-GGUF
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repo de herramientas Xylolabs (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- arXiv (tags del repo): 2504.13181 y 2609.19969

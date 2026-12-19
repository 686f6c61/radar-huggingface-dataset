# OpenDeaf/OpenDeaf1-35B-A3B-Pro

## Resumen

OpenDeaf1-35B-A3B-Pro es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por OpenDeaf, con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Se construye como un ajuste fino (post-training) del modelo base Qwen/Qwen4-35B-A3B, orientado a un dominio muy especifico: la extraccion semantica de eventos dirigidos, la consistencia gramatical en cantonés y el procesamiento de documentos civicos oficiales en escenarios aislados (air-gapped).

El modelo destaca por su enfoque en lenguaje de signos de Hong Kong (HKSL), cantonés y un pipeline documental limpio de codigo abierto (Apache-2.0) que permite procesar PDF oficiales en aproximadamente 20,6 ms. Su entrenamiento se realizo en BF16 sin cuantizar sobre una unica NVIDIA DGX Spark de 128 GB de memoria unificada en 77 minutos, lo que lo convierte en un caso practico de ajuste fino de un MoE de gran tamano en hardware de escritorio.

La relevancia actual radica en su combinacion de licencia permisiva (Apache-2.0), soporte multilingue declarado (cantonés, chino, ingles y multilingue) y un enfoque de verificacion bidireccional con puerta de abstencion, pensado para entornos donde la trazabilidad y la exactitud numerica son criticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, 256 expertos enrutados + 40 expertos compartidos |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (aproximadamente 3.000 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 sin cuantizar en entrenamiento; referencia a Q4 (~20 GB) en inferencia |
| Idiomas soportados | yue (cantonés), zh (chino), en (ingles), multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (33 shards, 105,84 GiB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 256 expertos enrutados y 40 expertos compartidos, con un vocabulario de 248.077 tokens compartido con los modelos hermanos OpenDeaf1-4B y OpenDeaf1-0.8B. El post-entrenamiento se realizo en BF16 puro sin cuantizar sobre una unica NVIDIA DGX Spark con 128 GB de memoria unificada, completandose en 77 minutos sin valores NaN.

La innovacion tecnica principal es la ingenieria de entrenamiento en una sola maquina: se utilizo offload de la tabla Per-Layer Embedding (PLE) de 38,15 GiB desde NVMe mediante `os.pread`, con 0,00 GiB de RAM ocupada, y se eliminaron 2,43 GiB de pesos de vision/MTP no utilizados, dejando 65,26 GiB de parametros activos. Se aplico disciplina de cache de paginas con `posix_fadvise(POSIX_FADV_DONTNEED)` por shard, logrando una carga en 122,85 s con un pico de CUDA de 71,91 GB. El ajuste fino incluye tecnicas de SimPO (segun los tags del modelo) y un pipeline documental `opendeaf_doc_translator` con indexado no destructivo de PII (PCPD), numeros racionales exactos en base 10.000 sin punto flotante y procedencia inmutable de codigo fuente Unicode.

## Capacidades

- Generacion de texto y clasificacion gramatical en cantonés, chino, ingles y multilingue (60 idiomas en pruebas declaradas).
- Extraccion estructurada de eventos dirigidos (directed-event extraction) con F1 estricto de 0,8059 sobre 833 frases.
- Razonamiento sobre estado gramatical y direccion de actor en 60 idiomas.
- Procesamiento de documentos civicos oficiales (PDF, DOCX, HTML) mediante pipeline limpio con verificacion bidireccional V1-V6 y puerta de abstencion.
- Manejo exacto de numerales racionales y fechas en documentos oficiales.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales: enfoque en lenguaje de signos HKSL (Hong Kong Sign Language), modo air-gapped y verificador bidireccional con abstencion.

## Casos de uso

- Procesamiento de documentos civicos oficiales: el modelo, junto con el pipeline `opendeaf_doc_translator`, puede parsear PDF oficiales del gobierno de Hong Kong (por ejemplo, la guia de vales de salud para mayores del Departamento de Salud) en aproximadamente 20,6 ms, extrayendo bloques estructurales, clausulas y obligaciones numericas verificadas.
- Extraccion de eventos en dominios regulados: gracias a su F1 estricto de 0,8059 en 833 frases y solo 2 pares actor-receptor erroneos, es adecuado para pipelines de extraccion estructurada donde la precision en relaciones dirigidas es critica.
- Atencion al publico en cantonés: el modelo alcanza 360/360 en estado gramatical en cantonés y 356/360 en 60 idiomas, lo que lo hace util para clasificacion y generacion en conversaciones con hablantes de cantonés y comunidades multilingues.
- Traduccion y adaptacion a lenguaje de signos HKSL: el modelo forma parte de la familia OpenDeaf1, con soporte declarado para HKSL y un pipeline hacia `OpenDeaf1-Motion-32M-Fast` y `OpenDeaf1-VAE-10M` para generar salidas a 30 FPS en formato `.od3m`.
- Despliegue en entornos air-gapped: la licencia Apache-2.0, el formato safetensors y la ausencia de dependencias externas en el pipeline documental permiten su uso en instalaciones aisladas sin conexion.
- Verificacion de consistencia gramatical en produccion: con un verificador bidireccional V1-V6 y puerta de abstencion, el modelo puede integrarse en sistemas de control de calidad de textos multilingues donde se requiera abstenerse ante incertidumbre.
- Clasificacion de direccion de actor en 60 idiomas: con 344/360 (95,6%) en la prueba de direccion de actor, es util para sistemas de analisis de discurso y atribucion de acciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados):

| Modelo | Cant. Status Orig /360 | Cant. Status Cant /360 | Cant. Status Both /360 | 60-Lang Status /360 | Natural /178 | Spoken F1 (107) | Directed-Event F1 (833) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (base) | 357 | 353 | 351 | 342 (57 NOT_YET) | 169 | 0,2083 | 0,3506 |
| OpenDeaf1-35B-A3B-Pro | 359 | 360 | 359 | 356 (58 NOT_YET) | 170 | 0,7470 | 0,8059 |

Desglose adicional declarado:

| Prueba | Resultado |
|---|---|
| Cantonés, estado gramatical (redaccion cantonesa) | 360/360 (100%) |
| Cantonés, estado gramatical (ambas redacciones) | 359/360 (99,7%) |
| Pares minimos exactos `冇` vs `仲未` | 60/60 |
| 60 idiomas, estado gramatical | 356/360 (98,9%), conteo por clase [60, 59, 58, 59, 60, 60] |
| 60 idiomas, direccion de actor | 344/360 (95,6%) |
| Extraccion de eventos dirigidos (833) | F1 estricto 0,8059 (723/833 exactos, F1 gramatical 0,9738, 2 pares actor-receptor erroneos) |
| PDF oficial real (4 paginas, 853 KB) | 20,6 ms, 11 bloques, 190 clausulas, 129 obligaciones numericas verificadas |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 20 GB en cuantizacion Q4 segun la model card; el modelo completo en BF16 ocupa 105,84 GiB (33 shards safetensors).
- GPU recomendadas: NVIDIA DGX Spark (128 GB de memoria unificada) fue la plataforma de entrenamiento; para inferencia en Q4 se requiere una GPU con al menos 24 GB de VRAM.
- Cabe en GPU de consumo: si, en GPUs de 24 GB o superiores (por ejemplo, RTX 4090) con cuantizacion Q4.
- Opciones de despliegue: vLLM (libreria declarada en la model card), llama.cpp, Ollama y TGI como opciones compatibles con safetensors/GGUF.
- Latencia y throughput estimados: no disponible para el modelo de lenguaje; el pipeline documental reporta 20,6 ms para un PDF de 4 paginas, y los modelos auxiliares de movimiento reportan 36,5 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenDeaf1-35B-A3B-Pro | 35B totales / 3B activos | no disponible | F1 0,8059 en eventos dirigidos; 100% en estado gramatical cantones | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | F1 0,3506 en eventos dirigidos; 357/360 en cantonés | no disponible en la informacion | Hugging Face |
| OpenDeaf1-4B | 4B | no disponible | no disponible | no disponible en la informacion | Hugging Face (mencionado) |
| OpenDeaf1-0.8B | 0,8B | no disponible | no disponible | no disponible en la informacion | Hugging Face (mencionado) |

## Limitaciones y advertencias

- Validacion humana: la model card declara explicitamente `"human_or_deaf_validation": false`; la validacion formal con firmantes sordos ciegos y interpretes certificados de HKSL esta abierta en https://opendeaf.ai/eval/.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: no se han publicado datos especificos; el modelo incorpora una puerta de abstencion y verificador bidireccional V1-V6 para mitigarlo en el pipeline documental.
- Limitaciones de contexto o idioma: la longitud de contexto no esta disponible; el soporte se centra en cantonés, chino, ingles y multilingue (60 idiomas en pruebas), con un vocabulario especifico de 248.077 tokens.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; no se declaran restricciones adicionales.
- Caveats para produccion: los resultados de benchmarks estan declarados por el autor y no verificados (`verified: false`); el modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica una validacion comunitaria practicamente inexistente; el pipeline depende de modelos auxiliares (OpenDeaf1-Motion-32M-Fast, OpenDeaf1-VAE-10M) para el flujo completo de lenguaje de signos.

## Enlaces

- Hugging Face: https://huggingface.co/OpenDeaf/OpenDeaf1-35B-A3B-Pro
- Evaluacion abierta: https://opendeaf.ai/eval/
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

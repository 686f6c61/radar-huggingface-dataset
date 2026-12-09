# samcharles93/Qwen4-35B-A3B-MCF

## Resumen

Qwen4-35B-A3B-MCF es una distribucion cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, empaquetada en formato MCF (Model Container Format) por el desarrollador independiente samcharles93 para su motor de inferencia Mantle. El modelo base es un transformer MoE multimodal (image-text-to-text) de 35.000 millones de parametros totales con 3.000 millones activos por token, disenado para generacion de texto, razonamiento y comprension de imagenes. Esta build reduce el checkpoint original de BF16 (106 GiB, o 60,77 GiB con PLE en BF16) hasta 33,35 GiB mediante cuantizacion mixta selectiva por grupo de tensores.

La relevancia de esta ficha reside en que demuestra una estrategia de cuantizacion granular: los expertos MoE enrutados y los embeddings n-gram por capa (PLE) se comprimen a 4 bits no uniforme, el tronco denso a 8 bits, y los tensores sensibles (normas, routers, embeddings de tokens, cabezas visuales y MTP) se conservan en BF16. El resultado es un contenedor que cabe en VRAM consumer modesta con streaming de expertos desde RAM, manteniendo una fidelidad alta respecto al BF16 de referencia (99,21% de coincidencia top-1 y KL medio de 0,01031).

No se dispone de informacion sobre la composicion del dataset de entrenamiento, la longitud de contexto nativa ni los idiomas soportados en la documentacion proporcionada; se indica como no disponible en las secciones correspondientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con atencion hibrida lineal/completa, hiper-conexiones y embeddings n-gram por capa (PLE) |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | nq4-32 (4 bits no uniforme, 16 niveles, escalas BF16 por grupo), q8 (8 bits simetrico por bloques), bf16 (keep), tq-64/128/256 (ternario 1,58 bits), nvfp4/mxfp8 (nativos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MCF v1.4 (aligned64), 33,35 GiB, 1.466 tensores |
| Tamano del contenedor | 35.812.424.672 bytes (33,35 GiB) |
| Hash de integridad | BLAKE3 root `dd9fd7437fe952a0feb3a3c811ebb6cc2c242f3b3a059ff0430a9f65e91d729c` |
| Modelo base | Qwen/Qwen4-35B-A3B (commit `c93e56b88723044caa5fb44d752795e41f7a0cc8`) |
| Runtime requerido | Mantle (build `main`, `95e9a17+`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura transformer con mezcla de expertos (MoE) enrutada: 40 capas con 256 expertos por capa en los grupos cuantizados, mas 40 expertos compartidos (shared_expert) en el tronco denso. Incorpora atencion hibrida que combina capas de atencion lineal y atencion completa, hiper-conexiones y un mecanismo de embeddings n-gram por capa (PLE) distribuido en 128 shards. Ademas incluye pesos `visual.*` para entrada de imagenes y pesos `mtp.*` (multi-token prediction). La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; esos datos figuran como no disponibles.

La innovacion principal de esta build es la cuantizacion selectiva por grupo: los 80 tensores de expertos MoE enrutados (16,88 GiB) y los 128 shards PLE (10,73 GiB) se comprimen con nq4-32, un esquema de 4 bits no uniforme con tabla de 16 niveles y escalas BF16 por grupo ponderadas por importancia de activacion (calculadas con `mantle probe --importance-out`). El tronco denso (self_attn, linear_attn, shared_expert, lm_head; 413 tensores, 2,23 GiB) pasa a q8. Se preservan intactos en BF16 los pesos visuales (333 tensores, 851,79 MiB), MTP (31 tensores, 1,60 GiB), embed_tokens (970 MiB), normas, routers, hiper-conexiones y tensores de control (477 tensores, 120,93 MiB). El soporte de PLE cuantizado con zero-copy por shard requiere Mantle `95e9a17+`.

## Capacidades

- Generacion de texto conversacional multi-turno (tag `conversational`).
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4.
- Comprension de imagenes y texto (pipeline `image-text-to-text`, pesos `visual.*` en BF16).
- Generacion de codigo (el ejemplo de la model card solicita una busqueda binaria iterativa en Rust).
- Prediccion multi-token (pesos `mtp.*` conservados, aunque el soporte de MTP aun no esta activo en el runtime segun la model card).
- Capacidades de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU consumer: el contenedor de 33,35 GiB permite ejecutar un MoE de 35B en una RTX 3060 de 12 GiB colocando 20 de 40 capas MoE en GPU y transmitiendo el resto desde RAM (16,79 GiB de RSS), con 13,1 tok/s de decodificacion.
- Prototipado de asistentes multimodales en local: la conservacion de los pesos `visual.*` en BF16 permite procesar entradas de imagen y texto sin reempaquetar el contenedor, util para demos de captioning o VQA en entornos sin GPU de datacenter.
- Generacion de codigo en flujos de desarrollo: el modelo responde a prompts de programacion (ejemplo oficial en Rust) y puede integrarse en scripts de Mantle para tareas de autocompletado o explicacion de codigo.
- Evaluacion de tecnicas de cuantizacion: el contenedor sirve como referencia reproducible para medir el impacto de nq4-32 frente a BF16 mediante `mantle compare`, con metricas KL y coincidencia top-1 documentadas.
- Experimentacion con atencion hibrida y PLE: investigadores pueden estudiar el comportamiento de la atencion lineal/completa y los embeddings n-gram cuantizados en un runtime abierto (Mantle) sin necesidad de infraestructura de gran escala.
- Inferencia en CPU con aceleracion AVX-VNNI: en un portatil con i5-12500H y RTX 3050 de 4 GiB se obtienen 15,3 tok/s de decodificacion, adecuado para asistentes de escritorio o herramientas CLI.
- Verificacion de integridad de artefactos: el hash BLAKE3 y el comando `mantle verify --require-integrity` permiten auditar la cadena de custodia de pesos cuantizados en pipelines de MLOps.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Si se documentan metricas de calidad de cuantizacion y de rendimiento de inferencia:

Calidad de cuantizacion (frente a BF16-PLE de referencia, PPL 7,8595, 127 posiciones de prosa tecnica):

| Variante | Tamano | PLE dtype | KL medio | KL mediano | p99 KL | KL max | Top-1 agree | PPL del modelo |
|---|---:|---|---:|---:|---:|---:|---:|---:|
| nq4-32-q8-plenq4 | 33,35 GiB | nq4-32 | 0,01031 | 0,00427 | 0,07336 | 0,09081 | 99,21% | 7,8348 |

Rendimiento de inferencia (`mantle benchmark --backend cuda --cache-type q8`):

| Hardware | Prompt (tok/s) | Decode (tok/s) | Carga | VRAM | MoE en GPU | RSS host |
|---|---:|---:|---:|---|---:|---:|
| RTX 3050 4 GiB + i5-12500H (AVX-VNNI) | 47,0 media (70,4 en caliente) | 15,3 | 1,33 s | 3,44 / 3,70 GiB | 2/40 | 12,22 GiB |
| RTX 3060 12 GiB + i7-6700K (AVX2) | 78,7 (82,1 pico) | 13,1 media (15,4 en caliente) | 25,85 s | 11,15 / 11,65 GiB | 20/40 | 16,79 GiB |

## Requisitos de hardware

- VRAM estimada: el contenedor ocupa 33,35 GiB en disco; en ejecucion se observo un uso de VRAM de 3,44 GiB en una RTX 3050 de 4 GiB y de 11,15 GiB en una RTX 3060 de 12 GiB, con el resto de expertos y filas PLE transmitidos desde RAM via mmap.
- RAM del sistema: se requieren aproximadamente 12,22 GiB de RSS en el perfil de 4 GiB de VRAM y 16,79 GiB en el de 12 GiB; conviene prever al menos 32 GiB de RAM para margen.
- GPU recomendadas: RTX 3060 12 GiB (20/40 capas MoE en GPU), RTX 3050 4 GiB (2/40 capas). No hay datos publicados para A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, con colocacion automatica por capas y streaming de expertos desde RAM.
- Opciones de despliegue: exclusivamente Mantle (build `main` con `95e9a17+` para PLE cuantizado zero-copy), con backends CPU y CUDA. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el formato MCF es propietario de Mantle.
- Latencia y throughput: carga de 1,33 s (RTX 3050) y 25,85 s (RTX 3060); decodificacion de 13,1 a 15,4 tok/s segun hardware y estado termico.
- Aceleracion CPU: se beneficia de AVX-VNNI (i5-12500H) y AVX2 (i7-6700K).

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base Qwen4-35B-A3B en la informacion proporcionada que permitan una comparacion cuantitativa fiable con alternativas. La siguiente tabla compara exclusivamente caracteristicas estructurales de la build MCF frente a su referencia BF16:

| Modelo | Parametros | Contexto | Tamano en disco | Licencia | Runtime |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MCF (nq4-32-q8-plenq4) | 35B totales / 3B activos | no disponible | 33,35 GiB | Apache 2.0 | Mantle |
| Qwen4-35B-A3B (BF16) | 35B totales / 3B activos | no disponible | 106 GiB (60,77 GiB con PLE BF16) | Apache 2.0 | no disponible |
| Qwen4-35B-A3B.nq4-32-q8.mcf (referencia PLE BF16) | 35B totales / 3B activos | no disponible | 60,77 GiB | Apache 2.0 | Mantle |

No se identifican en la informacion proporcionada modelos de terceros comparables (mismo tamano o misma tarea) con datos verificables.

## Limitaciones y advertencias

- Dependencia de runtime propietario: el formato MCF solo es compatible con Mantle; no se puede cargar en ecosistemas estandar como transformers, vLLM o llama.cpp, lo que limita la portabilidad.
- Version minima requerida: el soporte de PLE cuantizado zero-copy exige Mantle `95e9a17+`; versiones anteriores no cargaran correctamente el contenedor.
- Perdida de fidelidad por cuantizacion: aunque el KL medio es bajo (0,01031), el p99 alcanza 0,07336 y el maximo 0,09081, con un 0,79% de discrepancias top-1 respecto a BF16; en tareas de alta sensibilidad puede degradarse la calidad.
- Pesos visuales y MTP sin validar en runtime: la model card indica que `visual.*` y `mtp.*` se conservan en BF16 para no reempaquetar cuando llegue el soporte, lo que implica que estas capacidades aun no estan operativas en Mantle.
- Rendimiento dependiente del hardware: la decodificacion cae a 13,1 tok/s en RTX 3060 frente a 15,3 tok/s en RTX 3050, un comportamiento contraintuitivo que sugiere cuellos de botella en el streaming de expertos desde RAM y en la CPU (AVX2 frente a AVX-VNNI).
- Datos de entrenamiento y sesgos: la model card no documenta composicion del dataset, sesgos conocidos ni tasas de alucinacion; no es posible evaluar estos riesgos a partir de la informacion disponible.
- Idiomas y contexto: se desconoce la longitud de contexto nativa y la cobertura linguistica, lo que impide garantizar su idoneidad en produccion multilingue o con documentos largos.
- Licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar que el modelo base Qwen4-35B-A3B mantiene esa licencia en la version concreta referenciada (commit `c93e56b...`).
- Adopcion nula: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/samcharles93/Qwen4-35B-A3B-MCF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de Mantle: https://github.com/samcharles93/mantle
- Especificacion del formato MCF: https://github.com/samcharles93/mantle/blob/main/model-container-file.md
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

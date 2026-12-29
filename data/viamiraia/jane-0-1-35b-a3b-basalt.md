# viamiraia/Jane-0.1-35B-A3B-Basalt

## Resumen

Jane-0.1-35B-A3B-Basalt es un empaquetado cuantizado en un solo fichero `.basalt` del modelo multimodal Jane-0.1-35B-A3B, desarrollado por el usuario viamiraia. Se trata de un modelo de arquitectura MoE (Mixture of Experts) de 35.000 millones de parametros totales y 3.000 millones activos, con capacidad de entrada de imagen y texto y una ventana de contexto de 131.072 tokens (128K). El fichero integra los pesos cuantizados en NVFP4 para los expertos enrutados, int8 para las proyecciones densas y la cabeza de salida, FP8 para las hiperconexiones, una tabla de n-gramas IQ4_NL, un codificador de vision embebido y un borrador especulativo MTP.

Su relevancia principal radica en el diseno para despliegue local en hardware de consumo: el pack ocupa 31,51 GiB y esta pensado para ejecutarse completamente en GPUs de 32 GB o mas, o mediante cacheo en VRAM de expertos calientes en portatiles con 8 GB de VRAM y 64 GB de RAM manteniendo el contexto completo de 128K. Requiere el runtime Basalt o Basalt-Ada, que expone una API compatible con OpenAI y perfiles de colocacion de expertos precalculados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer hibrido con atencion lineal y atencion completa; 30 capas de atencion lineal y 10 de atencion completa segun el ejemplo del autor) |
| Parametros totales | 35B (segun el identificador del modelo; cifra exacta no disponible) |
| Parametros activos | 3B (segun el identificador del modelo) |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), int8 (proyecciones densas y cabeza), FP8 (hiperconexiones), IQ4_NL (tabla de n-gramas); ademas existe GGUF Q4_K_M y BF16 safetensors en repositorios separados |
| Idiomas soportados | no disponible |
| Licencia | other: apache-2.0-and-third-party-notices (ver LICENSE y NOTICE.md en el repositorio) |
| Formato de pesos | `.basalt` (single-file pack); alternativas en `.safetensors` (BF16) y GGUF |

## Arquitectura y entrenamiento

La model card indica que el modelo base Jane-0.1-35B-A3B emplea una arquitectura MoE con una mezcla de capas de atencion lineal y de atencion completa (el ejemplo de la documentacion menciona 30 capas de atencion lineal y 10 de atencion completa), diseno orientado a mantener reducida la cache KV a 128K tokens. El pack Basalt anade sobre los pesos cuantizados un codificador de vision embebido para entrada de imagen y texto, una tabla de n-gramas por capa (referida como PLE, con opciones de E/S `direct` desde SSD o en RAM) y un borrador especulativo MTP (Multi-Token Prediction) que se usa junto a decodificacion especulativa con factor `spec: 6`.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF o DPO) no estan disponibles en la informacion proporcionada. Si se documenta la existencia de un modo de razonamiento configurable con presupuesto de tokens (`reasoning-effort` y `reasoning-budget-tokens`), probablemente mediante etiquetas think en el prompt, y de hiperconexiones cuantizadas en FP8 como innovacion del empaquetado. El runtime Basalt incorpora cacheo adaptativo de expertos con intercambio automatico de expertos calientes y carga dinamica de la vision solo durante la codificacion de imagenes.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`) mediante codificador de vision embebido con carga dinamica.
- Razonamiento con esfuerzo configurable (`low` y `medium` documentados) y presupuesto de tokens (`reasoning-budget-tokens`, de 0 a 2048+).
- Programacion y matematicas, segun los presets incluidos ("coding & math", "coding, math, tool use").
- Uso de herramientas (tool use) mencionado en la descripcion del preset por defecto.
- Decodificacion especulativa con borrador MTP integrado para acelerar la generacion.
- Servidor local con API compatible con OpenAI (`/v1/chat/completions`), utilizable desde Jan, Open WebUI, Zed o Claude Code.
- Idiomas especificos no disponibles en la informacion.

## Casos de uso

- Asistente de programacion local: el modelo se sirve con `basalt serve` en `http://127.0.0.1:8080/v1` con el preset por defecto de razonamiento medio y se conecta a Zed o Claude Code como backend compatible con OpenAI para generacion y explicacion de codigo sin salida de datos a la nube.
- Lectura de documentos largos con imagenes: el preset `basalt_jane_4060_fast_qa.json` reduce el presupuesto de razonamiento a 640 tokens y activa respuestas rapidas, adecuado para preguntas sobre PDFs longos o capturas combinando los 128K de contexto con el codificador de vision.
- Analisis de derivaciones matematicas: con `reasoning_budget_tokens` configurado a 2048 o mas por peticion, el modelo puede resolver problemas de varias etapas manteniendo fija la configuracion de turnos previos para no invalidar la cache KV.
- Atencion al cliente multi-turno en local: la ventana de 128K permite mantener historiales extensos de conversacion en una GPU de 32 GB con varias ranuras concurrentes (`--max-running 4`).
- Despliegue en portatil con GPU de 8 GB: con el perfil de colocacion `qwen4exp-40x256.prof` y cacheo de expertos en RAM, se pueden usar tareas de QA y lectura de documentos largos en un portatil con RTX 4060, 64 GB de RAM y SSD NVMe.
- Automatizacion con tool calling: el preset por defecto esta orientado a "coding, math, tool use", por lo que puede integrarse en flujos de agentes que emiten llamadas a herramientas a traves de la API compatible con OpenAI.
- Evaluacion de arquitecturas hibridas: investigadores pueden comparar el rendimiento de 30 capas de atencion lineal frente a 10 de atencion completa midiendo uso de cache KV a 128K con `kv: int8` en Basalt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Almacenamiento: el pack `.basalt` ocupa 31,51 GiB; se recomienda SSD NVMe si se usa `ple-io: direct` (la tabla de n-gramas se lee desde disco).
- GPU de 32 GB o mas (por ejemplo, RTX 5090): la mayoria o todos los pesos activos permanecen en la tarjeta y se pueden ejecutar varias ranuras concurrentes (`--max-running 4`).
- GPU de 24 GB (por ejemplo, RTX 4090): el autor la incluye en el rango de 24 a 32 GB+, sin cifras concretas de VRAM para ese caso.
- Portatil con 8 GB de VRAM y 64 GB de RAM (por ejemplo, Laptop RTX 4060): el preset `basalt_jane_4060.json` usa ~7,10 GiB de VRAM (dejando ~0,90 GiB al gestor de pantalla) y ~20,88 GiB de RAM a contexto completo de 131.072 tokens, con `ple-io: direct`; si se cambia a `ram`, el uso total sube a ~31 GiB de RAM. Si el entorno de escritorio consume VRAM extra, subir `vram-reserve-mib` de 700 a 1000.
- Opciones de despliegue: runtime Basalt / Basalt-Ada (servidor propio compatible con OpenAI, puerto 8080); GGUF Q4_K_M en repositorio separado para LM Studio, llama.cpp y Strata.
- Aceleracion: decodificacion especulativa con borrador MTP (`spec: 6`) y cache KV en int8. Latencia y throughput concretos no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Jane-0.1-35B-A3B-Basalt | 35B totales / 3B activos (MoE) | 131.072 | apache-2.0-and-third-party-notices | Pack `.basalt` en HF | Cuantizacion NVFP4/int8/FP8, vision embebida, MTP |
| Jane-0.1-35B-A3B (BF16) | 35B totales / 3B activos (MoE) | no disponible | no disponible | `.safetensors` en HF | Version canonica sin cuantizar del mismo modelo |
| Jane-0.1-35B-A3B-GGUF | 35B totales / 3B activos (MoE) | no disponible | no disponible | GGUF Q4_K_M en HF | Pensado para LM Studio, llama.cpp y Strata |
| Otras alternativas de terceros | no disponible | no disponible | no disponible | no disponible | La informacion disponible solo referencia variantes del mismo modelo base |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se documenta ninguna evaluacion; como todo modelo generativo, no hay garantia de veracidad.
- Limitaciones de idioma: no se especifica que idiomas soporta; el autor no declara cobertura multilingue.
- Licencia: `other` con nombre `apache-2.0-and-third-party-notices`; es obligatorio revisar `LICENSE` y `NOTICE.md` del repositorio para conocer las atribuciones de terceros exigidas antes de uso comercial o redistribucion.
- Dependencia de runtime: el formato `.basalt` solo se ejecuta con Basalt o Basalt-Ada; para otros motores hay que usar los repositorios GGUF o BF16.
- El modo de 8 GB de VRAM depende del perfil `qwen4exp-40x256.prof` y de SSD NVMe; con `ple-io: direct` la latencia puede verse afectada por el almacenamiento.
- Cambiar `reasoning_effort` entre turnos invalida la cache KV del prompt multi-turno; el autor recomienda mantenerlo fijo y variar solo `reasoning_budget_tokens`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face (pack Basalt): https://huggingface.co/viamiraia/Jane-0.1-35B-A3B-Basalt
- Modelo base BF16: https://huggingface.co/viamiraia/Jane-0.1-35B-A3B
- Version GGUF: https://huggingface.co/viamiraia/Jane-0.1-35B-A3B-GGUF
- Licencia: https://huggingface.co/viamiraia/Jane-0.1-35B-A3B-Basalt/blob/main/NOTICE.md

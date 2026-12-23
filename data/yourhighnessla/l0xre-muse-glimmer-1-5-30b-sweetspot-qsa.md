# YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-SweetSpot-QSA

## Resumen

L0xRE-Muse-Glimmer-1.5-30B-SweetSpot-QSA es una cuantizacion GGUF del modelo Muse Glimmer 1.5 30B, publicada por el usuario YourHighnessLA bajo el formato propietario L0xRE-NEXT (version v0.2.0 RC1). El paquete incluye el cuerpo principal del modelo cuantizado en QSA SweetSpot (unos 13,96 GiB en GPU mas 1,03 GiB de `token_embd.weight` en CPU), un borrador especulativo DFlash2 en INT4-Q4_K con arbol de dos hojas (`n_max=7`) y un proyector de vision INT4 bajo demanda.

El modelo esta disenado para GPUs de 24 GB o superiores y declara una ventana de contexto de 512k tokens, segun las etiquetas del repositorio. La model card reporta una fidelidad de cuantizacion medida sobre WT2 65K con KLD medio de 0,0098, Top-1 del 95,94 % y una perplejidad BF16 de referencia de 8,313. El repositorio ocupa 19,7 GB y los metadatos del Hub indican 10.742.549.005 parametros en los pesos completos.

Es relevante porque combina decodificacion especulativa (DFlash2), cuantizacion agresiva INT4 y soporte multimodal en un unico paquete orientado a despliegue local en hardware de consumo alto, aunque el ecosistema es muy especifico (requiere L0xRE-NEXT v0.2.0 RC1+) y la informacion publica disponible es escasa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer, segun el formato GGUF y el uso de `token_embd.weight`; no se detalla en la model card) |
| Parametros totales | 10.742.549.005 (metadatos del Hub); el nombre comercial indica 30B |
| Parametros activos | no disponible |
| Longitud de contexto | 512k tokens (segun la etiqueta `512k-context`) |
| Tipos de cuantizacion | QSA SweetSpot (cuerpo principal), INT4-Q4_K (borrador DFlash2), INT4 (proyector de vision) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | GGUF |

Artefactos incluidos:

| Fichero | Tamano (bytes) |
|---|---|
| `L0xRE-Muse-Glimmer-1.5-30B-SweetSpot-QSA.gguf` | 16.145.183.328 |
| `dflash-Muse-Glimmer-1.5-30B-INT4-Q4_K.gguf` | 1.883.980.192 |
| `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf` | 1.664.293.760 |
| `build_receipt.json` y `SHA256SUMS` | no disponible |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base Muse Glimmer 1.5 30B ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF/DPO). Lo que si se detalla es la arquitectura del paquete de despliegue: un cuerpo principal cuantizado en QSA SweetSpot con el tensor de embeddings (`token_embd.weight`, 1,03 GiB) residente en CPU y el resto (unos 13,96 GiB) en GPU, acompanado de un borrador especulativo DFlash2 cuantizado en INT4-Q4_K que opera con `n_max=7` y un arbol de dos hojas para decodificacion especulativa.

Tambien se incluye un proyector multimodal (`mmproj`) cuantizado en INT4 que se carga bajo demanda, lo que sugiere soporte de vision sin coste de memoria permanente cuando no se usa. La innovacion tecnica destacable del paquete es precisamente esa combinacion: decodificacion especulativa con arbol de dos hojas, cuantizacion QSA SweetSpot con fidelidad medida (KLD 0,0098 sobre WT2 65K) y offload parcial de embeddings a CPU para encajar en GPUs de 24 GB.

## Capacidades

- Generacion de texto conversacional (etiqueta `conversational` en el Hub).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Capacidades multimodales (vision): inferidas por la presencia del proyector `mmproj-Muse-Glimmer-1.5-30B-INT4.gguf`, cargado bajo demanda.
- Ventana de contexto larga: 512k tokens segun la etiqueta `512k-context`.
- Decodificacion especulativa integrada mediante el borrador DFlash2 (`n_max=7`, arbol de dos hojas).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (thinking): no disponible.

## Casos de uso

- Asistente conversacional local en estacion de trabajo con GPU de 24 GB: el paquete cabe en VRAM (13,96 GiB de cuerpo mas 1,03 GiB de embeddings en CPU) y ofrece 512k tokens de contexto para conversaciones largas con historial extenso.
- Analisis de documentos extensos: la ventana de 512k tokens permite cargar contratos, informes o bases de codigo completas en una sola pasada sin troceado agresivo.
- Procesamiento de imagenes con vision bajo demanda: el proyector INT4 se carga solo cuando se necesita, de modo que las tareas de texto no pagan el coste de memoria del modulo multimodal.
- Inferencia de baja latencia en local: la decodificacion especulativa DFlash2 con arbol de dos hojas y `n_max=7` reduce el numero de pasos de decodificacion en GPUs consumer de gama alta.
- Despliegue en entornos con RAM de sistema abundante y VRAM limitada: el offload de `token_embd.weight` a CPU libera aproximadamente 1 GiB de VRAM, util para ajustar el modelo a tarjetas de 24 GB junto con el borrador y el proyector.
- Evaluacion de tecnicas de cuantizacion: el paquete incluye `build_receipt.json` y `SHA256SUMS`, lo que facilita reproducir y auditar la cuantizacion en estudios de fidelidad (KLD, Top-1, PPL).
- Integracion en endpoints compatibles: la etiqueta `endpoints_compatible` sugiere compatibilidad con interfaces de tipo endpoint, aunque no se detalla el protocolo.

## Benchmarks y rendimiento

La model card solo reporta metricas de fidelidad de la cuantizacion frente a la referencia BF16, no benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| KLD medio (WT2 65K) | 0,0098 |
| Top-1 (WT2 65K) | 95,94 % |
| PPL de referencia BF16 | 8,313 |

No se han publicado resultados de benchmarks de capacidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 13,96 GiB para cuerpo y cabeza en GPU, mas 1,03 GiB de `token_embd.weight` en CPU; el borrador DFlash2 ocupa 1,88 GB y el proyector de vision 1,66 GB (cargado bajo demanda).
- GPU recomendadas: el autor indica diseno para GPUs de 24 GB o superiores (por ejemplo, RTX 4090, RTX 3090, A5000, L40S, A100, H100).
- Cabe en GPU consumer: si, en tarjetas de 24 GB como la RTX 4090 o la RTX 3090, siempre que se respete el offload de embeddings a CPU y se cargue el proyector de vision solo cuando sea necesario.
- Opciones de despliegue: requiere L0xRE-NEXT v0.2.0 RC1 o superior; no se indica compatibilidad con llama.cpp, Ollama, vLLM o TGI. La etiqueta `endpoints_compatible` sugiere soporte de endpoints, sin detalle del protocolo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar este paquete con alternativas concretas: la model card no identifica el modelo base exacto (Muse Glimmer 1.5 30B) ni publica benchmarks de capacidad, y el formato L0xRE-NEXT es propietario. Como referencia estructural, se compara con cuantizaciones GGUF genericas de modelos de ~30B en Q4:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| L0xRE-Muse-Glimmer-1.5-30B-SweetSpot-QSA | 10.742.549.005 (metadatos Hub); 30B nominal | 512k (etiqueta) | QSA SweetSpot + DFlash2 INT4 | other | Hugging Face, requiere L0xRE-NEXT |
| Cuantizacion GGUF Q4_K_M de un modelo 30B generico | ~30B | depende del base | Q4_K_M | depende del base | llama.cpp / Ollama |
| Cuantizacion GGUF Q4 de un modelo 27B-32B con vision | ~27-32B | depende del base | Q4 | depende del base | llama.cpp / Ollama |

Los datos de rendimiento comparativo no estan disponibles.

## Limitaciones y advertencias

- Licencia "other": no se detallan los terminos; es imprescindible revisar el texto completo de la licencia antes de cualquier uso comercial.
- Dependencia de un runtime propietario: requiere L0xRE-NEXT v0.2.0 RC1 o superior, lo que limita la portabilidad frente a llama.cpp, Ollama o vLLM.
- Informacion publica muy escasa: 0 descargas y 0 likes en el momento de la consulta, sin model card detallada sobre arquitectura, entrenamiento, idiomas ni sesgos.
- Riesgo de alucinacion: no evaluado ni documentado en la informacion disponible.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se garantiza un rendimiento multilingue fuera del idioma principal del modelo base.
- Contexto de 512k tokens: la etiqueta lo declara, pero no se aportan mediciones de degradacion a longitudes extremas ni de memoria KV necesaria.
- Integridad: el autor recomienda verificar los digests contra `SHA256SUMS` antes de usar los artefactos.
- El nombre comercial indica 30B pero los metadatos del Hub reportan 10.742.549.005 parametros; conviene verificar la correspondencia real antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/YourHighnessLA/L0xRE-Muse-Glimmer-1.5-30B-SweetSpot-QSA
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.

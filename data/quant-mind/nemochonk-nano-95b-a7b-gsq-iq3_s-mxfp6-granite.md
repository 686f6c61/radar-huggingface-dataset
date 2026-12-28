# quant-mind/NemoChonk-Nano-95B-A7B-GSQ-IQ3_S-MXFP6-Granite

## Resumen

NemoChonk-Nano-95B-A7B-GSQ-IQ3_S-MXFP6-Granite es una cuantizacion del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo MoE multimodal de tipo image-text-to-text. Lo publica quant-mind como checkpoint en formato propietario `.granite`, un contenedor que agrupa pesos y tokenizador y que no es compatible ni con GGUF ni con safetensors: solo lo lee el motor de inferencia Granite.

Es relevante porque demuestra una combinacion inusual de tecnicas de compresion selectiva: los expertos enrutados de las 28 capas MoE se conservan en IQ3_S (procedentes de la publicacion GSQ-RCO), mientras que el trunk y la cabeza de salida se redondean a MXFP6 a partir de un redondeo MXFP8. El resultado ocupa 45,9 GB en el repositorio y se ejecuta en dos RTX 3090 en paralelo tensorial con decodificacion especulativa mediante un drafter dedicado.

Requiere Granite `a75b34ba` o posterior, el drafter quant-mind/NemoChonk-Nano-95B-A7B-DFlash2-tlwu-MXFP6-Granite y, para entrada de imagen, el proyector `mmproj-BF16.gguf` de unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (28 capas MoE segun la model card) |
| Parametros totales | 95B (segun nombre del modelo; no disponible detalle por componente) |
| Parametros activos | A7B, aproximadamente 7B (segun nombre del modelo) |
| Longitud de contexto | 524.288 tokens configurados en el comando de lanzamiento (`--max-context 524288`) |
| Tipos de cuantizacion | MoE/solo-expertos en IQ3_S; trunk y cabeza de salida en MXFP6 (codigos E2M3, escala potencia de dos cada 32 valores); KV en FP8 opcional |
| Idiomas soportados | No disponible (la model card evalua "varios idiomas" en benchmarks, sin listarlos) |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia `other`, archivo `LICENSE.md`) |
| Formato de pesos | `.granite` (propietario del motor Granite; no GGUF ni safetensors) |

Detalles adicionales: SHA-256 del archivo `fd8bc0510e53abd97f5a70ff4c99e9cd54214f70b27de4cdbe6f4f4cb6dfd514`; tamano del repositorio 45,9 GB; libreria declarada `granite`; pipeline `image-text-to-text`.

Fuentes de los componentes segun la model card:

| Parte | Origen |
|---|---|
| Expertos enrutados de las 28 capas MoE | ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF (revision `e9144389`), IQ3_S |
| Trunk y cabeza de salida | jesdga/Mistral-5-Nano-Basalt (revision `dfade876`), redondeo MXFP8 previo |

## Arquitectura y entrenamiento

El modelo base es un Transformer de mezcla de expertos con 95B de parametros totales y unos 7B activos, segun la nomenclatura A7B del nombre. La model card no detalla el numero de capas totales ni la dimension de los expertos; si concreta que existen 28 capas MoE cuyos expertos enrutados se cuantizan de forma independiente en IQ3_S. Esta separacion por capa y por rol se conserva bit a bit respecto de la publicacion GSQ-RCO de ISTA-DASLab.

La parte densa (trunk y cabeza de salida) se redondea a MXFP6 con codigos E2M3 y una escala potencia de dos por cada 32 valores, partiendo de un redondeo MXFP8 del release original. El checkpoint emplea decodificacion especulativa con un drafter dedicado y un factor de especulacion de 8 (`--spec 8`), modo expert-parallel en tensor parallel sobre dos GPU y cache KV en FP8 de tipo basinkv. Para entrada visual se necesita un proyector aparte en BF16. La model card no aporta datos sobre volumen de tokens de entrenamiento, composicion del dataset, ni sobre uso de RLHF o DPO.

## Capacidades

- Generacion de texto multimodal: la pipeline declarada es image-text-to-text, con soporte de vision habilitado via `--mmproj mmproj-BF16.gguf --vision dynamic`.
- Conversacion multi-turno (el bloque de calidad evalua 278.295 filas de chat).
- Generacion de codigo (115.312 filas evaluadas).
- Razonamiento (10.297 filas evaluadas).
- Uso de herramientas: la evaluacion incluye un bloque de "Tools" con 9.140 filas, consistente con soporte de tool calling, aunque la model card no detalla el formato.
- Multilingue: se evaluan 65.485 filas de "varios idiomas", sin lista explicita.
- Contexto largo: se evaluan 12.530 filas de long context y se admite una ventana configurable de hasta 524.288 tokens.
- Decodificacion especulativa con drafter externo para acelerar generacion.
- Modo thinking: no disponible.

## Casos de uso

- Atencion al cliente automatizada: con 524.288 tokens de ventana configurable y buen comportamiento en el bloque de chat (KL 0,0449), permite gestionar conversaciones largas con historial extenso sin truncar.
- Generacion de codigo en produccion: el bloque de codigo obtiene la menor divergencia tras razonamiento (KL 0,0216, 95,78% de mismo token top), lo que lo hace adecuado para autocompletado y generacion asistida integrada en pipelines.
- Analisis de documentos con imagen: al soportar image-text-to-text via proyector BF16, sirve para extraccion de informacion de capturas, formularios o PDF renderizado junto con texto.
- Agentes con uso de herramientas: el bloque de tools muestra KL 0,0197, lo que respalda orquestacion de function calling en flujos multi-paso.
- Asistentes sobre repositorios de codigo extensos: la ventana de 524.288 tokens y el buen rendimiento en long context (KL 0,0256) permiten incluir arboles de fichero y fragmentos de codigo en el contexto.
- Razonamiento matematico o analitico: el bloque de razonamiento obtiene la KL mas baja (0,0078, 97,87% de mismo token top), adecuado para tareas de derivacion paso a paso.
- Despliegue economico en dos GPU consumer: al ejecutarse con tensor parallel en dos RTX 3090, ofrece una alternativa a servidores con A100/H100 para inferencia local auditada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. La model card si publica metricas de fidelidad frente al modelo original, medidas con `--kv fp8` sobre el dataset basalt-quality-v2:

| Bloque | Filas | Divergencia KL | Mismo token top |
|---|---:|---:|---:|
| Todos | 491.059 | 0,0377 [0,0353, 0,0401] | 93,59% |
| Chat | 278.295 | 0,0449 | 92,49% |
| Codigo | 115.312 | 0,0216 | 95,78% |
| Razonamiento | 10.297 | 0,0078 | 97,87% |
| Varios idiomas | 65.485 | 0,0447 | 93,24% |
| Herramientas | 9.140 | 0,0197 | 95,59% |
| Contexto largo | 12.530 | 0,0256 | 94,65% |

## Requisitos de hardware

- VRAM: el repositorio ocupa 45,9 GB, por lo que necesita aproximadamente 46 GB solo para pesos; sumando cache KV basinkv en FP8 para 524.288 tokens y el proyector BF16, el consumo real es superior y no esta cuantificado en la model card.
- GPU recomendadas: el comando de referencia usa dos RTX 3090 (24 GB cada una) en tensor parallel con `--gpu 0,1 --expert-mode tp`, lo que suma 48 GB y encaja con el tamano del repositorio.
- GPU consumer: si cabe en dos RTX 3090; no cabe en una unica GPU consumer de 24 GB por el tamano de pesos.
- Despliegue: exclusivamente con el motor Granite (version `a75b34ba` o posterior). No hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, y el formato `.granite` no es compatible con ellos.
- Dependencias de ejecucion: drafter quant-mind/NemoChonk-Nano-95B-A7B-DFlash2-tlwu-MXFP6-Granite para especulacion (`--spec 8`) y proyector `mmproj-BF16.gguf` de unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF para vision (`--vision dynamic`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos de rendimiento (benchmarks) del modelo, y las alternativas comparables solo pueden contrastarse en parametros, contexto y licencia:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (GSQ-IQ3_S-MXFP6-Granite) | 95B totales / A7B activos | 524.288 tokens configurables | mistral-5-ecosystem-open-weight-license | `.granite` | Solo motor Granite, dos RTX 3090 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B / A7B | No disponible | Licencia del release de Mistral | safetensors | Modelo base; requiere hardware de mayor VRAM |
| ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF | 95B / A7B | No disponible | Licencia del release de Mistral | GGUF | Misma cuantizacion GSQ-RCO pero en GGUF; no incluye la mezcla MXFP6 del trunk |
| unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF | 95B / A7B | No disponible | Licencia del release de Mistral | GGUF + proyector BF16 | Fuente del proyector de vision empleado como dependencia |

## Limitaciones y advertencias

- Formato propietario: `.granite` no se carga con herramientas estandar (llama.cpp, vLLM, Ollama); el modelo queda atado al motor Granite y a la version `a75b34ba` o posterior.
- Dependencia de dos checkpoints adicionales: sin el drafter se pierde la decodificacion especulativa, y sin el `mmproj-BF16.gguf` no hay capacidad de vision.
- Licencia: la licencia Mistral 5 Ecosystem Open-Weight exige una licencia separada para ciertos usos comerciales; hay que revisar `LICENSE.md` antes de desplegar en produccion.
- Divergencia acumulada: la cuantizacion introduce una KL de 0,0377 global y un 6,41% de tokens top distintos frente al original; la mayor perdida se concentra en chat y en varios idiomas (KL 0,0449 y 0,0447).
- Idiomas: no se publica la lista de idiomas soportados.
- Alucinacion y sesgos: no hay evaluaciones publicadas de sesgo ni de tasas de alucinacion; la divergencia KL frente al release original es la unica referencia.
- Sin soporte de benchmarks publicados (MMLU, HumanEval, GSM8K), lo que impide validar su calidad frente a otros modelos de la misma categoria de forma directa.
- Popularidad practicamente nula en el repositorio (0 descargas, 0 likes en la fecha de actualizacion), sin evidencia de validacion por la comunidad.
- El contexto de 524.288 tokens en FP8 necesita memoria KV considerable, que no esta cuantificada; en dos RTX 3090 el margen es estrecho.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quant-mind/NemoChonk-Nano-95B-A7B-GSQ-IQ3_S-MXFP6-Granite
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Drafter: https://huggingface.co/quant-mind/NemoChonk-Nano-95B-A7B-DFlash2-tlwu-MXFP6-Granite
- Proyector de vision: https://huggingface.co/unsloth/NemoChonk-Nano-95B-A7B-Preview-GGUF
- Fuente de expertos GSQ-RCO: https://huggingface.co/ISTA-DASLab/NemoChonk-Nano-95B-A7B-Preview-GSQ-RCO-GGUF
- Fuente del trunk y la cabeza de salida: https://huggingface.co/jesdga/Mistral-5-Nano-Basalt
- Dataset de evaluacion de calidad: https://huggingface.co/datasets/jesdga/basalt-quality-v2
- Motor Granite: https://github.com/quantforge-br/granite

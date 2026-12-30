# XiajieGuo/vyutpatti-tangut-4b-sft-v3.1

## Resumen

Vyutpatti-Tangut-4B v3.1 (SFT) es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por XiajieGuo, especializado en filología tangut (escritura xixia, siglo XI-XIV) y estudios buddhistas. El modelo resuelve el problema de que la mayoria de LLM genericos apenas disponen de cobertura del tangut: el autor amplia el vocabulario con 6.176 tokens atomicos del bloque Unicode 16.0 dedicado al tangut, lo que reduce la longitud de la tokenizacion en un 74,84 % respecto al tokenizador original.

Con 4.441.898.496 parametros, el checkpoint se presenta como la version "flagship" de la suite Vyutpatti-Tangut y sucede a la v3 (`XiajieGuo/vyutpatti-tangut-4b-sft-v3`). Su relevancia inmediata reside en que combina dos enfoques poco habituales en modelos de nicho: un grounding RAG con un banco paralelo buddhista de 780 frases de dominio publico (max_input_len=2048) y un protocolo de evaluacion propio (Tangut-Bench) con metricas de fabricacion y abstencion calibrada, orientado a reducir alucinaciones en un dominio epigrafico donde los datos son escasos.

El entrenamiento se realizo sobre NVIDIA A100-SXM4-40GB con `embed_tokens` descongelados y una longitud maxima de 1.536 tokens. Se distribuye en formato safetensors y con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B, con vocabulario ampliado en 6.176 tokens tangut atomicos Unicode 16.0) |
| Parametros totales | 4.441.898.496 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma nativa; el autor entrenó con MAX_LEN=1536 y reporta `max_input_len=2048` en la configuracion RAG |
| Tipos de cuantizacion | no disponible (repo publicado en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | txg (tangut), zh (chino), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B, un transformer decoder-only denso, y aplica un SFT sobre el checkpoint intermedio `XiajieGuo/vyutpatti-tangut-4b-sft-v3`. La modificacion estructural mas relevante es la ampliacion del vocabulario con 6.176 tokens atomicos de tangut correspondientes a Unicode 16.0, lo que segun el autor reduce un 74,84 % la longitud de la tokenizacion. Los embeddings (`embed_tokens`) permanecieron descongelados durante el entrenamiento, realizado en una NVIDIA A100-SXM4-40GB con `MAX_LEN=1536`.

El proceso de datos indica una fase de continued pretraining (CPT) con un 55,95 % de caracteres tangut de tematica buddhista, incluyendo 115 pasajes multi-frase (2-3 frases consecutivas). El SFT reporta `sft_eval_loss = 0.2155`. El modelo se acompaña de un grounder RAG deterministico (`tangut_rag.py`) y de un banco paralelo buddhista de 780 frases de dominio publico (`buddhist_fewshot_bank.json`), estricto de entrenamiento, que se usa como contexto few-shot. El autor declara que todos los datos proceden de textos historicos de dominio publico y bases linguisticas con licencias abiertas (Apache-2.0, CC BY-SA 4.0, Public Domain). No se detalla el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto y traduccion de texto en tangut (running-text) hacia chino moderno, con grounding RAG sobre el banco buddhista.
- Glosado linguistico en formato Leipzig (`leipzig_gloss`) con reparacion determinista del campo `\glb` segun el estandar `GX2024.11`.
- Cumplimiento estricto del protocolo V4 de Leipzig: 100 % de glosas validas, 100 % de alineamiento 1:1 y 100 % de conservacion de caracteres en las 30 clausulas *Leilin* del conjunto de evaluacion.
- Abstencion calibrada ante consultas adversarias: 98,25 % en 40 sondas adversariales, con 100 % de disciplina en identificadores de catalogo y 0 % de generacion de code points falsos (`U+1792D`).
- Discursos buddhistas a nivel de parrafo (pasajes de 2-3 frases) en CPT y SFT.
- Procesamiento de texto en tangut, chino moderno e ingles.
- Capacidad de funcionar en modo few-shot con hasta `max_input_len=2048` tokens de entrada para el grounding RAG.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking.

## Casos de uso

- Traduccion de running-text buddhista tangut: el modelo, combinado con `tangut_rag.py` y el banco paralelo de 780 frases, alcanza un 58,25 % en un conjunto de 80 items multigenero con 0 % de fabricacion. Uso idoneo para pre-catalogar manuscritos de Khara-Khoto antes de la revision humana.
- Glosado filologico asistido: genera glosas Leipzig conformes al estandar V4 (100 % de glosas validas y alineamiento 1:1), lo que permite al filologo obtener una propuesta estructurada y corregir solo los desacuerdos.
- Analisis fonologico tangut: el bloque `phonology` de Tangut-Bench obtiene 80,67 %, de modo que el modelo sirve para reconstrucciones y consultas de correspondencias foneticas en corpus xixia.
- Investigacion en estudios buddhistas comparados: los pasajes multi-frase permiten traducir fragmentos de sutras como el *Avataṃsaka* (78,75 %) o la *Mahāmudrā Commentary* (87,78 %) en evaluacion controlled.
- Catalogacion y control de calidad de colecciones: la disciplina del 100 % en identificadores de catalogo (por ejemplo `Tang. 2892/2546/5116`) permite verificar referencias documentales sin que el modelo invente signaturas.
- Asistente de lectura con capacidad de abstencion: ante glifos no presentes o consultas fuera de dominio, el modelo responde con abstencion calibrada (100 % en las sondas), lo que resulta util en interfaces de consulta para investigadores donde una respuesta inventada es peor que un "no disponible".
- Ensenanza universitaria de lengua tangut: se puede usar para generar ejercicios de glosado Leipzig y transcripcion, con la advertencia de revisar manualmente las salidas.

## Benchmarks y rendimiento

| Evaluacion | Resultado v3.1 (SFT) | Referencias reportadas |
|---|---|---|
| Tangut-Bench (macro 5 tareas) | 42,02 % | - |
| Tangut-Bench - phonology | 80,67 % | - |
| Tangut-Bench - translation | 55,13 % | - |
| Tangut-Bench - leipzig_gloss | 39,83 % | v3.0: 0,00 % (se restaura con normalizacion y reparacion `GX2024.11`) |
| Traduccion buddhista running-text (80 items) | 58,25 % | v3.0 RAG: 46,69 %; v3.0 ZS: 54,49 % |
| Mahāmudrā Commentary | 87,78 % | - |
| Avataṃsaka Sutra | 78,75 % | - |
| Pramāṇa (*Sibian Rumen Mingshi*) | 74,46 % | - |
| Aṣṭasāhasrikā §97 | 66,80 % | - |
| Naropa Six Yogas | 59,01 % | - |
| Khara-Khoto `Tang. 2892/2546/5116` | 51,45 % | - |
| Sondas adversariales de alucinacion (40) | 98,25 % (2,50 % fabricacion) | - |
| Clausulas *Leilin* V4 (30) | 97,50 % de cumplimiento | - |
| `sft_eval_loss` | 0,2155 | - |

No se han publicado resultados comparativos frente a modelos externos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Con 4,44 mil millones de parametros en safetensors (fp16/bf16), la inferencia requiere aproximadamente 8,9 GB solo para pesos; el repo ocupa 8,9 GB.
- El entrenamiento del autor se hizo en una NVIDIA A100-SXM4-40GB con `MAX_LEN=1536`, por lo que una A100 40GB deberia bastar para fine-tuning ligero o LoRA.
- Para inferencia en consumer GPU: cabe con cuantizacion de 4 bits en GPUs de 8-12 GB de VRAM (RTX 3060 12GB, RTX 4070, RTX 4080), aunque es necesaria cuantizacion adicional porque el vocabulario ampliado anade tokens al modelo de embeddings. En fp16/bf16 se recomienda GPU con 16 GB o mas (RTX 4090, RTX 5090, A10, L4).
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI son compatibles con modelos basados en Qwen3, pero el repositorio solo distribuye safetensors; haria falta convertir a GGUF o AWQ para despliegues en memoria baja.
- No se proporcionan datos de latencia ni throughput medidos. La longitud de contexto de trabajo del autor (1536 en entrenamiento y 2048 en RAG) limita el tamano de los lotes y afecta al throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vyutpatti-Tangut-4B v3.1 (SFT) | 4.441.898.496 | 1536 (entrenamiento) / 2048 (RAG) | Tangut-Bench macro 42,02 %; 98,25 % en sondas adversariales | apache-2.0 | Hugging Face (0 descargas) |
| XiajieGuo/vyutpatti-tangut-4b-sft-v3 | no disponible en la informacion | no disponible | 46,69 % RAG / 54,49 % ZS en traduccion buddhista; leipzig_gloss 0,00 % | apache-2.0 (heredada) | Hugging Face |
| Qwen3-4B (base) | ~4B | depende de la variante Qwen3 | no disponible para tangut (no tiene tokens tangut) | apache-2.0 | Hugging Face |
| Modelos filologicos genericos para lenguas muertas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de nicho extremadamente especifico: su rendimiento en tareas generales no esta documentado y probablemente sea inferior al de Qwen3-4B original por sobreajuste al dominio filologico.
- Riesgo de alucinacion reducido pero no nulo: el autor reporta 2,50 % de fabricacion en sondas adversariales y 0 % en identificadores de catalogo; en producing texto libre fuera del contexto RAG el riesgo aumenta.
- Las metricas dependen del grounder RAG determinista y del banco few-shot; sin ellos, los resultados caen (por ejemplo, `leipzig_gloss` pasa de 39,83 % con RAG a 0,00 % en evaluacion pura).
- El alcance linguistico se limita a txg, zh y en; el rendimiento fuera de esos idiomas no se ha evaluado.
- No se documentan cuantizaciones oficiales; usar el modelo en produccion exigira validar el impacto de cuantizacion fuera de bf16.
- El modelo tiene 0 descargas y 0 likes en el Hub en la fecha de publicacion (2026-12-29), por lo que la comunidad de usuarios es practicamente inexistente y no hay validacion externa.
- La licencia Apache-2.0 permite uso comercial, pero el banco few-shot y el grounder RAG se citan como dominio publico y licencias abiertas sin inventario detallado de todas las fuentes.
- La longitud de contexto probada (1536 en entrenamiento, 2048 en RAG) es corta: documentos extensos deberan dividirse en segmentos.

## Enlaces

- Hugging Face: https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v3.1
- Checkpoint base (v3): https://huggingface.co/XiajieGuo/vyutpatti-tangut-4b-sft-v3
- Repositorio de codigo, grounder RAG y evaluacion: https://github.com/LeonieGUO/vyutpatti-tangut
- Modelo base de Alibaba: Qwen/Qwen3-4B (referenciado en la model card; no se proporciona URL en la informacion disponible)

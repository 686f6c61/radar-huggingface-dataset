# RichLAB/RICH-AI-BRAIN

## Resumen

RICH-AI-BRAIN es un modelo de lenguaje derivado de Gemma 4 E4B, desarrollado por RichLAB sobre la base `huihui-ai/Huihui-gemma-4-E4B-it-abliterated` (una version sin censura del modelo Gemma 4 E4B instruct de Google). El autor lo presenta como un "cerebro de IA autonomo local" orientado a razonamiento profundo en coreano y a la acumulacion continua de conocimiento cientifico de nivel doctorado, con actualizaciones versionadas del modelo y de su corpus de conocimiento.

El modelo se ha afinado mediante QLoRA SFT en 4 bits (NF4) y posteriormente alineado con DPO usando `trl.DPOTrainer`. El repositorio incluye los adaptadores LoRA, el adaptador DPO, un indice de conocimiento de 1254 articulos de arXiv y un archivo de memoria de 1258 entradas con recuperacion hibrida (BM25 + Dense RRF + FlashRank + LanceDB). Se distribuye tambien una version GGUF cuantizada en Q4_K_M pensada para su uso en LM Studio.

Es relevante ahora porque ejemplifica una tendencia de modelos locales especializados y "autoactualizables" que combinan fine-tuning ligero en GPU de consumo (RTX 3060) con un pipeline de recuperacion de conocimiento cientifico, todo bajo licencia Apache 2.0 y con soporte para coreano e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 E4B; el autor no detalla variantes) |
| Parametros totales | no disponible (etiqueta E4B sugiere ~4B efectivos, no confirmado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); QLoRA 4-bit NF4 para entrenamiento |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA/DPO), GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de `huihui-ai/Huihui-gemma-4-E4B-it-abliterated`, una variante abliterated del Gemma 4 E4B instruct. Sobre esa base se aplica un proceso de ajuste en dos fases: primero QLoRA SFT en 4 bits (NF4) con 1681 ejemplos de entrenamiento integrados, ejecutado en una RTX 3060 con CUDA; despues una alineacion por preferencias con DPO (`trl.DPOTrainer`) sobre 20 pares de preferencia. Los adaptadores resultantes (`lora_adapter/` y `dpo_adapter/`) se fusionan para producir la version GGUF Q4_K_M publicada.

El componente diferencial no es solo el ajuste del modelo sino el ecosistema asociado: un corpus de 1254 articulos de arXiv (areas de IA, agentes, RL, medicina, derecho, fiscalidad, electricidad, semiconductores, matematicas, fisica, quimica, biomedicina, biomecanica y Nature/Science) y un archivo de memoria de 768 dimensiones con 1258 entradas, recuperadas mediante BM25, Dense RRF, reranking en dos etapas con FlashRank y almacenamiento en LanceDB. No se especifican detalles sobre la composicion exacta del dataset de SFT ni sobre hiperparametros de entrenamiento.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento profundo orientado a dominios cientificos y tecnicos (corpus de articulos arXiv).
- Recuperacion aumentada sobre un indice de conocimiento propio (BM25 + Dense RRF + FlashRank + LanceDB).
- Memoria persistente de 768 dimensiones con 1258 entradas.
- Ajuste por preferencias (DPO) para alineacion conversacional.
- Modelo base abliterated, sin los filtros de rechazo tipicos del modelo original.
- Compatible con endpoints (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling, vision, audio ni modo thinking.

## Casos de uso

- Asistente de investigacion local en coreano: el modelo puede responder consultas sobre articulos cientificos indexados en el corpus de 1254 papers, usando el pipeline de recuperacion hibrida para fundamentar las respuestas.
- Chat conversacional en LM Studio: la version GGUF Q4_K_M esta pensada para cargarse directamente en LM Studio y servir como asistente local sin conexion.
- Fine-tuning adicional sobre GPU de consumo: los adaptadores LoRA y DPO publicados permiten reproducir o extender el entrenamiento en una RTX 3060 con cuantizacion NF4.
- Prototipado de agentes con memoria a largo plazo: el archivo de memoria de 768 dimensiones y 1258 entradas sirve como base para experimentar con sistemas de memoria persistente.
- Analisis tecnico en dominios regulados (legal, fiscal, medico): el corpus cubre esas areas y el modelo puede usarse como borrador de resumenes o explicaciones, siempre con revision humana.
- Educacion y divulgacion cientifica en coreano: generacion de explicaciones en lenguaje natural sobre conceptos de fisica, quimica, matematicas o biomecanica a partir del conocimiento indexado.
- Experimentacion academica con DPO: los 20 pares de preferencia y el adaptador resultante sirven como ejemplo reproducible de alineacion por preferencias en modelos pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. La etiqueta E4B sugiere un modelo de ~4B parametros efectivos; en Q4_K_M el peso del archivo GGUF suele rondar los 2-3 GB, aunque el autor no lo confirma.
- GPU recomendadas: no disponibles. El entrenamiento se realizo en una RTX 3060 con CUDA y QLoRA 4-bit NF4, lo que indica que el ajuste cabe en 12 GB de VRAM.
- Cabe en GPU de consumo: si, segun el flujo de entrenamiento documentado (RTX 3060). No se especifican requisitos para inferencia en otras GPU.
- Opciones de despliegue: LM Studio (mencionado explicitamente), llama.cpp (via GGUF), y potencialmente vLLM/TGI con los pesos safetensors, aunque no se documenta.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RICH-AI-BRAIN | no disponible (~4B efectivos por etiqueta E4B) | no disponible | Apache 2.0 | Fine-tuning QLoRA + DPO sobre Gemma 4 E4B abliterated, coreano/ingles |
| huihui-ai/Huihui-gemma-4-E4B-it-abliterated | no disponible | no disponible | no disponible | Modelo base sin censura del que deriva |
| Gemma 4 E4B instruct (Google) | no disponible | no disponible | no disponible | Modelo original con filtros de seguridad |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo deriva de una version abliterated, por lo que carece de los filtros de rechazo del modelo original; puede generar contenido sensible sin las salvaguardas habituales.
- El ajuste DPO se realizo con solo 20 pares de preferencia, lo que es una muestra muy pequena y puede no producir una alineacion robusta.
- El corpus de conocimiento y la memoria estan orientados principalmente al coreano; el soporte en otros idiomas distintos de coreano e ingles no esta garantizado.
- No se documentan evaluaciones de benchmarks ni de seguridad, por lo que el riesgo de alucinacion no esta cuantificado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base abliterated puede tener implicaciones legales o eticas que el usuario debe evaluar.
- El autor no proporciona detalles sobre la arquitectura exacta, el contexto maximo ni los hiperparametros de entrenamiento, lo que dificulta la reproducibilidad.
- El uso en dominios regulados (medico, legal, fiscal) requiere revision humana obligatoria; el modelo no sustituye asesoramiento profesional.

## Enlaces

- Hugging Face: https://huggingface.co/RichLAB/RICH-AI-BRAIN
- Modelo base: https://huggingface.co/huihui-ai/Huihui-gemma-4-E4B-it-abliterated

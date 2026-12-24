# ridloabelian/nusaverif-qwen3-4b-judge-lora

## Resumen

NusaVerif-Qwen3-4B-Judge-LoRA es un adaptador LoRA desarrollado por ridloabelian sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, orientado a la verificacion de fidelidad (groundedness) a nivel de afirmacion en pipelines de RAG en indonesio. Forma parte de la Stage 2 de la pipeline NusaVerif, integrada en la suite NusaStack Trilogy junto a TamengNusa y NusaRAG. El adaptador actua como juez y reescritor de respuestas: emite un objeto JSON estricto con veredicto, puntuacion de fidelidad, fragmentos alucinados con tipo de error y una respuesta corregida fundamentada en el contexto de referencia.

El modelo resuelve un problema concreto de los sistemas RAG en produccion: detectar y clasificar alucinaciones sutiles en respuestas generadas, atribuyendo cada error a una taxonomia de seis tipos (distorsion numerica, error temporal, fabricacion de citas legales, inversion de negacion, intercambio de entidades y extrinseco no soportado). Con 4.000 millones de parametros en el modelo base y un adaptador de apenas 0,1 GB, es relevante porque demuestra que un ajuste QLoRA barato puede elevar el recall de alucinaciones del 85,03 % al 100 % y la atribucion tipificada de errores de 0 a 0,9452 de F1 en un modelo pequeno desplegable en hardware modesto. Soporta indonesio, javanes, sundanés e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con adaptador LoRA (QLoRA 4-bit NF4) sobre Qwen/Qwen3-4B-Instruct-2507; rango r=16, lora_alpha=32, lora_dropout=0,05, proyecciones q/k/v/o/gate/up/down_proj |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Instruct-2507); adaptador LoRA de ~0,1 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como valor oficial; evaluado con prompt max_length=2800 y max_new_tokens=400; el entrenamiento incluyo ejemplos long-context de hasta 3052 tokens |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; el adaptador se distribuye en safetensors de PEFT |
| Idiomas soportados | indonesio (id), javanes (jv), sundanés (su), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere el modelo base Qwen/Qwen3-4B-Instruct-2507 |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 entrenado en cuantizacion 4-bit NF4 (QLoRA) sobre todas las proyecciones lineales del modelo base Qwen3-4B-Instruct-2507. El entrenamiento utilizo el 100 % de `llm_sft_train.jsonl` con 2400 filas: 1600 de contexto estandar y 800 de contexto largo (hasta 3052 tokens), sin descartes por longitud (`skipped_too_long = 0`). Se aplico enmascaramiento de perdida solo sobre el turno del asistente y `enable_thinking=False`. El ajuste se ejecuto en una GPU NVIDIA L4 durante 5282,7 segundos, con 150 pasos de optimizacion y una perdida media final de 0,1404.

La innovacion principal no es arquitectonica, sino de contrato de salida y taxonomia: el adaptador fuerza un esquema JSON tipado que incluye veredicto de cuatro clases, score de fidelidad, spans alucinados con error_type y reason en indonesio, y una reescritura factual minima. El modelo base sin ajustar ya emitia JSON valido (1,0000) pero con esquema estricto 0,0000 y sin taxonomia tipificada; el LoRA corrige precisamente la conformidad estructural y la atribucion de errores.

## Capacidades

- Deteccion de alucinaciones a nivel de afirmacion frente a un contexto de referencia ("Konteks Rujukan") en respuestas RAG.
- Emision de veredicto de cuatro clases: `faithful`, `numeric_or_temporal_hallucination`, `contradiction_negation` y `unsupported_fabrication`.
- Clasificacion de errores en seis tipos: `numeric_distortion`, `temporal_error`, `legal_citation_fabrication`, `negation_inversion`, `entity_swap` y `unsupported_extrinsic`.
- Extraccion de fragmentos alucinados verbatim con explicacion breve fundamentada en el contexto.
- Puntuacion de fidelidad continua (faithfulness_score).
- Reescritura corregida de la respuesta, apoyada estrictamente en el contexto de referencia.
- Salida JSON estricta consumible por pipelines automatizados.
- Soporte multilingue: indonesio, javanes, sundanés e ingles.
- No se reporta soporte de tool calling, agentes o vision en la informacion disponible.

## Casos de uso

- Verificacion en pipelines RAG de produccion: el modelo se inserta como etapa posterior a la generacion para auditar cada afirmacion frente a los documentos recuperados y emitir un veredicto JSON antes de mostrar la respuesta al usuario.
- Atencion al cliente automatizada en indonesio: detecta distorsiones numericas o temporales en respuestas sobre productos, plazos o precios y reescribe la respuesta conforme al contexto oficial.
- Cumplimiento legal y regulatorio: clasifica fabricaciones de citas legales (`legal_citation_fabrication`) y ofrece spans verbatim con explicacion, util para auditorias documentales.
- Evaluacion automatica de calidad en CI/CD de sistemas LLM: el esquema tipado y el score de fidelidad permiten integrar el juez como gate de calidad en despliegues de modelos RAG.
- Monitorizacion de sesgos y negaciones: detecta `negation_inversion` y `entity_swap` en respuestas sobre politicas, normativas o datos de clientes.
- Generacion de conjuntos de datos de evaluacion: al reescribir respuestas y etiquetar errores, sirve para construir benchmarks de fidelidad en indonesio y lenguas regionales.
- Aplicacion en mercados de Indonesia, Java y Sunda: cobertura de lenguas locales que los jueces genericos de fidelidad (solo ingles) no cubren.

## Benchmarks y rendimiento

Datos declarados por el autor sobre 300 clusters no vistos del dataset `ridloabelian/nusaverif-bench` (`eval_metrics.json`), con `enable_thinking=False`, greedy `do_sample=False`, prompt `max_length=2800` y `max_new_tokens=400` (100 de contexto largo, 200 de contexto estandar):

| Metrica | Qwen3-4B-Instruct-2507 sin ajustar | NusaVerif-Qwen3-4B-Judge-LoRA | Delta |
|---|---:|---:|---:|
| Validez JSON bruta (`raw_json_valid_rate`) | 1,0000 | 0,9967 | -0,0033 |
| Conformidad estricta de taxonomia y esquema tipado (`strict_raw_json_rate`) | 0,0000 | 0,9967 | +0,9967 |
| Macro-F1 binario de veredicto | 0,9095 | 0,9950 | +0,0855 |
| Macro-F1 de veredicto de cuatro clases | 0,0000 | 0,9498 | +0,9498 |
| Recall de alucinaciones | 0,8503 | 1,0000 | +0,1497 |
| Especificidad en respuestas fieles | 0,9673 | 0,9869 | +0,0196 |
| Token-F1 de frases alucinadas | 0,7870 | 0,9819 | +0,1949 |
| Macro-F1 de atribucion de error (seis tipos) | 0,0000 | 0,9452 | +0,9452 |
| MAE del score de fidelidad (menor es mejor) | 0,1348 | 0,0160 | -0,1188 (8,4x) |

El propio autor advierte que el modelo base ya emitia JSON valido y detectaba falsedades binarias obvias, pero fallaba en alucinaciones sutiles, precision de spans y taxonomia tipificada.

## Requisitos de hardware

- El modelo base Qwen3-4B-Instruct-2507 en BF16 requiere aproximadamente 8-10 GB de VRAM para inferencia; en cuantizacion 4-bit (NF4/GPTQ) baja a unos 3-4 GB estimados, sin datos autorales de medicion.
- GPU recomendadas: NVIDIA L4 (usada por el autor para el entrenamiento QLoRA), A100, H100; para inferencia consumer, RTX 4090, RTX 3090 y GPUs con al menos 8 GB en BF16.
- Cabe en GPU consumer con cuantizacion en 4-bit; en BF16 requiere GPUs de 12 GB o mas.
- Despliegue: via PEFT + Transformers (ver ejemplo del autor con `peft` y `transformers`); no se documenta soporte directo de vLLM, llama.cpp, Ollama o TGI en la informacion disponible. Los adaptadores LoRA pueden fusionarse con el modelo base para compatibilidad con algunos de esos motores, pero el autor no lo documenta.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento consta de 150 pasos en 5282,7 s en una L4, sin datos de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con jueces de fidelidad externos en la informacion disponible. La unica comparacion documentada es contra el propio base sin ajustar:

| Modelo | Parametros | Contexto | Conformidad estricta | Recall alucinaciones | Licencia |
|---|---|---|---|---|---|
| Qwen3-4B-Instruct-2507 (base) | 4.000 M | no disponible | 0,0000 | 0,8503 | Apache 2.0 |
| NusaVerif-Qwen3-4B-Judge-LoRA | 4.000 M (+0,1 GB LoRA) | no disponible | 0,9967 | 1,0000 | Apache 2.0 |

Alternativas de jueces genericos (por ejemplo, modelos de evaluacion de fidelidad en ingles) no estan evaluadas en la model card ni con el mismo benchmark, por lo que se indica "no disponible".

## Limitaciones y advertencias

- Los benchmarks reportados son declarados por el autor (`verified: false` en el model-index) y proceden de su propio dataset NusaVerif-Bench; no hay validacion independiente.
- La evaluacion es sobre 300 clusters del propio suite; el rendimiento fuera de dominio (otros idiomas, otros formatos de contexto) no esta documentado.
- El modelo esta disenado y entrenado para indonesio y lenguas regionales (javanes, sundanés); en ingles su comportamiento puede degradarse.
- La validez JSON bruta baja ligeramente del 1,0000 al 0,9967, por lo que un 0,33 % de salidas puede no ser JSON estricto; es necesario manejo de errores de parseo en produccion.
- Riesgo de alucinacion residual del modelo base en tareas fuera de la verificacion de groundedness; el adaptador no convierte al modelo en un generador de proposito general fiable.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 debe verificarse contra su propia licencia (Apache 2.0 segun el modelo base declarado).
- Requiere descargar el modelo base ademas del adaptador; no es un checkpoint autonomo.
- No dispone de thinking mode (entrenado con `enable_thinking=False`); el contrato JSON es rigido y cualquier cambio de esquema requiere reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/nusaverif-qwen3-4b-judge-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/nusaverif-bench
- Dataset NusaRAG: https://huggingface.co/datasets/ridloabelian/nusarag-bench
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735

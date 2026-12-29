# nola-ai/calder-v2-models

## Resumen

NOLA-AI Calder v2 Models es un repositorio de dos encoders ligeros basados en la arquitectura ModernBERT (Ettin-68M), desarrollados por nola-ai para la pipeline de comprensión documental y descontextualización selectiva de AtomicIQ. El repo incluye `calder_parser_v2`, un parser multitarea para análisis sintáctico y semántico, y `bert_controller_v2`, un cross-encoder controlador de ingesta con cabezales calibrados.

El modelo se distribuye como pesos safetensors para la librería Rust `candle`, lo que permite ejecución sin PyTorch y sin la infraestructura pesada habitual de spaCy o transformers. Cada artefacto pesa unos 140 MiB (144,6 MB y 137,4 MB respectivamente), lo que lo sitúa en la categoría de encoders compactos con uso en CPU y GPU consumer.

Su relevancia reside en la procedencia limpia de los datos de entrenamiento (corpora de dominio público de EE. UU. y material MIT/Apache-2.0, 0% de solapamiento con 9-gramas de evaluación) y en la orientación comercial sin restricciones, algo poco frecuente en modelos de parsing y NER.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder Ettin-68M, `jhu-clsp/ettin-encoder-68m`) |
| Parametros totales | ~68 M (base Ettin-68M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; el runtime `candle` admite cuantizacion pero no se documenta) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`), config.json y tokenizer.json; librería `candle` |

## Arquitectura y entrenamiento

Ambos artefactos comparten la misma arquitectura base: Ettin-68M de `jhu-clsp/ettin-encoder-68m`, un encoder ModernBERT con atención de complejidad subcuadrática y soporte para longitudes de contexto extensas (longitud máxima no especificada en la ficha). Sobre el encoder se añaden cabezales multitarea.

`calder_parser_v2` implementa: parsing de dependencias ClearNLP con scoring biaffine y búsqueda Maximum Spanning Tree multi-raíz (`biaffine + multi-root MST`), etiquetado POS fino PTB, NER BIO con 18 clases OntoNotes y decodificación Viterbi restringida, y cinco cabezales escalares para atributos de cláusula (`modality`, `negated`, `has_condition`, `attributed`, `exemption`).

`bert_controller_v2` es un cross-encoder con cuatro cabezales calibrados en temperatura para la etapa 5.5 de ingesta: `[LEAD_REL]` (guarda contra lead-ins obsoletos), `[NEED_DECTX]` (router de autosuficiencia y skip de NP demostrativos), y `[ENTAIL_FWD]` + `[ENTAIL_BWD]` (crítico de entailment bidireccional). Incluye un archivo `controller_calibration.json` con los parámetros de calibración.

El entrenamiento se declara 100% clean-room sobre corpus comerciales de dominio público (17 U.S.C. § 105) y prosa MIT/Apache-2.0, con maestros de destilación MIT/Apache-2.0 exclusivamente y 0,00% de solapamiento en 9-gramas con el conjunto de evaluación. No se especifica el número total de tokens ni si se aplicó RLHF/DPO (probablemente no dado que son encoders de clasificación y parsing).

## Capacidades

- Parsing de dependencias sintácticas ClearNLP (árboles multi-raíz) sobre texto en inglés o multilingüe según el tokenizer (idiomas no declarados).
- Etiquetado POS fino según PTB.
- Reconocimiento de entidades nombradas (NER) con 18 clases OntoNotes BIO y decodificación Viterbi.
- Clasificación de atributos de cláusula: modalidad, negación, condicionalidad, atribución y exención (5 cabezales escalares).
- Razonamiento de entailment bidireccional (forward y backward) como cross-encoder.
- Clasificación binaria de control: detección de lead-ins obsoletos y decisión de descontextualización (router).
- Calibración de temperatura de los logits de los controladores para uso en umbrales estables.
- No soporta tool calling, visión, audio ni agentes multi-paso: son encoders de tareas de clasificación/etiquetado.

## Casos de uso

- Preprocesado de contratos y documentos legales: usar `calder_parser_v2` para obtener árboles de dependencias, POS y NER antes de pasarlos a un pipeline de extracción de cláusulas; los cabezales `negated`, `modality` y `has_condition` facilitan detectar condiciones y exenciones en contratos.
- Anonimización selectiva y descontextualización: aplicar `bert_controller_v2` para decidir qué frases necesitan reescritura (`[NEED_DECTX]`) y validar la fidelidad semántica del texto reescrito con `[ENTAIL_FWD]`/`[ENTAIL_BWD]`.
- Limpieza de documentos de ingesta: el guard `[LEAD_REL]` permite detectar y eliminar lead-ins obsoletos en encabezados de sección, útil en pipelines de RAG donde encabezados heredados contaminan los chunks.
- Extracción de entidades para enriquecimiento de bases de conocimiento: los 18 tipos OntoNotes cubren personas, organizaciones, ubicaciones, fechas, cantidades y eventos, integrables en sistemas de búsqueda o enlazado de registros.
- Moderación y control de calidad de contenido: los cabezales de modalidad y atribución permiten clasificar si una afirmación es atribuida, condicional o exenta, útil para revisiones de cumplimiento.
- Ejecución embebida en Rust: al depender de `candle`, los modelos se pueden compilar dentro de servicios Rust sin dependencias Python, adecuado para servicios de despliegue ligero con latencia baja en CPU.
- Análisis lingüístico en batch offline: con ~68 M parámetros y peso de ~140 MiB por artefacto, se pueden procesar lotes grandes de documentos en servidores sin GPU o en una única GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~272 MB por artefacto (68 M × 4 B); en fp16/bf16: ~136 MB; en int8: ~68 MB. El repo completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con más de 1 GB liberado (T4, L4, RTX 3060 en adelante, A10, A100). Cabe en GPU consumer con holgura.
- Opciones de despliegue: `candle` (Rust, librería de referencia); no se documenta exportación a GGUF, vLLM, llama.cpp, Ollama ni TGI. Los pesos safetensors y el tokenizer.json permiten convertirlos a otros runtimes si se dispone del código del modelo.
- Latencia y throughput: no disponibles; al ser un encoder de 68 M parámetros es adecuado para inferencia en CPU, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Calder v2 (calder_parser_v2 + bert_controller_v2) | ~68 M (Ettin-68M) | no disponible | Parsing, POS, NER, atributos de cláusula, entailment, router de descontextualización | MIT | Hugging Face, librería `candle` |
| `jhu-clsp/ettin-encoder-68m` | ~68 M | no disponible | Representaciones de encoder (base) | MIT | Hugging Face |
| spaCy `en_core_web_trf` | ~100 M+ | no disponible | POS, NER, dependency parsing | MIT (según componente) | spaCy / transformers |
| Models2vec / modelos de parsing tipo Stanza | variable | no disponible | Parsing y NER | variable | diversa |

Nota: los valores exactos de contexto, rendimiento y tamaño de los comparadores no proceden de la información proporcionada para este modelo; la comparación se limita a arquitectura base, licencia y disponibilidad conocida.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Los datos de entrenamiento proceden de dominio público de EE. UU. y prosa MIT/Apache-2.0, lo que puede sesgar hacia géneros técnicos/legales estadounidenses y prosa de código.
- Riesgo de alucinación: bajo en tareas de etiquetado y clasificación (encoders discriminativos), pero los cabezales de entailment y clasificación de cláusula pueden producir falsos positivos/negativos con umbrales mal calibrados.
- Limitaciones de contexto e idioma: no se especifican la longitud máxima ni los idiomas soportados; el tokenizer proviene de Ettin-68M y el uso principal descrito parece centrado en inglés.
- Licencia: MIT en base y cabezales; el uso comercial está permitido, pero conviene revisar las obligaciones de atribución de `jhu-clsp/ettin-encoder-68m` (MIT) al redistribuir.
- Caveat de producción: la model card enfatiza la ausencia de PyTorch y spaCy, así que la integración real depende de `candle`; si se necesita otro runtime habrá que escribir la carga del modelo y los cabezales desde los archivos safetensors, config.json y tokenizer.json.
- No se documentan métricas de evaluación ni umbrales recomendados; los archivos de calibración (`controller_calibration.json`) son imprescindibles para el uso previsto del controlador.
- Descargas y likes a cero en el momento de la consulta: no hay validación comunitaria publicada.

## Enlaces

- Hugging Face: https://huggingface.co/nola-ai/calder-v2-models
- Base encoder `jhu-clsp/ettin-encoder-68m`: https://huggingface.co/jhu-clsp/ettin-encoder-68m
- Librería `candle` (Hugging Face): https://github.com/huggingface/candle
- Librería `candle` (crates.io): no disponible en la información proporcionada
- Paper de ModernBERT: no disponible en la información proporcionada
- Repositorios o demos adicionales: no disponible en la información proporcionada

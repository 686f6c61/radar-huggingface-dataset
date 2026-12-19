# QinEmPeRoR93/nassila-sanad-7b

## Resumen

Nassila Sanad 7B es un ajuste fino (fine-tuning) del modelo base `inception42/Jais-3-7B`, desarrollado por el usuario QinEmPeRoR93, orientado a una tarea muy concreta: la verificacion (grounding) de afirmaciones extraidas de un manuscrito frente a extractos literales de fuentes, en ingles y arabe. El modelo no es un asistente generalista, sino un componente especializado dentro de la aplicacion Nassila (version 2.2.0 o superior), donde descompone un pasaje en afirmaciones atomicas y devuelve JSON estricto con citas textuales, justificacion y veredicto.

El checkpoint publicado es FT-7L (v131), resultado de fusionar un LoRA en `bfloat16` sobre la arquitectura `k2-horizon` de Jais-3-7B. Se distribuye exclusivamente en formato GGUF cuantizado para `llama.cpp`, con variantes desde BF16 (16,77 GiB) hasta Q4_K_M (5,21 GiB), y esta disenado para funcionar en local sin dependencia de APIs externas. Su relevancia actual radica en que cubre un nicho poco atendido: verificacion academica bilingue con salida estructurada y sin tokens de razonamiento intermedios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer `k2-horizon` (base Jais-3-7B, LoRA fusionado en bfloat16) |
| Parametros totales | 8.999.178.240 (~9B segun metadatos del Hub; el autor lo denomina 7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de despliegue usa `--ctx-size 8192` |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M (Q3_K_M y Q2_K evaluados y descartados) |
| Idiomas soportados | Ingles (en) y arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo parte de `inception42/Jais-3-7B`, un transformer de la familia Jais-3 con arquitectura `k2-horizon`, soportada de forma nativa en `llama.cpp` a partir de builds recientes (>= b13432 / v1.2.0+, PR #29535). Sobre ese base se aplico un ajuste fino con LoRA en `bfloat16` que fue fusionado en los pesos finales, dando lugar al checkpoint FT-7L (v131). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La innovacion tecnica principal es de caracter conductual mas que arquitectonico: el modelo fue entrenado para cerrar inmediatamente la etiqueta think y emitir JSON puro desde el primer byte, con cero tokens de razonamiento intermedio. Segun el autor, esto produce una tasa de parseo estricto de 1.000 bajo `llama-server --jinja`. Ademas, el modelo incorpora la plantilla Jinja de `k2-horizon`, por lo que no requiere el workaround de `--chat-template-file` que si necesitaba el predecesor `nassila-sanad-9b` basado en Qwen3.5. El contrato de salida se denomina `sanad-grounding-v1` e incluye los campos `claim`, `hasNumericClaim`, `sourceQuotes`, `rationale`, `verdict` y `overallVerdict`.

## Capacidades

- Descomposicion de pasajes en afirmaciones atomicas y verificacion frente a extractos de fuente literales.
- Generacion de JSON estricto conforme al esquema `sanad-grounding-v1` desde el primer token, sin tokens de razonamiento.
- Veredictos por afirmacion: `supported`, `weak`, `contradicted`, `not_in_source`, `insufficient_evidence`.
- Deteccion de afirmaciones numericas mediante el campo `hasNumericClaim`.
- Extraccion de citas textuales (`sourceQuotes`) y justificacion de una frase (`rationale`).
- Soporte bilingue ingles-arabe, primera release bilingue de la familia Sanad.
- Compatibilidad con endpoints OpenAI a traves de `llama-server`, LM Studio u Ollama.
- No se documentan capacidades de vision, audio, tool calling generico ni agentes multi-paso; el modelo esta disenado para una unica tarea estructurada.

## Casos de uso

- Verificacion de manuscritos academicos: el modelo recibe un pasaje y los extractos de las fuentes citadas, y devuelve por cada afirmacion un veredicto con la cita literal que la respalda o la contradice. Es adecuado porque su salida JSON encaja directamente en pipelines de revision editorial.
- Revision de articulos en arabe: es la primera release bilingue de Sanad y mantiene una tasa de falsos positivos del 0,00% en arabe con Q6_K segun el autor, lo que lo hace util para publicaciones arabofonas.
- Control de calidad en editoriales cientificas: integrado en Nassila 2.2.0+, el verificador deterministico (`grounding-llm.ts`) consume la salida del modelo y decide el estado final del pasaje (`pass`, `warn`, `insufficient_evidence`).
- Deteccion de afirmaciones numericas no respaldadas: el campo `hasNumericClaim` permite filtrar automaticamente cifras o datos cuantitativos que no aparecen en las fuentes.
- Despliegue local en entornos con requisitos de privacidad: al ser GGUF y ejecutarse con `llama.cpp`, el manuscrito y las fuentes no salen de la maquina, algo relevante para material no publicado.
- Auditoria de tesis y trabajos de fin de master: el modelo puede procesar capitulos completos por pasajes y generar un informe estructurado de afirmaciones no sustentadas.
- Integracion en herramientas de escritura academica: mediante la API compatible con OpenAI de `llama-server`, se puede conectar a editores o plugins que consulten la verificacion mientras el autor redacta.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluacion oficial con 3 semillas (42, 43, 44) bajo el contrato `sanad-grounding-v1` (`temperature=0.2`, `max_tokens=2048`), pero la informacion proporcionada esta truncada y solo se ven las cabeceras de columna (`Parse`, `Verdict`, `Passage Status`, `Quote Validity`, `Pass Recall`, `False Pass`, `False Supported`, `Copied Claims`) sin los valores numericos de la mayoria de celdas.

Datos numericos explicitos que si aparecen en el texto de la model card:

| Metrica | Valor | Contexto |
|---|---|---|
| Parseo estricto JSON | 1.000 | Con `llama-server --jinja`, 0 tokens de razonamiento |
| Tasa de falsos positivos en arabe (Q6_K) | 0,00% | Cuantizacion recomendada |
| Veredicto en arabe (Q6_K) | 0,902 | — |
| Precision de pasaje en arabe (Q5_K_M) | 0,929 | Falsos positivos 0,50% |
| Precision en ingles (Q4_K_M) | 0,975 | Falsos positivos en arabe 2,51% |
| Falsos positivos en arabe (Q3_K_M) | 9,05% | Cuantizacion descartada |
| Division multi-afirmacion en arabe | 0,945 → 0,024 | Colapso con Q3_K_M |
| Puerta ciega en arabe | 10/10 barras superadas | 3 semillas |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que el modelo esta especializado en grounding y no en tareas generales.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: BF16 16,77 GiB (24 GB de VRAM o 32 GB de RAM); Q8_0 8,92 GiB (12 GB+ VRAM); Q6_K 6,89 GiB (10 GB VRAM, 12-16 GB RAM); Q5_K_M 6,02 GiB (8 GB VRAM); Q4_K_M 5,21 GiB (8 GB VRAM, 8-12 GB RAM).
- GPU recomendadas: el autor indica que BF16 cabe en 24 GB de VRAM (por ejemplo RTX 4090, A10G o L4 de 24 GB); Q8_0 en 12 GB o mas; Q6_K en 10 GB; Q5_K_M y Q4_K_M en 8 GB (RTX 3070, RTX 4060 Ti, etc.).
- Cabe en GPU de consumo: si, desde 8 GB de VRAM con Q5_K_M o Q4_K_M; para trabajo intensivo en arabe se recomienda Q6_K.
- Opciones de despliegue: `llama-server` (recomendado, con `--jinja -fa on`), LM Studio y Ollama. Es necesario un build de `llama.cpp` con soporte para `k2-horizon` (>= b13432 / v1.2.0+, PR #29535).
- Latencia y throughput: no disponible.
- Tamano total del repositorio en el Hub: 47,0 GB (incluye todas las cuantizaciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nassila Sanad 7B (este) | ~9B (metadatos) | no disponible (ejemplo con 8192) | Grounding academico bilingue EN/AR, salida JSON estricta | Apache 2.0 | GGUF en Hugging Face |
| Nassila Sanad 9B (FT-6, v119) | ~9B (base Qwen3.5) | no disponible | Grounding solo en ingles; requiere `--chat-template-file` | no disponible en la informacion | Referenciado en la model card |
| Jais-3-7B (base) | ~7B | no disponible | Modelo base arabe-ingles de proposito general | no disponible en la informacion | Hugging Face (`inception42/Jais-3-7B`) |

La comparativa con otros modelos de grounding fuera de la familia Nassila no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (grounding de afirmaciones); no es adecuado como asistente generalista ni para generacion de codigo o matematicas.
- Solo soporta ingles y arabe; no se documenta cobertura de otros idiomas.
- La cuantizacion Q3_K_M degrada gravemente el rendimiento en arabe (falsos positivos del 9,05% y colapso de la division multi-afirmacion de 0,945 a 0,024); el autor la excluye explicitamente.
- Con Q4_K_M la tasa de falsos positivos en arabe sube al 2,51%, por lo que se recomienda Q6_K o Q5_K_M para trabajo en arabe.
- El estado final del pasaje no lo decide el modelo, sino el verificador deterministico de Nassila (`grounding-llm.ts`); usarlo aislado sin ese verificador puede alterar el comportamiento esperado.
- Requiere builds recientes de `llama.cpp` con soporte `k2-horizon`; versiones antiguas no cargaran el modelo.
- La model card no detalla sesgos conocidos, datos de entrenamiento ni riesgos de alucinacion especificos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no hay validacion independiente de la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de documentacion sobre el dataset de ajuste impide verificar posibles restricciones derivadas de los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/QinEmPeRoR93/nassila-sanad-7b
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
- Repositorio Nassila: https://github.com/jamalesam93/Nassila
- Licencia Apache 2.0: https://huggingface.co/QinEmPeRoR93/nassila-sanad-7b (badge de licencia en la model card)

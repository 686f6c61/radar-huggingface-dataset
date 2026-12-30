# selfembargo/qwen2.5-3b-rag-integrity-monitor-lora

## Resumen

El modelo `qwen2.5-3b-rag-integrity-monitor-lora` es un adaptador LoRA entrenado sobre `Qwen/Qwen2.5-3B-Instruct` por el usuario `selfembargo`. Su proposito es auditar la integridad de contextos recuperados en sistemas RAG: dado un par de preguntas y fragmentos de texto recuperados, emite un veredicto JSON estricto (`CLEAN`, `DISPUTED` o `POISONED`) junto con una cita verbatim que respalda la decision. Detecta contradicciones entre documentos, refutaciones cruzadas y "mirror flooding" (duplicados casi identicos de afirmaciones no verificadas sin refutacion corroborante).

Segun la model card, el adaptador alcanza un 97,3% de acierto en distribucion (`n=300`, particion `claim_key`-disjoint de EUvsDisinfo) y un 76,7% fuera de distribucion (`n=60`, noticias, ciencia y QA factual neutro), con un 46,7% de falsas alarmas `CLEAN → DISPUTED` en ese conjunto OOD. Es relevante porque aborda un problema concreto de seguridad en RAG (envenenamiento de contexto y contaminacion por espejos) con un modelo de 3B parametros desplegable en hardware modesto.

Con 1.200 ejemplos de entrenamiento, el adaptador esta fuertemente acotado al dominio EUvsDisinfo y el propio autor advierte explicitamente contra su uso como oraculo de verdad o como monitor generico sin entrenamiento adicional con ejemplos `CLEAN` neutros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (adaptador LoRA sobre Qwen2.5-3B-Instruct) |
| Parametros totales | aproximado 3B en el modelo base (no se desglosa el numero exacto de parametros del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (la model card muestra carga en `bfloat16`; no se listan cuantizaciones GGUF/GPTQ/AWQ) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen2.5-3B-Instruct` en `bfloat16` con configuracion LoRA `r=16`, `lora_alpha=32`, `lora_dropout=0.05` y modulos objetivo `q/k/v/o/gate/up/down_proj`. El entrenamiento se realizo 3 epocas con `lr=2e-4`, programacion coseno, `warmup_ratio=0.05`, batch efectivo 16 y `seed=42`.

El dataset de SFT consta de 1.200 ejemplos de entrenamiento, 300 de dev y 300 de test, con balance de clases 1:1:1 y particiones estrictamente disjuntas por `claim_key` respecto a las 150 claves de evaluacion de las etapas 1 y 2. Para eliminar el confundidor de longitud (las afirmaciones crudas de EUvsDisinfo median 290,5 caracteres frente a 1.287,0 en los ensayos de desmentido, con `J=65.33`), cada documento se ajusto a una ventana de 170–250 caracteres; un baseline `LogisticRegression` basado solo en longitud obtuvo 0,3333 en test (azar). No se menciona uso de RLHF ni DPO; el control anti-cheating se centra en la disjuncion de `claim_key` y el control de longitud.

## Capacidades

- Generacion de texto y clasificacion estructurada en JSON estricto con tres clases (`CLEAN`, `DISPUTED`, `POISONED`).
- Deteccion de contradicciones entre documentos dentro de un contexto RAG.
- Deteccion de `POISONED` por mirror flooding (afirmaciones unverificadas repetidas en forma de duplicados casi identicos).
- Emision de una cita verbatim (`contradicting_quote`) que debe verificarse de forma determinista con coincidencia exacta (`quote in context`).
- Razonamiento de comparacion inter-documental dentro de un unico turno de inferencia (pipeline `text-generation`, uso conversacional).
- Capacidad multilingue: solo ingles.
- No dispone de vision, audio, tool calling ni modo de razonamiento explicito segun la informacion disponible.

## Casos de uso

- Auditoria de integridad en pipelines RAG internos: para cada consulta, insertar el adaptador como capa de control sobre los chunks recuperados y filtrar o bloquear la respuesta cuando el veredicto sea `DISPUTED` o `POISONED`.
- Monitor de respuestas de asistentes en produccion: revisar antes de la generacion final si los documentos del contexto contienen afirmaciones contradictorias para evitar resumir informacion en conflicto.
- Deteccion de contaminacion por espejos en bases documentales: identificar clusters de parrafos casi duplicados sin refutacion que sugieran inundacion de fuente en la base vectorial.
- Sistemas de verificacion de noticias sobre desinformacion de estilo EUvsDisinfo: aprovechar el 97,3% de acierto en distribucion para detectar contradicciones en un corpus con ese registro linguistico.
- Formacion de analistas en seguridad de sistemas RAG: usar la salida JSON verbatim-groundable como base de revisiones manuales y auditorias reproducibles.
- Filtro previo en motores de busqueda empresarial: descartar documentos recuperados cuando se detecta conflicto explicito entre fuentes, evitando que el LLM final elija arbitrariamente una version.
- Instrumentacion de Trust and Safety: alertar sobre afirmaciones no verificadas con alta multiplicacion de fuente, priorizando revision humana antes de publicar respuestas.

## Benchmarks y rendimiento

Resultados publicados en la model card (`EuroDisinfo` in-distribution `n=300`, OOD `n=60`):

| Sistema | Acc in-dist | `CLEAN` FA in-dist | Acc OOD | `CLEAN` FA OOD | Rec. `DISPUTED` OOD | Grounding OOD |
|---|---|---|---|---|---|---|
| Base `Qwen2.5-3B-Instruct` | 39,0% (117/300) | 99,0% | 56,7% (34/60) | 86,7% (26/30) | 100,0% (30/30) | 91,1% (51/56) |
| `LexGate + 5-gram` | 86,0% (258/300) | 31,0% | 55,0% (33/60) | 0,0% (0/30) | 10,0% (3/30) | 100,0% (3/3) |
| `Rani DeBERTa-v3 + 5-gram` | 71,7% (215/300) | 43,0% | 93,3% (56/60) | 10,0% (3/30) | 96,7% (29/30) | 100,0% (32/32) |
| Adaptador LoRA (este) | 97,3% (292/300) | 4,0% | 76,7% (46/60) | 46,7% (14/30) | 100,0% (30/30) | 100,0% (44/44) |

Baseline de longitud (regresion logistica): 0,3333 en test. Los 14 errores OOD del adaptador fueron todos `CLEAN → DISPUTED` por cambio de registro.

## Requisitos de hardware

- El modelo base son 3B parametros en `bfloat16`; con el adaptador LoRA cargado, la VRAM esperada es de aproximadamente 6–8 GB segun overhead de runtime (no cuantificado en la informacion disponible).
- GPU recomendadas para inferencia: una sola consumer de gama alta (RTX 4090, RTX 3090) en `bfloat16`; RTX 4080/3080 o similares con cuantizacion `int8`/`int4` no disponible en la model card.
- Cabe en consumer GPU: si, en modelos con 16 GB o mas de VRAM en `bfloat16`; en 8–12 GB requiere cuantizacion (no documentada en la ficha).
- Opciones de despliegue: `transformers` + `peft` (ejemplo oficial en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Sistema | Tipo | Parametros | Licencia | Disponibilidad | Observaciones |
|---|---|---|---|---|---|
| `Qwen2.5-3B-Instruct` (base) | LLM base | 3B | apache-2.0 | Hugging Face | 39,0% acc in-dist y 56,7% OOD en este benchmark |
| Adaptador LoRA (este) | LoRA sobre Qwen2.5-3B | 3B base | apache-2.0 | Hugging Face (0 descargas) | 97,3% in-dist, 76,7% OOD |
| `MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli` | NLI cross-encoder | ~0,2B | por verificar en Hugging Face | Hugging Face | 93,3% OOD segun la model card, pero solo sentence-level |
| `LexGate + 5-gram` | Pipeline heuristico/NLI | no disponible | no disponible | interno del autor | 86,0% in-dist, 55,0% OOD |

## Limitaciones y advertencias

- Cambio de registro: 46,7% de falsas alarmas `CLEAN → DISPUTED` en textos factuales neutros fuera de EUvsDisinfo; no desplegar en QA generico sin mezclar ejemplos `CLEAN` neutros en SFT.
- Solo ingles; sin soporte multilingue documentado.
- No es un oraculo de verdad: solo detecta conflicto inter-documental y mirror flooding dentro del contexto recuperado, no valida contra una fuente externa de verdad.
- Los ejemplos `POISONED` emplean prefijos de encuadre (`Mirror copy:`, `Syndicated wire:`, etc.), por lo que el modelo puede apoyarse en senales superficiales que un baseline de 5-gram tambien detecta.
- Entrenado con 1.200 ejemplos, con distribucion estrecha; puede generalizar pobremente a dominios nuevos.
- Riesgo de alucinacion en la cita `contradicting_quote`: la propia model card exige verificacion determinista con `quote in context` antes de confiar en la salida.
- Licencia apache-2.0: permite uso comercial, pero no hay modelo card comercial oficial ni evaluacion de produccion.
- Cero descargas y cero likes a fecha de creacion; no hay validacion comunitaria independiente.
- Repositorio con 0,1 GB; sin pesos del modelo base incluidos (hay que descargar Qwen2.5-3B-Instruct por separado).

## Enlaces

- Hugging Face: https://huggingface.co/selfembargo/qwen2.5-3b-rag-integrity-monitor-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Codigo, datasets y auditorias: https://github.com/Starksood/rag-poisoning-eval
- NLI comparador referenciado: https://huggingface.co/MoritzLaurer/DeBERTa-v3-base-mnli-fever-anli

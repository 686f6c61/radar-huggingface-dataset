# QinEmPeRoR93/nassila-sanad-7b

## Resumen

Nassila Sanad 7B es un modelo de lenguaje causal especializado en la verificacion de afirmaciones academicas (grounding) a partir de extractos de fuentes verbatim. Lo desarrolla QinEmPeRoR93 y se construye mediante fine-tuning QLoRA sobre el modelo base inception42/Jais-3-7B, de arquitectura k2-horizon. Su funcion es descomponer un pasaje de un manuscrito en afirmaciones atomicas, extraer citas de apoyo o contradiccion, redactar una justificacion semantica de una frase y emitir veredictos calibrados en JSON estricto (contrato `sanad-grounding-v1`).

El modelo esta disenado para ejecutarse localmente como GGUF en llama.cpp (v1.2.0 o superior), con un objetivo claro: evitar que borradores academicos sin publicar tengan que subirse a APIs en la nube solo para comprobar si las afirmaciones citadas coinciden con sus fuentes. Es bilingue ingles-arabe, con paridad declarada entre ambos idiomas y sin regresion en ingles respecto a la version anterior `nassila-sanad-9b`.

Su relevancia reciente radica en dos factores: primero, supera en grounding en arabe a generalistas abiertos hasta 4,5 veces mas grandes (Jais-3-32B, Qwen3.5-9B, Gemma-4-12B-it, Fanar-2-27B) bajo el mismo contrato de evaluacion; segundo, cierra las etiquetas think en el primer token (0 tokens de razonamiento), lo que reduce latencia y permite salida JSON estricta sin overhead. El modelo tiene 9,0B parametros totales (8.999.178.240).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model sobre k2-horizon (`K2HorizonForCausalLM`), base inception42/Jais-3-7B |
| Parametros totales | 9,0B (8.999.178.240) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.560 tokens de entrenamiento (`max_seq_length=2560`); ventana de inferencia no especificada |
| Tipos de cuantizacion | GGUF mixto calibrado por ΔKL (build recomendada `dkl-5.6g`, 5,60 GiB / 5,335 bpw), Q8_0, Q6_K, Q5_K_M, Q4_K_M (builds previas), bfloat16 sin cuantizar en repo separado |
| Idiomas soportados | Ingles (`en`) y arabe (`ar`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio principal), Safetensors bfloat16 (repo `nassila-sanad-7b-unquant`) |

## Arquitectura y entrenamiento

El modelo parte de inception42/Jais-3-7B, un transformer causal de arquitectura k2-horizon (clase `K2HorizonForCausalLM`, licencia Apache-2.0) con 9,0B parametros. El fine-tuning se realizo en dos fases: adaptacion QLoRA en bfloat16 nativo y fusion limpia mediante `PeftModel.merge_and_unload(safe_merge=True)`, produciendo la version FT-7L (`v131`).

El conjunto de entrenamiento consta de 2.606 filas bilingues adjudicadas por el propietario (1.719 en ingles y 887 en arabe), verificadas con `check_contamination.py` y `ar_train_gates.py` con 0 contaminacion y 0 colisiones lexicas debiles/IE. La funcion de perdida se aplica solo sobre los tokens del asistente (`--assistant-only-loss`) con descarte por desbordamiento (`--on-overflow drop`) para evitar respuestas JSON truncadas por la derecha. Una innovacion tecnica destacable es el cierre inmediato de las etiquetas think en el primer token, lo que elimina los tokens de razonamiento y permite un parseo JSON estricto (1,000) con unas 150 palabras por fila y 2,32 s de latencia mediana en RTX 6000 Ada. Los veredictos finales del pasaje se delegan siempre a codigo determinista (`grounding-llm.ts`), que verifica cada subcadena de cita y normaliza digitos arabigo-indicos antes de los guardas de contradiccion numerica.

## Capacidades

- Generacion de texto y razonamiento orientado a grounding factologico sobre extractos verbatim.
- Descomposicion de pasajes en afirmaciones atomicas (`claims[]`) con campo `hasNumericClaim`.
- Extraccion de citas de apoyo o contradiccion literal (`sourceQuotes[]`).
- Redaccion de justificaciones semanticas de una frase (`rationale[]`).
- Veredictos calibrados por afirmacion y veredicto global del pasaje (`verdict`, `overallVerdict`, `overallRationale[]`) en JSON estricto segun el contrato `sanad-grounding-v1`.
- Bilingue ingles-arabe con paridad declarada y normalizacion de digitos arabigo-indicos (0-9 / ۰-۹) en los guardas de contradiccion numerica.
- Cierre inmediato de etiquetas think (0 tokens de razonamiento), sin overhead de thinking.
- Compatible con `llama-server --jinja` en llama.cpp v1.2.0 o superior (b13432).
- No soporta tool calling, function calling, vision, audio ni agentes multi-paso segun la informacion disponible.

## Casos de uso

- Verificacion pre-publicacion de manuscritos academicos: el modelo recibe un pasaje y extractos verbatim de las fuentes citadas y devuelve afirmaciones atomicas con citas de apoyo o contradiccion y veredicto calibrado en JSON estricto, sin subir borradores sin publicar a APIs en la nube.
- Control de calidad editorial en revistas y repositorios: integrado en un pipeline de submission que ejecuta `eval_grounding.py` sobre cada borrador para detectar afirmaciones no respaldadas por su fuente antes de la revision por pares.
- Auditoria de citas en tesis doctorales: procesamiento por lotes de cientos de filas con ~150 palabras y 2,32 s de latencia mediana en RTX 6000 Ada, factible en local con una GPU de 8 GB usando la build `dkl-5.6g`.
- Deteccion de contradicciones numericas: los guardas deterministas (`grounding-llm.ts`) normalizan digitos arabigo-indicos y comparan cifras entre afirmacion y fuente, util en articulos con datos estadisticos citados en arabe o ingles.
- Verificacion de articulos bilingues arabe-ingles: cobertura nativa de ambos idiomas sin regresion en ingles (99,5% Docling Clean, 97,9% EN v3 Gate), apta para revistas y actas de congresos mixtos.
- Extraccion estructurada de evidencia para bases de datos de revision sistematica: la salida JSON estricta (1,000 de parseo) se ingesta directamente en pipelines de scraping academico sin post-procesado manual.
- Asistencia a revisores y editores: generacion de justificaciones semanticas de una frase por afirmacion para adjuntar al informe de revision, reduciendo el tiempo de comprobacion manual de fuentes.

## Benchmarks y rendimiento

Resultados declarados por el autor bajo el contrato `sanad-grounding-v1` a precision Q8_0 emparejada, `temperature=0.2`, `seed=42`, sin ajuste de prompt por modelo y con fallos de parseo contados como fallos:

| Metrica | Resultado |
|---|---|
| Veredicto de afirmacion en arabe (ciego, 3 semillas) | 90,7% |
| Estado de pasaje en arabe | 92,3% |
| Citas verbatim en arabe | 100,0% |
| Falsos positivos en arabe | 0 / 597 (0,00%) |
| Docling Clean (ingles) | 99,5% |
| EN v3 Gate | 97,9% |
| EN Compound | 95,7% |
| Parseo JSON estricto | 1,000 |
| Latencia mediana (RTX 6000 Ada) | 2,32 s |

Comparativa frente a bases abiertas bajo el mismo contrato (precision Q8_0 emparejada, grounding en arabe ciego):

| Modelo | Diferencia frente a Sanad 7B | Ratio de falsos apoyos |
|---|---|---|
| Jais-3-7B (stock) | -12,4 pp | 22x-99x peor |
| Jais-3-32B | -17,8 pp | 22x-99x peor |
| Qwen3.5-9B | -22,7 pp | 22x-99x peor |
| Gemma-4-12B-it | -22,8 pp | 22x-99x peor |
| Fanar-2-27B | -30,2 pp | 22x-99x peor |
| Fanar-1-9B | -42,2 pp | 22x-99x peor |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Build recomendada `nassila-sanad-7b-dkl-5.6g.gguf`: 5,60 GiB (6,01 GB) en disco, cabe en GPUs de escritorio con 8 GB de VRAM junto con cache KV `q8_0` para 8K de contexto.
- Precision Q8_0: requiere aproximadamente 9-10 GB de VRAM segun el grafo y el contexto activo (no se especifica valor exacto en la model card).
- GPU recomendadas: RTX 6000 Ada para el rendimiento medido (2,32 s de latencia mediana); cualquier GPU con 8 GB o mas es valida para la build `dkl-5.6g`.
- Cabe en GPU de consumo: si, en gamas de 8 GB (RTX 4060, RTX 3070, etc.) con la build cuantizada recomendada.
- Opciones de despliegue: llama.cpp v1.2.0 o superior (b13432) con `llama-server --jinja`, libreria principal del repositorio; depende de soporte nativo de la arquitectura k2-horizon, por lo que Ollama, vLLM y TGI no estan confirmados como compatibles.
- Latencia y throughput: 2,32 s de latencia mediana por fila en RTX 6000 Ada con ~150 palabras por fila; no se declara throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Grounding arabe (delta vs Sanad 7B) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nassila Sanad 7B (este modelo) | 9,0B | 2.560 (entrenamiento) | referencia | Apache-2.0 | HF (GGUF + safetensors) |
| Jais-3-32B | 32B | no disponible | -17,8 pp | no disponible | no disponible |
| Qwen3.5-9B | 9B | no disponible | -22,7 pp | no disponible | no disponible |
| Gemma-4-12B-it | 12B | no disponible | -22,8 pp | no disponible | no disponible |
| Fanar-2-27B | 27B | no disponible | -30,2 pp | no disponible | no disponible |
| nassila-sanad-9b (retirado) | no disponible | no disponible | sustituido | Apache-2.0 (declarada) | HF (solo ingles) |

Nota: los deltas de grounding corresponden a la evaluacion del autor bajo el contrato `sanad-grounding-v1` a Q8_0 emparejado; no son resultados de terceros independientes.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. El modelo se entrena con 2.606 filas adjudicadas por el propietario, lo que puede limitar la generalizacion a dominios academicos muy alejados de los datos de entrenamiento.
- Riesgo de alucinacion en los veredictos de nivel pasaje: la arquitectura delega los veredictos finales (`overallVerdict`) a codigo determinista precisamente para mitigarlo; usar el modelo sin el codigo `grounding-llm.ts` no cumple el contrato de garantia.
- Los guardas numericos requieren normalizacion de digitos arabigo-indicos antes de comparar; sin ella, las contradicciones numericas pueden pasar sin detectarse.
- Cobertura de idiomas limitada a ingles y arabe; cualquier otro idioma queda fuera de lo evaluado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y sin garantias; revisar las obligaciones de la licencia del modelo base Jais-3-7B (tambien Apache-2.0).
- Cierre de etiquetas think en el primer token: si el entorno de despliegue intenta forzar razonamiento adicional, el comportamiento no esta garantizado.
- Sistema de inferencia: requiere llama.cpp v1.2.0 o superior (b13432) por la arquitectura k2-horizon; versiones anteriores pueden cargar el modelo incorrectamente.
- Los resultados de benchmarks son autoinformados por el autor; no hay evaluacion independiente disponible.
- La comparativa frente a generalistas usa solo el contrato `sanad-grounding-v1`; fuera de ese contrato, modelos genericos pueden ser mas versatiles.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/QinEmPeRoR93/nassila-sanad-7b
- Hugging Face (safetensors bfloat16): https://huggingface.co/QinEmPeRoR93/nassila-sanad-7b-unquant
- Modelo base: https://huggingface.co/inception42/Jais-3-7B
- Modelo retirado (solo ingles): https://huggingface.co/QinEmPeRoR93/nassila-sanad-9b
- Repositorio Nassila: https://github.com/gsakkaf93/Nassila
- Documentacion Nassila: https://nassila-web.vercel.app/

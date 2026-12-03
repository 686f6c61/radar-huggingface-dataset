# sdsdsddds/LFM2.5-1.2B-Spanish-Tutor-Idiomatizer-GGUF

## Resumen

LFM2.5-1.2B-Spanish-Tutor-Idiomatizer es un ajuste fino (fine-tuning) del modelo instructivo LiquidAI/LFM2.5-1.2B-Instruct, publicado por el usuario sdsdsddds en Hugging Face. El modelo se presenta como un tutor de rol en castellano sin estado (stateless) y con contexto corto (n_ctx=512), disenado para corregir calcos linguisticos, falsos amigos y construcciones poco naturales en el habla de estudiantes de espanol, a la vez que mantiene una conversacion de rol en personaje. La distribucion se hace unicamente en formato GGUF cuantizado Q4_K_M (730,90 MB), pensada para ejecucion local con llama.cpp.

La relevancia del modelo es acotada pero concreta: cubre un nicho de aprendizaje de idiomas asistido por IA donde el modelo no solo responde, sino que reescribe la intervencion del usuario a un espanol idiomatico antes de contestar. El autor documenta un pipeline de destilacion en cuatro etapas (SFT, DPO, destilacion privilegiada de logits y GKD con WARP) sobre un modelo profesor de 2,6B, comprimiendo el comportamiento en un modelo de 1,17B parametros. La licencia es Apache 2.0 y el modelo hereda la arquitectura del LFM2.5 base de LiquidAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | 1.170.340.608 |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (n_ctx=512, stateless single-turn) |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | es, en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM2.5-1.2B-Instruct y conserva su arquitectura transformer. El autor describe un pipeline de cuatro etapas: (1) SFT con un profesor de 2,6B en espanol, con ponderacion por tokens y anclaje mediante etiquetas think de diagnostico; (2) DPO anclado a referencia sobre el profesor de 2,6B con think fijo tras el cierre de la etiqueta think; (3) destilacion privilegiada de logits top-16 sin pensamiento sobre las 16 capas del modelo de 1,2B, con rank=12 y scale=16.0, alineando 63.894 tokens BPE con ponderacion 1,6x en reescritura y 1,8x en conservacion limpia; (4) rollouts on-policy con critica GKD de 2,6B, DPO y fusion WARP de rango 24. El resultado se fusiona en BF16 y se cuantiza a Q4_K_M.

La innovacion tecnica principal es la compresion de un comportamiento de tutor con diagnostico explicito (via etiquetas think) en un modelo pequeno que opera sin pensamiento en tiempo de inferencia, manteniendo el contrato de formato de dos lineas (Rewrite y Reply). No se detalla la composicion exacta del dataset de entrenamiento ni el numero total de tokens vistos.

## Capacidades

- Reescritura idiomatica: transforma la frase del usuario en espanol natural, conservandola si ya es correcta.
- Correccion de calcos y falsos amigos: entrenado especificamente para reparar transferencias negativas desde la L1 del estudiante.
- Conversacion de rol en personaje: responde en el papel definido por el escenario y cierra con una pregunta de seguimiento.
- Formato estructurado de dos lineas (Rewrite y Reply) con cumplimiento del 100% en el benchmark interno.
- Soporte bilingue es/en en la definicion del escenario y perfil de usuario.
- Inferencia stateless de un solo turno: no mantiene memoria entre peticiones.
- No se documentan capacidades de tool calling, agentes, vision ni audio.

## Casos de uso

- Practica de conversacion guiada: el modelo recibe un escenario de rol y la frase del estudiante, devuelve una version idiomatica y una respuesta en personaje, util para apps de aprendizaje de espanol con feedback inmediato.
- Correccion de calcos en produccion de textos: integrado en un corrector que reescribe frases de aprendices y senala implicitamente la forma natural mediante la linea Rewrite.
- Simulacion de interlocutor en examenes orales: escenarios como pedir direcciones o una entrevista de trabajo, con pregunta de seguimiento para mantener el turno.
- Entrenamiento de profesores: generar pares de frase original y reescritura idiomatica como material didactico.
- Prototipado local en portatil: al ocupar 730,90 MB en Q4_K_M, se puede desplegar con llama.cpp en equipos sin GPU dedicada para demos y pruebas.
- Filtrado de calidad linguistica en foros o chats: detectar y proponer reescrituras de intervenciones con calcos antes de publicarlas.
- Evaluacion comparativa de tecnicas de destilacion: el pipeline documentado sirve como referencia reproducible para investigadores que comprimen tutores linguisticos.

## Benchmarks y rendimiento

Resultados del benchmark interno de 28 items no vistos, segun la model card:

| Metrica | Resultado |
|---|---|
| Similitud coseno semantica de calcos (paraphrase-multilingual-MiniLM-L12-v2) | 0,9795 |
| Reparacion de calcos multi-L1 y falsos amigos (CalqueFix) | 90,0% (18/20) |
| Preservacion de espanol coloquial hablado (CleanKeep) | 87,5% (7/8) |
| Cumplimiento de formato Rewrite y Reply | 100,0% (28/28) |
| Cumplimiento de pregunta de seguimiento en personaje | 100,0% (28/28) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en Q4_K_M el fichero pesa 730,90 MB; la inferencia cabe en menos de 1,5 GB de VRAM o RAM considerando overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 2 GB o mas (GTX 1650, RTX 3050, RTX 4060); tambien funciona en CPU.
- Cabe en GPU consumer: si, practicamente en cualquier modelo actual.
- Despliegue: llama.cpp (formato nativo), Ollama y otros runners compatibles con GGUF; los endpoints son compatibles segun los tags del repo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Spanish-Tutor-Idiomatizer (este) | 1,17B | 512 | GGUF Q4_K_M | Apache 2.0 | Tutor de espanol con reescritura idiomatica |
| LiquidAI/LFM2.5-1.2B-Instruct (base) | 1,17B | no disponible | safetensors y otros | Apache 2.0 | Instructivo generalista |
| Modelos de correccion gramatical tipo GECToR o T5-small ajustados | variable | variable | safetensors | variable | Correccion gramatical, sin rol conversacional |

No se dispone de datos de rendimiento comparables de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto muy limitado (512 tokens) y diseno stateless de un solo turno: no mantiene historial conversacional entre peticiones.
- Entrenado sobre un benchmark interno de solo 28 items; la generalizacion a otros dominios o variantes dialectales no esta validada.
- Riesgo de alucinacion en escenarios de rol no vistos y en la reescritura de frases muy alejadas del registro entrenado.
- Sesgos no documentados: no se detalla la composicion del dataset ni la representacion dialectal (peninsular frente a latinoamericano).
- Solo se publica una cuantizacion Q4_K_M, lo que limita el ajuste fino de la relacion calidad/tamano.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte; verificar el cumplimiento de la licencia del modelo base LiquidAI.
- El formato de salida esta rigido por el contrato de prompt ChatML; desviarse de el puede romper el cumplimiento del 100% documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sdsdsddds/LFM2.5-1.2B-Spanish-Tutor-Idiomatizer-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Paper de DPO: https://arxiv.org/abs/2305.18290
- Paper de GKD (On-Policy Distillation): https://arxiv.org/abs/2306.13649

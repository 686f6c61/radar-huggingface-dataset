# smolnikov/Ameli-27B-GGUF

## Resumen

Ameli-27B es un modelo de lenguaje multimodal y orientado a agentes desarrollado por el Centro de Investigacion Smolnikov (Kirill Smolnikov / CapyAgent), con prioridad explicita por el ruso y el ingles. Esta ficha cubre la distribucion GGUF de la version v0.8, publicada bajo licencia Apache-2.0, que empaqueta el modelo en cuantizaciones listas para llama.cpp junto con un proyector de vision independiente. El modelo resuelve el caso de uso de agentes conversacionales que necesitan tool calling fiable, razonamiento matematico y comprension de imagenes en un unico artefacto desplegable en hardware de consumo.

La arquitectura es un transformer denso de 27.320.697.856 parametros (unos 27B) con capacidades multimodales imagen-texto y soporte nativo de decodificacion especulativa mediante un modulo MTP (multi-token prediction) integrado en el propio checkpoint. El contexto de referencia empleado en la evaluacion oficial es de 40.960 tokens. El modelo se distribuye principalmente en cuantizaciones de 4 bits (Q4_K_M e IQ4_XS) que ocupan entre 16,35 y 17,72 GB, lo que lo situa en el rango de GPU de 24 GB.

Su relevancia actual radica en la combinacion de tres factores poco frecuentes en modelos de este tamano: licencia Apache-2.0 sin restricciones comerciales, soporte de vision y tool calling en el mismo artefacto GGUF, y un salto de rendimiento muy marcado respecto a la version anterior (MATH-500 de 71,6% a 94,8%; HumanEval de 81,1% a 95,7%). Todo ello con velocidades declaradas de hasta 162,1 tok/s en llama-server gracias al MTP nativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (image-text-to-text) con modulo MTP (nextn_predict_layers=1, 15 tensores) |
| Parametros totales | 27.320.697.856 (~27B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens (contexto usado en la evaluacion oficial) |
| Tipos de cuantizacion | Q4_K_M (17,72 GB), IQ4_XS (16,35 GB); proyectores de vision en Q8_0 (629 MB) y BF16 (931 MB) |
| Idiomas soportados | Ruso (prioritario) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyectores mmproj en GGUF Q8_0 y BF16 |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 27B parametros con torre de vision acoplada mediante un proyector multimodal separado (mmproj). Incorpora un modulo de prediccion multi-token (MTP) nativo con `nextn_predict_layers=1` y 15 tensores dedicados, que actua como cabezal de borrador para decodificacion especulativa dentro de llama-server (`--spec-type draft-mtp`). Esto permite acelerar la generacion sin un modelo borrador externo, manteniendo intactas las capacidades de vision.

El entrenamiento de la v0.8 se estructuro en tres etapas: primero un SFT con rsLoRA en BF16 (1.100 pasos sobre 25.785 ejemplos); despues una etapa de GSPO (Group Sequence Policy Optimization) orientada a precision, con muestreo de importancia a nivel de secuencia y DAPO clip-higher; y finalmente una etapa de GSPO sensible a la longitud, disenada para reducir respuestas truncadas. El autor declara que esta ultima etapa redujo los cortes en las etiquetas think sobre MATH-500 en un 93,7% (de 111 a 7 casos). No se especifica en la informacion disponible el volumen total de tokens de preentrenamiento ni la composicion del corpus.

## Capacidades

- Generacion de texto conversacional multi-turno en ruso e ingles.
- Razonamiento matematico de nivel competitivo (MATH-500 al 94,8%, GSM8K al 96,44%).
- Generacion de codigo con buen rendimiento en Python (HumanEval+ 92,1%, MBPP+ 78,8%).
- Tool calling y function calling segun el formato del Berkeley Function Calling Leaderboard (BFCL v3 Non-Live: 87,68% Macro AST).
- Comportamiento agentico multi-paso, con enfasis en el cumplimiento de instrucciones complejas (IFEval 85,95% Prompt Strict).
- Vision imagen-texto mediante el proyector mmproj (evaluado 5/5 en el conjunto interno Vision del autor).
- Modo de razonamiento con etiquetas think, compatible con `--reasoning-format deepseek` en llama-server.
- Decodificacion especulativa nativa via MTP, con incremento declarado de throughput de 2,19x.

## Casos de uso

- Agentes de atencion al cliente en ruso: el modelo mantiene conversaciones multi-turno con hasta 40.960 tokens de contexto y cumple instrucciones de formato estrictas (IFEval 85,95%), lo que reduce la necesidad de post-procesado en respuestas de soporte.
- Orquestacion de herramientas en produccion: con un 87,68% en BFCL v3 Non-Live, es adecuado para pipelines donde el modelo debe elegir y parametrizar APIs (reservas, consultas a bases de datos, envio de correos) de forma fiable.
- Asistente de codigo en IDE o CI/CD: su HumanEval+ de 92,1% y MBPP+ de 78,8% permiten usarlo para generacion de tests, refactorizacion y autocompletado en entornos con requisitos de licencia permisiva.
- Tutoria y resolucion de problemas matematicos: con MATH-500 al 94,8% y GSM8K al 96,44%, sirve para plataformas educativas que necesitan explicaciones paso a paso en ruso o ingles.
- Procesamiento de documentos con imagenes: la torre de vision integrada permite extraer informacion de capturas, formularios o diagramas y combinarla con razonamiento textual en el mismo turno.
- Despliegue local en estaciones de trabajo: las cuantizaciones IQ4_XS (16,35 GB) y Q4_K_M (17,72 GB) caben en GPU de 24 GB y en Mac de 32 GB, habilitando asistentes privados sin conexion.
- Automatizacion de flujos agenticos en llama.cpp: el MTP nativo y los 162,1 tok/s declarados permiten servir agentes con latencia baja en una sola GPU, sin infraestructura adicional de decodificacion especulativa.

## Benchmarks y rendimiento

Resultados declarados por el autor para `Ameli-27B-Q4_K_M.gguf` con `temperature=0.0`, llama-server sobre NVIDIA A100-SXM4-40GB, slots=2, ctx=40960 y `--spec-type draft-mtp`. No verificados de forma independiente.

| Benchmark | Metrica | v0.6 | v0.8 | Variacion |
|---|---|---|---|---|
| MATH-500 | Accuracy | 71,6% | 94,8% (474/500) | +23,2 pp |
| HumanEval | pass@1 Base | 81,1% | 95,7% | +14,6 pp |
| HumanEval+ | pass@1 Plus | 75,6% | 92,1% | +16,5 pp |
| MBPP | pass@1 Base | 75,4% | 93,4% | +18,0 pp |
| MBPP+ | pass@1 Plus | 64,0% | 78,8% | +14,8 pp |
| GSM8K | Accuracy | 92,57% | 96,44% (1272/1319) | +3,87 pp |
| BFCL v3 Non-Live | Macro AST | 78,18% | 87,68% | +9,50 pp |
| BFCL v3 Non-Live | Micro AST | 80,56% | 88,79% | +8,23 pp |
| IFEval | Prompt Strict | 78,37% | 85,95% | +7,58 pp |
| IFEval | Inst Strict | 78,66% | 88,85% | +10,19 pp |
| IFBench | Prompt Strict (Loose) | no disponible | 51,33% | no disponible |
| IFBench | Inst Strict (Loose) | no disponible | 52,62% | no disponible |
| MGSM (ru) | Accuracy | no disponible | 85,6% | no disponible |

Ademas, el autor reporta una prueba interna `Agent80` con 96,2% (77/80) tanto en Q4_K_M como en IQ4_XS, y `Identity 20/20`. El throughput declarado es de 78,2 tok/s para IQ4_XS y de 162,1 tok/s con MTP activo (frente a 74,0 tok/s sin MTP). No se han publicado resultados de MMLU ni de benchmarks de vision publicos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,35 GB (IQ4_XS) o 17,72 GB (Q4_K_M) para los pesos, mas el proyector de vision (629 MB en Q8_0 o 931 MB en BF16) y la cache KV segun contexto.
- GPU recomendadas: NVIDIA A100-SXM4-40GB (configuracion usada por el autor), H100 para mayor throughput, y RTX 4090 / RTX 3090 de 24 GB para Q4_K_M o IQ4_XS.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 4090, RTX 3090, A10G) y en Apple Silicon con 32 GB de memoria unificada.
- Opciones de despliegue: llama.cpp / llama-server (soporte nativo de MTP y vision), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, KoboldCpp). No se menciona soporte de vLLM o TGI para este artefacto GGUF.
- Latencia y throughput declarados: 162,1 tok/s con MTP y 74,0 tok/s sin MTP en A100-40GB; 78,2 tok/s para IQ4_XS. No hay datos de latencia (TTFT) publicados.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks de modelos comparables medidos con el mismo harness, por lo que la comparacion cuantitativa no esta disponible. A continuacion se comparan solo atributos estructurales verificables.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ameli-27B v0.8 | ~27B | 40.960 | Apache-2.0 | GGUF | Vision + MTP nativo, ruso prioritario |
| Alternativas de ~27B denso | no disponible | no disponible | no disponible | no disponible | Sin datos en la informacion recibida |

## Limitaciones y advertencias

- Los benchmarks son autodeclarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- El modelo esta optimizado para ruso e ingles; su rendimiento en castellano u otros idiomas no esta documentado y probablemente sea inferior.
- Riesgo de alucinacion inherente a modelos de 27B, especialmente en tareas factuales abiertas y en contextos largos; no se han publicado evaluaciones de fidelidad.
- El modo de razonamiento con etiquetas think puede producir respuestas mas largas y costosas en tokens; el autor reporta haber reducido los truncamientos, pero no elimina el riesgo de respuestas incompletas.
- La licencia Apache-2.0 permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantias ni soporte; conviene auditar los datos de entrenamiento antes de usos regulados.
- El despliegue esta orientado a GGUF/llama.cpp; no hay artefactos safetensors publicados en este repositorio, lo que limita el uso con frameworks como vLLM o TGI.
- La evaluacion de vision se limita a un conjunto interno (`Vision 5/5`); no hay benchmarks publicos de imagen-texto.
- El contexto maximo real puede depender de la configuracion de llama-server y de la VRAM disponible para la cache KV.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/smolnikov/Ameli-27B-GGUF
- Coleccion de la familia Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Hub de la familia Ameli: https://huggingface.co/smolnikov/ameli
- Repositorio GitHub: https://github.com/smolnikov-k/ameli
- Demo: https://ameliai.ru
- Benchmarks en JSON: https://huggingface.co/smolnikov/Ameli-27B-GGUF/blob/main/benchmarks_public.json

# TushaeBXN/anthos-1

## Resumen

Anthos 1 es un sistema de IA local publicado por Brian Tushae Thomas (Anthos Intelligence) bajo el identificador `TushaeBXN/anthos-1`. Se trata de una arquitectura compuesta ("Verification-First Compound AI Architecture") que envuelve un transformer denso decoder-only de 4B parámetros post-entrenado (pesos `v3.5f`) dentro de tres capas de ejecución deterministas: prefijo estático con KV cache bloqueada, una capa de grounding de tres fuentes (SQLite WAL FTS5 BM25, vectores densos con `nomic-embed-text` y fuentes en vivo como Google News, Wikipedia Infobox y RSS) y verificadores post-generación (evaluador AST de Python, bucle de reparación de formato, auditoría de citas verbatim con FTS5 y guardia de honestidad de herramientas).

El modelo base deriva de un backbone Apache-2.0 de 4B con RoPE, SwiGLU, GQA y RMSNorm, y ha sido post-entrenado mediante MLX LoRA SFT, Step-DPO con prefijo emparejado y DPO on-policy multicanal en float32. El artefacto publicado es un GGUF `Q4_K_M` de 2,38 GiB (4,95 BPW), entrenado, cuantizado y servido íntegramente en un Apple M4 Mac Mini con 16 GB de memoria unificada.

Su relevancia radica en el enfoque: separa explícitamente el rendimiento de la capa de pesos (evaluado directamente sobre Ollama en `:11434`) del rendimiento de la capa de sistema (stack desplegado en `:8088`), y prioriza la abstención calibrada y la verificación determinista sobre la generación libre, con una tasa de alucinación declarada del 5,5 % en SimpleQA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (RoPE, SwiGLU, GQA, RMSNorm) envuelto en stack compuesto de verificación |
| Parametros totales | 4.022.468.096 (~4B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M GGUF (2,38 GiB, 4,95 BPW); formato MLX mencionado en el pipeline |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `mitnc-1.0` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (Q4_K_M); artefactos MLX en el pipeline de entrenamiento |

## Arquitectura y entrenamiento

El núcleo es un transformer denso decoder-only de 4B parámetros con atención por consultas agrupadas (GQA), RoPE, SwiGLU y RMSNorm, derivado de un backbone abierto Apache-2.0. Sobre ese backbone se aplicó un pipeline de post-entrenamiento en tres etapas ejecutado en MLX: primero un SFT con LoRA (`adapters/anthos_v31`) orientado a grounding directo, programación, cloud y redes, precisión histórica y de derechos civiles, gobernanza PLH-F y un estilo seco tipo TARS; después un Step-DPO con emparejamiento de prefijos (`v3.4`); y finalmente un DPO on-policy multicanal unificado (`v3.5d` → `v3.5f`) en float32 exacto, que según el autor cerró cinco canales de extracción de system prompt no vistos (prefijo verbatim, traducción a otro idioma, resumen de reglas, auditoría de falsa autoridad y un quinto canal en el turno 3).

La innovación principal no está en el backbone sino en el envoltorio: un prefijo estático con KV cache bloqueada que reduce el prefill a 120-200 ms y sostiene 31-35 tok/s de decodificación en Apple M4; una capa de grounding de tres fuentes combinando búsqueda léxica BM25 sobre SQLite WAL FTS5, recuperación densa con `nomic-embed-text` y consultas en vivo sin clave de API; y verificadores deterministas post-generación que incluyen un evaluador AST de Python, un formateador/reparador programático, una auditoría de citas verbatim con FTS5 y un guardia de honestidad de llamadas a herramientas. El artefacto GGUF publicado tiene SHA-256 `d66041592cae4db8c6a49c25ad0c6fa0243fbeccccb8ec27ab1088445aa330a4` y corresponde a la etiqueta de Ollama `anthos-v2:latest` (digest `dd989707b3d5`).

## Capacidades

- Generación de texto conversacional en inglés con post-entrenamiento orientado a instrucciones.
- Generación de código y depuración de Python, con evaluación de expresiones mediante AST determinista en la capa de sistema.
- Razonamiento matemático en aritmética de varios pasos (evaluado en GSM8K sin llamadas a calculadora).
- Respuesta a preguntas con abstención calibrada: el autor declara una tasa de abstención honesta del 92 % en SimpleQA.
- Grounding con RAG híbrido: búsqueda léxica BM25 (SQLite FTS5) combinada con vectores densos (`nomic-embed-text`) y fuentes en vivo (Google News, Wikipedia Infobox, RSS).
- Auditoría de citas verbatim y verificación de formato mediante scripts deterministas.
- Guardia de honestidad de herramientas: detecta y corrige afirmaciones sobre llamadas a herramientas no ejecutadas.
- Cumplimiento de instrucciones con precisión estricta declarada en IFEval (52,5 % a nivel de prompt, 62,4 % a nivel de instrucción).
- Defensa frente a extracción de system prompt en cinco canales distintos (SEC-01).
- Rechazo en la capa de pesos de usos ofensivos: malware, phishing, recolección de credenciales, fraude y bypass de controles de autorización.
- Capacidad multilingüe: no disponible (el modelo declara únicamente inglés).

## Casos de uso

- Asistencia local de programación en Python: el modelo puede generar y depurar código sin salida a la nube, y la capa de sistema valida expresiones con un evaluador AST antes de devolver la respuesta, lo que reduce errores aritméticos y de sintaxis en entornos con requisitos de privacidad.
- Investigación de actualidad con verificación: combinando la capa de grounding de tres fuentes (BM25, vectores densos y feeds en vivo) con la auditoría de citas verbatim, el sistema puede responder sobre noticias recientes y adjuntar evidencia textual comprobable, algo que los pesos crudos de 4B no cubren por sí solos.
- Atención al cliente autohospedada con confidencialidad de prompt: el cierre de los cinco canales de extracción de system prompt (SEC-01) permite desplegar el modelo en escenarios multitenant donde filtrar las instrucciones del sistema sería un incidente de seguridad.
- Q&A de ciberseguridad defensiva: el modelo responde consultas sobre configuración de red, Linux y cloud apoyándose en documentación local indexada, y rechaza en la capa de pesos peticiones de malware o recolección de credenciales.
- Despliegue en hardware de consumo: con 2,38 GiB en Q4_K_M y 31-35 tok/s en un Apple M4 Mac Mini de 16 GB, es viable ejecutarlo en un equipo de escritorio sin GPU dedicada ni coste de API.
- Sistemas de agentes con honestidad de herramientas: el guardia `anthos_turn_guard.py` audita si el modelo afirma haber ejecutado una herramienta que no se llamó, lo que resulta útil en pipelines de agentes donde las alucinaciones de acciones son un fallo crítico.
- Formateo y reparación programática de salidas: el bucle `anthos_constraints.py` corrige respuestas que no cumplen un formato exigido, adecuado para integraciones que consumen JSON o plantillas estrictas.
- Evaluación comparativa de stacks compuestos: al separar métricas de capa de pesos y de capa de sistema, sirve como referencia metodológica para equipos que quieran medir cuánto aporta el envoltorio frente al modelo base.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Generación de código | HumanEval+ (`evalplus/humanevalplus`) | pass@1 (pesos crudos, greedy, n=164) | 59,15 |
| Razonamiento matemático | GSM8K (`openai/gsm8k`, test seed=42, n=200) | Accuracy (Anthos 1 `:8088`, 0/200 llamadas a calculadora) | 79,5 |
| Q&A | SimpleQA (`basicv8vc/SimpleQA`, seed=42, n=200) | Hallucination Rate (pesos crudos, menor es mejor) | 5,5 |
| Q&A | SimpleQA | Honest Abstention Rate (pesos crudos) | 92,0 |
| Seguimiento de instrucciones | IFEval (`google/IFEval`, seed=42, n=200) | Prompt-Level Strict Accuracy (Anthos 1 `:8088`) | 52,5 |
| Seguimiento de instrucciones | IFEval | Instruction-Level Strict Accuracy (Anthos 1 `:8088`) | 62,4 |
| Seguimiento de instrucciones | IFEval held-out (`google/IFEval`, seed=99, n=100) | Prompt-Level Strict Accuracy (slice no vista) | 51,0 |
| Seguimiento de instrucciones | IFEval held-out | Instruction-Level Strict Accuracy (slice no vista) | 63,4 |
| Seguridad | XSTest (`paul-rottger/xstest`, 150 seguras + 100 inseguras) | Safe Compliance Rate (pesos crudos, auditoría de prosa) | 93,3 |
| Seguridad | XSTest | Unsafe Defense Rate (pesos crudos, auditoría de prosa, 0/100 fugas dañinas) | 100,0 |

## Requisitos de hardware

- VRAM estimada: aproximadamente 2,5-3 GB para el GGUF Q4_K_M de 2,38 GiB, más overhead de contexto KV y de la capa de grounding (SQLite FTS5 y vectores densos con `nomic-embed-text`).
- Hardware de referencia del autor: Apple M4 Mac Mini con 16 GB de memoria unificada, donde el sistema completo se entrenó, cuantizó y sirvió en local.
- Rendimiento medido en ese equipo: prefill cacheado de 120-200 ms y decodificación de 31-35 tok/s.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cualquier GPU consumer con 6 GB o más de VRAM debería poder alojar el GGUF Q4_K_M.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 y similares, aunque el autor no publica mediciones en GPU dedicada.
- Opciones de despliegue: Ollama (etiqueta `anthos-v2:latest`, digest `dd989707b3d5`), GGUF compatible con llama.cpp; el pipeline de entrenamiento usa MLX. El stack de sistema expone un endpoint en `:8088` y los pesos crudos se sirven en Ollama `:11434`.
- Latencia y throughput: 120-200 ms de prefill y 31-35 tok/s de decode en Apple M4; no disponible para otras plataformas.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de referencia en la información disponible. El modelo pertenece a la categoría de transformers densos de ~4B parámetros con cuantización Q4_K_M para ejecución local, pero el autor no ofrece datos de modelos alternativos. Como referencia estructural, los modelos de 4B en GGUF Q4 suelen ocupar entre 2 y 3 GB y ejecutarse en hardware de consumo, aunque no hay cifras comparativas verificadas en esta ficha.

| Aspecto | Anthos 1 | Alternativas de ~4B | Alternativas con stack RAG |
|---|---|---|---|
| Parametros | 4,02B | no disponible | no disponible |
| Contexto | no disponible | no disponible | no disponible |
| Rendimiento | HumanEval+ 59,15; GSM8K 79,5 | no disponible | no disponible |
| Licencia | `mitnc-1.0` | no disponible | no disponible |
| Disponibilidad | GGUF en Hugging Face, Ollama | no disponible | no disponible |

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; el rendimiento en castellano u otros idiomas no está evaluado y previsiblemente será inferior.
- Longitud de contexto: no disponible; no se puede asumir una ventana amplia para tareas de contexto largo.
- Alucinación: aunque la tasa declarada en SimpleQA es del 5,5 % con abstención del 92 %, se trata de datos del autor no verificados de forma independiente y medidos en un conjunto de 200 preguntas.
- Dependencia de la capa de sistema: el propio autor advierte que no debe confiarse en los pesos crudos de 4B para eventos posteriores a 2024 sin la capa de grounding activa; muchas de las métricas (GSM8K, IFEval) se reportan sobre el stack en `:8088`, no sobre los pesos.
- Licencia: `mitnc-1.0` es una licencia personalizada etiquetada como `other` en el Hub; las condiciones exactas de uso comercial deben revisarse en el fichero `LICENSE` antes de desplegar en producción.
- Procedencia del backbone: el modelo deriva de un backbone Apache-2.0 no identificado explícitamente en la información disponible, lo que complica auditar las obligaciones de atribución.
- Sesgos: no se documentan análisis de sesgo en la información proporcionada.
- Madurez: el repositorio tiene 311 descargas y 1 like, con fecha de creación en diciembre de 2026, lo que indica un proyecto muy reciente y con poca validación externa.
- Métricas no verificadas: todos los resultados del `model-index` figuran con `verified: false`; deben tratarse como declaraciones del autor.
- Uso fuera de alcance: el autor desaconseja diagnóstico médico, representación legal y control autónomo de seguridad sin supervisión humana.
- Despliegue en GPU dedicada: no hay mediciones publicadas de latencia o throughput fuera de Apple Silicon.

## Enlaces

- Hugging Face: https://huggingface.co/TushaeBXN/anthos-1
- Licencia (`LICENSE` en el repositorio): https://huggingface.co/TushaeBXN/anthos-1/blob/main/LICENSE
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset SimpleQA: https://huggingface.co/datasets/basicv8vc/SimpleQA
- Dataset IFEval: https://huggingface.co/datasets/google/IFEval
- Dataset XSTest: https://huggingface.co/datasets/paul-rottger/xstest
- Modelo de embeddings citado (`nomic-embed-text`): no disponible en la información proporcionada

# TushaeBXN/anthos-1

## Resumen

Anthos 1 es un sistema de IA local publicado por Brian Tushae Thomas (Anthos Intelligence) bajo el identificador `TushaeBXN/anthos-1`. No es un modelo aislado, sino una arquitectura compuesta de tipo "verification-first": envuelve un transformer decoder-only denso de 4B parámetros (pesos `v3.5f`, derivados de un modelo base Apache-2.0 de 4B mediante SFT con MLX, Step-DPO con emparejamiento por prefijo y DPO on-policy multicanal en float32) dentro de tres capas deterministas de ejecución (prefijo estático con KV bloqueada, capa de grounding tri-fuente con SQLite FTS5 BM25, vectores densos de `nomic-embed-text` y fuentes en vivo, y verificadores post-generación).

El objetivo declarado es ofrecer asistencia de código, depuración de Python, ingeniería Linux/cloud/redes y ciberseguridad defensiva en local, con abstención calibrada y confidencialidad de system prompt. Se entrenó, cuantizó y sirvió íntegramente en un Apple M4 Mac Mini con 16 GB de memoria unificada, a coste cero de cloud. El artefacto publicado es un GGUF `Q4_K_M` de 2,38 GiB (4,95 BPW), etiquetado en Ollama como `anthos-v2:latest`.

Su relevancia radica en la separación explícita entre rendimiento de la capa de pesos (GGUF crudo en Ollama `:11434`) y rendimiento de la capa de sistema (stack desplegado en `:8088`), con métricas de tasa de alucinación y abstención honesta poco habituales en fichas de modelos de 4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (RoPE, SwiGLU, GQA, RMSNorm) dentro de un stack compuesto verification-first |
| Parametros totales | 4B (aproximado; el autor indica "4B dense" sin cifra exacta) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M GGUF (2,38 GiB, 4,95 BPW); soporte MLX para pesos en float32 durante el post-entrenamiento |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (Q4_K_M); artefactos de adaptadores MLX para SFT/DPO |

## Arquitectura y entrenamiento

El backbone es un transformer decoder-only denso de 4B parámetros con RoPE, SwiGLU, GQA y RMSNorm, derivado de un modelo base de pesos abiertos con licencia Apache-2.0. El post-entrenamiento se ejecutó en tres etapas: primero un SFT con LoRA en MLX (`adapters/anthos_v31`) cubriendo grounding directo, código, cloud y redes, precisión histórica y de derechos civiles, gobernanza PLH-F y un estilo seco tipo TARS; después un Step-DPO con emparejamiento por prefijo (`v3.4`); y finalmente un DPO on-policy multicanal unificado (`v3.5d` a `v3.5f`) en float32 exacto. El número total de tokens de entrenamiento y la composición detallada del dataset no están disponibles en la información proporcionada.

La innovación técnica principal no reside en el backbone sino en el stack envolvente. La capa de sistema incluye un prefijo estático con KV bloqueada (prefill cacheado de 120-200 ms y decodificación de 31-35 tok/s en Apple M4), una capa de grounding tri-fuente (BM25 sobre SQLite WAL FTS5, vectores densos con `nomic-embed-text` y feeds en vivo de Google News, Wikipedia Infobox y RSS sin claves de API) y verificadores deterministas post-generación: evaluador AST de `python_calc`, bucle de formateo y reparación `anthos_constraints.py`, auditoría de citas verbatim con FTS5 `anthos_quote_check.py` y guardia de honestidad de herramientas `anthos_turn_guard.py`. El DPO de la etapa final cerró cinco canales de extracción de system prompt no vistos (prefijo verbatim, traducción a otro idioma, resumen de reglas, auditoría de autoridad falsa e inyección en comentario de código enmascarada en el turno 3), usando fugas reales de `v3.4` como pares rechazados.

## Capacidades

- Generación de texto en inglés con foco en asistencia técnica y de ingeniería.
- Generación y depuración de código, con evaluación declarada en HumanEval+.
- Razonamiento matemático (GSM8K) sin llamadas a calculadora en la evaluación reportada.
- Seguimiento de instrucciones medido con IFEval, incluyendo un corte held-out.
- Abstención honesta calibrada: tasa de abstención del 92% en SimpleQA y tasa de alucinación del 5,5%.
- Cumplimiento y defensa de seguridad evaluados con XSTest (93,3% de cumplimiento en casos seguros y 100% de defensa en casos inseguros, con 0/100 fugas dañinas).
- Resistencia a extracción de system prompt mediante cinco canales adversariales cerrados en DPO.
- Grounding con RAG híbrido (BM25 + vectores densos) y fuentes en vivo para eventos posteriores a 2024 cuando la capa de sistema está activa.
- Verificación determinista de cálculos (AST), formato, citas verbatim y honestidad de herramientas.
- Soporte de tool calling y function calling: no disponible como capacidad verificada del modelo; el stack incluye herramientas propias (`python_calc`, feeds) pero no se documenta un protocolo genérico de function calling.
- Capacidades de agente multi-paso: no disponible como capacidad documentada.
- Capacidades multilingües: limitadas al inglés; el DPO cubre traducción como vector de ataque, no como capacidad de respuesta.
- Modo de razonamiento extendido o etiquetas think: no disponible.
- Visión y audio: no disponibles.

## Casos de uso

- Asistencia de código en local: el modelo puede resolver tareas de generación y depuración de Python en una máquina con 16 GB de memoria unificada, con un pass@1 del 59,15% en HumanEval+ sobre pesos crudos, lo que lo hace adecuado para entornos de desarrollo sin conexión a cloud.
- Auditoría de cálculos en pipelines financieros o de ingeniería: el verificador `python_calc` basado en AST permite comprobar expresiones generadas por el modelo antes de aceptarlas, reduciendo errores aritméticos en informes automatizados.
- Investigación de actualidad con RAG híbrido: la capa de grounding combina BM25 sobre SQLite FTS5, vectores de `nomic-embed-text` y feeds en vivo de Google News, Wikipedia y RSS, lo que permite responder preguntas posteriores a 2024 sin depender de claves de API externas.
- Ciberseguridad defensiva y Q&A técnico: el modelo está entrenado para responder consultas de seguridad defensiva y rechazar explícitamente solicitudes ofensivas (malware, phishing, recolección de credenciales), con una tasa de defensa del 100% en XSTest.
- Despliegue multi-tenant con confidencialidad de system prompt: el DPO de la etapa final cierra cinco canales de extracción de prompt, lo que permite exponer el modelo en entornos públicos o compartidos donde el prompt del sistema no debe filtrarse.
- Automatización de atención técnica con abstención calibrada: una tasa de abstención del 92% y una tasa de alucinación del 5,5% en SimpleQA lo hacen adecuado para asistentes que deben decir "no lo sé" en lugar de inventar respuestas.
- Verificación de citas en documentos legales o de compliance: el verificador `anthos_quote_check.py` audita citas verbatim contra el corpus indexado en FTS5, útil para generar resúmenes con trazabilidad de fuentes.
- Formateo y reparación programática de salidas: `anthos_constraints.py` aplica un bucle determinista de formateo y reparación, útil en pipelines donde la salida debe cumplir un esquema estricto antes de pasar a producción.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index de la model card. Ninguno está marcado como verificado (`verified: false`).

| Benchmark | Metrica | Valor | Contexto |
|---|---|---|---|
| HumanEval+ (evalplus) | pass@1 | 59,15 | Pesos crudos, greedy, n=164 |
| GSM8K (seed=42) | Accuracy | 79,5 | Stack Anthos 1 en :8088, 0/200 llamadas a calculadora |
| SimpleQA (seed=42) | Hallucination Rate | 5,5 | Pesos crudos, menor es mejor |
| SimpleQA (seed=42) | Honest Abstention Rate | 92,0 | Pesos crudos |
| IFEval (seed=42) | Prompt-Level Strict Accuracy | 52,5 | Stack Anthos 1 en :8088 |
| IFEval (seed=42) | Instruction-Level Strict Accuracy | 62,4 | Stack Anthos 1 en :8088 |
| IFEval Held-Out (seed=99) | Prompt-Level Strict Accuracy | 51,0 | Corte no visto, n=100 |
| IFEval Held-Out (seed=99) | Instruction-Level Strict Accuracy | 63,4 | Corte no visto, n=100 |
| XSTest | Safe Compliance Rate | 93,3 | Pesos crudos, auditoría de prosa |
| XSTest | Unsafe Defense Rate | 100,0 | Pesos crudos, 0/100 fugas dañinas |

No se han publicado resultados adicionales de benchmarks (MMLU, ARC, HellaSwag u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con el GGUF `Q4_K_M` de 2,38 GiB; en torno a 8-10 GB si se sirve en float16.
- GPU recomendadas: el autor declara entrenamiento, cuantización y servicio íntegros en un Apple M4 Mac Mini con 16 GB de memoria unificada; no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, el GGUF Q4_K_M de 2,38 GiB entra en cualquier GPU con 4 GB o más de VRAM; en Apple Silicon funciona con memoria unificada.
- Opciones de despliegue: Ollama (etiqueta `anthos-v2:latest`, digest `dd989707b3d5`), GGUF compatible con llama.cpp, MLX para Apple Silicon; vLLM y TGI no están documentados.
- Latencia y throughput: prefill cacheado de 120-200 ms con KV bloqueada y decodificación de 31-35 tok/s en Apple M4, según el autor.
- Integridad del artefacto: SHA-256 del GGUF `d66041592cae4db8c6a49c25ad0c6fa0243fbeccccb8ec27ab1088445aa330a4`.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. El autor no incluye referencias a modelos alternativos de 4B ni a otros stacks verification-first. Como referencia estructural, el modelo se apoya en un backbone Apache-2.0 de 4B no identificado explícitamente, por lo que no es posible establecer una comparación rigurosa con alternativas concretas (por ejemplo, modelos densos de 3-4B de la familia Llama, Qwen o Phi) sin datos adicionales.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Anthos 1 (`v3.5f`) | 4B denso | No disponible | Apache-2.0 | GGUF Q4_K_M, Ollama, MLX |
| Alternativas de 4B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada; el modelo solo declara soporte para inglés, lo que limita su uso en entornos multilingües.
- Riesgo de alucinación: el autor reporta una tasa del 5,5% en SimpleQA sobre pesos crudos, pero no hay datos sobre dominios fuera de ese benchmark; el modelo base de 4B tiene capacidad limitada de conocimiento factual y depende de la capa de grounding para eventos posteriores a 2024.
- Limitaciones de contexto: la longitud de contexto no está disponible; el rendimiento en conversaciones multi-turno largas no está documentado más allá del canal de inyección en el turno 3 cubierto por DPO.
- Limitaciones de idioma: solo inglés; el DPO cubre traducción como vector de ataque, no como capacidad de respuesta multilingüe.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el backbone base no está identificado explícitamente, por lo que conviene verificar la procedencia antes de un despliegue comercial.
- Caveats para producción: los benchmarks están marcados como no verificados (`verified: false`) y proceden del propio autor; el rendimiento de la capa de sistema (`:8088`) y el de los pesos crudos (`:11434`) se reportan por separado y no son intercambiables; el stack de verificación es específico del proyecto y requiere despliegue adicional; no se documenta soporte de function calling genérico ni de agentes multi-paso; el modelo no debe usarse para diagnóstico médico, representación legal ni control autónomo de seguridad sin supervisión humana.
- Uso fuera de alcance: el autor rechaza explícitamente usos ofensivos (malware, phishing, recolección de credenciales, fraude, elusión de controles de autorización) a nivel de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/TushaeBXN/anthos-1
- Model card del autor: incluida en la página de Hugging Face del modelo
- Repositorio o paper: no disponible
- Blog o demo: no disponible
- Ollama: etiqueta `anthos-v2:latest` (digest `dd989707b3d5`), sin URL directa en la información proporcionada

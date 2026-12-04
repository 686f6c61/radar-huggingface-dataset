# Wasserstoff-AI/odin-forge

## Resumen

Wstf-Odin-Forge es un modelo de lenguaje ultracompacto de 0,6 mil millones de parametros (596.049.920 segun los pesos en safetensors) desarrollado por Wasserstoff Innovation. Se construye mediante ajuste fino sobre Qwen/Qwen3-0.6B y se distribuye con licencia Apache-2.0. Su proposito no es la generacion de texto generalista, sino actuar como orquestador agentico especializado en la emision de procedimientos operativos estandar (SOP) autenticos por oficio, con anclaje temporal, planificacion de flujos de trabajo y llamada estricta a herramientas.

El modelo aborda un problema concreto: los LLM generalistas tienden a producir SOP genericos y desactualizados, y fallan al mapear cada etapa de un procedimiento a las herramientas disponibles en un runtime agentico. Odin-Forge aplica, ya en el primer turno, reglas doradas especificas de cada profesion (abogacia, ingenieria de software, diseno UX, edicion de video, guion) dentro de etiquetas think, y emite planes estructurados compatibles con LangGraph, Ollama y llama.cpp.

Su relevancia actual reside en la combinacion de un tamano minimo (inferencia en CPU y GPU de consumo) con un cumplimiento estricto de esquemas JSON y tool calling, lo que lo hace apto para despliegues en el borde y entornos con recursos limitados. El contexto maximo no esta declarado en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3-0.6B) |
| Parametros totales | 596.049.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q8_0 (8,50 BPW), GGUF Q4_K_M (5,24 BPW) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, Modelfile de Ollama |

## Arquitectura y entrenamiento

Odin-Forge es un ajuste fino de Qwen3-0.6B, un transformer decoder-only denso. La model card describe una "arquitectura cognitiva de cuatro fases" orientada a la planificacion SOP: identificacion del oficio y reglas doradas, anclaje temporal y verificacion de fuentes, mapeo de etapas a herramientas y auditoria de calidad. El modelo conserva la plantilla nativa de Qwen3, incluyendo etiquetas think para el razonamiento y el formato de tool calling de dicha familia.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card si menciona componentes funcionales como memoria de errores (bug-memory), recuperacion aumentada temporal (temporal-RAG) y planificacion de tablero de larga duracion, que sugieren un entrenamiento orientado a tareas agenticas y verificacion de frescura documental, aunque sin especificar la metodologia exacta.

## Capacidades

- Generacion de SOP profesionales por oficio: abogacia, ingenieria de software, diseno UX/producto, edicion de video y guion, con reglas especificas por disciplina.
- Razonamiento con etiquetas think para auditar y estructurar el plan antes de responder.
- Tool calling y function calling con cumplimiento estricto de esquema JSON (100% de validez declarada en 220 casos).
- Orquestacion agentica y planificacion multi-paso, con soporte declarado para LangGraph y reanudacion de planes de larga duracion.
- Anclaje temporal: verificacion de la fecha actual, deteccion de documentos obsoletos y busqueda en fuentes primarias con filtro since_date.
- Memoria de errores y recuperacion aumentada (bug-memory, RAG, temporal-RAG).
- Generalizacion zero-shot a oficios no vistos (evaluada en Clinical Trial Lead).
- Capacidades multilingues: solo ingles declarado.

## Casos de uso

- Generacion de SOP para equipos legales: el modelo produce procedimientos de investigacion y redline de contratos (por ejemplo, adendas de privacidad SaaS) aplicando IRAC y jerarquia de autoridades, util para estandarizar el trabajo de equipos juridicos internos.
- Orquestacion de agentes en LangGraph: emite planes estructurados que mapean cada etapa a herramientas concretas, lo que permite integrarlo como nodo planificador en pipelines agenticos existentes.
- Asistencia en ingenieria de software: genera procedimientos de depuracion con analisis de radio de impacto, ediciones minimas y guardarrailes de seguridad, adecuado para flujos de CI/CD con verificacion automatizada.
- Diseno de producto y UX: elabora matrices de estados (vacio, carga, error) y checklists de accesibilidad WCAG AA, util para equipos que necesitan plantillas de revision consistentes.
- Postproduccion de video: produce SOP de ingesta, montaje A-Roll/B-Roll, mezcla de loudness LUFS y control de calidad final, aplicable como guia operativa en estudios pequenos.
- Despliegue en el borde o en CPU: con GGUF Q4_K_M (378 MB) puede ejecutarse en Ollama sobre hardware de consumo o servidores sin GPU, para asistentes internos de bajo coste.
- Verificacion de frescura documental en RAG: comprueba fechas y descarta fuentes cacheadas obsoletas antes de responder, util en bases de conocimiento corporativas que requieren trazabilidad temporal.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Temporal Freshness, Self-Audit & Legal Multi-Hop (n=10) | 100,0% |
| Professional SOP Personalities Score (7 oficios, 2 zero-shot) | 93,5 / 100 |
| Unseen Orchestration Pass Rate (n=120) | 90,8% |
| Core Tool & Bug-Memory Pass Rate (n=100) | 83,0% |
| Strict Tool-Call Schema Validity (n=220) | 100,0% |
| Zero-Shot Cloud Security & Ops Rules (dominio no visto) | 100,0% |

La model card anade cifras internas adicionales no incluidas en el model-index: 87,3% agregado en 220 casos no vistos, 65,0 en codigo multi-archivo en vivo y 5/5 en reglas de seguridad cloud. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en BF16; unos 0,7 GB con GGUF Q8_0 y unos 0,45 GB con Q4_K_M (mas overhead de contexto).
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM; no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060 y GPUs integradas modestas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna, y tambien en CPU pura con Q4_K_M.
- Opciones de despliegue: Ollama (via hf.co con etiqueta Q8_0 o Q4_K_M), llama.cpp, Transformers, vLLM y text-generation-inference (declarado en los tags).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| Wstf-Odin-Forge | 0,6B | no disponible | Orquestacion agentica y SOP | Apache-2.0 |
| Qwen3-0.6B (base) | 0,6B | no disponible | Texto general | Apache-2.0 |
| Modelos agenticos de 0,5-1B | no disponible | no disponible | Tool calling general | variable |

La comparacion con alternativas especializadas en orquestacion agentica de tamano similar no esta disponible en la informacion proporcionada; el referente directo es su modelo base Qwen3-0.6B, sobre el que anade ajuste especifico para SOP y tool calling estricto.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El contexto maximo no esta documentado, lo que dificulta dimensionar conversaciones largas o documentos extensos.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; deben tomarse con cautela.
- Riesgo de alucinacion inherente a un modelo de 0,6B, especialmente en dominios legales o de seguridad donde la precision es critica.
- El rendimiento en codigo multi-archivo en vivo es bajo (65,0 declarado), por lo que no es adecuado como generador de codigo principal.
- Sesgos no documentados en la informacion disponible.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se apoya en Qwen3-0.6B; conviene revisar las condiciones de la familia base.
- No debe usarse como sustituto de revision profesional en contextos legales, clinicos o de seguridad sin supervision humana.

## Enlaces

- Hugging Face: https://huggingface.co/Wasserstoff-AI/odin-forge
- Sitio del desarrollador: https://thewasserstoff.com
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B

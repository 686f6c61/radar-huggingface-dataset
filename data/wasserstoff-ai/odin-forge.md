# Wasserstoff-AI/odin-forge

## Resumen

Wstf-Odin-Forge (v3.1) es un modelo de lenguaje ultracompacto de 0,6 mil millones de parámetros desarrollado por Wasserstoff Innovation (Wasserstoff-AI), construido mediante ajuste fino sobre Qwen/Qwen3-0.6B. Está diseñado específicamente como orquestador agéntico conversacional, con énfasis en descubrimiento interactivo de requisitos, aplicación de procedimientos operativos estándar (SOP) profesionales y razonamiento temporal con soporte de tool calling y function calling. Se distribuye bajo licencia Apache-2.0 en formatos BF16 safetensors, GGUF Q8_0 y Q4_K_M, además de un Modelfile listo para Ollama.

El modelo resuelve el problema de integrar un agente ligero capaz de ejecutarse en CPU o hardware de consumo manteniendo una alta fiabilidad en la generación de JSON válido para herramientas (100 % en formato y 98,3 % en validez estricta de esquema sobre n=120 según el autor). Incorpora un modo de razonamiento con etiquetas think heredado de Qwen3, y aplica "reglas de oro" específicas por oficio dentro de ese bloque de razonamiento para generar SOP estructurados en seis etapas.

Su relevancia actual radica en la combinación de tamaño reducido (596 millones de parámetros reales en safetensors), huella mínima (378 MB en Q4_K_M) y throughput de aproximadamente 88-91 tokens por segundo en CPU, lo que lo hace adecuado para pipelines LangGraph, RAG temporal y despliegues locales sin GPU. El contexto operativo recomendado en los ejemplos de la model card es de 8192 tokens.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parámetros totales | 596.049.920 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos usan num_ctx=8192 |
| Tipos de cuantización | BF16 (safetensors), GGUF Q8_0 (8,50 BPW), GGUF Q4_K_M (5,24 BPW) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF, Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B, un transformer decoder-only con modo de razonamiento nativo mediante etiquetas think y plantilla de herramientas integrada. Wasserstoff-AI ha realizado un ajuste fino orientado a tres ejes: descubrimiento conversacional (formular preguntas aclaratorias ante peticiones ambiguas en lugar de disparar llamadas a herramientas de forma prematura), aplicación de SOP profesionales por oficio (abogado, diseñador UI/UX, editor de vídeo, guionista, ingeniero de software y oficios no vistos en zero-shot como líder de ensayo clínico) y orquestación estricta de tool calling con esquemas JSON.

La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. Sí se documenta que las "reglas de oro" por oficio se aplican dentro del bloque de razonamiento (etiquetas think) y que el modelo genera SOP estructurados en seis etapas mapeadas directamente a las herramientas disponibles. La innovación principal es la combinación de razonamiento temporal (verificación de la fecha actual antes de responder consultas de frescura, detección de documentos obsoletos y resolución de conflictos legales multi-hop) con un comportamiento conversacional corregido en v3.1 que evita bucles y llamadas a herramientas prematuras sin necesidad de system prompt.

## Capacidades

- Generación de texto conversacional multi-turno con preguntas aclaratorias ante prompts ambiguos.
- Razonamiento con modo think (etiquetas think) heredado de Qwen3.
- Tool calling y function calling con salida JSON estructurada y validación estricta de esquema.
- Orquestación agéntica multi-paso: planificación en tablero de tareas, adquisición de documentación web oficial y bucles de memoria episódica de errores.
- Generación de SOP profesionales en seis etapas para distintos oficios, con checklist de QA.
- Razonamiento temporal: consulta de fecha actual, detección de documentación obsoleta y resolución de conflictos legales multi-hop.
- Integración con LangGraph mediante langchain-ollama y bind_tools.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Descubrimiento de requisitos en asistentes de producto: ante un prompt vago como "quiero crear una app", el modelo formula preguntas aclaratorias concisas (plataforma, audiencia, problema central, stack) antes de proponer una arquitectura, evitando llamadas prematuras a herramientas.
- Orquestación de agentes en LangGraph: se integra vía ChatOllama con bind_tools, exponiendo herramientas como obtención de fecha o inicialización de tablero de tareas, y devuelve tool_calls con JSON válido en el 100 % de los casos evaluados por el autor.
- Generación de SOP legales: con el rol de abogado senior corporativo, produce un SOP de seis etapas con checklist de QA para revisar un DPA de SaaS empresarial, apoyándose en sus reglas de oro específicas del oficio.
- Planificación de producción audiovisual: como editor de vídeo senior, genera un SOP editorial completo (especificaciones de entrega, radio cut de A-Roll, B-Roll, audio LUFS, color, QC) para un documental 4K de YouTube.
- RAG temporal y verificación de vigencia documental: comprueba primero la fecha actual, detecta estatutos o documentos obsoletos y selecciona fuentes oficiales de 2026 frente a blogs o foros.
- Despliegue local en CPU para prototipado: con Q4_K_M (378 MB) y aproximadamente 91 tok/s en CPU, permite iterar sobre flujos agénticos en portátiles sin GPU.
- Automatización de planificación de tareas: inicializa planes estructurados con objetivo, lista de tareas y checklist mediante herramientas dedicadas, útil en pipelines de gestión de proyectos.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Métrica | Resultado | Contexto |
|---|---|---|
| Professional SOP Personalities Score | 90,6 / 100 | 7 oficios, 2 zero-shot; 9/10 superados |
| Temporal Freshness, Self-Audit & Legal Multi-Hop | 80,0 % | n=10; base Qwen3-0.6B: 40,0 % |
| Valid Tool-Call JSON Format | 100,0 % | n=120 |
| Strict Tool-Call Schema Validity | 98,3 % | n=120 |
| Unseen Orchestration Pass Rate | 76,7 % | n=120 |

Desglose por oficio en SOP: Lawyer 100/100, UI/UX Designer 100/100, Video Editor 100/100, Screenwriter 100/100, Software Engineer 90/100, Clinical Trial Lead (zero-shot) 97/100. En tool calling: 100 % en Task Board Planning, Custom Tool Schemas y Official Web Docs Acquisition; 86,7 % en Episodic Bug-Memory loops.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,2 GB en BF16 (safetensors de 1,19 GB); 610 MB en Q8_0; 378 MB en Q4_K_M.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para BF16; el modelo está pensado principalmente para CPU.
- Cabe en cualquier GPU de consumo (RTX 3060, RTX 4090, etc.) e incluso en sistemas sin GPU dedicada.
- Opciones de despliegue: Ollama (recomendado, con Modelfile incluido), llama.cpp, Transformers, vLLM y text-generation-inference (etiqueta tgi en el repo); compatible con endpoints.
- Rendimiento en CPU según el autor: aproximadamente 88 tok/s con Q8_0 y 91 tok/s con Q4_K_M.
- Contexto operativo recomendado: 8192 tokens (num_ctx=8192 en los ejemplos).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Wstf-Odin-Forge v3.1 | 0,6 B | no disponible (ejemplos a 8192) | Apache-2.0 | Agente conversacional, SOP, tool calling, razonamiento temporal |
| Qwen/Qwen3-0.6B (base) | 0,6 B | no disponible en esta ficha | Apache-2.0 | Modelo generalista con modo think y tool calling |
| Qwen3-1.7B | 1,7 B | no disponible en esta ficha | Apache-2.0 | Generalista de mayor tamaño, misma familia |

El único punto de comparación cuantitativo disponible es el modelo base: en la métrica de frescura temporal y multi-hop legal, Odin-Forge alcanza 80,0 % frente al 40,0 % de Qwen3-0.6B. No se dispone de datos comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Idioma: la model card declara únicamente inglés; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Tamaño reducido: con 0,6 B de parámetros, la profundidad de razonamiento generalista y el conocimiento factual son limitados frente a modelos de mayor escala; riesgo elevado de alucinación en dominios no cubiertos por sus SOP.
- Benchmarks no verificados: todas las métricas proceden del autor y están marcadas como no verificadas; los tamaños de muestra son pequeños (n=10 en frescura temporal).
- Longitud de contexto: no se especifica en la model card; los ejemplos usan 8192 tokens, por lo que contextos mayores no están garantizados.
- Orquestación en escenarios no vistos: la tasa de éxito en orquestación no vista es del 76,7 %, lo que implica un margen de error relevante en producción.
- Bucles de memoria episódica de errores: 86,7 % de éxito, el punto más débil del tool calling declarado.
- Licencia Apache-2.0: permite uso comercial, pero no se ofrece garantía ni soporte; conviene auditar el comportamiento en dominios sensibles (legal, clínico) antes de producción.
- Dependencia del modo think: el comportamiento de razonamiento depende de la plantilla de Qwen3; usar plantillas incorrectas puede degradar la calidad de las respuestas y del tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wasserstoff-AI/odin-forge
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Sitio del desarrollador: https://thewasserstoff.com

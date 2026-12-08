# salihfurkaan/MedDecision-System1-3B

## Resumen

MedDecision-System1-4B es un adaptador PEFT (LoRA más una cabeza de decisión) sobre el modelo base Qwen3.5-4B, publicado por el usuario salihfurkaan en Hugging Face. No es un modelo generativo al uso: sustituye la generación autoregresiva de tokens por una puntuación discriminativa en un único pase hacia delante, siguiendo el paradigma "System 1" de Jev (TypeSafe AI) y Clef (Cloudflare). Recibe una viñeta clínica junto con un conjunto de rúbricas tipadas y devuelve distribuciones de probabilidad calibradas sobre opciones discretas.

El modelo está orientado a soporte a la decisión clínica: selección de diagnósticos o acciones de manejo (`choice`), compuertas binarias de seguridad clínica como suficiencia de evidencia o necesidad de revisión humana (`noul`) y escalas ordenadas de urgencia (`score`). Al eliminar la generación libre de texto, evita errores de sintaxis JSON y reduce la superficie de alucinación abierta, un problema habitual cuando se emplean LLM generativos en entornos clínicos.

La relevancia actual del modelo reside en su enfoque de calibración: declara un ECE de 0,0152 en el split de test, lo que implica que las probabilidades predichas se aproximan a la precisión empírica. Está pensado como front-end rápido de triaje y verificación de evidencia delante de un modelo de razonamiento más lento (System 2), como Avicenna-8B-Base del mismo autor. El repositorio ocupa 0,2 GB y contiene 64,5 millones de parámetros entrenados (LoRA más cabeza de decisión) sobre un backbone de 3,07B parámetros activos en cuantización de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer discriminativo (Qwen3.5-4B) con cabeza de decisión tipo Clef y adaptadores LoRA; puntuación en un único pase |
| Parametros totales | Backbone Qwen3.5-4B (tamaño total no disponible); 64,5M parámetros entrenados (LoRA + cabeza) |
| Parametros activos | 3,07B en cuantización de 4 bits |
| Longitud de contexto | 2048 tokens (max_seq_length en el ejemplo de uso) |
| Tipos de cuantizacion | 4 bits (load_in_4bit) mediante Unsloth; otros formatos no disponibles |
| Idiomas soportados | Inglés (etiqueta `en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores PEFT) |
| Modelo base | Qwen3.5-4B |
| Libreria | peft / unsloth (FastDecisionModel) |
| Tamano del repositorio | 0,2 GB |
| Fecha de publicacion | 2026-11-22 (creacion), 2026-11-24 (actualizacion) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma "System 1" discriminativo: en lugar de generar texto token a token, codifica simultáneamente la presentación del paciente (`state`) y todas las rúbricas clínicas candidatas (`questions`) en un único pase hacia delante. Sobre el backbone Qwen3.5-4B se añaden adaptadores LoRA y una cabeza de decisión estilo Clef implementada en Unsloth como `FastDecisionModel`. La salida son distribuciones de probabilidad sobre primitivas tipadas: `choice` (selección multiclase entre diagnósticos o acciones), `noul` (compuertas binarias como `evidence_sufficient` o `needs_human_review`) y `score` (escalas ordenadas de urgencia como `routine`, `urgent`, `emergent`).

El entrenamiento se realizó sobre el corpus `salihfurkaan/meddecision-clinical-case-corpus`, configuración `typed_decisions`. La calibración de temperatura se ajusta por tipo de primitiva sobre el split de validación mediante `FastDecisionModel.calibrate`, de modo que las probabilidades predichas reflejen la precisión empírica. El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO; únicamente se indica que el split de test contiene 984 casos clínicos libres de fuga de datos.

## Capacidades

- Puntuación discriminativa de decisiones clínicas tipadas en un único pase, sin generación autoregresiva de texto.
- Selección multiclase (`choice`) entre diagnósticos candidatos o acciones de manejo clínico.
- Compuertas binarias de seguridad clínica (`noul`): suficiencia de evidencia y necesidad de revisión humana.
- Escalas ordenadas de urgencia y completitud (`score`): routine, urgent, emergent.
- Calibración de temperatura por primitiva, con ECE declarado de 0,0152.
- Integración como front-end de triaje delante de un modelo System 2 (Avicenna-8B-Base) en arquitecturas de doble proceso.
- Soporte de inferencia en 4 bits mediante Unsloth, con `max_seq_length` configurable (2048 en el ejemplo).
- Capacidades multilingües: no disponibles más allá del inglés declarado.
- Tool calling, agentes multi-paso, visión o audio: no disponibles.

## Casos de uso

- Triaje hospitalario automatizado: el modelo recibe la viñeta del paciente y una rúbrica de urgencia (`score`) y devuelve una distribución calibrada sobre routine, urgent o emergent, lo que permite priorizar la cola de atención con probabilidades interpretables en lugar de texto libre.
- Verificación de suficiencia de evidencia: como compuerta `noul` previa a un diagnóstico automático, el modelo indica si el texto clínico disponible basta para confirmar una impresión diagnóstica o si debe solicitarse más información.
- Enrutamiento a revisión humana: la compuerta `needs_human_review` permite derivar casos ambiguos o de alto riesgo a un clínico antes de cualquier decisión automatizada, integrándose en flujos de trabajo con supervisión.
- Selección de diagnóstico diferencial: dada una lista cerrada de condiciones candidatas (`choice`), el modelo devuelve probabilidades calibradas que pueden ordenar las sospechas y alimentar sistemas de apoyo a la decisión.
- Front-end de un sistema de doble proceso: al actuar como gatekeeper rápido delante de un modelo de razonamiento lento como Avicenna-8B-Base, reduce el coste computacional al filtrar y estructurar los casos antes del razonamiento profundo.
- Auditoría y monitorización de decisiones clínicas: la calibración por primitiva permite registrar probabilidades y compararlas con resultados reales, facilitando la detección de deriva y la validación regulatoria.
- Investigación en calibración de modelos médicos: sirve como referencia para estudiar ECE y fiabilidad de probabilidades en tareas de clasificación clínica tipada.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test (984 casos) del corpus `meddecision-clinical-case-corpus`, configuración `typed_decisions`. No verificados de forma independiente.

| Metrica | Cabeza aleatoria pre-entrenamiento | MedDecision-System1-4B (calibrado) | Mejora |
|---|---|---|---|
| Per-Decision Accuracy | 31,34% | 94,46% | +63,12% |
| Full-Record Exact Match | 8,01% | 90,55% | +82,54% |
| Expected Calibration Error (ECE) | 0,1999 | 0,0152 | -92,40% |
| Validation / Test Loss | 1,0571 | 0,2178 | -0,8393 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al cargar el backbone de 3,07B parámetros activos en 4 bits, se estima un consumo en torno a 2-3 GB de VRAM para pesos, más overhead de activaciones y contexto (2048 tokens); cifra no confirmada por el autor.
- GPU recomendadas: no disponibles de forma explícita; por tamaño, cabría en RTX 3060 12 GB, RTX 4070, RTX 4090, A100 y H100.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 6 GB o más de VRAM en cuantización de 4 bits.
- Opciones de despliegue: Unsloth `FastDecisionModel` (requerido por la cabeza de decisión personalizada); vLLM, llama.cpp, Ollama o TGI no están soportados de forma nativa al no ser un modelo causal estándar.
- Latencia y throughput: no disponibles; el autor lo describe como "ultra-fast" para triaje, pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDecision-System1-4B | 3,07B activos (4 bits) + 64,5M entrenados | 2048 | Discriminativo System 1, decisiones tipadas | Apache 2.0 | Hugging Face (45 descargas) |
| Avicenna-8B-Base | 8B (no confirmado) | no disponible | Generativo System 2, razonamiento | no disponible | Hugging Face (mismo autor) |
| Jev (TypeSafe AI) | no disponible | no disponible | Discriminativo System 1 | no disponible | Referencia conceptual citada |
| Clef (Cloudflare) | no disponible | no disponible | Cabeza de decisión tipada | no disponible | Referencia conceptual citada |

No se dispone de datos de benchmarks comparativos directos con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y marcados como no verificados; no han sido reproducidos de forma independiente.
- El modelo no genera texto: requiere el uso de `FastDecisionModel` de Unsloth y no es compatible con pipelines estándar de `transformers`, vLLM o llama.cpp.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Contexto limitado a 2048 tokens, lo que puede ser insuficiente para historiales clínicos extensos.
- Riesgo de alucinación reducido por el enfoque discriminativo, pero persisten sesgos derivados del corpus de entrenamiento, cuya composición y procedencia no se detallan.
- No es un dispositivo médico: no se declara validación regulatoria (CE, FDA) ni estudios clínicos prospectivos; su uso en producción sanitaria requeriría supervisión humana y evaluación adicional.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre decisiones clínicas recae en el implementador.
- El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni posibles sesgos demográficos.
- La model card mezcla referencias a "MedDecision-System1-3B" y "MedDecision-System1-4B", lo que puede generar confusión sobre la versión exacta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salihfurkaan/MedDecision-System1-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/salihfurkaan/meddecision-clinical-case-corpus
- Modelo System 2 complementario (Avicenna-8B-Base): https://huggingface.co/salihfurkaan/Avicenna-8B-Base
- Unsloth (librería de inferencia): https://github.com/unslothai/unsloth
- Referencia conceptual Jev (TypeSafe AI): no disponible
- Referencia conceptual Clef (Cloudflare): no disponible

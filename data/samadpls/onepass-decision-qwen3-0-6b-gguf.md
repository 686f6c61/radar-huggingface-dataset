# samadpls/onepass-decision-qwen3-0.6b-GGUF

## Resumen

onepass-decision-qwen3-0.6b es un modelo de decisión tipada construido sobre Qwen3-0.6B mediante un adaptador LoRA que entrena unos 20 millones de parámetros. No genera texto libre: recibe un fragmento de texto (el "estado") junto con preguntas tipadas (sí/no, elección única o selección de nivel en una escala) y devuelve, en un único forward pass, una distribución de probabilidad sobre todas las respuestas posibles de todas las preguntas simultáneamente. Al leer las respuestas directamente de los logits, la salida no puede estar malformada, lo que elimina los fallos de parseo típicos de los LLM generativos en tareas de clasificación.

El modelo está calibrado sobre la proporción de anotadores humanos que eligieron cada respuesta, no sobre una única etiqueta, de modo que sus probabilidades reflejan incertidumbre real. Se entrenó con 68.061 textos y 138.928 preguntas procedentes de 19 conjuntos de datos abiertos (NLI, moderación de contenido, spam, intenciones bancarias, emociones, entre otros). El autor es samadpls y la licencia es Apache-2.0.

Esta versión del repositorio contiene los pesos en formato GGUF para llama.cpp y el runtime onepass, con un tamaño de repositorio de 1,0 GB. Es relevante para quienes necesitan clasificación y enrutamiento deterministas, baratos y desplegables en local, sin depender de la generación autoregresiva. Solo soporta inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA para cabecera de decisión tipada |
| Parámetros totales | 596.049.920 (0,6B); 20M entrenados con LoRA |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF; el archivo de ejemplo es Q8_0 (8 bits); no se detallan otros niveles en la información disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (para llama.cpp y runtime onepass); el adaptador LoRA está en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B, un transformer decoder-only, y le superpone un adaptador LoRA que añade una cabeza de decisión tipada. En lugar de generar tokens, el modelo formula cada pregunta como una comparación entre criterios textuales (por ejemplo, "true": "Yes." frente a "false": "No.") y lee las puntuaciones de esos criterios para producir una probabilidad por respuesta. Todas las preguntas se resuelven en un solo forward pass, sin decodificación autoregresiva, lo que garantiza salidas siempre bien formadas y elimina la latencia de generación.

El entrenamiento usó 68.061 textos con 138.928 preguntas extraídas de 19 datasets abiertos, entre ellos BoolQ, MultiNLI, WANLI, UNLI, Civil Comments, PAWS, VitaminC, SMS Spam Collection, Banking77, CLINC OOS, DBpedia14, Hate Speech Offensive, GoEmotions, Measuring Hate Speech, HelpSteer2 y BRIGHTER. La calibración se hizo contra la distribución de respuestas de anotadores humanos (no una etiqueta única), con temperatura de calibración 1.0. El modelo no se entrenó con su propio benchmark de evaluación (LocalLLaMA/typed-decisions), lo que reduce el riesgo de contaminación.

## Capacidades

- Clasificación tipada en un solo paso: preguntas de sí/no (tipo `noul`), elección única (`choice`) y selección de nivel en escala (`level`), todas resueltas simultáneamente.
- Salida probabilística calibrada por respuesta, apta para umbrales y para medir incertidumbre.
- Enrutamiento y etiquetado multidominio: atención al cliente, facturación, incidentes de seguridad, trazas de agentes, moderación de contenido.
- Sin generación de texto: la salida es siempre una estructura de probabilidades válida, sin riesgo de JSON malformado.
- Soporte de API local vía `onepass-serve` (endpoint `/v1/systemone`) y uso desde Python con `onepassai`.
- Compatible con llama.cpp y con el runtime onepass.
- Capacidades multilingües: no, solo inglés.
- Tool calling, agentes generativos, visión o audio: no disponibles en este modelo.

## Casos de uso

- Enrutamiento de tickets de soporte: dado un mensaje de cliente, decidir en una sola pasada si requiere reembolso y a qué equipo (facturación, técnico) derivarlo, usando las probabilidades para priorizar casos ambiguos.
- Moderación de contenido: clasificar comentarios según toxicidad, odio o emociones con probabilidades calibradas, útil para umbrales ajustables y revisión humana de casos de baja confianza.
- Detección de spam en SMS y mensajes: etiquetado binario rápido y determinista, adecuado para filtrado en tiempo real en pipelines de mensajería.
- Clasificación de intenciones en asistentes conversacionales: asignar la intención del usuario (Banking77, CLINC OOS) antes de invocar el flujo correspondiente, con salida estructurada garantizada.
- Verificación de respuestas en pipelines RAG: comprobar si una respuesta está respaldada por el contexto (estilo RAGTruth) mediante una pregunta sí/no, para descartar alucinaciones antes de mostrarla.
- Evaluación de trazas de agentes: etiquetar pasos de un agente (éxito, error, tipo de acción) para monitorización y análisis de calidad sin coste de generación.
- Clasificación temática de documentos: asignar categorías tipo DBpedia14 a textos entrantes en procesos de indexación o triaje documental.

## Benchmarks y rendimiento

Evaluado sobre el split de test de 400 casos (2.000 decisiones) de LocalLLaMA/typed-decisions. Accuracy: mayor es mejor; KL, Brier y ECE: menor es mejor.

| Modelo | Accuracy | KL from gold | Brier | ECE |
|---|---|---|---|---|
| Qwen3-0.6B sin fine-tuning | 0,311 | 0,888 | 0,428 | 0,306 |
| Frecuencias de etiquetas del train split (ignora la entrada) | 0,481 | 0,327 | 0,181 | 0,036 |
| onepass 0.6B | 0,601 | 0,270 | 0,154 | 0,049 |

Accuracy por tipo de pregunta y flujo (onepass 0.6B):

| Categoría | Accuracy |
|---|---|
| Sí/no | 0,737 |
| Elección única | 0,518 |
| Selección de nivel | 0,561 |
| Trazas de agentes | 0,564 |
| Atención al cliente | 0,630 |
| Facturas | 0,614 |
| Incidentes de seguridad | 0,596 |

Conjuntos humanos no vistos en entrenamiento (accuracy antes → después):

| Conjunto | Respuesta más común | Antes → después |
|---|---|---|
| CondaQA (negación, sí/no) | 0,483 | 0,455 → 0,563 |
| Cosmos QA (sentido común, elección única) | 0,260 | 0,282 → 0,373 |
| SummEval (calidad de resumen, nivel) | 0,651 | 0,504 → 0,265 |
| RAGTruth (¿respuesta respaldada?, sí/no) | 0,768 | 0,704 → 0,752 |

El autor señala que la accuracy es mixta (empeora en SummEval), pero las probabilidades mejoran en los cuatro conjuntos (el KL frente al gold cae en todos).

## Requisitos de hardware

- VRAM estimada: el archivo Q8_0 de 0,6B ocupa aproximadamente 0,6-0,7 GB; en cuantizaciones menores cabría en menos de 0,5 GB.
- Cabe holgadamente en cualquier GPU consumer (RTX 3060, RTX 4090) e incluso en CPU, dado el tamaño reducido.
- Despliegue mediante llama.cpp, el runtime onepass (`onepass-serve`) o `onepassai` en Python; el modelo base también puede servirse con vLLM o TGI si se usa el repo safetensors.
- Latencia: un único forward pass sin generación, por lo que la latencia es muy baja comparada con modelos generativos; no se publican cifras de throughput en la información disponible.
- No requiere GPU dedicada para uso en producción de baja concurrencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| onepass-decision-qwen3-0.6b | 0,6B (20M LoRA) | no disponible | Decisión tipada probabilística, un solo paso | Apache-2.0 |
| onepass-decision-qwen3-1.7b | 1,7B | no disponible | Misma familia, mayor tamaño | Apache-2.0 |
| Qwen3-0.6B (base) | 0,6B | no disponible | LLM generativo general | Apache-2.0 |

La comparación con clasificadores BERT pequeños o con LLM generativos usados como clasificadores no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo inglés; no soporta otros idiomas.
- Accuracy limitada en elección única (0,518) y selección de nivel (0,561); rinde mejor en sí/no (0,737).
- En SummEval la accuracy cae por debajo de la línea base de respuesta más común (0,265 frente a 0,651), aunque las probabilidades mejoran.
- Modelo de 0,6B: capacidad semántica limitada frente a modelos mayores; puede fallar en matices complejos.
- Riesgo de sesgo heredado de los datasets de entrenamiento (moderación, emociones, NLI), que pueden reflejar sesgos sociales.
- Aunque no genera texto y evita salidas malformadas, las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las licencias de los datasets subyacentes si se redistribuye.
- No es un modelo conversacional ni de generación; usarlo para tareas generativas no es su propósito.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-GGUF
- Modelo base (safetensors): https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b
- Adaptador LoRA: https://huggingface.co/samadpls/onepass-decision-qwen3-0.6b-lora
- Versión 1.7B GGUF: https://huggingface.co/samadpls/onepass-decision-qwen3-1.7b-GGUF
- Modelo base Qwen3-0.6B: https://huggingface.co/Qwen/Qwen3-0.6B
- Repositorio GitHub: https://github.com/samadpls/onepass-decision-model
- Paquete PyPI: https://pypi.org/project/onepassai/
- Dataset de evaluación: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Sitio del autor: https://samadpls.com

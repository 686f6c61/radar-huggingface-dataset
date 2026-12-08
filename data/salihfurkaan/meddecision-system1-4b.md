# salihfurkaan/MedDecision-System1-4B

## Resumen

MedDecision-System1-4B es un modelo de decisión clínica discriminativo desarrollado por el usuario salihfurkaan. Se construye sobre el backbone Qwen3.5-4B mediante un adaptador LoRA y una cabeza de decisión de estilo Clef, entrenados con Unsloth. A diferencia de los LLM generativos que producen texto token a token, este modelo procesa una viñeta clínica junto con un conjunto de rúbricas tipadas en una única pasada hacia delante y devuelve distribuciones de probabilidad calibradas sobre opciones discretas de diagnóstico, comprobaciones binarias de suficiencia de evidencia y niveles de urgencia de triaje.

El modelo sigue el paradigma "System 1" (respuesta rápida, discriminativa) inspirado en Jev de TypeSafe AI y Clef de Cloudflare. Elimina la generación autoregresiva de texto, lo que evita errores de sintaxis JSON y alucinaciones de texto abierto en el contexto clínico. Incorpora calibración de temperatura por tipo de primitiva, con un error de calibración esperado (ECE) de 0.0152 sobre el split de test.

Es relevante porque propone una arquitectura distinta para el soporte a la decisión clínica: en lugar de un chatbot que redacta, un clasificador calibrado que se puede usar como puerta de entrada rápida (gatekeeper) delante de un modelo de razonamiento más lento (System 2), como Avicenna-8B-Base del mismo autor. El repositorio es pequeño (0.2 GB) y la licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer discriminativo con cabeza de decisión Clef-style sobre backbone Qwen3.5-4B (adaptador LoRA + cabeza de decisión) |
| Parámetros totales | 3.07B parámetros activos en cuantización 4-bit (64.5M parámetros entrenados: LoRA + cabeza de decisión) |
| Parámetros activos | No aplica (no es MoE); 3.07B activos según model card |
| Longitud de contexto | 2048 tokens (max_seq_length en el ejemplo de uso) |
| Tipos de cuantización | 4-bit (load_in_4bit=True en el quickstart) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo sustituye la generación autoregresiva de tokens por una cabeza de puntuación discriminativa (`FastDecisionModel` de Unsloth), inspirada en el paradigma System 1 de Jev (TypeSafe AI) y Clef (Cloudflare). Codifica simultáneamente la presentación del paciente (state) y todas las rúbricas candidatas de decisión (questions) en una sola pasada, y emite distribuciones de probabilidad sobre primitivas tipadas: `choice` (selección multiclase entre diagnósticos o acciones clínicas), `noul` (puertas binarias de seguridad clínica como evidence_sufficient o needs_human_review) y `score` (escalas ordenadas de urgencia como routine, urgent, emergent).

El entrenamiento se realizó con Unsloth sobre el dataset salihfurkaan/meddecision-clinical-case-corpus (configuración typed_decisions). Se entrenaron 64.5M parámetros (LoRA más cabeza de decisión) sobre el backbone Qwen3.5-4B. La calibración de temperatura se ajustó por tipo de primitiva sobre el split de validación held-out mediante `FastDecisionModel.calibrate`, de modo que las probabilidades predichas reflejan la precisión empírica. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Clasificación clínica discriminativa de opciones discretas (diagnóstico o acción de manejo) mediante primitiva `choice`.
- Comprobaciones binarias de seguridad clínica (`noul`): suficiencia de evidencia y necesidad de revisión humana.
- Puntuación ordenada de urgencia y completitud clínica (`score`): routine, urgent, emergent.
- Salida de probabilidades calibradas por temperatura (ECE = 0.0152), aptas para umbrales de confianza y abstención.
- Inferencia en una sola pasada, sin generación de texto, lo que evita errores de sintaxis JSON y alucinaciones de texto libre.
- Integración como gatekeeper System 1 delante de un modelo System 2 de razonamiento (Avicenna-8B-Base).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad propia; está diseñado para integrarse en un pipeline dual con un modelo System 2.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: calibración de confianza, abstención y triaje; no se mencionan visión ni audio.

## Casos de uso

- Triaje de urgencias: el modelo clasifica una viñeta clínica en routine, urgent o emergent en una sola pasada, lo que permite priorizar casos en un servicio de admisión con latencia baja y probabilidades calibradas para fijar umbrales.
- Puerta de evidencia antes de derivar a un modelo de razonamiento: se usa la primitiva `noul` evidence_sufficient para decidir si la información clínica basta para un diagnóstico definitivo; si no, se escala al modelo System 2 o a revisión humana.
- Gatekeeper de revisión humana: la salida needs_human_review permite enrutar automáticamente casos ambiguos a un clínico, con una probabilidad calibrada que sirve como criterio de escalado.
- Soporte a la decisión diagnóstica: dado un conjunto de diagnósticos candidatos definidos por el equipo clínico, el modelo devuelve la distribución de probabilidad sobre ellos en una sola pasada, sin generar texto libre que pueda alucinar.
- Estandarización de rúbricas clínicas: al recibir rúbricas tipadas (choice, noul, score), el modelo produce salidas estructuradas y consistentes, útiles para auditoría y para alimentar sistemas de registro clínico.
- Pre-filtrado en pipelines de investigación clínica: clasificación rápida de cohortes de viñetas según urgencia o suficiencia de evidencia antes de un análisis más costoso con un LLM generativo.
- Integración dual System 1 / System 2: el modelo actúa como front-end rápido que descarta o escala casos, reduciendo el coste de inferencia del modelo de razonamiento más grande (Avicenna-8B-Base).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre el split de test (984 casos clínicos) del dataset salihfurkaan/meddecision-clinical-case-corpus, configuración typed_decisions:

| Métrica | Cabeza aleatoria pre-entrenamiento | MedDecision-System1-4B (calibrado) | Mejora |
|---|---|---|---|
| Per-Decision Accuracy | 31.34% | 94.46% | +63.12% |
| Full-Record Exact Match (record_accuracy) | 8.01% | 90.55% | +82.54% |
| Expected Calibration Error (ECE) | 0.1999 | 0.0152 | -92.40% |
| Validation / Test Loss | 1.0571 | 0.2178 | -0.8393 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo se carga en 4-bit con un backbone de 3.07B parámetros activos; una estimación razonable es de 3 a 5 GB de VRAM para pesos en 4-bit más overhead de activaciones con max_seq_length=2048.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría en GPUs consumer con al menos 8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070) y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU consumer: sí, previsiblemente en GPUs con 8 GB o más en cuantización 4-bit.
- Opciones de despliegue: el quickstart oficial usa `FastDecisionModel` de Unsloth con `load_in_4bit=True`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedDecision-System1-4B | 3.07B activos (4-bit), 64.5M entrenados | 2048 | Discriminativo System 1 con cabeza de decisión calibrada | Apache 2.0 | Hugging Face (salihfurkaan) |
| Avicenna-8B-Base | 8B (según nombre) | no disponible | Generativo System 2 de razonamiento | no disponible | Hugging Face (salihfurkaan) |
| Jev (TypeSafe AI) | no disponible | no disponible | Discriminativo System 1 (referencia de paradigma) | no disponible | no disponible |
| Clef (Cloudflare) | no disponible | no disponible | Cabeza de decisión discriminativa (referencia de paradigma) | no disponible | no disponible |

La comparación con modelos de la misma categoría (clasificadores clínicos calibrados) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- El contexto está limitado a 2048 tokens, insuficiente para historiales clínicos extensos.
- No es un modelo generativo: no produce texto libre ni explicaciones; solo devuelve distribuciones sobre opciones predefinidas en las rúbricas.
- Los benchmarks son declarados por el autor y no están verificados (verified: false); deben interpretarse con cautela.
- El dataset de evaluación es del propio autor, lo que puede introducir sesgo de selección; no hay evaluación en datasets clínicos externos.
- Riesgo de alucinación reducido por el diseño discriminativo, pero persiste el riesgo de clasificaciones erróneas con confianza alta si la viñeta se sale de la distribución de entrenamiento.
- Sesgos conocidos: no disponible.
- Uso clínico: no se documenta validación regulatoria ni clínica; no debe usarse como sustituto del juicio médico.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El despliegue depende de la librería Unsloth y de `FastDecisionModel`; no se documentan alternativas de serving estándar.
- La model card menciona en algún punto "MedDecision-System1-3B" en lugar de 4B, lo que sugiere posibles erratas en la documentación.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/salihfurkaan/MedDecision-System1-4B
- Dataset: https://huggingface.co/datasets/salihfurkaan/meddecision-clinical-case-corpus
- Modelo System 2 relacionado: https://huggingface.co/salihfurkaan/Avicenna-8B-Base
- Unsloth (librería de despliegue): no disponible enlace directo en la información proporcionada
- Papers, blogs o demos adicionales: no disponible

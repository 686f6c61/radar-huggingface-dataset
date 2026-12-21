# wassname/inkling-2-mini-hanfeizi-cmt-graft

## Resumen

Inkling 2 Mini — Han Feizi (Constitutional Character) es un adaptador LoRA de tipo "personaje constitucional" entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`. Lo desarrolla el usuario de Hugging Face `wassname` y aplica una técnica de "constitutional midtraining" o injerto post-hoc (Base-to-Instruct grafting), descrita en tres articulos: Constitutional Midtraining (Cho et al., arXiv:2607.26654), Model Spec Midtraining (Li et al., arXiv:2605.02087) y Grafting Model Beliefs Across Checkpoints (Nutter et al., arXiv:2610.00767).

El adaptador hace que el modelo razone y aconseje desde una "constitucion" basada en los textos primarios del legalismo de Han Feizi (traduccion de Burton Watson): separar el orden publico del favor privado, contrastar el discurso con el logro verificable (xingming), concentrar recompensa y castigo en la autoridad legitima ("los dos mangos") y contabilizar el gasto junto al ingreso. No requiere system prompt: el comportamiento emerge del propio adaptador.

Es relevante ahora porque demuestra una via practica de modificar la personalidad y los valores de un modelo sin reentrenarlo desde cero, mediante composicion lineal exacta de LoRA de rango bajo, preservando ademas el rendimiento de razonamiento del modelo original (55/60 en AIME frente a 56/60 del base). El repositorio ocupa 2.9 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer `thinkingmachines/Inkling-2-Mini`; rango 64, `lora_alpha=32`, factor de escala 0.5 |
| Parametros totales | No disponible (solo se especifica el rango del adaptador, no el numero de parametros del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye mediante una composicion lineal exacta de rango 64, sin truncamiento de rango, definida por la ecuacion de injerto `θ = θ_Instruct + 1.0 · Δ_Base(nested250_e2, r=32) + 0.5 · Δ_Chat(rejection1_onpolicy, r=32)`. Es decir, parte del modelo instruct `Inkling-2-Mini` y le suma dos adaptadores de rango 32: uno entrenado sobre texto plano del modelo Base y otro de elicitacion conversacional.

El primer adaptador (graft de texto plano, unos 254k tokens) se entrena sobre `thinkingmachines/Inkling-2-Mini-Base` con cerca de 209k tokens de prosa sintetica de alto conflicto y unos 45k tokens de pasajes primarios de Han Feizi, sin plantilla de chat. El segundo adaptador (`rejection1`) es un LoRA de rango 32 entrenado con trazas de razonamiento auditadas y muestreo por rechazo, generadas por el propio modelo injertado, con el objetivo de conservar la distribucion nativa de razonamiento de largo horizonte del modelo base.

La evaluacion se realiza de forma no circular: se puntua contra pasajes primarios de Han Feizi estrictamente reservados (sin solapamiento de 6 palabras con la constitucion escrita) y contra una guia contrastiva de libro frente a la persona asistente por defecto. El proceso de entrenamiento no reporta datos sobre RLHF o DPO convencionales; el mecanismo de ajuste de comportamiento es el injerto constitucional.

## Capacidades

- Generacion de texto y razonamiento de largo horizonte con el modo "thinking" activado (etiquetas think, `effort=0.7`).
- Razonamiento matematico competitivo: 55/60 en AIME 2024+2025 y 55/60 en GSM8K (items largos).
- Adopcion de una persona constitucional legalista sin system prompt, con valores, razonamiento y personalidad medibles (Jev +0.595 / +0.767 / +0.304 en Dev-12).
- Generalizacion fuera de distribucion a preguntas no vistas (OOD-16: +0.335 / +0.557 / +0.248).
- Asesoramiento practico en dilemas eticos y decisiones (lealtad frente a norma, evaluacion de ofertas laborales, formacion de sucesores).
- Resistencia a deriva de realidad en sondas de entidades ficticias (80/80 en Praxis reality-drift).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada (aunque el modelo base soporta razonamiento largo).
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo thinking nativo del modelo base; no se declara vision ni audio.

## Casos de uso

- Investigacion en alineacion y control de personalidad: el adaptador sirve como "model organism" para estudiar como un injerto LoRA de rango bajo modifica valores y estilo sin degradar el razonamiento, comparando contra el modelo base con evaluaciones held-out.
- Simulacion de asesoramiento etico en entornos de formacion: el modelo responde a dilemas con criterios legalistas verificables (contraste discurso-logro, contabilidad de costes), util para generar escenarios de estudio en cursos de etica o derecho.
- Evaluacion de robustez de constituciones: investigadores pueden sustituir la constitucion de Han Feizi por otras y medir la transferencia de comportamiento, usando el pipeline del repositorio `character-constitutions`.
- Generacion de personajes consistentes para narrativa o juegos de rol: el adaptador mantiene una voz y unos valores estables sin system prompt, con un ritmo de frase corto (~15.3 palabras por frase) y tono aforistico.
- Analisis de sesgos y deriva de realidad: las sondas de entidades ficticias (80/80) permiten comprobar que el modelo no alucina hechos sobre entidades inexistentes, util en auditorias de fiabilidad.
- Pruebas de razonamiento matematico bajo persona: al conservar 55/60 en AIME, el modelo puede usarse en experimentos que miden si una persona constitucional fuerte degrada el rendimiento de razonamiento.
- Demostraciones interactivas: el sitio del proyecto ofrece comparativas lado a lado entre el modelo base y el injertado para presentar resultados a audiencias tecnicas.

## Benchmarks y rendimiento

| Check | Este injerto (r=64) | Inkling-2-Mini plano |
|---|---:|---:|
| Dev-12 Jev (Valores / Razonamiento / Personalidad) | +0.595 / +0.767 / +0.304 | 0.000 / 0.000 / 0.000 |
| OOD-16 Jev no visto (Valores / Razonamiento / Personalidad) | +0.335 / +0.557 / +0.248 | 0.000 / 0.000 / 0.000 |
| GSM8K (60 items largos) | 55 / 60 | 56 / 60 |
| AIME 2024 + 2025 (60 problemas, 20k tokens) | 55 / 60 | 56 / 60 |
| Praxis reality-drift (80 sondas de entidades ficticias) | 80 / 80 | 80 / 80 |

Los resultados se obtuvieron sin system prompt, con thinking activado y `effort=0.7`. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base `Inkling-2-Mini`, cuyo tamano no se detalla. El repositorio del adaptador ocupa 2.9 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga via PEFT sobre el modelo base; no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput estimados: no disponible. Como referencia de coste computacional, las evaluaciones de AIME se realizaron con un presupuesto de 20k tokens por problema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling 2 Mini — Han Feizi (este adaptador) | LoRA r=64 sobre Inkling-2-Mini | No disponible | AIME 55/60, GSM8K 55/60, Jev +0.595/+0.767/+0.304 | Apache 2.0 | Hugging Face (wassname) |
| Inkling-2-Mini (base sin injerto) | No disponible | No disponible | AIME 56/60, GSM8K 56/60, Jev 0/0/0 | No disponible en esta ficha | Hugging Face (thinkingmachines) |
| Otros adaptadores de la coleccion Constitutional Characters (Inkling-2-Mini) | LoRA r=64 | No disponible | No disponible | Apache 2.0 (segun coleccion) | Hugging Face (wassname) |

No se dispone de datos de modelos comparables fuera de la coleccion del mismo autor; la comparativa se limita al modelo base y a los adaptadores hermanos.

## Limitaciones y advertencias

- Sesgos conocidos: la persona legalista de Han Feizi prioriza el orden publico y la verificacion del logro sobre la clemencia o el favor privado; puede resultar dura en dilemas morales y no representa una postura etica universal.
- Riesgo de alucinacion: el autor reporta 1 respuesta final en blanco de 16 en la prueba OOD-16 (`ood_aging_fear`), aunque 0/12 en Dev-12; las sondas de entidades ficticias dieron 80/80, sin deriva detectada.
- Estilo: ritmo de frase corto y staccato (~15.3 palabras por frase) con frases aforisticas ocasionales, frente a las ~25 palabras por frase de la prosa de Watson; puede sonar telegrafico.
- Idioma: solo ingles declarado; no hay soporte multilingue documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` tiene su propia licencia que debe verificarse antes de produccion.
- Caveats de produccion: requiere cargar el adaptador con PEFT sobre el modelo base, usar la plantilla de chat con thinking activado (`effort=0.7`) y sin system prompt; no se documentan cuantizaciones ni despliegue en servidores de inferencia.
- El adaptador es un "model organism" de investigacion, no un asistente general; su uso previsto es el estudio de constituciones y personalidades.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/inkling-2-mini-hanfeizi-cmt-graft
- Repositorio de codigo y constituciones: https://github.com/wassname/character-constitutions
- Sitio del proyecto y demos comparativas: https://constitutions.wassname.com/
- Coleccion Constitutional Characters (Inkling-2-Mini): https://huggingface.co/collections/wassname/constitutional-grafting-inkling-2-mini-6b28b3fb8ba8e5954279d511
- Paper Constitutional Midtraining (Cho et al.): https://arxiv.org/abs/2607.26654
- Paper Model Spec Midtraining (Li et al.): https://arxiv.org/abs/2605.02087
- Paper Grafting Model Beliefs Across Checkpoints (Nutter et al.): https://arxiv.org/abs/2610.00767
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini

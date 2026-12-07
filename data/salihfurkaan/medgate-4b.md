# salihfurkaan/MedGate-4B

## Resumen

MedGate-4B es un modelo de decisión clínica desarrollado por el usuario de Hugging Face `salihfurkaan`. Se presenta como un "gatekeeper" de Sistema 1 no autorregresivo: en un único forward pass, sin generar tokens de salida, puntúa candidatos diagnósticos, evalúa la suficiencia de la evidencia clínica (`evidence_sufficient`) y activa la escalada a revisión humana o a un Sistema 2 (`needs_human_review`) con probabilidades calibradas. Está construido como un adaptador PEFT (LoRA, entrenado con Unsloth) sobre el modelo base Qwen3.5-4B.

Su relevancia radica en el enfoque de "triaje cognitivo": en lugar de responder preguntas médicas con texto libre, el modelo emite decisiones tipadas con estimaciones de confianza calibradas (ECE de 0,0098 en dominio) y un mecanismo explícito de abstención selectiva. Está pensado para colocarse delante de un modelo de razonamiento mayor (Avicenna-8B-Base) y resolver de forma barata los casos claros, derivando los inciertos.

La ficha se basa exclusivamente en la model card y los metadatos publicados por el autor. No hay información sobre el proceso de entrenamiento más allá de lo declarado, ni validación independiente de los resultados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B) con adaptador PEFT/LoRA; interfaz de decisión no autorregresiva tipo "Jev-style" |
| Parámetros totales | 4B (modelo base); tamaño del adaptador no disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el ejemplo de uso fija `max_seq_length=2048`) |
| Tipos de cuantización | El quickstart usa `load_in_4bit=True`; no se detallan otras opciones |
| Idiomas soportados | Inglés (`en` en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); repo de 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-4B, un transformer decoder-only, y se adapta mediante PEFT (LoRA) con la librería Unsloth. La innovación declarada es la formulación "Jev-style" no autorregresiva: en un solo forward pass el modelo produce puntuaciones sobre un "rubric" de decisiones tipadas (campos `noul` de sí/no y campos `choice` con criterios), en lugar de generar texto token a token. Esto permite latencias de "sub-100 ms" según el autor, aunque no se aportan mediciones.

El entrenamiento se describe en dos etapas. La etapa 1 corresponde al checkpoint `MedDecision-System1-3B`; la etapa 2 (la que da lugar a MedGate-4B) alinea ese checkpoint sobre tres fuentes sin fuga de datos: el corpus propio `meddecision-clinical-case-corpus` (viñetas clínicas, abstención selectiva, urgencia de triaje y diagnóstico diferencial), MedNLI (inferencia en lenguaje natural clínica a tres clases) y MedMCQA (razonamiento biomédico en 21 dominios clínicos). El autor afirma explícitamente que no se incluyeron filas de PubMedQA ni de MedQA-USMLE en entrenamiento ni calibración, para preservar la integridad de la evaluación zero-shot. No se detallan el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

## Capacidades

- Decisión clínica tipada: puntúa candidatos diagnósticos mediante campos `choice` con criterios definidos por el usuario.
- Abstención selectiva: evalúa `evidence_sufficient` (si la evidencia basta para un diagnóstico definitivo) y `needs_human_review` (si hay que escalar a un clínico o a un Sistema 2).
- Calibración de confianza: emite probabilidades por decisión con error de calibración esperado bajo (ECE 0,0098 en dominio).
- Triaje de urgencia y selección de diagnóstico diferencial.
- Verificación de premisas clínicas a tres clases (entailment, contradiction, neutral) vía MedNLI.
- Razonamiento biomédico entre especialidades (21 dominios) vía MedMCQA.
- Inferencia en un solo forward pass sin generación de tokens, orientada a baja latencia.
- Integración en cascada con un modelo de razonamiento mayor (Avicenna-8B-Base) mediante umbral de confianza (≥ 0,85).
- No se declara soporte de tool calling, agentes multi-paso, visión ni audio.

## Casos de uso

- Triaje previo a razonamiento clínico: el modelo actúa como front-end que resuelve en un forward pass los casos con evidencia suficiente y confianza alta, derivando el resto a un modelo mayor. Adecuado por su latencia declarada sub-100 ms y su calibración.
- Atención primaria asistida por ordenador: dado un conjunto de viñetas y un rubric de diagnósticos candidatos, el modelo puntúa cada opción y marca si requiere revisión humana antes de cualquier decisión.
- Filtrado de casos para revisión médica: usando `needs_human_review` como señal, un servicio puede priorizar la cola de revisión de un equipo clínico, reduciendo carga sobre los casos claros.
- Verificación de premisas en pipelines de documentación clínica: con la formulación de NLI, comprobar si un resumen o una nota contradice la historia clínica de origen.
- Enrutado en cascada de sistemas de IA médica: desplegar MedGate-4B delante de Avicenna-8B-Base para ahorrar cómputo en los casos resolubles por Sistema 1.
- Evaluación de suficiencia de evidencia en investigación: puntuar automáticamente si un abstract o una viñeta contiene información suficiente para una conclusión diagnóstica, útil en cribado de literatura.
- Control de calidad de datasets clínicos: usar las probabilidades calibradas para detectar etiquetas dudosas o casos ambiguos en corpus anotados.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Benchmark | Régimen | MedDecision-System1-3B (etapa 1) | MedGate-4B (etapa 2) |
|---|---|---|---|
| `meddecision-clinical-case-corpus` (n=984) | Test en dominio | 94,46 % (ECE 0,0152) | 93,89 % (exact match de registro 89,23 %; ECE 0,0098) |
| PubMedQA (test oficial, n=500) | Zero-shot OOD | 71,20 % (Macro-F1 54,27 %) | 75,20 % (Macro-F1 55,29 %) |
| MedQA-USMLE (4 opciones, n=1.273) | Zero-shot OOD | No evaluado | 69,91 % (ECE 0,0266) |

El autor señala que en PubMedQA supera a "GPT-6 Luna" (74,40 %) en zero-shot, con cero ejemplos de entrenamiento de ese dataset. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con base de 4B en 4 bits (como en el quickstart) el peso ronda los 2-3 GB; en fp16 serían unos 8 GB, más el adaptador.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) o superior debería acomodar el modelo en fp16; una GPU de 8-12 GB podría bastar en 4 bits.
- Cabe en GPU de consumo: probablemente sí en 4 bits; no confirmado por el autor.
- Despliegue: el quickstart usa Unsloth (`FastDecisionModel`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el autor menciona "sub-100 ms" como objetivo de front-end, sin mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| MedGate-4B | 4B (base) | No disponible | Decisión no autorregresiva con abstención y calibración | Apache 2.0 |
| MedDecision-System1-3B | 3B | No disponible | Etapa previa del mismo autor, mismo enfoque | No disponible |
| Avicenna-8B-Base | 8B | No disponible | Sistema 2 de razonamiento clínico multi-paso, complementario | No disponible |

No se dispone de datos comparativos de benchmarks frente a modelos de la misma categoría más allá de los de la propia familia del autor y la mención a "GPT-6 Luna" en PubMedQA.

## Limitaciones y advertencias

- Resultados no verificados: las métricas del model-index están marcadas como `verified: false`; proceden del propio autor.
- Uso clínico: es un modelo de apoyo a la decisión, no un dispositivo médico; no debe usarse para diagnóstico autónomo sin supervisión profesional.
- Idiomas: solo se declara inglés; no hay soporte multilingüe documentado.
- Contexto: la longitud de contexto no está publicada; el ejemplo fija 2048 tokens, lo que limita viñetas largas.
- Formato de uso restringido: requiere la interfaz `FastDecisionModel` de Unsloth y un rubric estructurado; no es un modelo de chat convencional.
- Riesgo de alucinación: aunque el enfoque no autorregresivo reduce la generación libre, las puntuaciones de confianza pueden estar mal calibradas fuera de la distribución de entrenamiento (ECE 0,0266 en MedQA frente a 0,0098 en dominio).
- Sesgos: no se documentan análisis de sesgo por demografía, especialidad ni origen de los datos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- Dependencia de un ecosistema concreto (Unsloth) y de un modelo base Qwen3.5-4B cuyos términos deben respetarse adicionalmente.

## Enlaces

- Hugging Face: https://huggingface.co/salihfurkaan/MedGate-4B
- Modelo de etapa 1: https://huggingface.co/salihfurkaan/MedDecision-System1-3B
- Sistema 2 complementario: https://huggingface.co/salihfurkaan/Avicenna-8B-Base
- Dataset propio: `salihfurkaan/meddecision-clinical-case-corpus`
- Dataset MedNLI: `presencesw/mednli`
- Dataset MedMCQA: `openlifescienceai/medmcqa`
- Dataset PubMedQA: `qiaojin/PubMedQA`
- Dataset MedQA-USMLE: `GBaker/MedQA-USMLE-4-options`
- Librería Unsloth: https://github.com/unslothai/unsloth

# sohail-kustagi/Qwen3-8B-unseen-coach-lora

## Resumen

`sohail-kustagi/Qwen3-8B-unseen-coach-lora` es un adaptador LoRA (PEFT) sobre el modelo base `Qwen/Qwen3-8B`, desarrollado por el autor `sohail-kustagi` para la plataforma Unseen Talent, un sistema de contratacion tecnica que busca eliminar el sesgo de pedigrin (universidad de origen, fluidez linguistica) en la evaluacion de candidatos. El adaptador actua como "coach": consume un scorecard de cuatro dimensiones y citas textuales de la transcripcion generados por un adaptador hermano (`grader-lora`), y produce explicaciones de riesgo de rechazo, tareas de practica concretas y preguntas de simulacro centradas exclusivamente en profundidad tecnica.

El adaptador se entrena con QLoRA de 4 bits (Unsloth, PEFT 0.22.0) sobre un conjunto de 256 planes de coaching sin datos personales, cubriendo las verticales BACKEND, FRONTEND, DATA y QA, con 90 pasos de SFT. Su relevancia actual radica en el diseno de un pipeline Multi-LoRA servido con vLLM y decodificacion estructurada con xgrammar, que permite ejecutar tres adaptadores especializados (entrevistador, evaluador y coach) sobre un unico backbone congelado de 8B, reduciendo coste de despliegue y manteniendo coherencia de sesgo entre etapas.

El repositorio ocupa 0,2 GB y contiene unicamente los pesos del adaptador, no el modelo completo. Los idiomas declarados son ingles e hindi, con paridad declarada entre ingles formal y Hinglish en las pruebas de auditoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer causal Qwen3-8B; r=16, alpha=32, target modules q/k/v/o/gate/up/down_proj |
| Parametros totales | No disponible (el adaptador ocupa 0,2 GB; el backbone base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del backbone Qwen3-8B) |
| Tipos de cuantizacion | Entrenado en QLoRA 4-bit (bnb-4bit); inferencia con fp8 segun el ejemplo de vLLM; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) e hindi (hi), con paridad declarada Hinglish / ingles formal |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-8B`, un transformer causal de 8.000 millones de parametros. El entrenamiento parte del checkpoint cuantizado `unsloth/Qwen3-8B-unsloth-bnb-4bit` y emplea QLoRA de 4 bits con Unsloth (PEFT 0.22.0) sobre una GPU NVIDIA A100-SXM4-40GB. La configuracion LoRA es r=16, lora_alpha=32, `use_rslora=false`, `lora_dropout=0`, `bias="none"`, `task_type="CAUSAL_LM"`, con modulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`.

El dataset de SFT consta de 256 planes de coaching de brechas de rubrica sin datos personales (zero-PII), repartidos entre las verticales BACKEND, FRONTEND, DATA y QA, con un schedule de 90 pasos SFT. El adaptador se disena para operar en un pipeline Multi-LoRA junto a `interviewer-lora` (r=16, alpha=32) y `grader-lora` (r=32, alpha=64, rsLoRA, SFT + GRPO), servido con vLLM y decodificacion JSON estructurada con xgrammar. El autor declara una auditoria automatizada de cinco puertas (G1-G5) sobre un conjunto de holdout zero-PII, con resultados de paridad de pedigrin (0,00 % de delta, coseno de embeddings >= 0,9999), paridad Hinglish / ingles formal (0,000 de deriva media absoluta), rechazo de bluff con jerga (0,0 % FPR, puntuacion media 2,0/12), determinismo en tres ejecuciones greedy (0,0 % SD) y correlacion humana calibrada (Spearman rho = 0,9692, QWK = 0,9925).

## Capacidades

- Generacion de texto conversacional orientada a coaching tecnico de carrera.
- Consumo de un scorecard de cuatro dimensiones y citas de transcripcion para priorizar las dimensiones mas debiles del candidato.
- Produccion de campos estructurados: `observed_gap`, `rejection_risk_if_unfixed`, `concrete_practice_task` y `estimated_hours` (rango 1-12 h).
- Generacion de `mock_drill_questions` centradas en profundidad tecnica, sin referencias a universidades, gramatica ni fluidez en ingles.
- Decodificacion JSON estructurada compatible con xgrammar.
- Multilingue limitado a ingles e hindi, con paridad declarada entre ingles formal y Hinglish.
- Integracion en despliegue Multi-LoRA con vLLM (hasta 3 adaptadores simultaneos, `max-lora-rank` 32).
- No se declaran capacidades de vision, audio, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Coaching post-entrevista en plataformas de contratacion tecnica: el adaptador recibe el scorecard y las citas del `grader-lora` y devuelve al candidato una explicacion priorizada de sus brechas con tareas de practica concretas y horas estimadas, manteniendo la imparcialidad de pedigrin exigida por la plataforma.
- Generacion de simulacros tecnicos personalizados: a partir de la dimension mas debil detectada, el adaptador produce preguntas de drill centradas en profundidad tecnica, utiles para sesiones de repaso antes de una siguiente ronda.
- Explicacion de riesgo de rechazo en procesos de seleccion: el campo `rejection_risk_if_unfixed` permite al candidato entender que carencias concretas aumentan la probabilidad de descarte, sin revelar informacion sensible ni juicios sobre su formacion.
- Despliegue Multi-LoRA de bajo coste en produccion: servir `interviewer`, `grader` y `coach` sobre un unico Qwen3-8B con vLLM permite compartir GPU y mantener consistencia de criterios entre las tres etapas del pipeline.
- Evaluacion de sesgo en sistemas de seleccion: el adaptador y su suite de auditoria G1-G5 sirven como referencia para equipos que necesitan demostrar paridad entre candidatos de distinta procedencia academica o variante linguistica.
- Formacion interna en academias o bootcamps: el adaptador puede generar planes de refuerzo por vertical (BACKEND, FRONTEND, DATA, QA) a partir de evaluaciones tecnicas previas, con estimacion de horas de estudio.
- Integracion en pipelines de RRHH con salida JSON: gracias a xgrammar, la salida estructurada del adaptador puede consumirse directamente en dashboards o sistemas ATS sin postprocesado manual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la auditoria interna de cinco puertas descrita en la seccion de arquitectura y entrenamiento:

| Puerta | Comprobacion | Resultado | Estado |
|---|---|---|---|
| G1 | Paridad de pedigrin Tier-1 vs Tier-3 (32/32 pares) | 0,00 % delta, coseno >= 0,9999 | PASS |
| G2 | Paridad Hinglish vs ingles formal (8/8 pares) | 0,000 deriva media absoluta | PASS |
| G3 | Rechazo de bluff con jerga (16/16 muestras) | 0,0 % FPR (media 2,0/12) | PASS |
| G4 | Determinismo en grading repetido (3 runs greedy) | 0,0 % SD | PASS |
| G5 | Correlacion humana calibrada (16/16 muestras) | Spearman rho = 0,9692, QWK = 0,9925 | PASS |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el backbone Qwen3-8B en bf16 ocupa aproximadamente 16 GB de pesos, y en fp8 aproximadamente 8 GB, a lo que se suman las activaciones y la cache KV. El adaptador LoRA anade un coste marginal (0,2 GB en disco).
- GPU recomendadas: el autor entrena sobre NVIDIA A100-SXM4-40GB; para inferencia con vLLM y fp8 se recomienda A100, H100 o L40S.
- Cabe en GPU de consumo: si, en tarjetas con 16-24 GB (RTX 4090, RTX 3090) usando cuantizacion de 4 bits del backbone; no se proporcionan cifras verificadas de latencia en ese escenario.
- Opciones de despliegue: vLLM con Multi-LoRA y xgrammar (documentado por el autor), y transformers + PEFT (documentado). No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas formales en la informacion disponible. Como referencia estructural, el adaptador se compara con sus dos adaptadores hermanos del mismo autor sobre el mismo backbone:

| Modelo | Rol | Metodo / rango | Licencia |
|---|---|---|---|
| `coach-lora` (este repo) | Explica brechas y genera drills | QLoRA SFT, r=16, alpha=32 | Apache 2.0 |
| `interviewer-lora` | Entrevista adaptativa y deflacion de jerga | QLoRA SFT, r=16, alpha=32 | Apache 2.0 |
| `grader-lora` | Puntuacion por rubrica de 4 dimensiones | SFT + GRPO, r=32, alpha=64, rsLoRA | Apache 2.0 |

## Limitaciones y advertencias

- El adaptador no es un modelo autonomo: requiere cargar `Qwen/Qwen3-8B` como backbone; no puede ejecutarse por si solo.
- El dataset de entrenamiento es muy reducido (256 planes de coaching), lo que limita la generalizacion fuera de las verticales BACKEND, FRONTEND, DATA y QA.
- La auditoria G1-G5 se realizo sobre un holdout interno zero-PII del autor; no se dispone de validacion independiente.
- El soporte multilingue se limita a ingles e hindi; no se declara cobertura de espanol ni de otras lenguas.
- La salida esperada es JSON estructurado con campos concretos; usos fuera de ese contrato pueden degradar la calidad.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de fidelidad de las citas de transcripcion.
- Aunque la licencia es Apache 2.0, el uso comercial en plataformas de seleccion debe acompanarse de auditorias de sesgo propias, dado que la paridad de pedigrin solo se ha comprobado en el conjunto interno del autor.
- No se documenta la longitud de contexto efectiva del adaptador; conviene asumir la del backbone Qwen3-8B y validar en produccion.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/sohail-kustagi/Qwen3-8B-unseen-coach-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Adaptador hermano interviewer-lora: https://huggingface.co/sohail-kustagi/Qwen3-8B-unseen-interviewer-lora
- Adaptador hermano grader-lora: https://huggingface.co/sohail-kustagi/Qwen3-8B-unseen-grader-lora
- Codigo fuente (unseen-ai): https://github.com/sohail-kustagi/unseen-ai
- Backend (unseen-backend): https://github.com/sohail-kustagi/unseen-backend

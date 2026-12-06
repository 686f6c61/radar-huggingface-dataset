# SamSankar/tiny-aya-fire-3.35b-tamil-tanglish-clinical-triage-lora

## Resumen

El modelo `SamSankar/tiny-aya-fire-3.35b-tamil-tanglish-clinical-triage-lora` es un adaptador LoRA (Low-Rank Adaptation) de tipo PEFT publicado por el usuario SamSankar sobre el modelo base `CohereLabs/tiny-aya-fire`. Su proposito es especializar un modelo multilingue de ~3.350 millones de parametros en tareas de triaje clinico (clinical triage) en tamil, tamil romanizado y tanglish (tamil codigo-mezclado con ingles), aplicando barandillas de seguridad estrictas que impiden la prescripcion de medicamentos.

El adaptador se entrena sobre 24 dominios clinicos alineados con las escalas ESI (Emergency Severity Index) y WHO, e incluye trampas de rechazo adversarial (adversarial refusal traps) para reforzar el comportamiento seguro ante peticiones inseguras. La salida se estructura en tres niveles de triaje: `CRITICAL`, `URGENT` y `NON-URGENT`.

Es relevante porque aborda un nicho poco cubierto: la atencion clinica en variantes linguisticas del tamil con mezcla de ingles, muy frecuentes en la India y en la diaspora, donde los modelos genericos suelen fallar por falta de datos y por riesgo de alucinacion medica. El adaptador es pequeno (1,5 GB en el repositorio, con pesos safetensors), lo que facilita su despliegue sobre el modelo base en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer `CohereLabs/tiny-aya-fire` |
| Parametros totales | no disponible (adaptador LoRA; el modelo base tiene ~3.350 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors) |
| Idiomas soportados | tamil (`ta`), ingles (`en`), tamil romanizado y tanglish (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador emplea LoRA con rango `r=32` y `alpha=64`, aplicado sobre el modelo base `CohereLabs/tiny-aya-fire`. Se distribuye como un repositorio PEFT compatible con la libreria `peft`, con pesos en safetensors y un tamano de repositorio de 1,5 GB. No se especifica en la informacion disponible sobre que modulos del transformer se aplica el adaptador, ni el numero de tokens de entrenamiento, ni la composicion exacta del dataset.

Segun la model card, el entrenamiento cubre 24 dominios clinicos alineados con las escalas ESI y WHO, e incluye dialectos del tamil, tamil romanizado, tanglish codigo-mezclado y trampas de rechazo adversarial. El objetivo declarado es imponer barandillas de seguridad de "prescripcion cero" y producir una clasificacion de triaje estructurada. No se detalla si hubo RLHF, DPO u otras tecnicas de alineacion mas alla del entrenamiento supervisado del adaptador.

## Capacidades

- Generacion de texto conversacional orientada a triaje clinico.
- Clasificacion estructurada en tres niveles: `CRITICAL`, `URGENT` y `NON-URGENT`.
- Comprension de tamil, tamil romanizado y tanglish codigo-mezclado.
- Manejo de dialectos del tamil (segun la model card, multiples variantes).
- Comportamiento de rechazo ante peticiones inseguras (adversarial refusal traps).
- Barandillas de seguridad que impiden la prescripcion de medicamentos.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje de urgencias en tamil: el modelo recibe la descripcion de sintomas del paciente en tamil y devuelve una etiqueta `CRITICAL`, `URGENT` o `NON-URGENT`, util para priorizar la atencion en centros con poco personal.
- Atencion en tanglish para poblaciones urbanas: permite interpretar mensajes codigo-mezclados (tamil + ingles) frecuentes en la India y en la diaspora, donde los modelos genericos fallan.
- Preclasificacion en telemedicina: integrado en un chatbot de admision, el adaptador puede derivar casos urgentes a un profesional y retener los no urgentes en cola.
- Formacion y simulacion clinica: sirve para generar escenarios de triaje en tamil y evaluar la capacidad de los sistemas de IA de mantener barandillas de seguridad.
- Filtrado de seguridad en pipelines de salud: el comportamiento de rechazo adversarial puede usarse como capa de defensa ante peticiones de prescripcion o diagnosticos inseguros.
- Investigacion en alineacion multilingue: permite estudiar como se comporta un modelo pequeno (~3.350 M) con un adaptador LoRA en dominios de alto riesgo y en lenguas de bajos recursos.
- Despliegue en entornos con recursos limitados: al ser un adaptador de 1,5 GB sobre un modelo de ~3.350 M, puede ejecutarse en GPU de consumo con cuantizacion del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo base de ~3.350 M en FP16 requiere aproximadamente 6-7 GB de VRAM; con cuantizacion de 4 bits puede reducirse a ~2-3 GB, aunque estos calculos no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano del modelo base, cabria esperar GPUs de consumo como RTX 3060/4060/4090, pero no se confirma.
- Cabe en GPU de consumo: probablemente si, segun el tamano del modelo base, pero no confirmado.
- Opciones de despliegue: la libreria declarada es `peft`, por lo que el adaptador se carga sobre el modelo base con `transformers` + `peft`. Otras opciones (vLLM, llama.cpp, Ollama, TGI) no estan confirmadas para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| tiny-aya-fire-3.35b-tamil-tanglish-clinical-triage-lora | Adaptador LoRA sobre ~3.350 M | no disponible | apache-2.0 | Triaje clinico tamil/tanglish |
| CohereLabs/tiny-aya-fire (base) | ~3.350 M | no disponible | no disponible en la informacion | Modelo multilingue general |
| Modelos clinicos multilingues de proposito general | no disponible | no disponible | no disponible | Triaje generico |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un dispositivo medico: el adaptador produce etiquetas de triaje, no diagnosticos ni prescripciones, y no debe sustituir la valoracion de un profesional sanitario.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir respuestas plausibles pero incorrectas, especialmente en casos clinicos atipicos.
- Cobertura linguistica limitada a tamil, tamil romanizado, tanglish e ingles; no se garantiza su comportamiento en otras lenguas.
- Sesgos potenciales derivados de los datos de entrenamiento, cuya composicion no se detalla en la informacion disponible.
- Longitud de contexto no especificada: no se puede garantizar el manejo de historiales clinicos largos.
- Las barandillas de "prescripcion cero" y el rechazo adversarial estan disenados para reducir riesgos, pero no se documenta su tasa de fallo.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni asume responsabilidad por el uso clinico.
- El repositorio tiene muy poca traccion (94 descargas, 1 like en el momento de la consulta), por lo que la validacion externa es practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/SamSankar/tiny-aya-fire-3.35b-tamil-tanglish-clinical-triage-lora
- Modelo base: https://huggingface.co/CohereLabs/tiny-aya-fire

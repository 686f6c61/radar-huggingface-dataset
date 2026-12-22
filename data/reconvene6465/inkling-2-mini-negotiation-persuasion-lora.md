# Reconvene6465/inkling-2-mini-negotiation-persuasion-lora

## Resumen

`inkling-2-mini-negotiation-persuasion-lora` es un adaptador LoRA de PEFT desarrollado por Reconvene6465 sobre el modelo base `thinkingmachines/Inkling-2-Mini`, orientado a analisis de conversaciones diadicas de negociacion y persuasion. Su funcion no es generar dialogo, sino predecir etiquetas estructuradas a partir de transcripciones: la prioridad oculta de cada interlocutor, la satisfaccion y simpatia esperadas tras la conversacion, y una probabilidad calibrada de que la persona donante cumpla su compromiso.

El adaptador se entrena exclusivamente con etiquetas humanas de dos corpus abiertos (CaSiNo y PersuasionForGood), sin profesor sintetico LLM. Destaca por su calibracion de probabilidades: reduce el error Brier de 0.3756 (base zero-shot) a 0.2267 en PersuasionForGood, y mejora la precision top-1 de prioridad en CaSiNo en +19.90 pp respecto al modelo base.

Es relevante porque demuestra que un LoRA pequeno (185.6M parametros, 708 MiB) puede especializarse en tareas de analisis conversacional con ganancias medibles y calibracion fiable, sin necesidad de reentrenar el modelo completo ni de datos sinteticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 185.6M (solo adaptador); tamano del repo 0.7 GB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA, `r=16`, `lora_alpha=32`, `all-linear`) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA con rango 16, alpha 32 y modulos `all-linear` sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El entrenamiento emplea unicamente etiquetas humanas (sin datos sinteticos generados por un LLM profesor), lo que reduce el riesgo de heredar sesgos o artefactos de un profesor.

Los datos provienen de los splits de desarrollo al 70% de dos corpus anotados manualmente: CaSiNo (Chawla et al., NAACL 2021, CC BY 4.0), con 559 dialogos de entrenamiento y 62 de validacion sobre rankings de prioridad, satisfaccion y simpatia; y PersuasionForGood (Wang et al., ACL 2019, Apache-2.0), con 569 dialogos de entrenamiento y 68 de validacion disjuntos por persuadee, truncados al primer 70% de turnos para predecir la donacion antes de revelar el desenlace. No hay solapamiento con los splits de test retenidos.

La evaluacion se realizo en un estudio pre-registrado multi-brazo sobre 589 dialogos no vistos (309 de CaSiNo, 618 juicios de hablante; 280 de PersuasionForGood), con 2.000 bootstraps agrupados por dialogo/persuadee. Este adaptador fue el brazo Companion Arm A (`v1-human`), con veredicto `CONFIRMED` en 2 de 2 hipotesis companion.

## Capacidades

- Prediccion de la prioridad oculta top-1 de cada hablante en una negociacion (p. ej. comida, agua, fuego).
- Estimacion de satisfaccion y simpatia post-conversacion (escala 1-5) mediante regresion.
- Prediccion calibrada de probabilidad de donacion en conversaciones de persuasion (primer 70% de turnos).
- Deteccion de casos de baja satisfaccion (`sat <= 2`) y de "warm false-yes" (compromiso verbal sin cumplimiento real).
- Analisis de transcripciones multi-turno diadicas con formato `[Turn N] Speaker X: ...`.
- No anade capacidad de generacion de texto nueva: hereda las del modelo base `Inkling-2-Mini`.
- No aporta mejora en tareas no relacionadas como decepcion en Diplomacy o reuniones laborales multi-hablante (dentro del intervalo de confianza del base, -3.4 a -5.5 pp, p >= 0.20).

## Casos de uso

- Analisis de negociaciones comerciales: dado un transcript completo, el adaptador predice la prioridad oculta de cada parte, lo que permite a un sistema de soporte a la decision identificar concesiones reales frente a posiciones declaradas. Su top-1 de 87.86% en CaSiNo lo hace adecuado para revisiones post-reunion.
- Evaluacion de campanas de captacion de fondos: sobre el primer 70% de una conversacion de persuasion, estima la probabilidad calibrada de donacion (AUROC 0.6922, Brier 0.2267), util para priorizar seguimiento de donantes con alta probabilidad.
- Deteccion de compromisos poco fiables: la capacidad de identificar "warm false-yes" (AUROC 0.7009) permite marcar promesas verbales que probablemente no se cumplan, relevante en CRM y en gestion de cobros.
- Formacion de agentes comerciales: analizando transcripts historicos, el modelo etiqueta que prioridades y niveles de satisfaccion se alcanzaron, sirviendo como feedback objetivo en programas de entrenamiento.
- Investigacion en linguistica computacional: como adaptador reproducible sobre corpus publicos, permite replicar experimentos de prediccion de prioridades y calibracion de compromisos con licencia Apache-2.0.
- Moderacion de calidad en plataformas de mediacion: detectar conversaciones con baja satisfaccion prevista (`sat <= 2`, AUROC 0.7421) para escalar a un mediador humano antes de que el acuerdo fracase.
- Analisis de chatbots de persuasion etica: evaluar si un asistente conversacional empuja al usuario hacia decisiones con compromiso real o solo verbal, comparando contra el modelo base con `model.disable_adapter()`.

## Benchmarks y rendimiento

Evaluacion held-out sobre 589 dialogos no vistos (309 CaSiNo / 618 juicios; 280 PersuasionForGood), 2.000 bootstraps agrupados.

| Benchmark y objetivo | Metrica | Este adaptador (`v1-human`) | Base `Inkling-2-Mini` zero-shot | TF-IDF | Lift vs base |
|---|---|---:|---:|---:|---|
| CaSiNo prioridad top-1 del companero | Top-1 Acc | 87.86% [85.44, 90.30] | 67.96% | 59.06% | +19.90 pp |
| CaSiNo prioridad top-1 del companero | Macro AUROC | 0.9633 | 0.8492 | 0.7769 | no disponible en pp |
| PersuasionForGood donacion real (70% turnos) | AUROC | 0.6922 [0.6193, 0.7660] | 0.7015 | 0.5819 | -0.0093 (p = 0.656) |
| PersuasionForGood calibracion | Brier Score | 0.2267 [0.1971, 0.2556] | 0.3756 | 0.2449 | -0.1489 de error |
| CaSiNo satisfaccion y simpatia | Pearson r medio | 0.5077 [0.4290, 0.5749] | 0.4214 | 0.3415 | +0.0863 |
| CaSiNo baja satisfaccion (`sat <= 2`) | AUROC | 0.7421 [0.6809, 0.7970] | 0.7064 | 0.6857 | +0.0357 |
| PersuasionForGood "warm false-yes" (n=216) | AUROC | 0.7009 [0.6246, 0.7806] | 0.6869 | 0.5839 | +0.0140 |

Veredicto pre-registrado del brazo Companion Arm A: `CONFIRMED` en 2 de 2 hipotesis (prioridad y donacion). Los objetivos secundarios son descriptivos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador pesa 708 MiB; el modelo base `Inkling-2-Mini` en bfloat16 requiere VRAM adicional no especificada en la informacion disponible.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; depende del modelo base.
- Opciones de despliegue: PEFT + Transformers (ejemplo oficial con `uv`, `torch`, `transformers`, `peft`, `safetensors`, `huggingface-hub`); vLLM, llama.cpp, Ollama o TGI no estan documentados para este adaptador.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `inkling-2-mini-negotiation-persuasion-lora` | 185.6M (adaptador) | no disponible | CaSiNo top-1 87.86%, Brier 0.2267 | Apache-2.0 | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` (base) | no disponible | no disponible | CaSiNo top-1 67.96%, Brier 0.3756 | Apache-2.0 | Hugging Face |
| TF-IDF baseline | no aplica | no aplica | CaSiNo top-1 59.06%, Brier 0.2449 | no disponible | no disponible |
| `Reconvene6465/pplx-decider-flash-v1.3-text-mlx-8bit` | no disponible | no disponible | no disponible | no disponible | Hugging Face (citado por el autor para tareas generales) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse solo con etiquetas humanas de dos corpus en ingles, puede heredar sesgos de anotacion de esos datasets.
- Riesgo de alucinacion: el adaptador no genera texto libre, sino etiquetas; el riesgo se traslada al modelo base si se usa para generacion.
- Limitaciones de contexto o idioma: idiomas soportados no disponibles; los corpus de entrenamiento son en ingles, por lo que el rendimiento fuera de ese idioma no esta garantizado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; los corpus de entrenamiento tienen licencias propias (CaSiNo CC BY 4.0, PersuasionForGood Apache-2.0) que conviene revisar en despliegues derivados.
- Caveat de produccion: el adaptador no aporta mejora en tareas no relacionadas (decepcion en Diplomacy, reuniones multi-hablante), donde se recomienda usar `model.disable_adapter()` o el modelo base. La ganancia en AUROC de donacion frente al base no es estadisticamente significativa (p = 0.656); la ventaja real esta en la calibracion (Brier) y en la prediccion de prioridad.
- El adaptador fue evaluado como brazo companion, no como brazo primario del estudio pre-registrado; el brazo primario (Arm B, 21-slot self-consistency) no se confirmo.

## Enlaces

- Hugging Face: https://huggingface.co/Reconvene6465/inkling-2-mini-negotiation-persuasion-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo alternativo citado por el autor: https://huggingface.co/Reconvene6465/pplx-decider-flash-v1.3-text-mlx-8bit
- CaSiNo (Chawla et al., NAACL 2021): no disponible en la informacion proporcionada
- PersuasionForGood (Wang et al., ACL 2019): no disponible en la informacion proporcionada

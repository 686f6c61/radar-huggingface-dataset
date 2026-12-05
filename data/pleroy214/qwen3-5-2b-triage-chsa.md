# pleroy214/qwen3.5-2b-triage-chsa

## Resumen

Qwen3.5-2B-triage-chsa es un ajuste fino del modelo base Qwen/Qwen3.5-2B-Base (2.274.069.824 parametros) orientado a la ayuda al triaje de urgencias segun la escala FRENCH, desarrollado por el autor pleroy214 como prueba de concepto para el CHSA. El modelo parte de un transformer denso de 2B parametros y se entrena en dos fases: primero un SFT con LoRA (r 16, alpha 32, 7 modulos) sobre 4.961 ejemplos bilingues (frances e ingles) que combinan 1.353 casos de triaje y 3.608 pares de preguntas-respuestas medicas, y despues una alineacion por DPO con 1.737 pares de preferencia (737 de triaje y 1.000 de UltraMedical-Preference). Los pesos finales se fusionan en 16 bits y se sirven con vLLM.

La relevancia del modelo es doble. Por un lado, demuestra que un modelo de solo 2B parametros puede alcanzar un 78% de exactitud en la prediccion de prioridad de triaje sobre un conjunto de test de 299 viñetas, partiendo de un 48% del modelo base, con un kappa ponderado de 0,81. Por otro lado, documenta con rigor un caso de uso sanitario de alto riesgo: el autor publica intervalos de confianza por bootstrap, analisis sin casi-duplicados, evaluacion de sub-triaje y sobre-triaje, y advierte explicitamente de que no es un dispositivo medico ni ha sido validado clinicamente.

El modelo es un POC de formacion, no un producto clinico. La decision de triaje queda en manos del IOA (personal de acogida y orientacion) y el modelo se integra en una API con guardarrailes deterministicos (umbrales de constantes FRENCH, signos de gravedad de motivos de triaje 1-2, suelo del cuestionario) que solo pueden elevar la prioridad; una salida invalida se convierte en "urgencia maxima" con evaluacion humana. La licencia es Apache 2.0 y los pesos estan en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5-2B-Base) con ajuste fino LoRA + DPO |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados fusionados en 16 bits) |
| Idiomas soportados | frances (triaje), ingles (datos de entrenamiento); triaje solo en frances |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 9,1 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 2B parametros derivado de Qwen3.5-2B-Base. El entrenamiento se realizo en dos etapas sobre una AMD RX 9070 XT con ROCm, usando Unsloth y TRL. La primera etapa (SFT) aplica LoRA con rango 16, alpha 32 y 7 modulos sobre 4.961 ejemplos: 1.353 casos de triaje y 3.608 pares de preguntas-respuestas medicas, en un conjunto bilingue frances-ingles. La optimizacion usa learning rate 2e-4 con schedule coseno, 2 epocas, batch 8 y seed 3407. La segunda etapa (DPO) entrena un nuevo adaptador sobre el SFT fusionado, tomando el SFT como referencia, con beta 0,5, learning rate 5e-5, 2 epocas, batch 8 (436 pasos) y 1.737 pares de preferencia: 737 de triaje (sin el campo "service") y 1.000 de UltraMedical-Preference.

La innovacion tecnica principal no esta en la arquitectura, sino en el pipeline de datos y evaluacion: las etiquetas de triaje se generan con LLM segun la grilla FRENCH, el DPO se alimenta de pares construidos a partir de errores del propio modelo mas un dataset de preferencias medicas, y la seleccion del checkpoint publicado (dpo-04e) se hace sobre validacion (101 viñetas) con una regla fijada antes de ver resultados, evaluando el test (299 viñetas) una sola vez. La salida esperada es un JSON con los campos `signes_alerte`, `justification`, `priorite` y `service`, usando el prompt de sistema del proyecto y la plantilla ChatML.

## Capacidades

- Generacion de texto y razonamiento clinico acotado: produce una prioridad de triaje FRENCH, una justificacion y una orientacion de servicio a partir de la presentacion libre de un paciente en frances.
- Extraccion de signos de alerta: recopia literalmente del texto del paciente los signos de alarma (97% en test), lo que permite verificar la evidencia citada.
- Salida estructurada: genera JSON con campos fijos (`signes_alerte`, `justification`, `priorite`, `service`), adecuado para integracion en APIs.
- Capacidades medicas generales: el SFT incluye 3.608 pares de preguntas-respuestas medicas, lo que le da cobertura de conocimiento clinico basico medido con un QCM de no regresion en frances (54,3% frente a 1% del base).
- Multilinguee limitado: entrenado con datos en frances e ingles, pero el uso previsto de triaje es exclusivamente en frances.
- No dispone de tool calling, function calling, capacidades de agente multi-paso, vision ni audio segun la informacion disponible.
- No se menciona un modo de razonamiento explicito ni etiquetas think en la model card.

## Casos de uso

- Ayuda al triaje en urgencias hospitalarias: el modelo recibe la presentacion libre del paciente en frances y devuelve una prioridad FRENCH con justificacion y servicio de orientacion; se usaria como segunda opinion para el IOA, nunca como decision autonoma, con los guardarrailes deterministicos del proyecto elevando la prioridad cuando se detectan constantes alteradas o signos de gravedad.
- Formacion y simulacion de personal de triaje: al generar justificaciones y prioridades sobre viñetas de examenes de medicina, permite construir escenarios docentes y comparar la decision del profesional con la del modelo, con la ventaja de que el modelo es pequeno y desplegable en hardware modesto.
- Investigacion en NLP clinico: el modelo y su pipeline (SFT + DPO con pares derivados de errores) sirven como linea base reproducible para estudiar alineacion en tareas de clasificacion de riesgo sanitario, con metricas publicadas de exactitud, kappa ponderado y tasas de sub-triaje y sobre-triaje.
- Pre-triaje telefonico o en linea con supervision: en un flujo de admision remota, el modelo puede estructurar la queja inicial en JSON y sugerir prioridad, derivando siempre a evaluacion humana; su contexto de 2B parametros permite latencias bajas en vLLM para atender picos de demanda.
- Extraccion de signos de alarma para sistemas de alerta: dado que recopia literalmente los signos de alerta del texto (97% en test), puede usarse como extractor de evidencia para reglas de escalado en un motor de triaje existente, sin sustituir al clasificador principal.
- Docencia y evaluacion de residentes: el QCM de no regresion en frances (54,3%) y las preguntas-respuestas medicas del SFT permiten usar el modelo como generador de preguntas y respuestas de repaso, siempre con revision por un clinico.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre test (n = 299 viñetas), con intervalos de confianza del 95% por bootstrap:

| Metrica | Base | SFT (sft-04) | SFT + DPO (este modelo) | Este modelo + guardarrailes |
|---|---|---|---|---|
| Exactitud de prioridad | 48% | 78% | 78% [73-83] | 79% [74-84] |
| Kappa ponderado | 0,41 | 0,80 | 0,81 | 0,81 |
| Sub-triaje | 10% | 8% | 12% [8-15] | 10% [7-14] |
| Sobre-triaje | 42% | 14% | 10% | 11% |
| Recall de urgencia maxima | 89% | 88% | 80% | 84% |
| Precision de urgencia maxima | 50% | 75% | 80% | 80% |
| Servicio de orientacion | 3% | 89% | 87% | 87% |
| Signos de alerta recopiados del texto | 0% | 97% | 97% | 97% |

Resultados adicionales:

| Evaluacion | Resultado |
|---|---|
| Sin casi-duplicados (261 viñetas, este modelo + guardarrailes) | Exactitud 78%, sub-triaje 11% [8-15], sobre-triaje 11%, recall maximo 83% |
| Sin casi-duplicados (261 viñetas, sft-04 + guardarrailes) | Exactitud 77%, sub-triaje 8%, sobre-triaje 15%, recall maximo 89% |
| QCM de no regresion (621 preguntas, FR) | Base 1%, SFT 54,9%, este modelo 54,3% [50-58] |
| Preferencias UltraMedical (496 pares de test, 107 anotados por humanos) | Precision de recompensas implicitas 79% (humanas 79%) |
| Criterio go/no-go del proyecto (sub-triaje < 2% en test) | No alcanzado por ningun modelo |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados estan fusionados en 16 bits (aproximadamente 4,5 GB para 2.274 millones de parametros); en cuantizacion de 8 bits rondaria 2,3 GB y en 4 bits unos 1,2 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: el autor sirve el modelo con vLLM; para 16 bits basta una GPU con 8 GB o mas de VRAM. Para cuantizaciones de 4-8 bits cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, en la mayoria de GPUs consumer modernas con al menos 8 GB para los pesos en 16 bits.
- Opciones de despliegue: vLLM es la opcion documentada por el autor; al ser un transformer denso estandar en safetensors, tambien seria compatible con TGI, llama.cpp u Ollama previa conversion a GGUF, aunque no se documenta en la model card.
- Latencia y throughput estimados: no disponibles. El entrenamiento se realizo en una AMD RX 9070 XT con ROCm, lo que sugiere que el autor trabaja en hardware consumer, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa de la misma categoria (modelos pequenos para clasificacion clinica):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| pleroy214/qwen3.5-2b-triage-chsa | 2,27B | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B-Base (modelo base) | 2B | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas medicas de 2-3B | no disponible | no disponible | no disponible | no disponible |

El modelo base Qwen3.5-2B-Base sirve como referencia directa: sobre el test de 299 viñetas obtiene 48% de exactitud de prioridad y 42% de sobre-triaje, frente al 78% y 10% del modelo ajustado, lo que cuantifica la ganancia del SFT y el DPO en esta tarea concreta.

## Limitaciones y advertencias

- No es un dispositivo medico: el autor lo declara explicitamente como proyecto de formacion sin validacion clinica; no debe usarse para triar pacientes reales.
- Sub-triaje de aproximadamente 1 caso de cada 10 en test, incluyendo urgencias maximas clasificadas como moderadas (trastornos psiquiatricos con delirio, hematemesis, quemadura ocular quimica); es la razon de ser de los guardarrailes y de la decision final por el IOA.
- El criterio go/no-go del proyecto (sub-triaje inferior al 2% en test) no se alcanzo con ningun modelo.
- Etiquetas generadas por LLM segun la grilla FRENCH, sin validacion por personal sanitario; parte de los errores medidos son casos limite o etiquetas discutibles.
- Riesgo de alucinacion en la justificacion: puede citar umbrales inexactos; los signos de alerta estan controlados (recopiados literalmente) pero la justificacion no.
- Sesgo de distribucion: las viñetas provienen de examenes de medicina y aproximadamente el 30% son urgencias maximas, lo que no refleja necesariamente la distribucion real de un servicio de urgencias.
- Idioma: el triaje funciona solo en frances; el modelo se entreno con datos en frances e ingles pero no se evaluo su uso clinico en otros idiomas.
- El DPO reduce el sobre-triaje y mejora la precision de la urgencia maxima, pero aumenta el sub-triaje respecto al SFT solo (12% frente a 8%; con guardarrailes, 10% frente a 7%, con intervalos de confianza que se solapan).
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de validacion clinica hace inadecuado su uso en produccion sanitaria sin evaluacion adicional y supervision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pleroy214/qwen3.5-2b-triage-chsa
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Prompt de sistema del proyecto (referenciado en la model card): `configs/prompts/systeme_triage_v1.md`
- Registros de entrenamiento (referenciados en la model card): `outputs/*/<run>/run.json`
- Paper, blog, repositorio o demo adicionales: no disponibles en la informacion proporcionada.

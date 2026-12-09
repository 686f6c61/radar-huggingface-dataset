# salihfurkaan/MedGate-9B

## Resumen

MedGate-9B es un adaptador PEFT (QLoRA) sobre el modelo base `unsloth/Qwen3.5-9B`, desarrollado por el autor salihfurkaan, orientado a la toma de decisiones clínicas y a la abstención selectiva. Su propuesta no es la generación de texto libre, sino actuar como una "puerta de decisión" de tipo System 1: en un único pase forward y sin generar tokens de salida, evalúa hipótesis diagnósticas, verifica afirmaciones biomédicas y determina si la evidencia disponible es suficiente o si el caso debe escalarse a revisión humana.

El modelo se construye sobre la arquitectura `FastDecisionModel` de Unsloth, con primitivas de decisión (`choice`, `noul`, `score`) y una cabeza de decisión calibrada por temperatura. Se entrena con QLoRA de rango 16 sobre una mezcla de viñetas clínicas con abstención, verificación de afirmaciones de abstracts biomédicos (SciFact) y preguntas de exámenes médicos (MedMCQA), con una estricta separación out-of-distribution respecto a PubMedQA y MedQA-USMLE.

Su relevancia actual radica en el enfoque de calibración y abstención: en lugar de maximizar la cobertura, prioriza señalar la incertidumbre. Declara un ECE de 0,0216 en su corpus in-domain y de 0,0918 en PubMedQA zero-shot, además de una mejora de +1,89 puntos en MedQA-USMLE al escalar de la variante 4B a la 9B. Es un modelo en inglés, con licencia Apache 2.0 y muy pocas descargas (25 en el momento de la consulta), lo que lo sitúa como un artefacto de investigación más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5-9B) con adaptador PEFT QLoRA y cabeza de decisión estilo `FastDecisionModel` (no autoregresiva, System 1) |
| Parametros totales | 9B en el modelo base; el adaptador LoRA se distribuye como pesos PEFT (repo de 0,9 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de uso fija `max_seq_length=2048`) |
| Tipos de cuantizacion | El adaptador se publica en safetensors; el ejemplo de la model card carga en 4 bits (`load_in_4bit=True`). No se enumeran otros formatos |
| Idiomas soportados | ingles (`en` en los metadatos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); no se publican GGUF |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Qwen3.5-9B`, un transformer decoder-only, y le superpone un adaptador QLoRA con `r=16` y `lora_alpha=16` entrenado en dos épocas de convergencia progresiva. La innovación principal no está en el backbone sino en la formulación de la tarea: en lugar de decodificar texto, el modelo puntúa directamente un conjunto cerrado de decisiones mediante primitivas `choice`, `noul` y `score`, de modo que la inferencia produce cero tokens de salida (`total_output_tokens = 0`). El layout de entrada es "contexto primero, pregunta al final" (abstract o viñeta clínica seguida de la pregunta), de forma que la atención causal procesa toda la evidencia antes de puntuar los tokens de decisión finales. La cabeza de decisión se calibra por temperatura.

El entrenamiento combina tres fuentes: el corpus propio `salihfurkaan/meddecision-clinical-case-corpus` (selección diagnóstica, urgencia de triaje, suficiencia de evidencia y gating de revisión humana), `allenai/scifact` (verificación de afirmaciones con etiquetas SUPPORT, CONTRADICT, NOINFO sobre abstracts reales) y `openlifescienceai/medmcqa` (recall biomédico multi-especialidad en 21 asignaturas). El autor declara deduplicación MD5 de todas las preguntas de entrenamiento contra los conjuntos de test, y que no se usaron filas de PubMedQA ni de MedQA-USMLE en entrenamiento, validación ni calibración de temperatura. No se especifica el número total de tokens de entrenamiento.

## Capacidades

- Clasificación y selección de decisiones clínicas tipadas (diagnóstico, urgencia de triaje) sobre viñetas.
- Abstención selectiva: emite una señal de suficiencia de evidencia (`evidence_sufficient`) y de escalado a revisión humana (`needs_human_review`).
- Verificación de afirmaciones biomédicas con tres estados (SUPPORT, CONTRADICT, NOINFO) sobre abstracts científicos.
- Respuesta a preguntas de opción múltiple de tipo examen médico (MedQA-USMLE de 4 opciones, MedMCQA).
- Puntuación calibrada de confianza por decisión, apta para umbrales operativos.
- Inferencia de un solo pase sin generación de tokens, lo que reduce latencia frente a esquemas autoregresivos.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión ni audio.
- Capacidad multilingüe no documentada; los metadatos solo declaran inglés.

## Casos de uso

- Triaje de urgencias asistido: el modelo puntúa la urgencia de una viñeta clínica y activa `needs_human_review` en los casos límite, de modo que el personal solo revisa la fracción incierta en lugar de todas las entradas.
- Segunda lectura de hipótesis diagnósticas: dado un caso con varias hipótesis candidatas, el modelo las puntúa en un solo pase y devuelve la más probable junto con una confianza calibrada que puede umbralizarse.
- Verificación de afirmaciones en revisión de literatura: integrado en un pipeline que extrae afirmaciones de manuscritos y las contrasta contra abstracts, devolviendo SUPPORT, CONTRADICT o NOINFO para priorizar la revisión manual.
- Filtrado previo en sistemas de question answering clínico: actúa como gatekeeper que descarta o deriva consultas con evidencia insuficiente antes de invocar un modelo generativo grande (System 2), ahorrando coste y reduciendo respuestas no fundamentadas.
- Evaluación de calidad de respuestas de otros modelos: la cabeza de decisión y su calibración permiten puntuar si una respuesta candidata está respaldada por el contexto, útil en pipelines de validación automática.
- Soporte a la formación médica: generación de ítems de práctica y comprobación de respuestas de opción múltiple con señal de confianza, útil para detectar preguntas ambiguas en bancos de examen.
- Enrutado de casos en seguros o telemedicina: clasificación de casos entrantes por especialidad y urgencia, con abstención explícita cuando la información es incompleta.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados de forma independiente).

| Benchmark | Regimen | MedGate-4B | MedGate-9B |
|---|---|---|---|
| meddecision-clinical-case-corpus (n=984) | In-domain test | 93,89 % (ECE 0,0098) | 93,46 % (exact match de registro 89,02 %; ECE 0,0216) |
| MedQA-USMLE 4 opciones (n=1.273) | Zero-shot OOD | 69,91 % | 71,80 % (+1,89) |
| PubMedQA test oficial (n=500) | Zero-shot OOD | 75,20 % (Macro-F1 55,29 %) | 72,80 % (Macro-F1 57,93 %; ECE 0,0918) |

Desglose por clase en PubMedQA zero-shot (n=500):

| Clase | Precision | Recall | F1 | Soporte |
|---|---|---|---|---|
| yes | 0,765 | 0,873 | 0,816 | 276 |
| no | 0,851 | 0,675 | 0,752 | 169 |
| maybe | 0,176 | 0,164 | 0,170 | 55 |
| Macro avg | 0,597 | 0,570 | 0,579 | 500 |
| Weighted avg / accuracy | 0,729 | 0,728 | 0,723 | 500 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,9 GB en safetensors, pero la inferencia requiere cargar el modelo base Qwen3.5-9B completo.
- En 4 bits (configuración del ejemplo de la model card), el peso del base ronda los 5-6 GB, por lo que cabe en GPUs de consumo con 8-12 GB de VRAM, como RTX 3060 de 12 GB, RTX 4070 o RTX 4060 Ti de 16 GB.
- En 8 bits se necesitan aproximadamente 10-11 GB; en bf16, alrededor de 18 GB, lo que exige RTX 4090 (24 GB), L40S, A100 o H100.
- El ejemplo de la model card fija `max_seq_length=2048`; no se documenta el contexto máximo real soportado.
- Despliegue: la model card usa la API `FastDecisionModel` de Unsloth. No se documenta soporte para vLLM, TGI, llama.cpp ni Ollama, y al ser un adaptador PEFT con cabeza de decisión no es directamente compatible con servidores de texto estándar.
- Latencia y throughput: no disponibles. Al no generar tokens de salida, la latencia por petición equivale a un único pase forward, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedGate-9B | 9B (adaptador PEFT) | no disponible | MedQA-USMLE 71,80 % zero-shot; PubMedQA 72,80 % | Apache 2.0 | Hugging Face (25 descargas) |
| MedGate-4B (mismo autor) | 4B (adaptador PEFT) | no disponible | MedQA-USMLE 69,91 %; PubMedQA 75,20 %; ECE in-domain 0,0098 | no disponible en la informacion proporcionada | Hugging Face |
| Modelos de QA biomédica generativos de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de terceros no está disponible en la informacion proporcionada; la única referencia directa es la variante 4B del mismo autor, que obtiene mejor accuracy en PubMedQA pero peor calibración y peor generalización en MedQA-USMLE.

## Limitaciones y advertencias

- Modelo de investigación con 25 descargas y 0 likes: no hay validación independiente de los resultados declarados; todas las métricas están marcadas como no verificadas.
- Calibración degradada fuera de dominio: el ECE sube de 0,0216 in-domain a 0,0918 en PubMedQA, de modo que los umbrales de confianza deben recalibrarse por despliegue.
- Clase minoritaria débil: `maybe` en PubMedQA obtiene F1 0,170, insuficiente para decisiones automatizadas sobre casos inconclusos.
- Solo inglés; no se documenta soporte multilingüe, lo que limita su uso en entornos clínicos en castellano.
- Riesgo de alucinación estructural: al puntuar decisiones sobre un conjunto cerrado, un contexto mal formateado o fuera de distribución puede producir una elección con alta confianza aparente; el orden contexto-primero, pregunta-al final es obligatorio.
- No es un dispositivo médico ni sustituye el juicio clínico; cualquier uso en entorno sanitario requiere validación regulatoria y supervisión humana.
- Licencia Apache 2.0 permite uso comercial, pero no se especifican términos adicionales sobre datos clínicos ni responsabilidad.
- Dependencia de la API propietaria `FastDecisionModel` de Unsloth: no hay rutas de despliegue estándar documentadas (vLLM, TGI, llama.cpp), lo que complica la integración en producción.
- No se documentan sesgos demográficos ni evaluación de subgrupos; la composición del corpus de entrenamiento no está detallada más allá de las tres fuentes citadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/salihfurkaan/MedGate-9B
- Variante 4B: https://huggingface.co/salihfurkaan/MedGate-4B
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-9B
- Dataset de casos clínicos: https://huggingface.co/datasets/salihfurkaan/meddecision-clinical-case-corpus
- SciFact: https://huggingface.co/datasets/allenai/scifact
- MedMCQA: https://huggingface.co/datasets/openlifescienceai/medmcqa
- PubMedQA: https://huggingface.co/datasets/qiaojin/PubMedQA
- MedQA-USMLE 4 opciones: https://huggingface.co/datasets/GBaker/MedQA-USMLE-4-options
- Unsloth: https://huggingface.co/unsloth

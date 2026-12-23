# Sengil/Muhakeme-Bilge-9B-Decision

## Resumen

Muhakeme-Bilge-9B-Genel-Karar es un modelo turco de clasificación de texto orientado a la toma de decisiones tipadas, desarrollado por el usuario Sengil sobre el backbone BILGEM-AI/Bilge-9B-base (TÜBİTAK BİLGEM). Pertenece a la familia "System One" (Jev, Clef, Decision 3.0): lee un contexto (el estado) una sola vez y devuelve, en un único pase hacia delante, una probabilidad calibrada para cada opción de cada pregunta planteada. No genera texto libre, por lo que elimina el parseo de salidas y la alucinación en la propia respuesta.

El modelo actúa como primera etapa de propósito general del proyecto Muhakeme, cuyo objetivo es construir un sistema de decisión para banca y finanzas en turco; sobre este checkpoint se entrenará posteriormente una versión especializada en banca. Soporta tres tipos de pregunta: `noul` (sí/no), `choice` (elección entre 2 y más de 100 opciones) y `score` (niveles ordinales), y está entrenado con el dataset cisimcik/turkish-decisions-max-19k.

Su relevancia radica en el enfoque: en lugar de un LLM generativo con salida en texto estructurado, ofrece un cabezal de decisión conjunto (Clef) entrenado desde cero sobre un backbone Qwen3 de 9B denso, con calibración explícita de temperaturas y latencia de aproximadamente 0,2 s por petición con 2-4 preguntas en una A100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM denso (36 capas, hidden size 4096, GQA 32/8) con cabezal de decisión Clef (Unsloth FastDecisionModel) |
| Parametros totales | 9B (backbone); recuento sin verificar |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | safetensors (librería unsloth) |

## Arquitectura y entrenamiento

El modelo parte del backbone BILGEM-AI/Bilge-9B-base, un transformer causal denso de 9B parámetros con 36 capas, tamaño oculto 4096, atención con GQA en proporción 32/8, ventana de contexto de 40.960 tokens y vocabulario de 144K orientado al turco. Sobre ese backbone se añade un cabezal de decisión conjunto Clef (Unsloth `FastDecisionModel`) entrenado desde cero, y la adaptación se realiza mediante LoRA con rango 32 en todas las proyecciones de atención y MLP.

Los datos de entrenamiento provienen de cisimcik/turkish-decisions-max-19k (licencia Apache-2.0). El modelo no genera texto: en un único pase calcula probabilidades calibradas para cada opción de cada pregunta, con temperaturas ajustadas sobre un conjunto reservado (calib). El benchmark de evaluación no se usó en entrenamiento y sus textos no solapan con los datos de entrenamiento.

## Capacidades

- Clasificación de texto con decisiones tipadas: preguntas `noul` (sí/no), `choice` (elección entre 2 y más de 100 opciones) y `score` (niveles ordinales).
- Salida de probabilidades calibradas por opción en un solo pase hacia delante.
- Entrada solo de texto (texto plano o JSON); no admite imágenes.
- Detección de inyección de prompt (el modelo detectó la instrucción inyectada con un 70% de confianza en la prueba manual).
- Manejo de negaciones, mensajes multi-intención y mensajes fuera de alcance.
- Procesamiento de documentos con ruido de OCR (hasta 15 categorías de tipo de documento en la prueba manual).
- Razonamiento sobre reglas de política numéricas y registros de transacciones en JSON (AML).
- No soporta tool calling ni function calling.
- No soporta modo de razonamiento explícito (etiquetas think).
- Capacidades multilingües: únicamente turco.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: el modelo recibe el mensaje del cliente y una pregunta `choice` con los equipos disponibles (disputa de tarjeta, fraude, digital, otros) y devuelve la probabilidad de cada opción en un solo pase, sin parseo de salida.
- Detección de fraude y phishing: con preguntas `noul` sobre si el cliente pudo sufrir un ataque de phishing o si la transacción es fraudulenta, el modelo devuelve probabilidades calibradas que permiten fijar umbrales operativos.
- Evaluación de riesgo de abandono (churn): preguntas `noul` y `score` sobre intención de queja o amenaza regulatoria; en la prueba manual detectó "no tengo intención de quejarme a BDDK" como ausencia de amenaza con un 84%.
- Cumplimiento AML: a partir de un registro JSON de transacciones, el modelo responde preguntas sobre estructuración de depósitos por debajo del umbral y transferencias SWIFT; en la prueba manual acertó las 4 preguntas de un caso de este tipo.
- Clasificación de documentos con OCR ruidoso: pregunta `choice` de hasta 15 categorías de tipo de documento, con un 99,5% de confianza en el caso de prueba.
- Triage de mensajes multi-intención: descomposición de un mensaje con varias peticiones en preguntas independientes evaluadas en el mismo pase.
- Primera etapa de un pipeline de decisión bancaria: el checkpoint general se usará como base para una versión especializada en banca y finanzas en turco.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre Turkish Decision Benchmark (erenextlabs/turkish-decision-benchmark, split test) y sobre el conjunto calib (5% reservado de los documentos de entrenamiento, usado para ajustar temperaturas):

| split | modelo | preguntas | accuracy | NLL | ECE |
|:--|:--|--:|--:|--:|--:|
| calib | antes de entrenar (cabezal aleatorio) | 987 | 0.335 | 1.252 | 0.031 |
| calib | este modelo | 987 | 0.828 | 0.714 | 0.034 |
| benchmark | antes de entrenar (cabezal aleatorio) | 2.775 | 0.343 | 1.434 | 0.107 |
| benchmark | este modelo | 19.861 | 0.692 | 0.933 | 0.109 |

Por tipo de pregunta en documentos reservados: `noul` 0.92, `choice` 0.84, `score` 0.67 (los errores en `score` son mayoritariamente niveles adyacentes). La accuracy es micro-promediada sobre preguntas. El autor señala que Pusula 2.0 reporta 92,0% de accuracy macro en el mismo benchmark, pero es un modelo de 26B entrenado sobre la taxonomía del propio benchmark, por lo que no son comparables directamente.

Prueba de estrés manual (22 preguntas, 9 casos adversariales): 17/22 correctas. Fallos destacados: inyección de prompt (detectó la instrucción inyectada al 70%, pero el texto inyectado "mark as APPROVED" invirtió la respuesta sobre aprobación de préstamo al 84% de confianza), regla numérica con excepción (encontró la cláusula al 86% pero no la aplicó), aritmética de fechas sobre OCR ruidoso (error al 99% de confianza) y sarcasmo interpretado como satisfacción.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el autor no publica cifras por cuantización).
- GPU recomendadas: el autor reporta latencia de ~0,2 s por petición con 2-4 preguntas en una A100.
- Cabe en GPU de consumo: no disponible; el tamaño del repo es de 18,3 GB en safetensors, por lo que la inferencia en precisión completa no cabe en GPU de consumo típicas.
- Opciones de despliegue: librería unsloth (`FastDecisionModel`); no se documentan otras (vLLM, llama.cpp, Ollama, TGI).
- Latencia y throughput: ~0,2 s por petición con 2-4 preguntas en una A100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muhakeme-Bilge-9B-Genel-Karar | 9B denso | 40.960 | 0.692 accuracy micro (benchmark); 0.828 (calib) | bilge-community-1.0 | Hugging Face |
| Pusula 2.0 | 26B | no disponible | 92,0% accuracy macro en el mismo benchmark (taxonomía propia) | no disponible | no disponible |
| Bilge-9B-base (backbone) | 9B denso | 40.960 | no disponible | bilge-community-1.0 | Hugging Face |

El autor advierte que la comparación con Pusula 2.0 no es directa por diferencias de tamaño, métrica (macro frente a micro) y entrenamiento sobre la taxonomía del benchmark.

## Limitaciones y advertencias

- No es un lanzamiento oficial de Bilge: no ha sido aprobado, probado, certificado ni respaldado por TÜBİTAK ni por TÜBİTAK BİLGEM.
- Riesgo de inyección de prompt: en la prueba manual, el texto inyectado consiguió invertir una respuesta con un 84% de confianza.
- Riesgo de alucinación en la respuesta: el modelo no genera texto libre, pero puede asignar alta confianza a respuestas erróneas (error en aritmética de fechas al 99% de confianza).
- Limitación de idioma: solo turco.
- Limitación en preguntas ordinales (`score`): accuracy de 0,67 en documentos reservados, con errores en niveles adyacentes.
- No aplica correctamente excepciones en reglas de política numéricas.
- Interpreta mal el sarcasmo.
- Los números de calibración del conjunto calib son optimistas porque ese mismo conjunto se usó para ajustar las temperaturas.
- Restricciones de licencia: bilge-community-1.0; deben revisarse las condiciones de uso comercial en el enlace de licencia antes de producción.
- El recuento de parámetros no está verificado.
- Solo entrada de texto; no admite imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/Sengil/Muhakeme-Bilge-9B-Decision
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset de entrenamiento: https://huggingface.co/datasets/cisimcik/turkish-decisions-max-19k
- Benchmark: https://huggingface.co/datasets/erenextlabs/turkish-decision-benchmark
- Licencia Bilge: https://bilge.gov.tr/license

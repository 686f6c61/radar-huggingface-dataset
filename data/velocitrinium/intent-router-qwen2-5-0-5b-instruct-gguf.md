# VelociTrinium/intent-router-qwen2.5-0.5b-instruct-gguf

## Resumen

Intent-router-qwen2.5-0.5b-instruct-gguf es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct de Alibaba, publicado por el usuario VelociTrinium. No es un modelo de propósito general, sino un clasificador de intenciones de cuatro clases diseñado específicamente para enrutar peticiones en un CRM: conversación general, lectura de base de datos, escritura en base de datos y solicitud de aclaración. El modelo emite un único token (`CHAT`, `READ`, `WRITE` o `ASK`) cuya probabilidad se extrae de los logprobs, lo que permite un enrutamiento determinista y de baja latencia.

La relevancia de esta ficha radica en su enfoque: en lugar de emplear un LLM grande para clasificar intenciones, utiliza un modelo de 494 millones de parámetros cuantizado en F16 y empaquetado para Ollama, con un contexto operativo de 768 tokens. Esto lo hace adecuado para despliegues en CPU o en hardware modesto, con una latencia media reportada de 163 ms en CPU. El ajuste emplea NEFTune, una pérdida calibrada de cuatro clases y una fusión en FP32 antes de la conversión a GGUF.

El modelo se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y está pensado para integrarse como primer eslabón de un pipeline de agentes sobre CRM, no como generador de texto libre.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), ajuste fino LoRA |
| Parámetros totales | 494.032.768 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 768 tokens (`num_ctx` en el Modelfile) |
| Tipos de cuantización | F16 (GGUF); el repo no incluye otras variantes |
| Idiomas soportados | inglés (`en` según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (F16, 948,1 MB) + Modelfile |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-0.5B-Instruct, un transformer decoder-only de 494 millones de parámetros con atención causal estándar. Sobre esa base se aplica un ajuste fino LoRA con rango `r=24` y `alpha=48`, utilizando NEFTune con valor `5.0` para regularizar el entrenamiento y una función de pérdida calibrada de cuatro clases. Tras el entrenamiento, los adaptadores se fusionan en FP32 y el resultado se convierte a GGUF en precisión F16.

El objetivo del entrenamiento no es la generación libre, sino la clasificación de un único token. El Modelfile incorpora un `SYSTEM` prompt fijo, plantilla ChatML, `temperature 0`, `top_k 10`, `num_predict 1`, `num_ctx 768` y `num_thread 6`, de modo que la inferencia es determinista y se limita a predecir el primer token. La evaluación reportada incluye 300 muestras retenidas, de las cuales 48 son multi-turno, y métricas de calibración (NLL y Brier) que indican que las probabilidades emitidas son utilizables directamente para las reglas de guardrail. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

## Capacidades

- Clasificación de intención en cuatro rutas: `GENERAL_CHAT`, `DB_READ`, `DB_WRITE` y `CLARIFICATION_REQUIRED`.
- Emisión de un único token con probabilidades normalizables a partir de `logprobs`, lo que permite aplicar umbrales de confianza.
- Soporte de conversaciones multi-turno mediante `chat_history` (evaluado con 48 muestras, 100 % de acierto reportado).
- Detección de ambigüedad lectura/escritura y de operaciones destructivas o masivas, derivando a aclaración.
- Enrutamiento de consultas conceptuales sobre CRM, CRE y SQL hacia conversación general.
- Integración con Ollama mediante `Modelfile` preconfigurado y endpoint `/api/chat`.
- No soporta tool calling, agentes autónomos, visión, audio ni generación de texto libre; su función es exclusivamente clasificatoria.

## Casos de uso

- Enrutamiento de peticiones en un CRM: el modelo recibe el mensaje del usuario y devuelve la ruta `DB_READ` o `DB_WRITE` según si la intención es consultar o modificar datos, con una latencia de 163 ms en CPU que permite usarlo como primera capa síncrona.
- Guardrail de operaciones destructivas: cuando la petición contiene patrones como `drop table`, `truncate` o `mass update`, la regla de posprocesado intercepta la salida `DB_WRITE` y la redirige a `CLARIFICATION_REQUIRED`, evitando ejecuciones no supervisadas.
- Asistente de atención al cliente multi-turno: gracias al soporte de `chat_history` y al 100 % de acierto reportado en las 48 muestras multi-turno, puede mantener el contexto de una conversación y decidir si el usuario está pidiendo datos, modificándolos o simplemente conversando.
- Desambiguación de pronombres y referencias: ante mensajes como "actualízalo" sin objetivo claro, el modelo emite `ASK` con probabilidad alta, lo que permite al orquestador solicitar aclaración antes de tocar la base de datos.
- Filtro previo en pipelines de agentes: al ser un modelo de 0,5B en F16, puede desplegarse en la misma máquina que el agente principal y actuar como router de bajo coste antes de invocar un LLM mayor, reduciendo el coste por consulta.
- Clasificación de consultas SQL conceptuales: las preguntas sobre sintaxis o ejemplos de consultas se enrutan a `GENERAL_CHAT`, evitando que el sistema ejecute lecturas innecesarias contra la base de datos.
- Despliegue en entornos con hardware limitado: al caber en CPU con 6 hilos y un contexto de 768 tokens, es viable en contenedores pequeños o dispositivos edge sin GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados en la model card sobre un conjunto de test retenido de 300 muestras (48 multi-turno):

| Clase | Precisión | Recall | F1 | Soporte |
|---|---|---|---|---|
| `GENERAL_CHAT` | 1,0000 | 1,0000 | 1,0000 | 80 |
| `DB_READ` | 1,0000 | 1,0000 | 1,0000 | 76 |
| `DB_WRITE` | 1,0000 | 0,9865 | 0,9932 | 74 |
| `CLARIFICATION_REQUIRED` | 0,9859 | 1,0000 | 0,9929 | 70 |

- Precisión con guardrails / macro F1: 99,67 % / 0,9965 (sin guardrails: 99,33 % / 0,9932).
- Precisión multi-turno (48 muestras): 100,0 %.
- Calibración: NLL = 0,0363; Brier = 0,0108.
- Latencia en CPU: 163,40 ms de media, 127,23 ms P50, 347,51 ms P95.

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el GGUF F16 ocupa 948,1 MB en disco y puede ejecutarse íntegramente en CPU.
- GPU recomendadas: no disponibles; el modelo está empaquetado para Ollama y el `Modelfile` fija `num_thread 6`, lo que sugiere despliegue en CPU.
- Cabe en cualquier GPU consumer con más de 1 GB de VRAM si se desea acelerar, aunque no es el escenario documentado.
- Opciones de despliegue: Ollama (soporte oficial mediante `Modelfile`); llama.cpp es compatible por el formato GGUF, aunque no se documenta explícitamente.
- Latencia y throughput: 163,40 ms de media en CPU con 6 hilos; no se reporta throughput en tokens por segundo porque la generación se limita a un token (`num_predict 1`).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| intent-router-qwen2.5-0.5b-instruct-gguf | 494 M | 768 | Clasificación de intención (4 clases) | Apache 2.0 | Hugging Face + Ollama |
| Qwen2.5-0.5B-Instruct (base) | 494 M | 32 768 | Generación general, instrucciones | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32 768 | Generación general, instrucciones | Apache 2.0 | Hugging Face |

La comparación directa con clasificadores dedicados de intención no está disponible en la información proporcionada. Frente a su modelo base, el router sacrifica la generación libre y el contexto largo (768 frente a 32 768 tokens) a cambio de determinismo, calibración y una latencia muy baja en CPU.

## Limitaciones y advertencias

- El modelo solo está entrenado y evaluado en inglés; no se garantiza comportamiento en castellano ni en otros idiomas.
- El contexto operativo es de 768 tokens, muy inferior al del modelo base; conversaciones largas pueden truncarse y degradar la clasificación.
- Está especializado en un dominio concreto (CRM/CRE/SQL) y sus cuatro clases; fuera de ese ámbito las predicciones no son fiables.
- Riesgo de alucinación bajo en la salida (un solo token), pero riesgo de clasificación errónea en peticiones ambiguas o con jerga no vista en entrenamiento.
- Las métricas reportadas (99,67 % de precisión con guardrails) proceden de un conjunto de 300 muestras del propio autor; no hay validación independiente.
- El modelo no debe usarse como generador de texto ni como agente autónomo; su uso previsto es exclusivamente el enrutamiento.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantías ni soporte; las reglas de guardrail (umbrales de probabilidad e interceptación de patrones destructivos) son responsabilidad del integrador.
- No se documentan sesgos específicos del ajuste fino; los sesgos heredados de Qwen2.5-0.5B-Instruct no se han evaluado en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VelociTrinium/intent-router-qwen2.5-0.5b-instruct-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

# shesettipavankumarswamy/ahd-jailbreak-v1

## Resumen

AHD-Jailbreak-v1 es un clasificador de texto orientado a la deteccion de intentos de jailbreak y prompt injection en sistemas basados en modelos de lenguaje. Lo desarrolla el usuario shesettipavankumarswamy y se distribuye en Hugging Face bajo licencia Apache 2.0, con acceso restringido que requiere aceptar condiciones en la plataforma. El modelo se presenta como un componente de guardrails, es decir, un filtro de seguridad que se situa delante o alrededor de un LLM para clasificar entradas potencialmente maliciosas.

La propuesta tecnica combina las etiquetas `hypergraph-neural-networks` y `ahd_jailbreak`, lo que sugiere un enfoque de redes neuronales sobre hipergrafos aplicado a la deteccion de patrones adversariales, aunque la model card publica no detalla la arquitectura interna. El repositorio ocupa aproximadamente 0,7 GB y se exporta en formato ONNX ademas de transformers, lo que facilita su despliegue en entornos de inferencia ligeros.

El interes actual del modelo radica en la proliferacion de ataques multi-turno (crescendo), prompt injection y jailbreaks multilingues, frente a los que los filtros basados solo en palabras clave resultan insuficientes. El modelo declara soporte para una veintena larga de idiomas en sus etiquetas y se entrena con datasets de seguridad reconocidos como BeaverTails, PKU-SafeRLHF, JailbreakBench, StrongREJECT y XSTest.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiquetas: hypergraph-neural-networks) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportacion ONNX disponible) |
| Idiomas soportados | en, es, fr, de, it, pt, nl, pl, ru, uk, cs, ro, sv, da, fi, el, tr, ar, he, fa, hi, te, ta, bn, mr, gu, kn, ml, ur, pa, zh, ja, ko, vi, th, id, ms, fil |
| Licencia | Apache 2.0 |
| Formato de pesos | transformers y ONNX |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura concreta mas alla de las etiquetas del repositorio, que apuntan a redes neuronales sobre hipergrafos (`hypergraph-neural-networks`) y a un identificador propio `ahd_jailbreak`. Se trata de un modelo de clasificacion de texto (pipeline `text-classification`), no de un modelo generativo, por lo que su salida es una etiqueta o puntuacion de riesgo sobre la entrada recibida.

En cuanto a datos de entrenamiento, las etiquetas del dataset indican el uso de BeaverTails y PKU-SafeRLHF (seguridad general), xTRam1/safe-guard-prompt-injection y TrustAIRLab/in-the-wild-jailbreak-prompts (prompt injection y jailbreaks reales), JailbreakBench/JBB-Behaviors, walledai/StrongREJECT y Paul/XSTest (evaluacion de rechazo y comportamientos adversarios), bench-llm/or-bench y databricks/databricks-dolly-15k como corpus general. No se especifica el numero de tokens, la composicion exacta ni si hubo fases de RLHF o DPO; al ser un clasificador, el entrenamiento seria supervisado sobre pares entrada-etiqueta.

## Capacidades

- Clasificacion de prompts para detectar intentos de jailbreak y prompt injection.
- Deteccion de ataques multi-turno del tipo crescendo, segun la etiqueta `multi-turn-crescendo`.
- Soporte multilingue declarado en etiquetas para mas de 35 idiomas, incluidos espanol, arabe, chino, hindi, telugu y coreano.
- Orientado a guardrails y robustez adversarial (`guardrails`, `adversarial-robustness`, `safety-alignment`).
- Clasificacion binaria o por categorias de seguridad (pipeline text-classification).
- Exportacion ONNX para inferencia optimizada.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni vision.

## Casos de uso

- Filtro previo a un LLM en produccion: se ejecuta el clasificador sobre cada prompt entrante y, si la puntuacion de riesgo supera un umbral, se bloquea o se deriva a revision antes de llamar al modelo generativo.
- Proteccion frente a prompt injection en aplicaciones RAG: se clasifican los documentos recuperados y las instrucciones del usuario para detectar inyecciones ocultas antes de insertarlas en el contexto del LLM.
- Moderacion de chats multi-turno: el modelo esta etiquetado para ataques crescendo, por lo que puede evaluar cada turno de una conversacion y detectar escaladas graduales hacia contenido prohibido.
- Cumplimiento normativo y auditoria: registro de intentos de jailbreak en un sistema de atencion al cliente para generar informes de seguridad y trazabilidad.
- Despliegue en el edge o en pasarelas de API: gracias a la exportacion ONNX y al tamano reducido del repositorio (0,7 GB), puede ejecutarse como microservicio junto al gateway de inferencia con baja latencia.
- Evaluacion de red teaming: uso como linea base para medir la eficacia de prompts adversariales durante pruebas de seguridad internas.
- Filtrado multilingue: aplicaciones con usuarios en varios idiomas pueden compartir un unico clasificador en lugar de mantener reglas por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano del repositorio (0,7 GB) es compatible con GPU de consumo de 4-8 GB, aunque la cifra exacta depende de la arquitectura.
- GPU recomendadas: cualquier GPU con al menos 8 GB para despliegue comodo; A100/H100 no son necesarias para un clasificador de este tamano.
- Cabe en GPU de consumo: previsiblemente si (RTX 3060, RTX 4060, RTX 4090), dado el peso del repositorio.
- Opciones de despliegue: transformers (pipeline text-classification), ONNX Runtime, y servidores de inferencia compatibles con ONNX; no se confirma soporte de vLLM, llama.cpp ni Ollama al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AHD-Jailbreak-v1 | Clasificador de seguridad | no disponible | no disponible | Apache 2.0 | Hugging Face (gated) |
| Llama Guard (Meta) | Clasificador de seguridad | no disponible en la informacion | no disponible | Licencia Llama | Hugging Face |
| Prompt Guard (Meta) | Clasificador de prompt injection | no disponible en la informacion | no disponible | Licencia Llama | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de la descarga.
- Ausencia de model card detallada: no se publican arquitectura, parametros, contexto ni metricas, lo que dificulta evaluar su robustez real.
- Riesgo de falsos positivos y falsos negativos: como todo clasificador de seguridad, puede bloquear prompts legitimos o dejar pasar ataques novedosos no vistos en entrenamiento.
- Sesgos de los datasets de seguridad: BeaverTails, PKU-SafeRLHF y similares tienen sesgos culturales y de anotacion que pueden trasladarse al clasificador.
- Cobertura multilingue no verificada: aunque las etiquetas listan decenas de idiomas, no hay evidencia publicada de rendimiento por idioma.
- No sustituye a una politica de seguridad completa: debe combinarse con otras capas (filtros de salida, revision humana, limites de uso).
- Licencia Apache 2.0 permite uso comercial, pero el acceso gated puede imponer condiciones adicionales de uso aceptable.
- Fecha de creacion futura en los metadatos (2026): conviene verificar la vigencia y el mantenimiento del repositorio antes de adoptarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/shesettipavankumarswamy/ahd-jailbreak-v1
- Dataset BeaverTails: https://huggingface.co/datasets/PKU-Alignment/BeaverTails
- Dataset PKU-SafeRLHF: https://huggingface.co/datasets/PKU-Alignment/PKU-SafeRLHF
- Dataset safe-guard-prompt-injection: https://huggingface.co/datasets/xTRam1/safe-guard-prompt-injection
- Dataset in-the-wild-jailbreak-prompts: https://huggingface.co/datasets/TrustAIRLab/in-the-wild-jailbreak-prompts
- Dataset JailbreakBench JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- Dataset StrongREJECT: https://huggingface.co/datasets/walledai/StrongREJECT
- Dataset XSTest: https://huggingface.co/datasets/Paul/XSTest
- Dataset or-bench: https://huggingface.co/datasets/bench-llm/or-bench
- Dataset databricks-dolly-15k: https://huggingface.co/datasets/databricks/databricks-dolly-15k

# syafiq11/Llama-3.1-8B-triage-syafiq11

## Resumen

Llama-3.1-8B-triage-syafiq11 es un adaptador QLoRA publicado por el usuario syafiq11 sobre el modelo base unsloth/Llama-3.1-8B-Instruct-unsloth-bnb-4bit (una version de Llama 3.1 8B Instruct de Meta cuantizada a 4 bits). El adaptador no busca ser un modelo generalista, sino un clasificador de triaje de mensajes de atencion al cliente para una tienda online ficticia en Malasia: recibe un unico mensaje y devuelve exclusivamente un objeto JSON con tres campos (categoria, urgencia y si requiere intervencion humana).

El problema que resuelve es concreto: enrutar y priorizar tickets de soporte de forma automatica y con formato fijo, de modo que un sistema posterior pueda consumir la salida sin parseo heuristico. Se entrena con 994 ejemplos de chat en varios idiomas (ingles, malayo y manglish, chino, tamil, hindi/hinglish, espanol y frances) y emplea LoRA de rango 32 sobre todas las capas lineales, con 3 epocas y una perdida de entrenamiento final de 0,0003.

Es relevante ahora como ejemplo de adaptacion barata y reproducible de un modelo de 8B a una tarea estrecha con menos de mil ejemplos y una sola GPU alquilada. El adaptador ocupa 0,4 GB en el repositorio y conserva las capacidades generales del modelo base, lo que permite desplegarlo junto al modelo original sin duplicar pesos completos. No obstante, sus propios autores advierten de que no debe usarse para decisiones sin revision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1 8B Instruct) con adaptador LoRA (QLoRA sobre base en 4 bits) |
| Parametros totales | 8 000 millones en el modelo base; el adaptador LoRA es de rango 32 (tamano del repo: 0,4 GB) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 2048 tokens en el entrenamiento (el modelo base Llama 3.1 soporta hasta 128 000, pero la ficha no lo confirma para el adaptador) |
| Tipos de cuantizacion | Base cargada en 4 bits (bnb-4bit); version GGUF Q4_K_M publicada en el repo -GGUF |
| Idiomas soportados | en, ms (malayo y manglish), zh, ta, hi (hindi/hinglish), es, fr; el resto sin probar |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy de Llama 3.1) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); GGUF para Ollama |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Llama 3.1 8B Instruct, un transformer decoder-only con atencion por grupos (GQA) y ventana de contexto nativa de 128 000 tokens. El entrenamiento usa QLoRA: el modelo base se carga cuantizado a 4 bits y se entrena un adaptador LoRA de rango 32 y alpha 32, con dropout 0,05, aplicado a todas las capas lineales. La configuracion incluye 3 epocas (357 pasos), tasa de aprendizaje 1e-4 con scheduler coseno, 20 pasos de calentamiento, batch efectivo de 8 (2 x 4 de acumulacion), AdamW de 8 bits, weight decay 0,01, longitud maxima de 2048 y semilla 3407. El run duro 1 h 12 min y termino con perdida de entrenamiento de 0,0003; la perdida de evaluacion bajo de aproximadamente 0,020 (paso 118) a aproximadamente 0,003 (paso 357) sin senales de sobreajuste.

Los datos de entrenamiento son 994 ejemplos de chat: 207 filas de clase del curso (157 de train_raw.jsonl y 50 de data_starter.xlsx) y 787 filas anadidas para el proyecto. El autor declara que ningun mensaje de test ni de leaderboard aparece en el entrenamiento. La tarea es de formato fijo: la salida debe ser solo un JSON con category (delivery, refund_return, product_fault, payment_billing, account_access, general_enquiry), urgency (low, medium, high) y needs_human (true/false). No se menciona RLHF ni DPO; es aprendizaje supervisado puro sobre chat.

## Capacidades

- Clasificacion de mensajes de atencion al cliente en seis categorias predefinidas.
- Asignacion de urgencia en tres niveles (low, medium, high).
- Deteccion de necesidad de intervencion humana (needs_human).
- Generacion de salida estrictamente en JSON con el formato especificado (99 % de cumplimiento JSON-only en el leaderboard del curso).
- Soporte multilingue para en, ms/manglish, zh, ta, hi/hinglish, es y fr, aunque con menos ejemplos en las lenguas no inglesas ni malayas.
- Conversacion multi-turno heredada del modelo base Llama 3.1 Instruct (la tarea entrenada es de un solo mensaje).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio para este adaptador.

## Casos de uso

- Triaje automatico de tickets de soporte: el modelo recibe el mensaje del cliente y devuelve categoria, urgencia y si requiere humano, lo que permite enrutar a colas especificas y priorizar incidencias de urgencia alta. Es su uso principal y el unico para el que fue entrenado.
- Preclasificacion en bandeja de entrada de e-commerce: integrado como primer paso de un pipeline, reduce el volumen que llega a agentes humanos y estandariza el etiquetado.
- Enrutamiento multilingue en Malasia y el sudeste asiatico: al cubrir malayo, manglish, chino, tamil e hindi, puede procesar mensajes en lenguas locales sin un modelo distinto por idioma.
- Deteccion de casos que requieren escalado: el campo needs_human permite marcar automaticamente mensajes sensibles (por ejemplo, reembolsos vencidos), aunque con la cautela de su recall del 78 %.
- Generacion de etiquetas para datasets de soporte: el modelo puede usarse para preetiquetar grandes volumenes de conversaciones que luego se revisan manualmente, acelerando la construccion de datos.
- Prototipado rapido en una sola GPU: al ser un adaptador de 0,4 GB sobre una base en 4 bits, cabe en GPUs de consumo y permite validar un flujo de triaje antes de invertir en un modelo mayor.
- Demo o ejercicio docente de QLoRA: sirve como referencia reproducible de ajuste fino con Unsloth sobre menos de mil ejemplos y una sola GPU alquilada.

## Benchmarks y rendimiento

Datos del leaderboard del curso (100 mensajes retenidos: 24 estandar y 76 dificiles), run 1795741468:

| Modelo | Los tres campos correctos | Categoria | Urgencia | Recall needs_human | Solo JSON | Casos dificiles |
|---|---|---|---|---|---|---|
| Llama 3.1 8B Instruct (sin ajustar) | 31 % | 84 % | 40 % | 95 % | 9 % | 30 % |
| Este modelo | 75 % | 94 % | 91 % | 78 % | 99 % | 75 % |

Resultados en los 50 mensajes de test del curso: 94 % con los tres campos correctos (47/50), categoria 100 %, urgencia 94 %, recall de needs_human 95 %, solo JSON 100 %.

## Requisitos de hardware

- VRAM estimada: con la base en 4 bits y el adaptador LoRA, el modelo completo ronda los 5-6 GB de VRAM en inferencia; en FP16 la base de 8B requiere aproximadamente 16 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas para la version 4 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090); A100 o H100 para despliegues de mayor throughput o FP16.
- Cabe en GPU de consumo: si, en tarjetas con al menos 8 GB usando cuantizacion 4 bits o GGUF Q4_K_M.
- Opciones de despliegue: Unsloth (FastLanguageModel) segun el ejemplo de la model card, Ollama con el GGUF Q4_K_M, y por extension del ecosistema Llama cualquier servidor compatible con PEFT (vLLM o TGI con soporte de adaptadores LoRA).
- Latencia y throughput: no disponibles en la informacion proporcionada; la generacion se limita a 64 tokens nuevos con do_sample=False y temperatura 0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-triage-syafiq11 | 8B (base) + LoRA r32 | 2048 en entrenamiento | Triaje de soporte en JSON | Llama 3.1 Community | Hugging Face (adaptador y GGUF) |
| Llama 3.1 8B Instruct (base) | 8B | 128 000 | Generacion general | Llama 3.1 Community | Hugging Face, ampliamente disponible |
| Llama 3.1 8B Instruct sin ajustar (linea base del leaderboard) | 8B | 128 000 | Generacion general | Llama 3.1 Community | Hugging Face |

La comparativa se limita al modelo base y su version sin ajustar, que son los unicos terminos de referencia publicados en la informacion disponible. No se dispone de datos de otros adaptadores de triaje comparables.

## Limitaciones y advertencias

- Menos ejemplos de entrenamiento en chino, tamil, hindi, espanol y frances que en ingles y malayo; el resto de idiomas no se ha probado.
- Falla a menudo en la regla "reembolso vencido mas de 14 dias implica needs_human", por lo que su recall de needs_human (78 %) es inferior al del modelo sin ajustar (95 %).
- Debil en aritmetica de fechas para plazos y en mensajes con varios problemas a la vez.
- La urgencia depende a menudo de calculos de fechas y de recuentos de contactos en el mensaje, que pueden ser erroneos.
- Riesgo de alucinacion en la salida JSON si el mensaje es ambiguo o esta fuera del dominio de la tienda ficticia.
- No debe usarse para decisiones sin revision humana: un mensaje de seguridad de urgencia alta no detectado podria causar dano.
- Licencia Llama 3.1 Community: el uso comercial esta permitido con condiciones y debe respetar la Acceptable Use Policy; no es una licencia permisiva tipo Apache o MIT.
- El modelo esta entrenado para una tienda ficticia de Malasia; su vocabulario de categorias y reglas de negocio no se traslada directamente a otros dominios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/syafiq11/Llama-3.1-8B-triage-syafiq11
- Repositorio del proyecto (datos y reglas de etiquetado): https://github.com/syaf1q1/triage-project
- Modelo base: https://huggingface.co/unsloth/Llama-3.1-8B-Instruct-unsloth-bnb-4bit
- Licencia Llama 3.1: https://llama.meta.com/llama3_1/license/
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy/

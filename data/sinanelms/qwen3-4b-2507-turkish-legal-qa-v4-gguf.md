# sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF

## Resumen

Qwen3-4B-2507-Turkish-Legal-QA-v4 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3-4B-Instruct-2507, especializado en derecho turco y publicado por el usuario sinanelms. El modelo resuelve el problema de la baja precision de los modelos generalistas en tareas de derecho turco (identificacion de articulos legales, razonamiento juridico y respuesta a preguntas sobre legislacion), mediante un entrenamiento LoRA sobre 24.000 registros de un dataset propio de preguntas y respuestas juridicas (hukukisorularV2). Se distribuye unicamente en formato GGUF, pensado para inferencia local con llama.cpp u Ollama.

La relevancia actual del modelo radica en que demuestra que un ajuste fino pequeno (4.000 millones de parametros) sobre un modelo base reciente puede superar al modelo original en tareas de dominio especifico: segun la model card, mejora el rendimiento general en su benchmark juridico de 649 preguntas de un 54,20 % a un 60,82 %, y el razonamiento juridico (Legal-NLI) de un 35,33 % a un 58,67 %. El modelo tiene 4.022.468.096 parametros, licencia Apache 2.0 y esta disponible exclusivamente en turco.

El modelo se presenta como una version "Instruct" sin modo de razonamiento explicito (no usa etiquetas think), lo que simplifica su integracion en pipelines de produccion. Su tamano compacto permite ejecutarlo en GPUs de consumo con cuantizaciones Q5_K_M o Q8_0, y su licencia permisiva facilita el uso comercial, aunque el autor recomienda acompanarlo de RAG y verificacion de citas por su tendencia a la alucinacion en numeros de jurisprudencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de llama.cpp usa -c 8192 |
| Tipos de cuantizacion | Q8_0 (4,28 GB) y Q5_K_M (2,89 GB) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros en su variante Instruct sin modo de pensamiento. Sobre esa base se aplico un ajuste fino con LoRA de rango r=64 y alpha=128, entrenado durante 750 pasos en una NVIDIA A100 con un pico de VRAM de 38,32 GB y un tiempo de entrenamiento de 2.424,75 segundos.

El dataset de entrenamiento es sinanelms/hukukisorularV2, compuesto por 24.000 registros muestreados de forma estratificada y sin fuga de datos (leaks = 0): 21.500 registros de repeticion, 1.570 registros de QA juridico limpio y 930 registros de razonamiento sintetico, extraidos de 10 leyes turcas fundamentales. No se menciona el uso de RLHF ni DPO en esta version (la v5 posterior si incorpora SFT+DPO). La innovacion principal es el diseno del dataset estratificado y la evaluacion especifica de dominio con metricas de captura de articulos legales (Law F1, Exact Art F1), no una innovacion arquitectonica.

## Capacidades

- Generacion de texto conversacional en turco, orientada a preguntas y respuestas juridicas.
- Razonamiento juridico: identificacion de articulos de leyes turcas y respuesta a preguntas de derecho (CMK, HMK y otras leyes).
- Respuesta a preguntas de opcion multiple (MCQ) y de si/no sobre legislacion turca.
- Capacidad de responder preguntas abiertas con captura de articulos esperados (Law F1 de 0,800 en validacion del Stage 2).
- Soporte de plantilla de chat embebida en el GGUF (ejecutable con --jinja en llama.cpp).
- Compatible con endpoints (tag endpoints_compatible) y con despliegue via Ollama.
- No dispone de vision, audio ni tool calling documentado en la model card.
- No usa etiquetas think (arquitectura Instruct natural de Qwen3-2507).

## Casos de uso

- Asistencia juridica interna para despachos: el modelo responde consultas sobre articulos de leyes turcas (por ejemplo, requisitos de detencion segun el articulo 100 del CMK) y sirve como primera capa de triaje antes de la revision por un abogado.
- Generacion de borradores de respuestas juridicas: dado un supuesto de hecho, el modelo produce una respuesta estructurada con referencias a articulos, util como punto de partida para documentacion legal.
- Motor de preguntas y respuestas sobre legislacion en portales de informacion juridica: con 4.000 millones de parametros y cuantizacion Q5_K_M (2,89 GB), puede desplegarse en servidores modestos para atender consultas de ciudadanos sobre leyes turcas.
- Componente de un pipeline RAG juridico: la model card documenta su uso junto a una base de articulos (kanun_maddeleri.db) y un reranker especifico (bge-reranker-v2-m3-turkish-legal), lo que lo hace adecuado como generador final en sistemas de recuperacion aumentada.
- Formacion y evaluacion academica: util como modelo de referencia para investigar ajuste fino de dominio en turco, con metricas publicadas de Law F1, Exact Art F1 y MCQ que permiten reproducir experimentos.
- Evaluacion automatizada de conocimiento legal: el modelo rinde en pruebas de opcion multiple (25/26 en la corrida RAG local con Q8_0), por lo que puede emplearse en herramientas de autoevaluacion para estudiantes de derecho.
- Despliegue local en estaciones de trabajo: gracias a su tamano y a las cuantizaciones GGUF, puede ejecutarse en una GPU de consumo (4-6 GB de VRAM con Q5_K_M) para prototipos y demos sin conexion.

## Benchmarks y rendimiento

Resultados publicados en la model card (benchmark juridico de 649 preguntas y RAG de 72 casos):

| Modelo | Tipo | LawChatAI (sin RAG) | Enes Bilgi (100) | Enes Vaka (100) | Legal-NLI (150) | MMLU Derecho (227) | Puntuacion general | Velocidad (tok/s) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-4B-2507 v4 (este modelo, Q5_K_M) | Stage 2 (24K) | 6,48 % | 80,00 % | 92,00 % | 58,67 % (88/150) | 66,96 % (152/227) | 60,82 % | 53,94 |
| Qwen3-4B-2507 v5 (Q5_K_M) | Stage 3 (10K SFT+DPO) | 3,89 % | 76,00 % | 94,00 % (94/100) | 56,67 % (85/150) | 63,00 % (143/227) | 58,71 % | 122,92 |
| Qwen/Qwen3-4B-Instruct-2507 (base) | Base | 4,05 % | 79,00 % | 87,00 % | 35,33 % (53/150) | 65,64 % (149/227) | 54,20 % | 15,30 |
| Domyn-Edge-4B v1 (Q5_K_M) | Stage 2 (24K) | 7,48 % | 82,00 % (82/100) | 88,00 % | 33,33 % | 59,47 % | 54,06 % | 100,06 |
| Qwen2.5-7B-DoRA | FT 7B anterior | 4,75 % | 77,00 % | 74,00 % | 36,67 % | 56,83 % | 49,85 % | 109,71 |

Resultados de validacion del Stage 2 (120 tareas y 500 de validacion):

| Metrica | Antes | Despues |
|---|---:|---:|
| Val Loss | 2,4821 | 1,2426 |
| PPL | 11,97 | 3,46 |
| BPB | 1,2008 | 0,6012 |
| MCQ | — | 22/26 (84,62 %) |
| Si/No | — | 17/24 (70,83 %) |
| QA abierta: Token F1 | — | 0,268 |
| QA abierta: Law F1 | — | 0,800 |
| QA abierta: Exact Art F1 | — | 0,512 |
| RAFT: Token F1 | — | 0,305 |
| RAFT: Exact Art F1 | — | 0,613 |

Corrida RAG local (217 preguntas abiertas y 26 MCQ, Q8_0): MCQ 25/26, captura de articulo esperado 0,741, Token F1 0,411, cobertura de elementos esperados 0,711, Si/No 25/41. En la prueba RAG LawChatAI HMK (72 casos) el recall de articulo obligatorio pasa de 5,21 % (sin RAG) a 6,13 % (con RAG), y la tasa de alucinacion de 92,25 % a 91,50 %.

## Requisitos de hardware

- VRAM estimada: 4-6 GB con cuantizacion Q5_K_M (2,89 GB de pesos) y aproximadamente 5-7 GB con Q8_0 (4,28 GB de pesos), mas overhead de contexto.
- GPU recomendadas: NVIDIA A100 (usada en el entrenamiento), H100 para mayor throughput; en consumo, RTX 4090, RTX 3090, RTX 4070 o superiores con al menos 6-8 GB de VRAM.
- Cabe en GPUs de consumo: si, con Q5_K_M en tarjetas de 6 GB o mas y con Q8_0 en tarjetas de 8 GB o mas.
- Opciones de despliegue: llama.cpp (llama-server con --jinja), Ollama (ollama create / ollama run), y cualquier runtime compatible con GGUF.
- Latencia y throughput: la model card reporta 53,94 tok/s para este modelo en Q5_K_M y 161,33 tok/s en la corrida RAG con Q8_0; el modelo base rinde 15,30 tok/s en la misma comparativa.
- Contexto de ejecucion: el ejemplo oficial usa -c 8192; la longitud de contexto nativa no se especifica en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion general (benchmark juridico) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-2507-Turkish-Legal-QA-v4 | 4,02 B | no disponible (ejemplo con 8192) | 60,82 % | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-2507-Turkish-Legal-QA-v5 | 4,02 B (base) | no disponible | 58,71 % | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4,02 B | no disponible | 54,20 % | Apache 2.0 | Hugging Face |
| Domyn-Edge-4B-Turkish-Legal-QA-v1 | 4 B (aprox.) | no disponible | 54,06 % | no disponible | GGUF en Hugging Face |
| Qwen2.5-7B-Instruct-Turkish-Legal-DoRA | 7 B (aprox.) | no disponible | 49,85 % | no disponible | GGUF en Hugging Face |

## Limitaciones y advertencias

- Alucinacion en numeros de jurisprudencia: la model card reporta hallucinated_case_cnt = 17 al generar numeros de casos de forma aislada; se recomienda usar RAG y verificacion de citas en produccion.
- Tasa de alucinacion elevada en la prueba RAG LawChatAI HMK: 91,50 % incluso con RAG, segun los datos del autor.
- Ambito limitado al derecho turco y al idioma turco; no se documenta soporte para otros idiomas ni otras jurisdicciones.
- El modelo esta pensado para investigacion academica segun la model card; no debe usarse como sustituto de asesoramiento juridico profesional.
- No se documentan sesgos especificos; al entrenarse sobre 10 leyes turcas concretas, su cobertura legislativa es parcial.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre la exactitud de las respuestas.
- No dispone de tool calling ni de modo de razonamiento explicito; el rendimiento en tareas fuera del dominio juridico no esta evaluado.
- La longitud de contexto nativa no se especifica; el ejemplo oficial limita a 8192 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v4-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/sinanelms/hukukisorularV2
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Version v5 del mismo autor: https://huggingface.co/sinanelms/Qwen3-4B-2507-Turkish-Legal-QA-v5-GGUF
- Modelo Gemma4-E2B v4 del mismo autor: https://huggingface.co/sinanelms/Gemma4-E2B-Turkish-Legal-QA-v4-GGUF
- Modelo Qwen3-4B v3 Reasoning: https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v3-Reasoning-GGUF
- Modelo Qwen3-4B v1: https://huggingface.co/sinanelms/Qwen3-4B-Turkish-Legal-QA-v1
- Reranker juridico turco: https://huggingface.co/sinanelms/bge-reranker-v2-m3-turkish-legal
- Modelo Domyn-Edge-4B v1: https://huggingface.co/sinanelms/Domyn-Edge-4B-Turkish-Legal-QA-v1-GGUF
- Modelo Qwen2.5-7B-DoRA: https://huggingface.co/sinanelms/Qwen2.5-7B-Instruct-Turkish-Legal-DoRA-GGUF

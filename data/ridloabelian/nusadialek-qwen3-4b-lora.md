# ridloabelian/nusadialek-qwen3-4b-lora

## Resumen

NusaDialek-4B v1.0 es un adaptador LoRA publicado por ridloabelian sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 (Apache-2.0). El adaptador esta entrenado para ocho variedades linguisticas del archipielago indonesio (id, jv, su, min, ban, bbc, bug, bjn, bew) y anade tres capacidades especificas: traduccion entre variedades, conversion de registro sociolinguistico cortes (ngoko a krama inggil en javanes, loma a lemes en sundanes), normalizacion de mensajes con cambio de codigo (code-switching) a JSON estructurado y respuesta a preguntas con contexto y abstenccion estricta.

El modelo esta pensado para el ecosistema NusaStack v2.4 y se evalua con el conjunto NusaDialek-Bench, un test ciego de 400 casos (50 por variedad). Frente al modelo base sin ajustar, el adaptador mejora la precision de registro cortes del 11,25 % al 70,00 % y eleva el pase estricto de JSON en mensajes con code-switching del 0,00 % al 96,74 %, lo que lo hace relevante para despliegues de atencion al cliente y microempresas (UMKM) en Indonesia. El repositorio ocupa 0,5 GB en formato PEFT/safetensors y cuenta con una version GGUF/Ollama derivada publicada por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer Qwen3 (Qwen/Qwen3-4B-Instruct-2507); r=32, alpha=64, entrenado en bf16 nativo |
| Parametros totales | 4B en el modelo base (no disponible el numero exacto de parametros del adaptador) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No especificados en el adaptador; la version GGUF derivada publica Q4_K_M |
| Idiomas soportados | id, jv, su, min, ban, bbc, bug, bjn, bew (indonesio, javanes, sundanes, minangkabau, balines, batak toba, bugis, banjar, betawi) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (safetensors); version GGUF/Ollama derivada disponible |
| Libreria | peft |
| Tamano del repositorio | 0,5 GB |
| Modelo base | Qwen/Qwen3-4B-Instruct-2507 |
| Pipeline | text-generation |
| Dataset de evaluacion | ridloabelian/nusadialek-bench |
| Descargas / likes | 82 descargas, 1 like (a fecha de actualizacion 2026-12-28) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA (rango 32, alpha 64) montado sobre Qwen3-4B-Instruct-2507. El modelo base es un transformer denso de 4B parametros, y el autor indica que el adaptador se entreno en bf16 nativo sobre hardware NVIDIA L4. Toda la arquitectura subyacente (mecanismos de atencion, dimension de contexto, tokenizer) corresponde al modelo base de Qwen.

El entrenamiento se orienta a tres tareas supervisadas: traduccion entre variedades nusantara, clasificacion/generacion de registro sociolinguistico cortes y normalizacion de mensajes code-switched a JSON estricto, mas QA con contexto. El modelo forma parte del conjunto NusaStack v2.4 y de NusaBench 1.0, descritos en el informe tecnico arXiv:2612.31735. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en nueve variedades (indonesio y ocho lenguas regionales).
- Traduccion entre variedades nusantara (chrF++ 40,39; Token-F1 39,26 % en el test ciego).
- Conversion de registro sociolinguistico cortes: ngoko a krama inggil (javanes) y loma a lemes (sundanes).
- Normalizacion de mensajes con cambio de codigo (code-switching) a JSON estructurado (pase estricto 96,74 %).
- Clasificacion de intencion en mensajes con code-switching (100 % de precision en 92 casos).
- QA basado en contexto (grounded QA) con abstenccion estricta cuando no hay evidencia (88,04 % de precision global, 94,74 % de abstenccion estricta).
- Reasoning y capacidades generales heredadas del modelo base Qwen3-4B-Instruct-2507 (no documentadas especificamente en la ficha).
- No se documenta soporte explicito de tool calling, ni vision, ni audio, ni modo de "thinking" en la informacion disponible.

## Casos de uso

- Atencion al cliente en Indonesia: el modelo gestiona conversaciones en indonesio y lenguas regionales y puede convertir respuestas al registro cortes (krama inggil, lemes) segun el interlocutor, con una precision de registro del 70 % en el test ciego.
- Normalizacion de mensajes UMKM a JSON: mensajes informales con mezcla de codigo se transforman en JSON estructurado listo para ingesta en NusaStack RAG, con un 96,74 % de pase estricto.
- Traduccion entre lenguas regionales y bahasa Indonesia: util para contenidos publicos, administraciones locales y ONG que operan en zonas con lenguas regionales, con chrF++ de 40,39.
- Asistentes RAG de bajo consumo: QA anclado a contexto con abstenccion estricta (94,74 %) permite rechazar preguntas sin soporte documental, reduciendo alucinaciones en bots sobre normativa local o catalogo de productos.
- Clasificacion de intencion en bandejas de entrada: el 100 % de precision en intenciones code-switched permite enrutar automaticamente quejas y solicitudes en un contact center multilingue.
- Prototipos y demos en hardware modesto: al ser un adaptador LoRA sobre 4B con version GGUF Q4_K_M, se puede desplegar en GPUs de consumo y en estaciones locales para pruebas de idioma y registro.
- Investigacion linguistica y corpus: como base para anotacion asistida de textos en variedades con escasa cobertura (bugis, betawi, banjar) y para estudiar la evolucion de registros cortes.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados) sobre NusaDialek-Bench Unseen Test (400 casos, 50 por variedad × 8):

| Tarea / metrica | Qwen3-4B-Instruct-2507 base | NusaDialek-4B v1.0 (LoRA r=32) |
|---|---:|---:|
| Traduccion chrF++ (n=136) | 34,52 | 40,39 |
| Traduccion Token-F1 (n=136) | 31,86 % | 39,26 % |
| Precision registro cortes global (n=80) | 11,25 % | 70,00 % |
| Jawa Krama Inggil y Sunda Lemes (n=32) | 0,00 % | 50,00 % |
| Code-switch JSON pase estricto (n=92) | 0,00 % | 96,74 % |
| Code-switch precision de intencion (n=92) | 0,00 % | 100,00 % |
| Grounded QA precision global (n=92) | 73,91 % | 88,04 % |
| Abstenccion estricta (n=38) | 97,37 % | 94,74 % |

No hay resultados publicados para benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 8-9 GB para el modelo base de 4B (no disponible el dato exacto publicado por el autor).
- La version GGUF Q4_K_M reduce el requisito a unos 3-4 GB de VRAM o memoria unificada.
- GPU recomendadas: NVIDIA L4 (usada por el autor durante el entrenamiento); cualquier GPU con al menos 8 GB para bf16, o RTX 3060/4060/4090 para cuantizacion GGUF.
- Cabe en consumer GPU: si, en GPUs con 8 GB o mas para bf16 y en GPUs con 4-6 GB usando GGUF Q4_K_M.
- Opciones de despliegue: peft/transformers para el adaptador LoRA; llama.cpp, Ollama y servidores GGUF para la version derivada ridloabelian/nusadialek-qwen3-4b-gguf. No se documenta compatibilidad con vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.
- Comando de prueba con Ollama: ollama run hf.co/ridloabelian/nusadialek-qwen3-4b-gguf:Q4_K_M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| NusaDialek-4B v1.0 (este) | 4B + LoRA r=32 | No disponible | Apache-2.0 | Publicado | Especifico en 8 variedades nusantara, registro cortes y JSON code-switch |
| Qwen/Qwen3-4B-Instruct-2507 | 4B | No disponible | Apache-2.0 | Publicado | Modelo base; peor en registro cortes (11,25 %) y JSON code-switch (0 %) |
| ridloabelian/nusadialek-qwen3-4b-gguf | 4B (GGUF) | No disponible | Apache-2.0 (derivada) | Publicado | Version cuantizada del mismo adaptador para Ollama/llama.cpp |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada; los unicos comparadores documentados son el modelo base y su version GGUF.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor (campo "verified: false" en el model-index); no existe verificacion independiente.
- La abstenccion estricta empeora ligeramente respecto al modelo base (94,74 % frente a 97,37 %), por lo que el adaptador puede responder en casos limite donde el base se habria abstenido.
- La precision en krama inggil y lemes es solo del 50 % en 32 casos; el registro cortes no es fiable en todos los contextos y requiere revision humana en produccion.
- El pase estricto de JSON es alto (96,74 %) pero no perfecto; en pipelines criticos conviene validar el esquema antes de persistir.
- Existen sesgos implicitos en datos de lenguas regionales con corpus limitados; no se documentan evaluaciones de sesgo.
- La ficha no documenta tool calling ni modo de razonamiento explicito; conviene verificar el comportamiento heredado del base antes de usarlo en agentes.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el adaptador hereda la licencia y restricciones del modelo base; conviene revisar la licencia de Qwen3-4B-Instruct-2507 antes de produccion.
- No se dispone de budget de contexto ni de datos de latencia, lo que impide dimensionar despliegues de atencion al cliente de alto volumen.

## Enlaces

- Modelo LoRA: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluacion: https://huggingface.co/datasets/ridloabelian/nusadialek-bench
- Version GGUF/Ollama: https://huggingface.co/ridloabelian/nusadialek-qwen3-4b-gguf
- Informe tecnico (arXiv): https://arxiv.org/abs/2612.31735
- Perfil Google Scholar del autor: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- ORCID del autor: https://orcid.org/0009-0004-6302-5608

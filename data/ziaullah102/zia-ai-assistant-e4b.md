# Ziaullah102/zia-ai-assistant-e4b

## Resumen

Zia AI Assistant (v2) es un ajuste fino supervisado del modelo google/gemma-4-E4B-it, desarrollado por el programador paquete Muhammad Zia Ubaid. El modelo está especializado en conversación en urdu (tanto en escritura urdu como en roman urdu) y en inglés, con un tono cálido y cercano, y con una identidad propia fijada mediante instrucciones de sistema: se presenta como "Zia AI Assistant" y atribuye su creación a su autor, no a Google. Se distribuye con licencia Apache 2.0, la misma del modelo base.

El ajuste se realizó mediante LoRA (r=16, alpha=16, QLoRA) sobre 2.500 ejemplos escritos a mano que cubren identidad, saludos, conversación cotidiana, explicaciones detalladas, poesía urdu y preguntas variadas, en escritura urdu, roman urdu e inglés. El adaptador se fusionó en los pesos del modelo base (W + B@A, escala 1.0) y el repositorio contiene el modelo fusionado en safetensors (22 shards, 2.130 tensores, unos 15,99 GB) junto con una cuantización GGUF Q4_K_M pensada para móviles y aplicaciones sin conexión.

La relevancia de este modelo es acotada pero clara: cubre un nicho poco atendido (asistente conversacional en urdu con tono afectivo y poesía) sobre una base de clase 4B con 128K de contexto declarado. No obstante, el entrenamiento se realizó en una única GPU T4 gratuita de Kaggle durante 313 pasos, con una pérdida que bajó de 4,11 a 0,21, lo que sugiere un ajuste muy estrecho sobre el dataset y un riesgo elevado de sobreajuste y de degradación de capacidades generales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Gemma 4 E4B, 42 capas, dimensión oculta 2560) |
| Parametros totales | 15.992.590.931 bytes en safetensors (aproximadamente 16B en pesos, clase 4B según el autor; el dato exacto de parámetros no está desglosado) |
| Parametros activos | no disponible |
| Longitud de contexto | 128K tokens (según model card, heredado del base) |
| Tipos de cuantizacion | safetensors (bf16/fp16 presumiblemente) y GGUF Q4_K_M |
| Idiomas soportados | urdu (escritura urdu), roman urdu, inglés; el autor declara respuesta en el idioma del usuario |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (22 shards) y GGUF (Q4_K_M) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer decoder-only de 42 capas y dimensión oculta 2560, con ventana de contexto de 128K tokens y soporte de plantilla de chat con canal de razonamiento (thinking). Sobre esta base se aplicó un ajuste fino con LoRA de rango 16, alpha 16 y cuantización QLoRA, entrenado en una GPU T4 gratuita de Kaggle durante 313 pasos, con una pérdida que descendió de 4,11 a 0,21. El dataset consta de 2.500 ejemplos escritos a mano: preguntas de identidad, saludos y small talk, explicaciones cotidianas detalladas, poesía urdu (390 ejemplos, incluidos 120 pareados famosos distintos) y preguntas variadas, en escritura urdu, roman urdu e inglés.

El adaptador LoRA se fusionó en los pesos base mediante la operación W + B@A con escala 1.0, de modo que el repositorio contiene un modelo denso estándar, no un adaptador separado. No se documenta el uso de RLHF ni DPO; el ajuste es puramente supervisado. La innovación técnica principal es la fijación de identidad y de estilo mediante un system prompt muy específico, junto con el espejo de género gramatical del usuario (formas masculinas y femeninas en urdu). El autor advierte de que el canal de razonamiento de la plantilla de Gemma 4 debe desactivarse (`enable_thinking=false`, o `--reasoning off` en llama.cpp), porque en caso contrario el modelo emite una traza de razonamiento en inglés en lugar de una respuesta directa.

## Capacidades

- Generación de texto conversacional en urdu (escritura urdu), roman urdu e inglés, con respuesta en el mismo idioma y escritura que el usuario.
- Identidad fijada: se presenta como "Zia AI Assistant" y atribuye su creación a Muhammad Zia Ubaid; no menciona a Google ni a Gemma como creadores.
- Tono cálido, educado y afectuoso; conversación romántica no explícita y poesía urdu (pareados clásicos incluidos en el dataset).
- Espejo de género gramatical: responde en forma masculina o femenina según la forma que emplee el usuario.
- Explicaciones cotidianas detalladas en lenguaje sencillo.
- Soporte de tool calling / function calling: no documentado en la model card; heredable del base pero no verificado tras el ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado; el autor recomienda desactivar el canal de razonamiento.
- Capacidades multilingües: limitadas a urdu, roman urdu e inglés según la model card; el autor afirma que responde en cualquier idioma del usuario, pero sin datos que lo respalden.
- Capacidad especial: ninguna adicional más allá del canal de pensamiento del base, que se recomienda desactivar.

## Casos de uso

- Asistente conversacional en urdu para usuarios de Pakistán: el modelo mantiene conversaciones multi-turno en escritura urdu y roman urdu con un tono cercano, adecuado para apps de chat de consumo en esa región.
- Aplicación móvil sin conexión: la cuantización GGUF Q4_K_M permite desplegar el modelo en teléfonos y dispositivos con recursos limitados, sin depender de la nube.
- Generación de poesía urdu: el dataset incluye 390 ejemplos de poesía, con 120 pareados famosos distintos, lo que lo hace útil para composición de versos y pareados en contextos creativos o educativos.
- Chatbot de compañía no explícito: el tono afectuoso y el espejo de género lo orientan a aplicaciones de acompañamiento conversacional ligero, siempre con moderación de contenido.
- Atención al cliente en urdu para mercados locales: puede gestionar conversaciones sencillas de soporte en urdu e inglés, aunque su naturaleza de ajuste estrecho limita la fiabilidad en dominios especializados.
- Traducción informal urdu-inglés en contextos cotidianos: útil para normalizar roman urdu a escritura urdu o para respuestas bilingües en interfaces de usuario.
- Prototipado de asistentes con identidad de marca: el system prompt permite fijar nombre y autoría, útil para demos de asistentes personalizados sobre una base Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, unos 32 GB (16B de pesos); en GGUF Q4_K_M, aproximadamente 10-11 GB; cuantizaciones menores no están publicadas.
- GPU recomendadas: A100 40GB o H100 para el modelo completo en precisión nativa; RTX 4090 (24 GB) para el modelo completo en fp16 con margen ajustado o para Q4_K_M con holgura.
- Cabe en GPU de consumo: sí, en Q4_K_M en GPUs con 12 GB o más (RTX 3060 12GB, RTX 4070, RTX 4090); en fp16 requiere GPUs de 24 GB o más.
- Opciones de despliegue: llama.cpp (el autor construyó el GGUF con el commit 6d54465e9db35a2683efe1ec672a075acb3fa0c2), Ollama, vLLM y TGI para safetensors.
- Latencia y throughput estimados: no disponibles; el entrenamiento se realizó en una T4, pero no se publican métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Zia AI Assistant (v2) | clase 4B (16 GB en pesos) | 128K | urdu, roman urdu, inglés | Apache 2.0 | Ajuste LoRA sobre Gemma 4 E4B; identidad y tono fijados |
| google/gemma-4-E4B-it | clase 4B | 128K | multilingüe | Apache 2.0 (según el autor) | Base sin ajustar; capacidades generales superiores, sin especialización en urdu |
| Zia AI Assistant v1 | clase 2B (Gemma 4 E2B) | no disponible | urdu, roman urdu, inglés | Apache 2.0 | Versión anterior con 1.900 ejemplos; menor base y menos poesía |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estos modelos.

## Limitaciones y advertencias

- Sobreajuste probable: 313 pasos sobre 2.500 ejemplos con pérdida final de 0,21 en una única T4 sugieren un ajuste muy estrecho al dataset, con riesgo de degradar capacidades generales del base (código, matemáticas, razonamiento).
- Identidad impuesta: el modelo niega ser de Google o Gemma por instrucción de sistema; esto puede producir respuestas incorrectas sobre su propia naturaleza y no debe tomarse como información fiable.
- Riesgo de alucinación: elevado en preguntas factuales fuera del dominio del dataset (identidad, saludos, poesía, conversación cotidiana); no hay evaluación publicada.
- Limitaciones de idioma: el foco es urdu y roman urdu; el rendimiento en otros idiomas distintos del inglés no está verificado.
- Canal de razonamiento: si no se desactiva, el modelo emite trazas de razonamiento en inglés en lugar de responder, lo que rompe la experiencia conversacional.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni evaluaciones de seguridad; el contenido romántico no explícito requiere moderación en producción.
- Sin datos de benchmarks ni métricas de inferencia: la evaluación de calidad en producción queda a cargo del integrador.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ziaullah102/zia-ai-assistant-e4b
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Versión anterior (v1): https://huggingface.co/Ziaullah102/zia-ai-assistant
- llama.cpp (commit usado para el GGUF): https://github.com/ggml-org/llama.cpp/commit/6d54465e9db35a2683efe1ec672a075acb3fa0c2

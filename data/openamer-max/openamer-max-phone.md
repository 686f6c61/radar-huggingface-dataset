# openamer-max/openamer-max-phone

## Resumen

OpenAmer-Phone es un ajuste fino (LoRA) sobre Qwen2.5-3B-Instruct, desarrollado por openamer-max, orientado a ejecución local en smartphones y portátiles. Se distribuye principalmente como GGUF Q6_K de 2,5 GB para llama.cpp y Ollama, con licencia Apache-2.0. El modelo forma parte de una familia escalonada por hardware objetivo (Watch, Phone, Tab, Desktop, Pro, Ultra, VL) y está especializado en asistencia conversacional de producto: identificación del propio modelo, respuestas sobre hechos del producto a partir de contexto (RAG) y rechazo honesto ante preguntas fuera de su alcance.

Su relevancia actual radica en el enfoque "on-device sin nube": el modelo corre en CPU a unos 110 tok/s con latencias de 0,08 a 0,5 s, sin API key, y sirve como motor del agente OpenAmer (126 herramientas, interfaz de escritorio). Los idiomas entrenados son alemán, bosnio, croata, serbio e inglés. Con 3.085.938.688 parámetros, es un transformer denso (no MoE) con contexto heredado de Qwen2.5.

El autor publica métricas propias sobre un conjunto congelado de 45 casos (43/45, 95,6 %) y un conjunto anterior de 23 casos (23/23). Estas cifras proceden de la model card y no de evaluaciones independientes, por lo que deben interpretarse como resultados autoinformados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), ajuste fino LoRA sobre Qwen/Qwen2.5-3B-Instruct |
| Parametros totales | 3.085.938.688 (3,09B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | GGUF Q6_K (build publicado); otras cuantizaciones no disponibles |
| Idiomas soportados | de, bs, hr, sr, en |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (libreria llama.cpp); safetensors para los parametros base |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA sobre Qwen2.5-3B-Instruct, un transformer denso de 3,09B parámetros. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset; la model card indica que se usaron "etapas dirigidas" (targeted stages) para corregir comportamientos concretos detectados en pruebas, en lugar de ampliar el volumen de datos. El resultado se empaqueta como GGUF Q6_K de 2,5 GB para inferencia en CPU.

La innovación destacable no es arquitectónica sino metodológica: el autor define un conjunto congelado de 45 casos que se aplica de forma idéntica a todos los niveles de la familia para permitir comparaciones, y documenta fallos detectados por pruebas frescas (por ejemplo, el modelo afirmaba que el producto podía generar música, o invertía la polaridad sobre soporte de iOS/Android) que se corrigieron con etapas específicas. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de texto conversacional en alemán (texto libre de dos o tres frases) y bosnio para preguntas directas.
- Identificación correcta de sí mismo y respuesta a hechos del producto a partir de contexto suministrado (RAG).
- Rechazo honesto ante desconocimiento ("Das weiss ich nicht"), verificado en el conjunto de pruebas.
- Declaración explícita de límites del producto: sin generación de música, sin vídeo, sin telefonía, sin iOS.
- Polaridad correcta en preguntas con negación (por ejemplo, iOS no soportado, Android sí).
- Aritmética de tres dígitos con respuesta inmediata.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades de agente multi-paso: el modelo actúa como motor del agente OpenAmer, que gestiona herramientas y selección de idioma; el modelo por sí solo no se describe como agente autónomo.
- Capacidades multilingües limitadas a los cinco idiomas entrenados; el bosnio solo funciona de forma fiable para formulaciones vistas en entrenamiento.
- Sin visión ni audio.

## Casos de uso

- Asistente de producto offline en móvil: el modelo responde preguntas sobre características y límites del producto usando contexto RAG, con latencia de 0,08 a 0,5 s en CPU, adecuado para apps que no pueden depender de la nube.
- Atención al cliente en alemán y bosnio: gestiona conversaciones multi-turno sobre el producto y rechaza con honestidad lo que no sabe, lo que reduce respuestas inventadas en soporte de primer nivel.
- Control de un agente de escritorio local: integrado en OpenAmer con Ollama, sirve como motor de un asistente con 126 herramientas, voz y control de navegador, sin API key ni conexión externa.
- Despliegue en portátiles de gama media: con 2,5 GB de GGUF y unos 3,5 GB de RAM, cabe en equipos sin GPU dedicada y ofrece ~110 tok/s en CPU.
- Filtro de alcance y refusal en pipelines: útil como componente que decide si una consulta está dentro del dominio del producto y deriva el resto, gracias a su comportamiento de rechazo verificado.
- Pruebas de concepto de asistentes multilingües en balcánico occidental: cubre bs/hr/sr junto con de y en, adecuado para demos locales en la región sin infraestructura cloud.
- Base para ajustes LoRA posteriores: al ser un fine-tune Apache-2.0 sobre Qwen2.5-3B, sirve como punto de partida para especializaciones verticales con presupuesto de cómputo reducido.

## Benchmarks y rendimiento

Resultados autoinformados en la model card, medidos sobre el build publicado con una RTX 5060 Laptop (8 GB) y registros en `proof-*.json`:

| Prueba | Resultado |
|---|---|
| Benchmark congelado, 23 casos no vistos | 23/23 (100 %) |
| Precisión de tokens de respuesta, split retenido | 98,76 % |
| Prueba fresca, 12 preguntas nunca vistas | 12/12 (100 %) |
| Sonda sobre la forma distribuida vía Ollama | 7/7 |
| Modelo base sin ajuste, mismo benchmark | 18/23 (+5 casos por entrenamiento) |
| Conjunto de 45 casos de producto | 43/45 (95,6 %) |
| Latencia | 0,08–0,5 s; ~110 tok/s en CPU |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: ~3,5 GB de RAM para el GGUF Q6_K de 2,5 GB; 8 GB de VRAM medidas en el caso del modelo VL-8B de la familia, no aplicable a este.
- GPU recomendadas: no requiere GPU; el autor reporta ejecución en CPU y pruebas en una RTX 5060 Laptop (8 GB).
- Cabe en GPU de consumo: sí, cualquier GPU con 4 GB o más de VRAM puede alojar el Q6_K; también en CPU pura.
- Opciones de despliegue: llama.cpp, Ollama (forma distribuida y probada), y por extensión cualquier runtime compatible con GGUF.
- Latencia y throughput: 0,08–0,5 s por respuesta y ~110 tok/s en CPU según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| OpenAmer-Phone | 3,09B | no disponible | Apache-2.0 | Asistente de producto on-device, de/bs/hr/sr/en |
| Qwen2.5-3B-Instruct (base) | 3,09B | no disponible en esta ficha | Apache-2.0 | Instrucción general multilingüe |
| OpenAmer-Watch (misma familia) | 0,6B | no disponible | Apache-2.0 | Objetivo smartwatch, 639 MB |
| OpenAmer-Tab (misma familia) | 7,6B | no disponible | Apache-2.0 | Objetivo tablet, 4,4 GB |

No se dispone de datos de benchmarks comparativos con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento general poco fiable: el autor documenta que puede responder "Génova" a la capital de Italia.
- Sin multiplicación de cuatro dígitos fiable: 86 × 83 da 7118 en lugar de 7138.
- Bosnio limitado a formulaciones vistas en entrenamiento; no generaliza a texto libre no visto.
- Riesgo de alucinación en capacidades del producto: la model card documenta casos pasados en los que inventó funciones (generación de música) o invirtió la polaridad de soporte de plataformas.
- Contexto y ventana no especificados en la información disponible; hereda los límites de Qwen2.5-3B-Instruct.
- Las métricas son autoinformadas sobre conjuntos propios y pequeños (23 y 45 casos); no sustituyen a evaluaciones independientes.
- El repositorio incluye enlaces a un instalador de Windows alojado en GitHub; conviene verificar su procedencia antes de ejecutarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero el modelo está especializado en un producto concreto y su valor fuera de ese dominio es limitado.

## Enlaces

- Hugging Face: https://huggingface.co/openamer-max/openamer-max-phone
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Modelo hermano (Watch): https://huggingface.co/openamer-max/openamer-max-watch
- Web del proyecto: https://openamer-max.github.io
- Página de compatibilidad de dispositivos: https://openamer-max.github.io/geraetepass/
- API de traducción (138 idiomas): https://openamer-max-openamer-translate.hf.space/health
- Código fuente: https://github.com/openamer-max/openamer
- Instalador del agente (Windows): https://github.com/openamer/openamer/releases/download/v261127/OpenAmer-Setup-261127-win-x64.exe

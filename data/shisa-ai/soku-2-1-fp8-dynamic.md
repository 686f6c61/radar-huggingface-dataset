# shisa-ai/soku-2.1-FP8-dynamic

## Resumen

Soku 2.1 FP8-Dynamic (anteriormente Shisa DE-2.1 FP8-Dynamic) es una cuantizacion en FP8 dinamico del modelo `shisa-ai/soku-2.1`, publicado por shisa-ai. Se trata de un modelo de tipo "decision engine" y "system-one" orientado a clasificacion de texto y generacion con un contrato de lectura (readout) especifico, construido sobre arquitectura Gemma 4 y con soporte multimodal (image-text-to-text), incluyendo torres de vision y audio. El modelo base tiene 25.805.936.206 parametros y esta disponible en ingles y japones.

La relevancia de esta variante radica en que reduce el tamano del repositorio de 51,6 GB (BF16 original) a 27,2 GB, manteniendo un rendimiento casi identico segun las pruebas del autor: sobre los 231 items publicos de JevBench, la coincidencia de respuesta con el original es de 224/231 en lectura unica y 221/231 con politica adaptativa, con un cambio medio en la probabilidad top de 0,017. Esto permite desplegar el modelo en GPUs con menos VRAM manteniendo el comportamiento de decision.

La cuantizacion se realizo sin datos (data-free) mediante `llm-compressor` 0.13.0 con el metodo `model_free_ptq`, cuantizando las capas `Linear` dentro de los bloques del transformer y manteniendo en BF16 la torre de vision, la torre de audio, los embeddings, la cabeza de salida, el router MoE y las capas de normalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Gemma 4 con componentes MoE (router en BF16) y torres multimodales de vision y audio |
| Parametros totales | 25.805.936.206 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8_DYNAMIC (pesos FP8 con escalas por canal, activaciones con escalas dinamicas por token); resto en BF16 |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 (con enlace a licencia Gemma 4) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo se basa en Gemma 4, una arquitectura transformer con componentes de mezcla de expertos (MoE), segun se deduce de la mencion al "MoE router" que se mantiene en BF16 durante la cuantizacion. El modelo incorpora ademas torres de vision y audio, lo que lo habilita para tareas image-text-to-text, aunque su proposito principal es actuar como motor de decision con un contrato de lectura calibrado (readout) y una politica de inferencia adaptativa.

Esta variante concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento sin datos del modelo original `shisa-ai/soku-2.1`. El proceso empleo `llm-compressor` 0.13.0 con `model_free_ptq`, aplicando el esquema `FP8_DYNAMIC` a las capas `Linear` de los bloques del transformer. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo original utilizo RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Clasificacion de texto y toma de decisiones mediante un contrato de lectura calibrado (readout) con probabilidades crudas.
- Generacion de texto conversacional (pipeline `text-generation`).
- Procesamiento multimodal image-text-to-text gracias a las torres de vision y audio preservadas en BF16.
- Politica de inferencia adaptativa (adaptive policy) para decisiones de mayor dificultad, con mejora observada en items dificiles (93 frente a 91 del original).
- Soporte de razonamiento de "system-one" (respuesta rapida y directa, no cadena de pensamiento larga).
- Capacidades multilingues limitadas a ingles y japones.
- Integracion con vLLM y con el SDK propio de Shisa (`shisa-soku`) para respuestas calibradas.
- No se menciona soporte explicito de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion de intenciones en atencion al cliente: el SDK permite llamar a `classify` con un ticket y un conjunto de intenciones (por ejemplo, refund o cancel) y obtener probabilidades calibradas, adecuado para enrutamiento automatico de tickets.
- Moderacion y filtrado de contenido: al ser un motor de decision con probabilidades crudas, puede usarse para clasificar texto o imagenes en categorias de riesgo con umbrales ajustables.
- Enrutamiento de solicitudes en pipelines de backend: la politica adaptativa permite decidir rapidamente en casos faciles y derivar los dificiles, reduciendo coste computacional.
- Procesamiento de documentos con imagen y texto: la torre de vision en BF16 permite extraer decisiones a partir de capturas o formularios combinados con texto.
- Sistemas de soporte en japones e ingles: el soporte nativo de ambos idiomas lo hace apto para mercados japoneses con interfaz bilingue.
- Despliegue en infraestructura con VRAM limitada: la reduccion de 51,6 GB a 27,2 GB permite servir el modelo en una unica GPU de gama profesional (el autor lo probo en una RTX PRO 6000) con vLLM.
- Evaluacion y benchmarking de decisiones: los items de JevBench y el contrato de lectura permiten usarlo como referencia reproducible en experimentos de clasificacion.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre los 231 items publicos de JevBench, leidos a traves del Shisa DE SDK desde vLLM 0.30.0 en una RTX PRO 6000, con probabilidades crudas, comparando el original BF16 con la version FP8-dynamic:

| Metrica | Original (BF16) | FP8-dynamic |
|---|---:|---:|
| Lectura unica, easy / medium / hard | 48 / 72 / 85 | 48 / 72 / 84 |
| Politica adaptativa, easy / medium / hard | 48 / 72 / 91 | 48 / 72 / 93 |
| Misma respuesta que el original, lectura unica | — | 224 de 231 |
| Misma respuesta que el original, politica adaptativa | — | 221 de 231 |
| Cambio medio en la probabilidad top, lectura unica | — | 0,017 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 27,2 GB en FP8, por lo que se necesita al menos ~28-30 GB de VRAM para cargar los pesos completos, mas overhead de activaciones y cache KV.
- GPU recomendadas: el autor valido el modelo en una RTX PRO 6000; tambien son adecuadas A100 40GB/80GB, H100 y GPUs con 32 GB o mas.
- No cabe en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) en su configuracion completa; requeriria cuantizacion adicional o descarga parcial.
- Opciones de despliegue: vLLM (`vllm serve shisa-ai/soku-2.1-FP8-dynamic`), con soporte de `compressed-tensors`; el SDK `shisa-soku` se instala con `pip install shisa-soku` para respuestas calibradas. No se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| shisa-ai/soku-2.1-FP8-dynamic | 25,8 B | no disponible | apache-2.0 | safetensors (FP8) | 27,2 GB, cuantizado sin datos |
| shisa-ai/soku-2.1 (original) | 25,8 B | no disponible | apache-2.0 | safetensors (BF16) | 51,6 GB, referencia de calidad |
| Otros modelos de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible es frente al modelo base original, con la que comparte arquitectura, contrato de lectura y politica de inferencia, diferenciandose unicamente en la cuantizacion FP8 y el tamano resultante.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; al derivar de Gemma 4, hereda los sesgos del modelo base.
- Riesgo de alucinacion: el modelo esta orientado a clasificacion con probabilidades calibradas, pero la generacion de texto libre puede presentar alucinaciones como cualquier LLM.
- Limitaciones de contexto o idioma: solo soporta ingles y japones; la longitud de contexto no esta documentada.
- Restricciones de licencia: la licencia es apache-2.0, pero el enlace apunta a la licencia de Gemma 4, por lo que conviene revisar las condiciones de uso comercial de la licencia Gemma 4 antes de desplegar en produccion.
- La cuantizacion FP8 puede degradar ligeramente la precision en tareas fuera de las evaluadas (JevBench); la coincidencia con el original es del 96,9% en lectura unica (224/231), no del 100%.
- Requiere hardware con soporte FP8 y vLLM 0.30.0 o superior; no es compatible con backends que no soporten `compressed-tensors`.
- El modelo es de tipo "system-one", por lo que no esta disenado para razonamiento multi-paso extenso ni cadenas de pensamiento largas.

## Enlaces

- Hugging Face: https://huggingface.co/shisa-ai/soku-2.1-FP8-dynamic
- Modelo base: https://huggingface.co/shisa-ai/soku-2.1
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- llm-compressor: https://github.com/vllm-project/llm-compressor
- JevBench: https://github.com/fstandhartinger/jevbench
- Shisa DE SDK: https://github.com/shisa-ai/shisa-de
- Soku SDK: https://github.com/shisa-ai/soku

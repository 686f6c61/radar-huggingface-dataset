# RoseG/Qwen3.5-0.8B-Base

## Resumen

Qwen3.5-0.8B-Base es el modelo base (pre-entrenado, sin ajuste conversacional final) de la familia Qwen3.5, desarrollada por el Qwen Team de Alibaba. Se trata de un modelo causal de lenguaje con codificador de vision integrado mediante fusion temprana de tokens multimodales, lo que le permite procesar conjuntamente texto e imagenes (pipeline `image-text-to-text`). Con 873 millones de parametros y una longitud de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, esta pensado para fine-tuning, experimentos de aprendizaje en contexto y desarrollo de investigacion, no para interaccion directa.

La relevancia de este lanzamiento radica en su arquitectura hibrida: combina capas de Gated DeltaNet (atencion lineal) con capas de Gated Attention clasica en un patron de 6 bloques de 3 capas DeltaNet seguidas de 1 capa de atencion, lo que reduce el coste de inferencia en contextos largos. Ademas, el modelo declara soporte para 201 idiomas y dialectos, y entrena tokens de control como las etiquetas de inicio y fin de mensaje (`<|im_start|>`, `<|im_end|>`) para facilitar ajustes LoRA sin reentrenar embeddings, algo relevante dado su vocabulario de 248.320 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con Vision Encoder; hibrida Gated DeltaNet + Gated Attention |
| Parametros totales | 873.438.784 (~0,8B) |
| Parametros activos | no disponible (no se indica que sea MoE en los metadatos del modelo) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 201 idiomas y dialectos (segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura hibrida de 24 capas con dimension oculta de 1024. El layout se organiza en 6 bloques, cada uno con 3 subcapas de Gated DeltaNet seguidas de una capa de Gated Attention, cada una acompanada de su red feed-forward (dimension intermedia 3584). Las capas de Gated DeltaNet usan 16 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; las capas de Gated Attention usan 8 cabezas para Q y 2 para KV con dimension de cabeza 256 y RoPE de dimension 64. El modelo incorpora MTP (multi-token prediction) entrenado con multiples pasos, lo que habilita decodificacion especulativa.

El entrenamiento combina pre-entrenamiento y post-entrenamiento, con fusion temprana de tokens multimodales para lograr paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual, superando segun la model card a los modelos Qwen3-VL. Incluye escalado de reinforcement learning en entornos de millones de agentes y una infraestructura de entrenamiento asincrona para orquestacion de entornos a gran escala. No se detallan el numero exacto de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto y razonamiento en contexto largo (hasta 262.144 tokens nativos).
- Comprension multimodal de imagen y texto mediante fusion temprana de tokens.
- Generacion de codigo y resolucion de problemas matematicos (segun la model card, con paridad frente a Qwen3).
- Capacidades de agentes y razonamiento multi-paso, entrenado con RL en entornos multi-agente.
- Soporte multilingue amplio: 201 idiomas y dialectos.
- Tokens de control entrenados (`<|im_start|>`, `<|im_end|>`) para PEFT/LoRA eficiente con la plantilla de chat oficial.
- Prediccion multi-token (MTP) para decodificacion especulativa.
- No es un modelo de chat: al ser base, no esta ajustado para interaccion directa.

## Casos de uso

- Fine-tuning especifico de dominio: al ser un modelo base de 0,8B con licencia Apache 2.0, es adecuado para ajustar con LoRA sobre tareas concretas (clasificacion, extraccion de entidades, resumen) sin requerir GPUs de gran memoria.
- Experimentos de aprendizaje en contexto: su ventana de 262.144 tokens permite estudiar tecnicas de in-context learning con demostraciones extensas en investigacion academica.
- Procesamiento de documentos largos con imagen: la combinacion de contexto largo y vision permite analizar informes, facturas o articulos con figuras en un unico paso.
- Prototipado de pipelines multimodales: util como base para construir asistentes que interpreten capturas de pantalla o diagramas junto con texto, antes de escalar a modelos mayores.
- Investigacion en arquitecturas hibridas: la mezcla Gated DeltaNet y Gated Attention lo convierte en un banco de pruebas para estudiar eficiencia de atencion lineal frente a atencion clasica.
- Generacion de codigo en entornos con recursos limitados: su tamano reducido permite desplegarlo en GPUs de consumo para tareas de autocompletado o generacion de fragmentos de codigo.
- Evaluacion de cobertura linguistica: con 201 idiomas declarados, sirve para medir calidad en lenguas de bajos recursos antes de invertir en modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, aproximadamente 1,8 GB de pesos mas overhead de activaciones y KV cache; en cuantizacion de 8 bits, alrededor de 1 GB; en 4 bits, en torno a 0,5-0,6 GB (estimaciones basadas en el tamano del repo de 1,8 GB; no se proporcionan cifras oficiales).
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM es suficiente en cuantizacion; para FP16 completo se recomienda al menos 6-8 GB.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores, siempre que se gestione el KV cache para contextos muy largos.
- Opciones de despliegue: Hugging Face Transformers, vLLM y SGLang (segun la model card); no se mencionan llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles. La arquitectura hibrida con Gated DeltaNet y MTP esta disenada para reducir latencia y coste en contextos largos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Multimodal | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-Base | 0,8B | 262.144 (ext. 1.010.000) | Apache 2.0 | Si (fusion temprana) | Hugging Face |
| Qwen3-VL (familia) | no disponible | no disponible | no disponible | Si | Hugging Face |
| Qwen3 (familia) | no disponible | no disponible | no disponible | No | Hugging Face |

La model card indica que Qwen3.5 supera a los modelos Qwen3-VL en razonamiento, codigo, agentes y comprension visual, y alcanza paridad con Qwen3. No se dispone de datos detallados de parametros, contexto ni licencia de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no esta ajustado para conversacion ni para seguir instrucciones de forma fiable; su uso previsto es fine-tuning e investigacion.
- Riesgo de alucinacion inherente a modelos pre-entrenados de este tamano; no se han publicado evaluaciones de fidelidad.
- La cuantizacion no esta documentada oficialmente; las estimaciones de VRAM son aproximadas.
- El soporte de 201 idiomas se declara en la model card, pero no se aportan metricas por idioma.
- Licencia Apache 2.0 permite uso comercial, pero al ser modelo base el usuario asume la responsabilidad del ajuste y la evaluacion.
- No se detallan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor listado es RoseG (no el Qwen Team), por lo que conviene verificar la procedencia de los pesos antes de usarlos en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/RoseG/Qwen3.5-0.8B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen3.5-0.8B-Base/blob/main/LICENSE

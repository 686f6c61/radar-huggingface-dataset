# Thox-ai/ThoxMini-Phi4Mini

## Resumen

ThoxMini-Phi4Mini es un ajuste fino (fine-tuning) del modelo Phi-4-mini-instruct de Microsoft, desarrollado por Thox-ai (THOX.ai). Se trata de un modelo de 3.836 millones de parámetros (3,8B) orientado a generación de texto conversacional, obtenido mediante la fusión de un adaptador LoRA de rango 32 entrenado sobre el corpus de factualidad propietario "THOX Wave B" (dataset `Thox-ai/thox-factory-sft-v5`). El objetivo declarado es que el modelo responda preguntas sobre productos y empresa de THOX a partir de hechos canónicos, rechace lo que la compañía no ha publicado y se detenga en lugar de fabricar información.

El modelo se presenta como el "flagship" del ecosistema ThoxMini y como carga útil del host para ThoxKey / ThoxBeam, con despliegue previsto en entornos de borde (edge-ai) y ejecución local mediante Ollama. La arquitectura subyacente es la de Phi-4-mini-instruct (transformer denso), y el repositorio incluye pesos fusionados en bf16 junto con cuantizaciones GGUF Q4_K_M y Q8_0. La licencia es MIT y el acceso es público y sin restricciones (ungated).

Es relevante ahora por su enfoque "local-first": un modelo pequeño que cabe en hardware de consumo, con cuantización Q4_K_M de apenas 2,49 GB, y con un conjunto de evaluación propio (GATE49 y una "flagship probe" de 6 prompts) cuyos resultados se publican de forma explícita, incluyendo los fallos. El autor indica que el estado es "baseline establecido, no promocionado": el GATE49 alcanza 47/49 pero la flagship probe solo 3/6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Phi-4-mini-instruct) |
| Parametros totales | 3.836.021.760 (3,8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Phi-4-mini-instruct) |
| Tipos de cuantizacion | bf16 (pesos fusionados), GGUF Q4_K_M, GGUF Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards), GGUF, Modelfile para Ollama |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/Phi-4-mini-instruct`, un transformer denso de aproximadamente 3,8B parámetros. Sobre esa base, THOX entrenó un adaptador LoRA de rango 32 (r32) utilizando el corpus de factualidad "THOX Wave B" (dataset `Thox-ai/thox-factory-sft-v5`) y posteriormente fusionó el adaptador con los pesos base en sus propias instalaciones. El resultado es un build de pesos completos en bf16 que se conserva junto al repositorio de registro de construcción `Thox-ai/ThoxMini-Phi4Mini-Merged`.

El entrenamiento es de tipo SFT (supervised fine-tuning) orientado a factualidad y alineación con hechos canónicos de producto y empresa. No se mencionan en la información disponible detalles sobre número de tokens de entrenamiento, composición exacta del dataset, ni si hubo fases de RLHF o DPO. La model card indica que el modelo se despliega siempre con un system prompt de "device-facts" (hechos del dispositivo) para anclarlo, y nunca "en crudo" (bare). No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Respuesta a preguntas sobre productos y empresa de THOX a partir de hechos canónicos del corpus de entrenamiento.
- Rechazo explícito de preguntas sobre información no publicada por THOX (comportamiento de abstención entrenado).
- Detención controlada de la generación para evitar divagación y fabricación.
- Enrutamiento de herramientas (tool routing): la model card menciona que el modelo ganó la evaluación THOX en "task completion and tool routing", lo que sugiere soporte de function calling, aunque no se detalla el formato.
- Ejecución local y en borde (edge-ai) mediante Ollama y cuantizaciones GGUF.
- Capacidad multilingüe: limitada al inglés según el campo `language` de la model card.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Asistente de producto en local: el modelo responde preguntas sobre especificaciones y funciones de dispositivos THOX usando los hechos canónicos del corpus, adecuado porque su ajuste SFT está orientado precisamente a esa factualidad y a abstenerse cuando no hay dato.
- Atención al cliente en el borde: al ejecutarse con GGUF Q4_K_M (2,49 GB) puede desplegarse en dispositivos con recursos limitados, gestionando conversaciones multi-turno sin depender de la nube.
- Servicio mesh para ThoxKey: actúa como carga útil del host ThoxBeam, de modo que un único modelo flagship cubre el slot ThoxMini y el slot ThoxKey sin ejecutar el asistente en el dispositivo clave.
- Enrutamiento de herramientas en agentes: su buen resultado en tool routing lo hace apto para pipelines donde el modelo decide qué función invocar en flujos multi-paso.
- Prototipado rápido con Ollama: el repositorio incluye un Modelfile con la configuración desplegada, lo que permite levantar el modelo con `ollama run` para pruebas de integración.
- Filtro de abstención en bases de conocimiento: útil como capa que declina preguntas fuera del dominio publicado, reduciendo respuestas inventadas en asistentes internos.
- Evaluación comparativa de ajustes SFT: los informes GATE49 y flagship probe incluidos permiten reproducir y auditar el comportamiento del modelo frente a otros builds de la flota.

## Benchmarks y rendimiento

Los únicos datos publicados son las evaluaciones internas del autor, no benchmarks estándar de la industria:

| Evaluacion | Resultado | Notas |
|---|---|---|
| GATE49 (conjunto de desarrollo) | 47/49 | Iguala el mejor resultado de la flota |
| Flagship probe (6 prompts) | 3/6 | Requiere 6/6 para promocion |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB con GGUF Q4_K_M; unos 4,1 GB con GGUF Q8_0; alrededor de 7,7 GB con pesos bf16 (más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM para Q4_K_M; RTX 3060/4060 o superiores para cuantizaciones mayores; A100/H100 no son necesarias dado el tamaño, pero pueden usarse para servir en lote.
- Cabe en GPU de consumo: sí, con Q4_K_M en tarjetas de 6 GB o más; Q8_0 requiere unos 6-8 GB.
- Opciones de despliegue: Ollama (Modelfile incluido), llama.cpp (GGUF), transformers (safetensors), y potencialmente vLLM o TGI al ser compatible con text-generation-inference según los tags.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxMini-Phi4Mini | 3,8B | No disponible | MIT | Publico, ungated | Ajuste SFT de dominio THOX |
| microsoft/Phi-4-mini-instruct | ~3,8B | No disponible en esta ficha | MIT | Publico | Modelo base, proposito general |
| ThoxNano-135M (tier de THOX) | ~135M | No disponible | No disponible | No disponible | Modelo de rol en dispositivo, no sustituido por este build |

No se dispone de datos de rendimiento comparativo con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El estado declarado es "baseline establecido, no promocionado": la flagship probe solo supera 3 de 6 prompts, por lo que el autor no recomienda su promoción sin revisión.
- El modelo está entrenado y evaluado únicamente en inglés; no se garantiza calidad en otros idiomas.
- Riesgo de alucinación mitigado pero no eliminado: el ajuste busca abstenerse ante datos no publicados, pero persisten fallos documentados en la probe.
- Requiere el system prompt de hechos del dispositivo en despliegue; ejecutarlo "en crudo" puede degradar la factualidad.
- Sesgos conocidos: no se documentan en la información disponible.
- Licencia MIT: permite uso comercial, pero el modelo base Phi-4-mini-instruct de Microsoft conserva sus propios términos, que deben verificarse.
- La model card incluye notas editoriales del fundador y de la CAO sobre política interna y "digital humans"; no son especificaciones técnicas y deben tratarse como material de contexto del proyecto.
- No se documentan límites de contexto concretos en esta ficha; conviene consultar la configuración del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-Phi4Mini
- Repositorio de registro de construcción (merged): https://huggingface.co/Thox-ai/ThoxMini-Phi4Mini-Merged
- Dataset de entrenamiento: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct

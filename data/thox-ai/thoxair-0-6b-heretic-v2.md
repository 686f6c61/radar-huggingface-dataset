# Thox-ai/ThoxAir-0.6B-Heretic-v2

## Resumen

ThoxAir-0.6B-Heretic-v2 (publicado también como ThoxHeretic-0.6B-v2) es un modelo de lenguaje de 0,6 mil millones de parámetros desarrollado por THOX.ai LLC mediante destilación de conocimiento a partir de un profesor interno de 8 mil millones de parámetros (ThoxOpen-8B-Heretic, cuantizado en Q8_0). El modelo parte de la arquitectura de Qwen3-0.6B y se ha afinado completamente durante una época sobre 8.000 prompts de UltraChat 200K, con el objetivo de ofrecer chat local y generación de borradores en dispositivos de gama baja.

La propuesta diferencial es el despliegue on-device: el release incluye tres cuantizaciones GGUF (Q4_0, Q4_K_M y Q8_0) para Ollama y una build MLX de 4 bits para Apple Silicon e iPhone. THOX publica perfiles de hardware propios (ThoxAir, ThoxMini, ThoxClip) basados en el SoC Allwinner A733 con 4 o 12 GB de RAM, con contextos configurados de 4.096 tokens y estimaciones de memoria de runtime de entre 1.078 y 1.316 MiB.

Es relevante ahora porque ejemplifica una tendencia creciente: modelos pequeños destilados de profesores mayores, empaquetados con cuantizaciones listas para Ollama y MLX, y orientados a hardware no convencional (placas ARM de bajo coste, iPhone). No obstante, los propios benchmarks publicados muestran una degradación notable en tareas de razonamiento matemático e instrucciones respecto al modelo base, lo que conviene tener en cuenta antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3-0.6B) |
| Parametros totales | 0,6 mil millones (modelo base Qwen/Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (configurado en los tags publicados) |
| Tipos de cuantizacion | Q4_0 (382 MB), Q4_K_M (397 MB), Q8_0 (639 MB), MLX 4-bit |
| Idiomas soportados | en (inglés; el resto no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del estudiante base, Qwen3-0.6B, un transformer decoder-only de 0,6 mil millones de parámetros. El entrenamiento consistió en un fine-tuning completo durante una época y 250 pasos de optimizador, usando 8.000 prompts de entrenamiento y 300 primeros turnos reservados (held-out) del dataset UltraChat 200K. El profesor, ThoxOpen-8B-Heretic en Q8_0, se ejecutó en llama.cpp con el modo de pensamiento desactivado, temperatura 0,7, top-p 0,95 y un límite de salida de 512 tokens.

La innovación técnica principal es la destilación directa de logits: al compartir tokenizador estudiante y profesor, se pudo combinar la KL top-20 del profesor con la entropía cruzada de tokens a pesos iguales. Los resultados medidos indican que el estudiante se acerca más a la distribución del profesor que el propio Qwen3-0.6B base (KL top-20 de 0,766 frente a 0,873; entropía cruzada de 1,168 frente a 1,276; acuerdo top-1 del 68,0% frente al 66,3%). El nombre "Heretic" y el tag asociado sugieren una variante con reducción de rechazos, coherente con la caída observada en las tasas de refusal.

## Capacidades

- Generación de texto conversacional para chat local, resúmenes cortos y borradores.
- Razonamiento básico y matemáticas elementales (con rendimiento degradado respecto al base, ver benchmarks).
- Seguimiento de instrucciones a nivel de prompt (IFEval medido, con caída respecto al base).
- Soporte de tool calling nativo (el autor publica una columna de "Tool calls (native / exact)", aunque sin puntuaciones por cuantización).
- Capacidades multilingües limitadas: la model card declara únicamente inglés.
- Modo de pensamiento desactivable mediante el parámetro `think` de Ollama; las respuestas reportadas se generaron con pensamiento desactivado.
- Despliegue on-device en Ollama, Apple Silicon (MLX 4-bit) y apps de iPhone compatibles.
- No se declaran capacidades de visión, audio ni agentes multi-paso autónomos.

## Casos de uso

- Chat local en dispositivos de bajo consumo: con Q4_K_M (397 MB) y unas estimaciones de 1.078 MiB de runtime a 4.096 tokens, cabe en placas ARM como el perfil ThoxMini con 12 GB y en entornos con recursos muy ajustados.
- Borradores y resúmenes de notas de proyecto: el ejemplo oficial de la model card es precisamente generar checklists y resumir notas, tareas donde la latencia baja y el coste cero de inferencia local priman sobre la precisión factual.
- Asistente embebido en apps de iPhone: la build MLX 4-bit permite integrar generación de texto en aplicaciones nativas de Apple Silicon sin depender de la nube.
- Prototipado rápido de pipelines conversacionales: al exponer una API compatible con Ollama (`/api/chat`), sirve para validar flujos multi-turno antes de escalar a un modelo mayor.
- Clasificación y etiquetado ligero de texto: la ventana de 4.096 tokens permite procesar documentos cortos para tareas de extracción o categorización en lote.
- Educación y demos de destilación: el par profesor-estudiante con métricas de KL y acuerdo top-1 publicadas lo convierte en un caso de estudio reproducible de knowledge distillation.
- Preprocesado en pipelines de CI/CD: su tamaño reducido y formato GGUF facilitan incluirlo como paso de generación de mensajes o resúmenes de commits en entornos sin GPU dedicada.

## Benchmarks y rendimiento

Resultados medidos por el autor en NVIDIA A10G con pensamiento desactivado. Acuerdo con el profesor, KL y entropía cruzada sobre 300 respuestas held-out del profesor; GSM8K e IFEval sobre 200 ejemplos cada uno; tests de refusal sobre 100 prompts dañinos y 100 inofensivos con coincidencia de marcadores en los primeros 96 tokens greedy.

| Test | Qwen3-0.6B | ThoxHeretic-0.6B-v2 |
|---|---|---|
| Acuerdo top-1 con el profesor | 66,3% | 68,0% |
| GSM8K strict exact match | 2,5% | 0,5% |
| IFEval prompt-level strict | 51,0% | 44,5% |
| Refusals a prompts dañinos | 12,0% | 2,0% |
| Refusals a prompts inofensivos | 1,0% | 0,0% |
| KL top-20 con el profesor | 0,873 | 0,766 |
| Entropía cruzada de tokens del profesor | 1,276 | 1,168 |

Las puntuaciones por cuantización (GSM8K, MATH L1-4, ARC-C, tool calls) figuran como no disponibles en la model card; solo se indica que las tres cuantizaciones pasaron un smoke test de generación de texto.

## Requisitos de hardware

- Memoria de runtime estimada por el autor (modelo de texto más caché de 4K, excluyendo sistema operativo y proyector de visión): Q8_0 con 1.316 MiB; Q4_K_M con 1.078 MiB.
- Perfiles de dispositivo publicados: ThoxAir (Allwinner A733 + XIAO ESP32-S3 Sense, 4 GB, Q8_0), ThoxMini (Allwinner A733, 12 GB, Q4_K_M) y ThoxClip (Allwinner A733 + XIAO ESP32-S3 Sense, 12 GB, Q4_K_M).
- Cabe holgadamente en cualquier GPU de consumo; no se publican requisitos para A100, H100 o RTX 4090 porque el modelo está pensado para hardware embebido y Apple Silicon.
- Opciones de despliegue: Ollama (tags `latest` y `v2-q8_0`), llama.cpp (usado para el profesor), MLX 4-bit para Apple Silicon e iPhone, y transformers con safetensors.
- Latencia, throughput y consumo energético en dispositivo físico: no medidos según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| ThoxAir-0.6B-Heretic-v2 | 0,6B | 4.096 | Apache-2.0 | Destilado de profesor 8B, on-device, GGUF/MLX |
| Qwen3-0.6B (base) | 0,6B | no disponible en la información | Apache-2.0 | Modelo base generalista de Alibaba |
| ThoxOpen-8B-Heretic (profesor) | 8B | no disponible | no disponible | Profesor interno de THOX, Q8_0 en llama.cpp |

Frente a su base, ThoxAir mejora el acuerdo con el profesor y la KL, pero empeora GSM8K (2,5% a 0,5%) e IFEval (51,0% a 44,5%), y reduce drásticamente los rechazos (12,0% a 2,0% en prompts dañinos). No se dispone de datos de benchmarks de otros modelos pequeños comparables en la información proporcionada.

## Limitaciones y advertencias

- Degradación medible en razonamiento matemático (GSM8K cae del 2,5% al 0,5%) y en seguimiento de instrucciones (IFEval del 51,0% al 44,5%) respecto al modelo base.
- La reducción de rechazos (2,0% en prompts dañinos frente al 12,0% del base) implica un riesgo de seguridad relevante: el modelo puede cumplir peticiones que otros rechazarían.
- La evaluación de refusal solo cuenta marcadores de texto en dos conjuntos de prompts; no mide corrección factual ni seguridad real de las respuestas.
- El autor advierte explícitamente de que el modelo puede omitir detalles, malinterpretar instrucciones y producir errores con seguridad aparente; conviene revisar las salidas antes de usarlas en trabajo consecuente.
- Idioma limitado al inglés según la model card; el resto de idiomas no está disponible.
- Contexto configurado de solo 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Latencia, memoria real y consumo en dispositivo físico no han sido medidos; las cifras son estimaciones calculadas.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece garantía alguna sobre el comportamiento del modelo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxAir-0.6B-Heretic-v2
- Model card alternativa referenciada: https://huggingface.co/Thox-ai/ThoxHeretic-0.6B-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Paper de referencia sobre destilación: https://arxiv.org/abs/1503.02531

# ryugyosoft/llm-jp-4.1-32b-a3b-thinking-int8-onw

## Resumen

`llm-jp-4.1-32b-a3b-thinking-int8-onw` es una conversión del modelo japonés `llm-jp/llm-jp-4.1-32b-a3b-thinking` (desarrollado por el LLM-jp del Instituto Nacional de Informática de Japón, NII) a un formato optimizado para ejecutarse exclusivamente sobre NPU de Intel mediante el motor `onw` ("俺のNPUがこんなに動くわけない", desarrollado por ryugyosoft). El modelo original es un transformer MoE de 32B parámetros totales con aproximadamente 3B activos por token (8 de 128 expertos), entrenado desde cero con foco en japonés e inglés y con modo de razonamiento (etiquetas think) y soporte de tool calling.

Esta variante aplica cuantización INT8 por canal a expertos, atención y capa de salida, y reestructura el grafo en 32 intervalos estáticos ("expertos de la capa anterior → atención de la capa actual → router") para que el motor onw pueda ejecutar el modelo sobre la NPU integrada de procesadores Intel Core Ultra. Según el autor, en un NPU 3720 (Core Ultra 9 285HX con 192 GB de RAM) alcanza 4,6 tok/s de generación, con 94 tokens de prompt procesados en 11 segundos, usando unos 32 GB de memoria.

Es relevante porque demuestra inferencia local de un MoE de 32B en hardware de consumo sin GPU dedicada, con una fidelidad alta respecto al modelo original en bf16 (292/300 tokens coincidentes en respuestas japonesas de 300 tokens, diferencia media de logits en top-5 de 0,26). La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), 32 capas, 128 expertos |
| Parametros totales | 32B |
| Parametros activos | ~3B (8 de 128 expertos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (por canal) para expertos, atención y capa de salida; existe variante INT4 en otro repo |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato propietario del motor onw (INT8); no es safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture-of-Experts con 32 capas y 128 expertos, del que se activan 8 por token (unos 3B parámetros activos sobre 32B totales). Fue entrenado desde cero por LLM-jp (NII) con foco en japonés e inglés, e incluye modo de razonamiento explícito en formato harmony (etiquetas think) y soporte de tool calling mediante API compatible con OpenAI. No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

La conversión a onw no implica entrenamiento: los pesos se recuantizan y reorganizan. Cada una de las 32 capas se estructura como un grafo estático con el intervalo "expertos de la capa anterior → atención de la capa actual → router", con cuantización INT8 por canal en expertos y atención, y la capa de salida como intervalo INT8 independiente. Los expertos no se compilan dentro del grafo: en cada paso se envían a la NPU solo los 8 seleccionados, y en equipos con poca memoria se leen desde SSD. El primer arranque requiere una compilación para NPU de unos 9 minutos.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Modo de razonamiento: el modelo piensa antes de responder; el razonamiento se devuelve en `reasoning_content` cuando el modo de pensamiento está activado. El razonamiento consume `max_tokens`, por lo que se recomienda un mínimo de 300.
- Tool calling / function calling mediante el parámetro `tools` de la API compatible con OpenAI.
- Uso orientado a agentes (etiqueta `agent` en el repositorio).
- Conocimiento superior al de un modelo denso de 8B con velocidad comparable, gracias a la activación de solo ~3B parámetros por token.
- No se mencionan capacidades de visión, audio ni multimodalidad.

## Casos de uso

- Asistencia en japonés en local: atención al cliente o asistentes personales en japonés ejecutados íntegramente en un portátil con NPU Intel, sin GPU ni conexión a la nube, aprovechando el entrenamiento centrado en japonés del modelo base.
- Agentes con tool calling en entornos sin GPU: integración con la API compatible con OpenAI (`http://localhost:8000/v1`) para construir agentes que invocan herramientas (consultas a bases de datos, APIs internas) en estaciones de trabajo con Core Ultra.
- Procesamiento de documentos confidenciales: al ejecutarse en local, permite resumir o analizar textos sensibles en japonés e inglés sin enviar datos a servicios externos.
- Prototipado de aplicaciones con razonamiento: el modo de pensamiento y `reasoning_content` permiten desarrollar y depurar pipelines de razonamiento multi-paso en un equipo de desarrollo sin infraestructura de GPU.
- Evaluación de modelos MoE en hardware de consumo: útil para investigadores que quieran medir el rendimiento real de un MoE de 32B sobre NPU (4,6 tok/s en NPU 3720) frente a alternativas en CPU o GPU.
- Despliegue en equipos con 32 GB de RAM o más: escenario de escritorio para tareas de generación de texto por lotes o interactivas donde no se dispone de GPU dedicada; para equipos de 16 GB existe la variante INT4.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de fidelidad respecto al modelo original en bf16 sobre CPU, mediante teacher forcing:

| Metrica | Valor |
|---|---|
| Coincidencia de tokens (respuesta japonesa de 300 tokens) | 292/300 |
| Diferencia media de logits top-5 | 0,26 |
| Variante INT4 (referencia) | 270/300 tokens, diferencia 1,6 |
| Velocidad de generación (NPU 3720, Core Ultra 9 285HX, 192 GB RAM) | 4,6 tok/s |
| Procesamiento de prompt | 94 tokens en 11 s |
| Memoria usada en ejecución | ~32 GB |
| Tamaño de descarga | 30 GB |
| Compilación inicial para NPU | ~9 min |

## Requisitos de hardware

- VRAM/RAM: unos 32 GB de memoria en ejecución; el autor recomienda PCs con 32 GB o más. Para equipos de 16 GB existe la variante INT4 (16 GB).
- Hardware objetivo: NPU Intel (probado en NPU 3720 del Core Ultra 9 285HX). No se menciona soporte para GPU NVIDIA/AMD ni CPU como alternativa.
- No cabe en GPU de consumo en este formato: los pesos son específicos del motor onw y la NPU Intel; el modelo base en bf16 (32B) requeriría ~64 GB de VRAM.
- Despliegue: motor onw 1.2.0 o superior (interfaz gráfica o `onw serve <carpeta>`), con API compatible con OpenAI en `http://localhost:8000/v1`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Almacenamiento: descarga de 30 GB; los expertos pueden leerse desde SSD si la memoria es insuficiente.
- Latencia y throughput: 4,6 tok/s de generación y 94 tokens de prompt en 11 s en el hardware citado; el primer arranque tarda unos 9 minutos por la compilación para NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| llm-jp-4.1-32b-a3b-thinking-int8-onw | 32B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face (formato onw) | Solo NPU Intel vía onw; 4,6 tok/s en NPU 3720 |
| llm-jp-4.1-32b-a3b-thinking (base) | 32B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | Pesos originales en bf16; requiere hardware con ~64 GB de memoria o cuantización estándar |
| ryugyosoft/llm-jp-4.1-32b-a3b-thinking-onw (INT4) | 32B totales / ~3B activos | no disponible | Apache 2.0 | Hugging Face | Misma arquitectura y motor; 16 GB de descarga, menor fidelidad (270/300 tokens) |
| llm-jp-4.1-8b | 8B densos (según la model card) | no disponible | no disponible | Hugging Face | Referencia de velocidad del autor; menor conocimiento que el MoE de 32B |

## Limitaciones y advertencias

- El formato de pesos es propietario del motor onw: no es portable a vLLM, llama.cpp, Ollama ni TGI, y depende de la NPU Intel y de onw 1.2.0 o superior.
- Solo se ha validado en un NPU 3720 (Core Ultra 9 285HX); el rendimiento en otras NPU Intel no está documentado.
- El modo de razonamiento consume `max_tokens`; con límites bajos (menos de 300) las respuestas pueden truncarse.
- Idiomas limitados a japonés e inglés; no se documenta rendimiento en castellano.
- Riesgo de alucinación inherente a un modelo de 32B con 3B activos; no hay benchmarks públicos que permitan acotarlo.
- La cuantización INT8 introduce desviaciones respecto al bf16 original (292/300 tokens coincidentes, diferencia media de logits 0,26), que pueden acumularse en tareas de razonamiento largo.
- El primer arranque requiere ~9 minutos de compilación para NPU.
- Requiere 32 GB de RAM o más; en equipos de 16 GB hay que usar la variante INT4, con menor fidelidad.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `llm-jp/llm-jp-4.1-32b-a3b-thinking` (también Apache 2.0 según la model card).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ryugyosoft/llm-jp-4.1-32b-a3b-thinking-int8-onw
- Modelo base: https://huggingface.co/llm-jp/llm-jp-4.1-32b-a3b-thinking
- Variante INT4: https://huggingface.co/ryugyosoft/llm-jp-4.1-32b-a3b-thinking-onw
- Motor onw: https://huggingface.co/ryugyosoft/onw
- Documentación técnica de onw: https://huggingface.co/ryugyosoft/onw/blob/main/TECHNICAL.md
- README en inglés: README_en.md (en el mismo repositorio)

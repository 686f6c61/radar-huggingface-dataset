# Thox-ai/ThoxMini-Phi4Mini

## Resumen

ThoxMini-Phi4Mini (también publicado como ThoxPhi-3.8B) es un ajuste fino mediante LoRA (r32) y posterior fusión de pesos sobre el modelo base microsoft/Phi-4-mini-instruct, desarrollado por el colectivo Thox-ai. Su propósito es actuar como asistente de hechos de la marca THOX: responde preguntas sobre productos y empresa apoyándose en un corpus de referencia ("THOX Wave B factuality corpus") y se niega a responder cuando no hay dato publicado, con el objetivo declarado de evitar invenciones.

El modelo está pensado para despliegue local en dispositivos con recursos limitados (ThoxMini, ThoxClip y ThoxKey sobre placa Allwinner A733 con 12 GB de RAM), por lo que se distribuye en pesos fusionados bf16 (safetensors) y en cuantizaciones GGUF Q4_K_M y Q8_0 listas para llama.cpp y Ollama. Es relevante ahora porque muestra un patrón de ajuste muy especializado ("fact assistant") y porque el propio autor publica una evaluación honesta en la que el modelo rinde peor que su base en razonamiento matemático y científica, lo que resulta útil como caso práctico de compromiso entre especialización y degradación de capacidades generales.

El ajuste se entrenó sobre el dataset Thox-ai/thox-factory-sft-v5 y se amalgama con soporte para la ventana de 32.768 tokens del modelo base. La ficha actualiza la evaluación el 2026-12-29 sobre la versión publicada en Ollama.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Phi-3/Phi-4-mini, tag `phi3`, `custom_code`) |
| Parámetros totales | 3.8B (según el nombre del modelo; recuento sin verificar) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | GGUF Q4_K_M (2,49 GB) y Q8_0 (4,08 GB); pesos fusión en bf16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (2 shards, 4,90 GB + 2,77 GB), GGUF, integración Ollama |

## Arquitectura y entrenamiento

El modelo parte de microsoft/Phi-4-mini-instruct, un transformer denso de ~3.8B parámetros con ventana de 32.768 tokens. Sobre él se entrenó un adaptador LoRA de rango 32 (r32) usando el dataset Thox-ai/thox-factory-sft-v5, descrito por el autor como el "THOX Wave B factuality corpus", orientado a que el modelo aprenda hechos canónicos de la empresa y de sus productos. El adaptador se fusionó posteriormente con los pesos bf16 en el propio repositorio y se exportaron las cuantizaciones GGUF Q4_K_M y Q8_0.

No se documentan número de tokens de entrenamiento, composición detallada del dataset ni uso de etapas de RLHF, DPO o verificación por recompensa. El autor indica que la carga de fundamentación ("grounding prompt") es parte del uso previsto: sin ella, la especialización se atenúa y el modelo no se distingue de su base. No se mencionan innovaciones como atención lineal, decodificación especulativa ni ningún mecanismo de razonamiento explícito tipo "thinking mode"; el tag `merged` confirma que se trata de un modelo fusionado estándar.

## Capacidades

- Generación de texto conversacional en inglés, con tono de asistente de producto.
- Respuesta a preguntas factuales sobre productos y empresa THOX a partir de hechos canónicos, con rechazo explícito cuando no hay dato publicado.
- Reducción del "rambling" o divagación: mediana de tokens de respuesta de 77 en GSM8K y 98 en MATH, frente a 116 y 151 del modelo base.
- Formato de instrucción compatible con el chat template de Phi-4-mini y con `text-generation-inference` y `endpoints_compatible`.
- Soporte de tool calling / function calling: no funciona. En la evaluación estandarizada del autor (146 prompts retenidos) ni el modelo ni su base realizaron llamadas nativas a herramientas (0% exact match); responden en texto plano.
- Capacidades multilingües: solo inglés.
- Capacidades especiales: tags `on-device`, `edge-ai`, `local-first`; sin visión, audio, ni modo de razonamiento extendido.

## Casos de uso

- Asistente de producto en el propio dispositivo (ThoxMini/ThoxClip/ThoxKey): el modelo carga como Q4_K_M en 2,49 GB y cabe en 6,8 GB de RAM pico, por lo que puede atender consultas sobre especificaciones, compatibilidad e instrucciones de uso sin conexión a internet.
- Punto de información de marca en atención al cliente: al estar entrenado para contestar solo sobre hechos publicados y declinar lo desconocido, se reduce el riesgo de respuestas inventadas sobre soporte, plazos o precios, con la carga diaria de una derivación a un humano cuando el modelo rechaza.
- Integración en apps de escritorio mediante Ollama (`ollama run Thox-ai/thoxphi-3.8b`): permite añadir un asistente de hechos ejecutable en portátil sin GPU dedicada (medido en Apple M4 Pro).
- Filtro o capa de consultas sobre documentación interna: se puede usar como primer nivel de respuesta para FAQs ya consolidadas, devolviendo texto breve (mediana de 9 tokens en preguntas de un solo hecho tipo ARC) y derivando las consultas no cubiertas.
- Base para pruebas de evaluación de factuality en entornos de I+D: el propio repositorio incluye un gate de 49 preguntas y una sonda de 6 prompts documentada, útil como plantilla para medir el compromiso entre especialización y degradación de razónamiento sobre un modelo base Phi-4-mini.
- Prototipado en edge AI: el repositorio publica hashes SHA256 y archivos de 2,49 GB / 4,08 GB, lo que facilita reproducir ensayos de rendimiento y latencia en placas embebidas (Allwinner A733) antes de desplegar.
- Nota negativa de uso: no es adecuado para pipelines que necesiten tool calling, cálculo matemático fiable ni razonamiento multi-paso, ya que el propio autor recomienda usar el modelo base para esas tareas.

## Benchmarks y rendimiento

Evaluación estándar THOX, 150 ítems por conjunto, semilla por ítem, Ollama 0.40.26, sin modo de razonamiento y con prompt de sistema plano. Mediciones del 2026-12-29.

| Prueba | Base (Phi-4-mini-instruct) | ThoxPhi-3.8B |
|---|---|---|
| GSM8K accuracy | 74,7 % | 63,3 % |
| MATH L1-4 accuracy | 58,0 % | 38,0 % |
| ARC-Challenge accuracy | 82,0 % | 78,0 % |
| Tool calls: llamada nativa | 0,0 % | 0,0 % |
| Tool calls: exact match | 0,0 % | 0,0 % |
| Sin llamada cuando no hay herramienta | 100,0 % | 100,0 % |
| Mediana tokens respuesta GSM8K | 116 | 77 |
| Mediana tokens respuesta MATH | 151 | 98 |
| Mediana tokens respuesta ARC | 9 | 9 |

Otras métricas citadas de mediciones previas (no repetidas): gate THOX de 49 preguntas, 47/49 sobre conjunto de desarrollo; sonda de 6 prompts de flagship, 3/6 (no promovido).

| Cuantización | Archivo | GSM8K | MATH L1-4 | ARC-C | Tool calls |
|---|---|---|---|---|---|
| Q4_K_M | 2,49 GB | 63,3 % | 38,0 % | 78,0 % | 0 % / 0,0 % |
| Q8_0 | 4,08 GB | no disponible | no disponible | no disponible | no disponible |

El autor advierte que las cifras provienen de conjuntos pequeños (entre ±4 y ±7 puntos de error) medidos en un Apple M4 Pro, por lo que diferencias estrechas deben tratarse como empates.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 2,49 GB en Q4_K_M y 4,08 GB en Q8_0 en disco; pico de RAM medido de 6.815 MB con Q4_K_M y contexto de 32.768 tokens en Ollama.
- GPU recomendadas: no se documentan. El despliegue referenciado es en Apple Silicon (M4 Pro) y en placas ARM Allwinner A733 con 12 GB de RAM. Con pesos bf16 (aprox. 7,6 GB en safetensors) cabe en tarjetas consumer de 8 GB o superior, aunque el autor no lo haya medido.
- Cabe en consumer GPU: sí, en cualquier tarjeta con 8 GB o más para Q4_K_M/Q8_0; el pico real medido (6,8 GB) implica que una GPU de 8 GB cubre el contexto completo con Q4_K_M.
- Opciones de despliegue: Ollama (`Thox-ai/thoxphi-3.8b:latest`, probado en ollama 0.40.26), llama.cpp, transformers (`text-generation-inference`, `endpoints_compatible`).
- Latencia y throughput: no disponibles. No se han publicado métricas de tokens por segundo a partir de la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU/razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxMini-Phi4Mini (ThoxPhi-3.8B) | 3,8B | 32.768 | GSM8K 63,3 · MATH 38,0 · ARC 78,0 | MIT | HF, Ollama, GGUF Q4/Q8 |
| microsoft/Phi-4-mini-instruct | 3,8B | 32.768 | GSM8K 74,7 · MATH 58,0 · ARC 82,0 (medido por el autor) | MIT | HF, amplio ecosistema |
| Otros Phi-3/Phi-4-mini ajustados | 3,8B | 32.768 | no disponible | habitual MIT | variable; no verificado |
| Modelos 3-4B de propósito general (p. ej. Qwen/Llama Small) | ~3-4B | varios | no disponible | varias | no verificado en la información |

Nota: la comparativa frente al base es la única con datos verificados y homogéneos (mismo conjunto de preguntas y semillas); el resto de alternativas se indica como no disponible.

## Limitaciones y advertencias

- El propio autor reconoce que el modelo rinde por debajo de su base en GSM8K, MATH y ARC-Challenge; para razonamiento general o matemático recomienda utilizar microsoft/Phi-4-mini-instruct.
- Tool calling / function calling no funciona en la evaluación (0 % de llamadas nativas tanto en el ajuste como en el base); no debe desplegarse en agentes que dependan de herramientas.
- Especialización estrecha: cometidos sobre productos THOX dependen de la carga de "grounding prompt" y del corpus usado; fuera de ese dominio el valor añadido frente al base no está demostrado.
- Riesgo de alucinación residual: aunque el ajuste busca que decline lo desconocido, la evaluación está en conjuntos muy pequeños (±4 a ±7 puntos de error) y con pocas repeticiones.
- Multilingüe limitado: solo inglés; no se ha evaluado respuesta en castellano.
- Estado declarado "BASELINE ESTABLISHED — NOT PROMOTED": la sonda de 6 prompts apenas aprueba 3/6, por lo que no está promocionado como flagship oficial.
- Tamaño del repo 14,3 GB (combina safetensors, GGUF y archivos duplicados), lo que implica coste de almacenamiento importante para un modelo de 3,8B.
- Licencia MIT: permite uso comercial siempre que se mantenga el aviso de copyright y se cite la licencia, pero el autor no ofrece garantías sobre los datos de entrenamiento (THOX Wave B) ni se documenta su procedencia legal.
- No se han publicado resultados en benchmarks estándar públicos (MMLU, HumanEval, etc.) aparte de los tres conjuntos citados.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxMini-Phi4Mini
- Modelo base: https://huggingface.co/microsoft/Phi-4-mini-instruct
- Dataset de SFT: https://huggingface.co/datasets/Thox-ai/thox-factory-sft-v5
- Repositorio de pesos fusionados citado en la card: https://huggingface.co/Thox-ai/ThoxPhi-3.8B-Merged (mencionado como enlace parcial en la información disponible)
- Imágenes y SVG de evaluación referenciados en la card: https://huggingface.co/Thox-ai/ThoxPhi-3.8B/resolve/main/assets/thoxphi-3.8b-accuracy.svg y https://huggingface.co/Thox-ai/ThoxPhi-3.8B/resolve/main/assets/thoxphi-3.8b-tools.svg

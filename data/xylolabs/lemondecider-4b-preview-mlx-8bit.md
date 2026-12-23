# Xylolabs/LemonDecider-4B-preview-MLX-8bit

## Resumen

LemonDecider-4B-preview-MLX-8bit es una cuantización de 8 bits (afín, `group_size=64`) del modelo inclusionAI/LemonDecider-4B-preview, publicada por Xylolabs para ejecución sobre Apple Silicon mediante la librería MLX. A diferencia de un modelo generativo al uso, LemonDecider es un clasificador de decisiones: recibe un texto o un estado en JSON y devuelve, en una única pasada de avance, probabilidades calibradas sobre un conjunto de opciones, una probabilidad sí/no o una puntuación ordinal, sin generar texto de respuesta ni mantener un bucle conversacional.

El modelo base se construye sobre el backbone híbrido de Qwen3.5-4B (atención lineal combinada con capas de atención completa periódica) y añade una cabeza de decisión lineal sobre el estado oculto final, con capacidad para hasta 255 opciones por pregunta. La ventana de contexto es de 262 144 tokens por pregunta, con la plantilla incluida, y las solicitudes que superan ese límite lanzan un error en lugar de truncar silenciosamente.

Esta variante de 8 bits es relevante porque permite ejecutar un modelo de 4B en memoria unificada de 16 GB o más con pérdida mínima frente a BF16: según la model card, alcanza una concordancia top-1 del 100 % sobre 75 peticiones de decisión retenidas en inglés, chino y coreano, con una KL de decisión de 0,000076 y una correlación PCC de logits válidos de 0,999978. El repositorio ocupa 4,5 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone híbrido Qwen3.5-4B (atención lineal + atención completa periódica) con cabeza de decisión lineal sobre el estado oculto final |
| Parametros totales | 4B (según nombre y modelo base); recuento exacto no disponible |
| Parametros activos | No es MoE; no procede |
| Longitud de contexto | 262 144 tokens por pregunta (plantilla incluida) |
| Tipos de cuantizacion | MLX 8-bit afín (`group_size=64`); el autor publica también variantes 6-bit y 4-bit |
| Idiomas soportados | Evaluado en inglés, chino y coreano; lista oficial completa no disponible |
| Licencia | Apache 2.0 (pesos del backbone); protocolo de decisión MIT (`LICENSE.code`) |
| Formato de pesos | Safetensors (MLX), archivo `model.safetensors` de 4,47 GB (8,50 bpw efectivos) |

## Arquitectura y entrenamiento

La arquitectura parte del backbone de Qwen3.5-4B, un transformer híbrido que intercala capas de atención lineal con capas de atención completa no causal (SDPA). Sobre el estado oculto del último token no de relleno se aplica una cabeza de lectura lineal que proyecta a tantas salidas como opciones plantea la pregunta (entre 1 y 256 preguntas por solicitud; hasta 255 opciones por pregunta). El postprocesado de probabilidades se realiza en FP32, aunque los pesos se almacenan en BF16 en el modelo original.

No hay bucle generativo: cada pregunta se renderiza con el protocolo incluido y se responde de forma independiente, sin compartir estado entre preguntas salvo el propio `state` de entrada. El modelo no se ha entrenado con RLHF ni DPO en lo que respecta a este artefacto; la información disponible no detalla el dataset de entrenamiento ni el número de tokens utilizados. La model card indica que la cuantización se realizó a partir del checkpoint `7f64d78cc66e` del modelo base, que solo se admiten texto y JSON estructurado (sin imagen ni vídeo) y que el runtime MLX incluido (`lemondecider_mlx.py`) es autocontenido y no requiere PyTorch.

## Capacidades

- Clasificación de decisiones de tipo `choice`: devuelve probabilidades por opción, la opción seleccionada y una confianza en [0, 1], con 1–255 opciones por pregunta.
- Decisiones binarias de tipo `noul`: devuelve la probabilidad de respuesta afirmativa, con criterios opcionales para describir el significado de `false` y `true`.
- Puntuaciones ordinales de tipo `score`: recibe una lista ordenada de 2–255 descripciones y devuelve el nivel esperado (base cero, no necesariamente entero) junto con su distribución.
- Procesamiento de estado en texto libre, listas o JSON estructurado, sin truncado: si se supera el límite de contexto se lanza un error.
- Hasta 256 preguntas nombradas por solicitud, cada una viendo el estado completo.
- Multilingüe: evaluación en inglés, chino y coreano; no hay lista oficial de idiomas soportados.
- No genera texto libre, no mantiene conversación multi-turno y no soporta tool calling ni agentes.
- No procesa imágenes ni vídeo.
- Inferencia en una sola pasada por pregunta sobre Apple Silicon, con runtime MLX sin dependencias de PyTorch (requiere `mlx>=0.24`, `numpy`, `tokenizers`, `jinja2`).

## Casos de uso

- Enrutamiento de tickets de soporte: con el estado del ticket en JSON y preguntas de tipo `choice` sobre intención, categoría o departamento, el modelo devuelve la categoría más probable y su confianza, permitiendo umbrales de derivación automática.
- Triaje de urgencia: usando preguntas de tipo `score` con niveles ordinales (bajo, medio, alto), se obtiene una puntuación esperada y su distribución para priorizar colas de atención.
- Control de calidad de contenidos: preguntas binarias `noul` sobre si un texto contiene afirmaciones dañinas, datos personales o incumplimientos de política, con la probabilidad de respuesta afirmativa como señal.
- Extracción de señales estructuradas para pipelines de datos: en lugar de generar JSON, se consulta al modelo por atributos concretos con preguntas `choice` y `noul`, reduciendo errores de formato y latencia frente a un modelo generativo.
- Moderación de comentarios y reseñas: combinación de varias preguntas binarias y de elección sobre un mismo estado de texto para clasificarlo en etiquetas de riesgo.
- Análisis de documentos largos: gracias a los 262 144 tokens de contexto por pregunta, puede responder decisiones sobre contratos, informes o expedientes completos sin fragmentación.
- Evaluación de intención en formularios o encuestas: procesamiento de respuestas abiertas en JSON para clasificar el motivo del contacto y la urgencia declarada.
- Inferencia local en portátiles Apple Silicon: al ejecutarse con MLX sin PyTorch y existir variantes 4-bit y 6-bit, es adecuado para flujos de decisión en el dispositivo sin enviar datos a la nube.

## Benchmarks y rendimiento

Datos de la model card, medidos frente a PyTorch BF16 sobre 75 peticiones de decisión retenidas en inglés, chino y coreano más `example.json`:

| Cuantización | Tamaño | KL de decisión | Concordancia top-1 | PCC de logits válidos | Ejemplo |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 4,47 GB | 0,000076 | 100,00 % (75/75) | 0,999978 | 3/3 |
| MLX 6-bit | 3,42 GB | 0,000278 | 100,00 % (75/75) | 0,999905 | 3/3 |
| MLX 4-bit | 2,53 GB | 0,005883 | 100,00 % (75/75) | 0,997696 | 3/3 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria: el archivo de pesos de 8 bits ocupa 4,47 GB; la model card recomienda Apple Silicon con 16 GB o más de memoria unificada.
- Variantes alternativas del autor: 6-bit (3,42 GB) y 4-bit (2,53 GB) para equipos con menos memoria disponible.
- GPU: la model card está orientada a Apple Silicon; el paquete original del modelo base menciona opción `--device cuda:0`, pero no se aportan datos específicos de consumo en GPU NVIDIA.
- Opciones de despliegue: runtime MLX incluido (`lemondecider_mlx.py`) con `mlx>=0.24`; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles. El cálculo es de una sola pasada por pregunta, sin generación de tokens de texto.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| LemonDecider-4B-preview-MLX-8bit | 4,47 GB (4B) | 262 144 tokens | MLX safetensors 8-bit | Apache 2.0 (MIT protocolo) | Hugging Face |
| LemonDecider-4B-preview-MLX-6bit | 3,42 GB (4B) | 262 144 tokens | MLX safetensors 6-bit | Apache 2.0 | Hugging Face |
| LemonDecider-4B-preview-MLX-4bit | 2,53 GB (4B) | 262 144 tokens | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| inclusionAI/LemonDecider-4B-preview | 4B | 262 144 tokens | PyTorch BF16 | Apache 2.0 | Hugging Face |

No se dispone de datos sobre modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre, no admite bucle conversacional ni tool calling, y no está pensado para tareas de redacción o razonamiento abierto.
- Sin soporte multimodal: solo texto y JSON estructurado; no procesa imágenes ni vídeo.
- Restricción dura de contexto: las solicitudes que superan 262 144 tokens lanzan un error en lugar de truncar, lo que puede romper pipelines que envíen entradas muy largas.
- Requiere usar el runtime y el protocolo incluidos: la model card advierte de no añadir plantilla de chat ni dividir probabilidades por temperatura, lo que implica acoplamiento al formato de solicitud.
- Evaluación limitada: las métricas publicadas corresponden a 75 peticiones en tres idiomas, por lo que su generalización a otros dominios e idiomas no está verificada.
- Distribución específica de Apple Silicon: la librería MLX limita el uso a hardware Apple; otras plataformas requerirían el modelo base en PyTorch.
- Riesgos de alucinación y sesgos: no se publican análisis de sesgo ni tasas de error fuera del conjunto de evaluación descrito.
- Licencia: Apache 2.0 permite uso comercial, pero el protocolo de decisión tiene licencia MIT separada y el modelo base incluye un archivo `NOTICE` que conviene revisar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/LemonDecider-4B-preview
- Variante 6-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-6bit
- Variante 4-bit: https://huggingface.co/Xylolabs/LemonDecider-4B-preview-MLX-4bit
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/lemondecider-4b-preview-mlx-8bit/
- Librería MLX: https://github.com/ml-explore/mlx
- Repositorio relacionado de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

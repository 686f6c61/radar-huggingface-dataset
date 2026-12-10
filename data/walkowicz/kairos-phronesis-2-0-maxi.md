# Walkowicz/kairos-phronesis-2.0-maxi

## Resumen

Kairos Phronesis 2.0 Maxi es un ajuste fino (finetune) del modelo base IFM/K2-Horizon-7B, publicado por el autor Walkowicz bajo licencia Apache-2.0. Se presenta como un motor de decisión multimodal y bilingüe (inglés y portugués de Brasil) calibrado, orientado a tareas donde el modelo debe elegir entre opciones, abstenerse activamente cuando no tiene información suficiente y mantener una calibración de confianza fiable. El modelo declara 9.000 millones de parámetros (8.999.178.240 según los pesos en safetensors) y una ventana de contexto de 512K tokens, heredada del modelo base.

La propuesta diferencial no es tanto el rendimiento en generación de texto general como el entrenamiento específico para toma de decisiones: el autor indica un pipeline de SFT con alineación de cadena de pensamiento a logits (CoT-to-logit), seguido de una etapa de GRPO con RLVR (refuerzo con recompensa verificable) y un proceso de calibración. Incorpora además proyectores multimodales: audio mediante Whisper-large-v3-turbo (licencia MIT) y visión mediante SigLIP2-SO400M (licencia Apache-2.0).

El modelo se distribuye principalmente en formato GGUF para su uso con llama.cpp y Ollama, con cuantizaciones generadas mediante imatrix sobre GPU. Su relevancia actual radica en el nicho de sistemas de decisión con abstención activa y calibración medible, un área poco cubierta por los modelos generalistas, y en su soporte bilingüe EN/PT-BR con entrenamiento declarado sin filtración entre idiomas (zero-leakage).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (finetune de IFM/K2-Horizon-7B); proyectores multimodales SigLIP2-SO400M (vision) y Whisper-large-v3-turbo (audio) |
| Parametros totales | 8.999.178.240 (9,00B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 512K tokens |
| Tipos de cuantizacion | GGUF (cuantizaciones generadas con GPU-imatrix); niveles concretos no disponibles |
| Idiomas soportados | Ingles (en) y portugues de Brasil (pt / pt-br) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 59,2 GB); safetensors referenciados en los metadatos de parametros |

## Arquitectura y entrenamiento

El modelo parte de IFM/K2-Horizon-7B, un transformer de 9,00B parámetros con contexto de 512K tokens. Sobre esa base, el autor aplica un ajuste fino orientado a decisión con tres componentes declarados: una etapa de SFT con alineación de cadena de pensamiento a logits (CoT-to-logit), que usa la etiqueta interna `think_fast` para estructurar el razonamiento antes de emitir la decisión; una etapa de GRPO con RLVR (Stage 3B), es decir, aprendizaje por refuerzo con recompensas verificables; y un proceso de calibración posterior orientado a que la confianza declarada por el modelo se corresponda con su acierto real (medido con ECE).

El entrenamiento bilingüe se declara como 50,0% inglés y 50,0% portugués de Brasil con "zero-leakage", lo que sugiere una separación controlada de los datos por idioma. La multimodalidad no se entrena de cero: se añaden proyectores sobre el modelo de lenguaje, usando Whisper-large-v3-turbo para audio y SigLIP2-SO400M para visión, ambos con licencias permisivas (MIT y Apache-2.0). No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación de texto conversacional en inglés y portugués de Brasil.
- Toma de decisiones estructurada: selección entre opciones, clasificación y emisión de un índice de decisión.
- Abstención activa (active abstention): el modelo puede declinar responder cuando la evidencia es insuficiente, en lugar de forzar una respuesta.
- Calibración de confianza: salidas con probabilidad declarada alineada con la precisión observada (ECE reportado de 0,0663).
- Razonamiento de cadena de pensamiento mediante etiquetas think, con alineación CoT-to-logit.
- Capacidades multimodales: entrada de audio (vía Whisper-large-v3-turbo) y de imagen (vía SigLIP2-SO400M).
- Soporte de tool calling y function calling: los tags incluyen `endpoints_compatible`, lo que indica compatibilidad con endpoints de inferencia, aunque no se detalla el esquema exacto de herramientas.
- Uso en agentes y razonamiento multi-paso: el entrenamiento con RLVR y la estructura de decisión apuntan a flujos de varios pasos, si bien no se documentan protocolos de agente específicos.
- Capacidad de contexto largo: 512K tokens heredados del modelo base.

## Casos de uso

- Sistemas de triaje y enrutado de tickets: el modelo puede clasificar una consulta entrante entre categorías predefinidas y, gracias a la abstención activa, derivar a revisión humana los casos ambiguos en lugar de asignar una categoría errónea.
- Moderación de contenido con umbral de confianza: la calibración permite fijar un umbral operativo (por ejemplo, confianza superior a 0,8) y escalar el resto, reduciendo falsos positivos en producción.
- Asistencia a la decisión clínica o financiera de bajo riesgo: en escenarios donde el coste de una respuesta incorrecta es alto, la capacidad de abstenerse y declarar incertidumbre es más valiosa que una respuesta forzada.
- Atención al cliente bilingüe EN/PT-BR: el entrenamiento equilibrado en ambos idiomas permite desplegar un único modelo para mercados de habla inglesa y brasileña sin duplicar infraestructura.
- Procesamiento de reuniones y llamadas: con el proyector de audio Whisper-large-v3-turbo, el modelo puede transcribir y resumir entradas de voz, útil en actas automáticas o análisis de soporte telefónico.
- Análisis de documentos con imagen: con SigLIP2-SO400M, puede procesar capturas, formularios escaneados o gráficos junto con texto para extraer decisiones o clasificaciones.
- Evaluación automática de respuestas: dado su índice de decisión calibrado, sirve como juez o evaluador en pipelines de RLHF/RLVR donde se necesita una puntuación con incertidumbre asociada.
- Despliegue en local con Ollama o llama.cpp: al distribuirse en GGUF, encaja en estaciones de trabajo sin GPU de datacenter para prototipado y pruebas de decisión.

## Benchmarks y rendimiento

Los datos provienen exclusivamente de la model card del autor; no se han verificado de forma independiente.

| Benchmark | Resultado |
|---|---|
| 14-Task DI Public Probe | 73,27 (base: 44,46) |
| 5-Task DI Public Probe | 68,47 |
| Unseen DI Public Probe | 68,00 |
| Hanno DecisionBench (23.900 casos) | 77,06% |
| Hanno DecisionBench, macro 43 tareas | 71,86% (ECE 0,0663) |
| Gauntlet 2.0 (80 casos) | 88,75% (71/80) |
| Gauntlet 2.0, esquema | 97,50% |
| Gauntlet 2.0, twins | 6/7 |

No se han publicado resultados en benchmarks estándar de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: para un modelo de 9,00B en GGUF, una cuantización Q4_K_M ronda los 5,5-6 GB; Q5_K_M en torno a 6,5-7 GB; Q8_0 aproximadamente 9,5-10 GB; FP16 en torno a 18 GB.
- GPU recomendadas: para FP16, una A100 40 GB o H100; para cuantizaciones Q4/Q5, una RTX 4090 (24 GB) o RTX 3090 (24 GB) sobran; también cabe en GPUs de 8-12 GB con cuantizaciones agresivas (Q3/Q4).
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090 con cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp, Ollama (el autor incluye el tag `ollama`), y endpoints compatibles (tag `endpoints_compatible`). No se documenta soporte explícito de vLLM o TGI en la información disponible.
- Latencia y throughput: no disponibles. El contexto de 512K implica un coste elevado de memoria KV en secuencias largas, por lo que conviene limitar la ventana efectiva en producción salvo que se use atención optimizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Kairos Phronesis 2.0 Maxi | 9,00B | 512K | Decisión calibrada + abstención, multimodal | Apache-2.0 | GGUF |
| IFM/K2-Horizon-7B (base) | 9,00B | 512K | Modelo generalista base | no disponible | no disponible |
| Modelos generalistas de 7-9B (p. ej. Llama 3.1 8B, Qwen2.5 7B) | 7-9B | 128K-32K según modelo | Generación general | licencias variables | safetensors, GGUF |

La comparación directa con modelos generalistas no es del todo justa: Kairos Phronesis está especializado en decisión y calibración, mientras que los generalistas rinden mejor en benchmarks de conocimiento y código. No se dispone de comparaciones publicadas con otros modelos de decisión en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con datos bilingües EN/PT-BR, puede presentar sesgos culturales de esos mercados.
- Riesgo de alucinación: aunque el modelo incorpora abstención activa, no está garantizado que se abstenga en todos los casos de incertidumbre; la calibración reportada (ECE 0,0663) es una media y puede degradarse fuera de distribución.
- Limitaciones de contexto o idioma: solo se declaran inglés y portugués de Brasil; no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los proyectores multimodales tienen sus propias licencias (Whisper MIT, SigLIP2 Apache-2.0), que deben respetarse por separado.
- Caveat de producción: los benchmarks provienen del autor y no han sido verificados de forma independiente; conviene reproducirlos en el dominio propio antes de desplegar.
- Contexto de 512K: útil en teoría, pero el coste de memoria KV y la degradación de atención en ventanas muy largas hacen recomendable validar el comportamiento real con secuencias extensas.
- Repo de 59,2 GB: el tamaño del repositorio sugiere múltiples cuantizaciones; conviene descargar solo el archivo GGUF necesario.
- Fecha de creación del repo (2026-12-07): inusualmente futura respecto a la fecha actual; verificar la procedencia y el estado del modelo antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Walkowicz/kairos-phronesis-2.0-maxi
- Modelo base: https://huggingface.co/IFM/K2-Horizon-7B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Whisper-large-v3-turbo: https://huggingface.co/openai/whisper-large-v3-turbo
- SigLIP2-SO400M: https://huggingface.co/google/siglip2-so400m-patch14-384

No se han encontrado en la información proporcionada papers, blogs del autor ni demos adicionales.

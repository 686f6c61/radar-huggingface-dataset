# Rahspide/MNN-Pocket-0.3B-RU

## Resumen

MNN-Pocket-0.3B-RU es un modelo de lenguaje causal de 303 millones de parámetros desarrollado por Rahspide, un ajuste por preentrenamiento continuado (continued pretraining) sobre el modelo base taobao-mnn/MNN-Pocket-0.3B-Base, que emplea la arquitectura Qwen3. Su objetivo es dotar de competencia en ruso a un modelo de bolsillo manteniendo un inglés y un chino legibles, con un presupuesto de tamaño y latencia dictado por el caso de uso principal: la predicción de texto en teclados móviles y sistemas de autocompletado en dispositivo.

El modelo no está entrenado para seguir instrucciones ni para mantener diálogos: es un LM causal puro entrenado sobre texto sin procesar, de modo que continúa un prefijo mecanografiado en lugar de responder a él. Para tareas conversacionales el autor publica un checkpoint hermano, Rahspide/MNN-Pocket-0.3B-RU-Chat, afinado sobre este mismo modelo. Con 40.960 posiciones de contexto, 1.200 millones de tokens de entrenamiento (0,9 B en ruso, 0,204 B en inglés y 0,096 B en chino) y compilaciones cuantizadas de entre 167 y 309 MB, está pensado para ejecutarse en CPU y en hardware de borde.

La relevancia actual del modelo reside en su enfoque de eficiencia extrema: demuestra que un transformer de 0,3 B puede alcanzar una perplejidad en ruso de 5,05 sobre texto retenido, con una mejora del 31 % en bits por carácter respecto al base, a un coste de inferencia de decenas de tokens por segundo en CPU x86 sin GPU. Es un caso de estudio útil para quienes trabajan en modelos on-device, teclados predictivos y despliegue en entornos con recursos restringidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Qwen3, GQA, 28 capas |
| Parámetros totales | 302.830.976 (58,7 M de embeddings + 244,1 M restantes); el archivo base declara 361,5 M por duplicar `lm_head` |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 posiciones |
| Tipos de cuantización | GGUF Q8_0 y Q4_K_M; MNN INT4 (W4A16, bloque 64); pesos en bfloat16 |
| Idiomas soportados | Ruso, inglés, chino |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MNN |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen3 en configuración compacta: 28 capas, dimensión oculta de 896, 14 cabezas de atención con GQA y solo 2 cabezas KV (head_dim de 64), FFN intermedio de 2560 con activación SiLU y embeddings de entrada/salida atados. El tokenizador es un BPE a nivel de byte de 65.536 tokens, con `<|endoftext|>` en el índice 65510. Los pesos se almacenan en bfloat16, y la compilación para el runtime MNN usa INT4 con cuantización de pesos W4A16 en bloques de 64.

El entrenamiento consistió en un ajuste completo (full fine-tune, sin LoRA) durante una época sobre 1.200 millones de tokens de texto sin procesar: 0,9 B en ruso, 0,204 B en inglés y 0,096 B en chino, provenientes de los datasets HuggingFaceFW/fineweb-2 y HuggingFaceFW/fineweb. No se aplicó RLHF ni DPO, al tratarse de un LM causal de continuación de texto. El autor documenta que la mezcla de replay en inglés (25 %) resultó insuficiente para un modelo de 0,30 B con un tokenizador poco eficiente en ruso, lo que provocó una regresión del 21–24 % en inglés y chino frente al objetivo de ≤10 %.

## Capacidades

- Generación de texto por continuación de prefijo: completa frases y párrafos a partir de un contexto mecanografiado, sin comportamiento de asistente.
- Predicción de siguiente token optimizada para ruso, con top-1 del 61,0 % y top-5 del 80,6 % sobre texto retenido.
- Autocompletado y sugerencias de teclado en dispositivo, caso de uso que definió el presupuesto de tamaño y latencia.
- Manejo de contexto largo de hasta 40.960 posiciones, útil para completar documentos o código extenso.
- Multilingüe limitado a ruso, inglés y chino, con competencia decreciente en ese orden.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para razonamiento multi-paso ni para comportamiento de agente.
- No dispone de modo thinking, visión ni audio.
- No sigue instrucciones: para diálogo debe usarse el checkpoint hermano RU-Chat.

## Casos de uso

- Teclados predictivos móviles: el modelo continúa el prefijo que el usuario está escribiendo y sugiere las siguientes palabras; sus 303 M de parámetros y las compilaciones INT4 de 167 MB permiten ejecutarlo en el propio dispositivo sin conexión.
- Autocompletado en editores de texto en ruso: con 40.960 posiciones de contexto puede mantener el hilo de un documento largo y proponer continuaciones coherentes a nivel de párrafo.
- Completado de código y texto técnico en inglés: aunque el inglés ha regresado respecto al base, sigue siendo legible y sirve para sugerencias de bajo riesgo en entornos de desarrollo.
- Sistemas de dictado y transcripción asistida: combinado con un motor ASR, el modelo puede corregir y completar frases transcritas en ruso antes de insertarlas en el documento.
- Procesamiento por lotes en servidores sin GPU: con 47 tok/s en un servidor de 4 vCPU, es viable para tareas de expansión de texto, generación de variantes y aumentación de datos en pipelines de bajo coste.
- Investigación en modelos on-device: sirve como referencia reproducible para estudiar el equilibrio entre tamaño, cuantización y calidad multilingüe en arquitecturas Qwen3 pequeñas.
- Filtrado y normalización de texto ruso: puede usarse para puntuar la fluidez de candidatos generados por otros sistemas, aprovechando su perplejidad baja en ruso.

## Benchmarks y rendimiento

Evaluación sobre 100.000 tokens retenidos por idioma, con ajustes idénticos para el base y para v1:

| Idioma | Perplejidad base → v1 | Bits/carácter base → v1 | Top-1 base → v1 | Top-5 base → v1 |
|---|---|---|---|---|
| Ruso | 10,42 → 5,05 | 1,625 → 1,123 (−31 %) | 46,2 % → 61,0 % | 69,3 % → 80,6 % |
| Inglés | 21,85 → 41,16 | 1,016 → 1,225 (+21 %) | 39,9 % → 35,5 % | 64,1 % → 58,7 % |
| Chino | 23,95 → 51,86 | 3,274 → 4,071 (+24 %) | 41,9 % → 37,7 % | 62,0 % → 55,6 % |

Una reevaluación independiente de los pesos publicados (CPU, fp32, 20.000 tokens por idioma) reproduce el mismo orden: ruso 1,022 frente a 1,519 del base; inglés 1,337 frente a 1,124; chino 4,054 frente a 3,393. Sobre un corpus fijo de 200.000 caracteres en ruso, el modelo registra 0,557 bits por byte frente a 0,878 del base.

Rendimiento de inferencia declarado: 88 tok/s con Q4_K_M en CPU x86 de 16 hilos y 47 tok/s en un servidor de 4 vCPU.

## Requisitos de hardware

- VRAM estimada: no aplica en el caso principal, ya que el modelo está pensado para CPU; en GPU, los pesos en bfloat16 ocupan aproximadamente 0,6 GB y las versiones cuantizadas entre 167 MB (INT4) y 309 MB (Q4_K_M).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 en adelante) puede alojarlo con holgura; también A100 y H100 para despliegues por lotes, aunque están sobredimensionadas para este tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM libre, incluidas las integradas.
- Opciones de despliegue: transformers, llama.cpp (GGUF Q8_0 y Q4_K_M), runtime MNN (INT4) y text-generation-inference; el modelo es compatible con endpoints.
- Latencia y throughput: 88 tok/s en CPU x86 de 16 hilos con Q4_K_M; 47 tok/s en servidor de 4 vCPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| MNN-Pocket-0.3B-RU | 303 M | 40.960 | ru, en, zh | Apache 2.0 | Continuación de texto en ruso on-device |
| taobao-mnn/MNN-Pocket-0.3B-Base | 361,5 M (declarados) | 40.960 | en, zh | Apache 2.0 | Base multilingüe sin especialización en ruso |
| Rahspide/MNN-Pocket-0.3B-RU-Chat | 303 M | 40.960 | ru, en, zh | Apache 2.0 | Instrucciones y diálogo sobre este mismo modelo |

No se dispone de datos de benchmarks de modelos de terceros comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de instrucciones: continúa el texto de entrada en lugar de responder, por lo que usarlo como asistente produce resultados incoherentes.
- Regresión significativa en inglés y chino: la perplejidad en inglés sube de 21,85 a 41,16 y en chino de 23,95 a 51,86, con pérdidas de 21–24 % en bits por carácter.
- Sesgos desconocidos: no se documenta ninguna evaluación de sesgos, toxicidad o alineación.
- Riesgo de alucinación: al ser un modelo de continuación, puede generar texto plausible pero falso, especialmente fuera del dominio ruso.
- Cobertura lingüística limitada a ruso, inglés y chino; otros idiomas no están soportados.
- El estado del repositorio se etiqueta como work-in-progress y la versión v1.2 solo actualiza la publicación (campos RoPE, carpeta MNN INT4, Q4_1 en gguf y mediciones), no los pesos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El tamaño reducido limita el razonamiento complejo, el conocimiento factual y las tareas de múltiples pasos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU
- Modelo base: https://huggingface.co/taobao-mnn/MNN-Pocket-0.3B-Base
- Checkpoint conversacional: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU-Chat
- Carpeta de revisión y métricas: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU/tree/main/review
- Métricas del base: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU/blob/main/review/metrics_base.json
- Métricas finales: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU/blob/main/review/metrics_final.json
- Evaluación del base: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU/blob/main/review/eval_base.json
- Evaluación del modelo v1: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU/blob/main/review/eval_model_v1.json
- Bits por byte en ruso: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU/blob/main/review/bytes_v1.json
- Corpus de validación en ruso: https://huggingface.co/Rahspide/MNN-Pocket-0.3B-RU/blob/main/review/val_ru_200k.txt
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset FineWeb: https://huggingface.co/datasets/HuggingFaceFW/fineweb
- Paper de referencia (arXiv): https://arxiv.org/abs/2611.12311

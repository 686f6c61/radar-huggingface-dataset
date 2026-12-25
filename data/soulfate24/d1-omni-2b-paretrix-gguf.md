# Soulfate24/d1-Omni-2B-Paretrix-GGUF

## Resumen

d1-Omni-2B-Paretrix-GGUF es una redistribución cuantizada en formato GGUF del modelo multimodal LiquidAI/d1-Omni-2B, publicada por el usuario Soulfate24 dentro de su suite de cuantización experimental Paretrix. El modelo base es un modelo de decisión y clasificación de tipo "system-one" orientado a edge computing, capaz de procesar entradas de audio y texto (pipeline audio-text-to-text) con proyector multimodal de visión y audio integrado.

El valor de esta publicación no reside en el modelo en sí, sino en las 13 variantes GGUF ofrecidas, cada una planificada mediante un procedimiento de cuantización híbrida sensible a activaciones (imatrix) que mueve cada clase de tensor de forma individual para encontrar el punto de la frontera de Pareto entre tamaño y fidelidad respecto al BF16 de referencia. Las variantes van desde 1590 MiB (Fidelity-48pc, 48 % del tamaño original) hasta 640 MiB (IQ2_M-imx), con métricas de fidelidad publicadas medidas sobre conjuntos propietarios de decisiones tipadas y OCR.

Con 1.728.801.600 parámetros en el repositorio y una ventana de contexto declarada de 128 000 tokens, el modelo está pensado para cargas de decisión estructurada en dispositivos con recursos limitados, no para generación creativa de texto libre. La licencia es lfm1.0 (etiquetada como "other" en el Hub), lo que introduce restricciones comerciales que conviene revisar antes de cualquier despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal híbrida con proyector omni (visión + audio) sobre columna vertebral de tipo liquid/LFM3; decodificador de decisiones "system-one" (detalles internos no disponibles) |
| Parametros totales | 1.728.801.600 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 128.000 tokens (según la model card del cuantizador) |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx, IQ2_M-imx (stock) y variantes Paretrix híbridas: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc; BF16 de referencia (3306 MiB) |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (licencia "other" en el Hub) |
| Formato de pesos | GGUF (consumible por llama.cpp); el repositorio declara también transformers y custom_code |

## Arquitectura y entrenamiento

La model card del cuantizador no describe la arquitectura interna del modelo base LiquidAI/d1-Omni-2B: solo etiqueta el modelo como "liquid", "lfm3", "edge", "decision", "system-one" y "multimodal", y declara un proyector omni que cubre visión y audio. El pipeline del Hub es audio-text-to-text, lo que confirma que acepta audio como entrada y produce salida textual, con capacidades adicionales de visión según las etiquetas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la existencia de fases de RLHF o DPO.

El proceso de cuantización sí está documentado con detalle. Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), mueve cada clase de tensor de forma aislada a cada tipo disponible y mide la respuesta frente a los logits del BF16. A partir de esas medidas resuelve un problema exacto de mochila (knapsack) que fija la composición de cada peldaño de la escalera de tamaños, y comprueba mediante un duelo contra el campeón vigente si el plan lo reemplaza. El repositorio incluye la build b13415 de llama.cpp (merged con los PR #31802 y #34380) con tablas de temperatura y calibración de respuestas y límite de píxeles del proyector. La atención requiere leer todo el prompt en un único lote: los parámetros `-b` y `-ub` de llama.cpp deben ser al menos iguales al número de tokens del prompt.

## Capacidades

- Decisión estructurada y clasificación: el modelo está diseñado para emitir decisiones tipadas ("typed-decisions") y juicios binarios o por opciones, con calibración de probabilidades.
- Extracción de información: las etiquetas incluyen "extraction", y la suite de evaluación cubre tareas de clasificación y extracción sobre filas estructuradas.
- Procesamiento de audio: el pipeline oficial es audio-text-to-text y el proyecto integra un proyector de audio cuantizado junto al de visión.
- Capacidades de visión: soporta preguntas visuales de sí/no, evaluadas en el conjunto JevOCRBench del propio repositorio.
- Multilingüismo: 16 idiomas declarados, incluyendo español, árabe, chino, japonés y coreano.
- Modo "system-one": el modelo está concebido para respuestas de un solo paso, sin cadena de razonamiento explícita.
- Compatibilidad con llama.cpp y matrices imatrix.
- No hay evidencia publicada de soporte de tool calling, function calling ni flujos agente multi-paso en la información disponible.

## Casos de uso

- Clasificación y enrutado de tickets en atención al cliente: el modelo recibe el texto (o un extracto transcrito por su rama de audio) y devuelve una etiqueta tipada con probabilidad calibrada, aprovechando la ventana de 128 000 tokens para incluir historial largo sin truncar. La calibración documentada permite usar el umbral de decisión como señal operativa.
- Extracción de campos de formularios escaneados: con su rama de visión puede responder preguntas binarias o de opción sobre la imagen, tal como se evalúa en JevOCRBench, para validar presencia o ausencia de campos en documentos.
- Moderación de contenido en dispositivos edge: las variantes Pico-24pc (838 MiB) y Nano-27pc (932 MiB) caben en GPU de consumo de 8 GB junto al resto del pipeline y ofrecen latencia mediana de ~45-50 ms por petición según el propio benchmark del autor, adecuada para filtrado en tiempo real.
- Decisión binaria sobre fragmentos de audio: clasificación de segmentos de audio-texto en categorías predefinidas (por ejemplo, intención en un IVR) aprovechando el proyector de audio cuantizado.
- Evaluación rápida de variantes en estaciones de desarrollo: la escalera de cuantizaciones permite cargar la misma tarea con distintos presupuestos de memoria para comparar fidelidad frente al BF16 antes de fijar una variante de producción.
- Prototipado en portátiles y módulos embebidos con llama.cpp: el formato GGUF y el soporte de imatrix habilitan ejecución sin GPU dedicada o en iGPU, con tamaño de repositorio de 27,8 GB que incluye todas las variantes.

## Benchmarks y rendimiento

Los únicos datos publicados proceden de la model card del cuantizador, medidos sobre conjuntos propietarios de la suite Paretrix (JevBench: 231 decisiones tipadas; typed-decisions: las primeras 1000 preguntas de cuatro flujos agente; JevOCRBench: 300 filas de pregunta visual sí/no). Son mediciones de fidelidad frente al BF16 del propio autor, no comparativas con modelos externos.

| Modelo | MiB | JevBench acc · same | typed acc · same | JevOCRBench acc · AUROC · same | decisive | opt KL | p50 ms |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 3306 | 74.9 · ref | 61.1 · ref | 52.7 · 0.767 · ref | no disponible | no disponible | 67 |
| Q8_0 (stock) | 1761 | 74.9 · 100.0 | 60.8 · 99.1 | 53.0 · 0.764 · 99.7 | 100.0 | 0.0002 | 47 |
| Fidelity-48pc | 1590 | 75.3 · 98.7 | 60.9 · 98.7 | 53.3 · 0.761 · 99.3 | 100.0 | 0.0005 | 49 |
| Precision-42pc | 1401 | 75.3 · 97.8 | 61.1 · 98.1 | 52.0 · 0.761 · 99.3 | 100.0 | 0.0007 | 52 |
| Q6_K-imx (stock) | 1362 | 74.9 · 98.3 | 60.8 · 98.2 | 53.7 · 0.765 · 99.0 | 100.0 | 0.0008 | 53 |
| Quality-36pc | 1211 | 75.3 · 97.4 | 62.2 · 96.4 | 51.0 · 0.773 · 98.3 | 100.0 | 0.0023 | 50 |
| Q5_K_M-imx (stock) | 1200 | 76.6 · 97.0 | 60.9 · 96.9 | 53.7 · 0.776 · 98.3 | 100.0 | 0.0023 | 48 |
| Compact-33pc | 1119 | 74.5 · 96.5 | 61.4 · 95.7 | 53.7 · 0.765 · 98.3 | 100.0 | 0.0041 | 48 |
| Mini-30pc | 1027 | 76.2 · 97.0 | 61.3 · 94.3 | 54.0 · 0.764 · 97.3 | 99.9 | 0.0068 | 48 |
| IQ4_XS-imx (stock) | 957 | 74.9 · 93.1 | 62.3 · 92.5 | 52.3 · 0.770 · 95.7 | 98.4 | 0.0130 | 45 |
| Nano-27pc | 932 | 75.8 · 95.2 | 60.9 · 93.2 | 55.0 · 0.764 · 95.7 | 99.1 | 0.0126 | 50 |
| Pico-24pc | 838 | 76.2 · 95.2 | 61.2 · 91.7 | 52.3 · 0.761 · 97.7 | 99.1 | 0.0169 | 45 |
| IQ3_M-imx (stock) | 829 | 75.8 · 93.9 | 59.7 · 87.3 | 52.7 · 0.730 · 94.7 | 97.4 | 0.0313 | 46 |
| IQ2_M-imx (stock) | 640 | 75.8 · 87.4 | 59.3 · 77.3 | 43.7 · 0.764 · 89.0 | 88.5 | 0.0957 | 49 |

Umbrales definidos por el autor para conceder estrella: dos estrellas ("authentic") exigen preservar el 98,5 % de las respuestas del BF16 y el 99,5 % de las decisivas, con KL media por opción ≤ 0,003 (p95 ≤ 0,015), KLD en dev ≤ 0,015 y Brier y AUROC dentro de 0,005; una estrella ("robust") exige 97 % de respuestas, 99 % de decisivas, exactitud dentro de 1,5 puntos y Brier dentro de 0,015, con AUROC dentro de 0,015. En JevOCRBench el BF16 responde al nivel de azar (52,7 % frente al 50 % esperado, AUROC 0,767), por lo que esa prueba no otorga estrella. La arquitectura de audio se cuantiza junto con la de visión y no está medida por la suite. No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks públicos estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: 3,2 GB para BF16; 1,6 GB para Fidelity-48pc; 1,0-1,2 GB para las variantes Compact y Mini; 0,84 GB para Pico-24pc; 0,64 GB para IQ2_M-imx. Hay que añadir la memoria del proyector y de los buffers de contexto (la model card cita el proyector omni en 582 MiB antes de cuantizar y 351 MiB tras la cuantización Paretrix-Balanced).
- Cabe en GPU de consumo de forma holgada: el autor mide latencias p50 de 45-53 ms por petición en una RTX 4060 de 8 GB, y el propio repositorio se ha diseñado para este perfil de hardware edge.
- GPU recomendadas: RTX 4060 8 GB (medida por el autor), cualquier RTX 3000/4000 con 4 GB o más; para BF16 completo conviene una GPU de 6-8 GB o más, y las cargas de 128 000 tokens de contexto requieren memoria adicional proporcional a la ventana activa.
- Despliegue: llama.cpp (build b13415 explícitamente soportada, con los PR #31802 y #34380), y por extensión los frontales que envuelven llama.cpp; el Hub declara también librería transformers con código personalizado.
- Ajustes obligatorios: los parámetros `-b` y `-ub` deben cubrir el número total de tokens del prompt, porque el modelo lee el prompt completo en un solo lote.
- Latencia: mediana de 67 ms para BF16 y de 45-53 ms para las variantes cuantizadas en JevBench (una pregunta, dos slots, RTX 4060 8 GB). No hay datos de throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---:|---|---|---|
| d1-Omni-2B-Paretrix-GGUF | 1.728 M | 128.000 | lfm1.0 | GGUF en el Hub | 13 variantes cuantizadas con métricas de fidelidad propias |
| LiquidAI/d1-Omni-2B (base, BF16) | 1.728 M | 128.000 | lfm1.0 | pesos completos en el Hub | Referencia de fidelidad; 3306 MiB |
| Q8_0 / Q6_K-imx / IQ-series stock de llama.cpp | misma familia | 128.000 | lfm1.0 | GGUF estándar | Cuantización uniforme; los datos del autor muestran que Fidelity-48pc iguala o supera a Q8_0 en tamaño y respuestas |
| Alternativas multimodales de audio de ~2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos fiables en la información proporcionada |

No se han encontrado en la información disponible comparativas con modelos externos de la misma categoría (modelos de decisión multimodales de ~2B); la única dimensión comparada por el autor es interna, entre peldaños de cuantización.

## Limitaciones y advertencias

- El conjunto de evaluación (JevBench, typed-decisions, JevOCRBench) es propietario del autor del cuantizador; las cifras no son comparables con benchmarks públicos y no validan el rendimiento del modelo en dominios generales.
- En JevOCRBench el BF16 responde al nivel de azar; la rama de visión no muestra capacidad demostrada en esa tarea.
- La rama de audio se cuantiza pero no está evaluada por la suite: su degradación tras la cuantización es desconocida.
- El modelo es "system-one": no hay modo de razonamiento explícito ni cadena de pensamiento, lo que limita tareas que requieran planificación multi-paso.
- No hay evidencia en la información disponible de soporte de tool calling, function calling ni uso agéntico.
- Riesgo de alucinación y sesgos: no documentados en la model card; los modelos de decisión calibrada pueden emitir confianza alta errónea fuera de la distribución de entrenamiento, y el uso de umbrales de probabilidad debe validarse por dominio.
- La evaluación se hace siempre dentro de una ventana de 4096 tokens según las insignias de la suite, muy por debajo de los 128 000 declarados: el comportamiento en ventanas largas no está validado.
- Licencia lfm1.0 ("other" en el Hub): impone condiciones que deben revisarse antes de uso comercial; no se detallan términos permisivos en la información disponible.
- El repositorio (27,8 GB) agrupa múltiples variantes; descargar un único GGUF requiere filtrar los archivos para no consumir todo el espacio.
- Sobrecostes de configuración: con `-b` y `-ub` inferiores al número de tokens del prompt, la inferencia puede fallar o degradar la calidad.
- Los umbrales de estrella se leen dentro de un error estándar sobre 1000 preguntas, por lo que las diferencias de 1-2 puntos entre peldaños contiguos no son estadísticamente significativas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Soulfate24/d1-Omni-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Benchmark de la suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Dominaciones de Pareto: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#summary--strict-pareto-dominations
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Llama.cpp build 12420 (insignia de la suite): https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite#-benchmarks
- Llama.cpp build 13415, PR #31802 y PR #34380 (citados en la model card como base de las tablas de calibración)

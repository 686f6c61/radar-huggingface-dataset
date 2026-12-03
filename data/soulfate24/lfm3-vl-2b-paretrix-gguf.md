# Soulfate24/LFM3-VL-2B-Paretrix-GGUF

## Resumen

LFM3-VL-2B-Paretrix-GGUF es una colección de cuantizaciones GGUF del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario Soulfate24 bajo el paraguas de su suite de cuantización Paretrix. El modelo base es un modelo de visión y lenguaje de Liquid AI, orientado a despliegue en el borde (edge), con arquitectura marcada como "liquid" y "hybrid", y una ventana de contexto no especificada en la información disponible. El repositorio incluye múltiples niveles de cuantización planificados de forma no uniforme, con métricas de perplejidad y divergencia KL frente a los logits en BF16.

La relevancia de esta ficha reside en que no se trata de un modelo nuevo, sino de una reempaquetación cuantizada de un modelo existente con una metodología de cuantización empírica y consciente de la activación. El autor documenta cada nivel con métricas objetivas (PPL, KLD, RMS Δp, top-p) y declara dominaciones estrictas de Pareto frente a las cuantizaciones estándar de llama.cpp, lo que permite elegir un compromiso tamaño/calidad con datos medidos en lugar de reglas heurísticas.

El modelo base pesa 1.728.801.600 parámetros (aproximadamente 1,73 mil millones) según los safetensors, y el repositorio completo ocupa 19,0 GB al contener todos los niveles de cuantización. Soporta 16 idiomas, pipeline image-text-to-text y licencia lfm1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida "liquid" (etiquetada como liquid, lfm3, hybrid en la model card); detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (~1,73 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (los benchmarks de cuantización se midieron a ctx 4096×8) |
| Tipos de cuantizacion | Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y niveles Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (llama.cpp / gguf-py); el modelo base en safetensors |
| Tamano del repo | 19,0 GB (incluye todos los niveles) |
| Rango de tamano por nivel | 738 MiB (Femto-21pc) a 1761 MiB (Q8_0 stock) |
| Libreria | transformers (custom_code), llama.cpp |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base LFM3-VL-2B más allá de las etiquetas "liquid", "lfm3", "hybrid" y "vision". Liquid AI ha trabajado históricamente en modelos híbridos con capas de estado recurrente, pero esta ficha no puede confirmar la composición exacta de capas, el mecanismo de atención ni el esquema de fusión visión-lenguaje, por lo que se indica como no disponible. El modelo es multimodal (image-text-to-text) y está orientado a despliegue en el borde.

El trabajo de este repositorio no es el entrenamiento del modelo, sino la cuantización. La suite Paretrix parte de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure) y, para cada clase de tensor, la mueve individualmente a cada tipo de cuantización midiendo la respuesta frente a los logits en BF16. Con esas celdas se resuelve una mochila exacta (knapsack) que planifica cada nivel, y un duelo en el régimen de veredicto (ctx 4096×8, build 12420 de llama.cpp) decide si el plan sustituye al campeón. El resultado son niveles con presupuestos de bits no uniformes por clase de tensor, en lugar de una única familia de bitwidth aplicada a toda la red.

## Capacidades

- Generación de texto conversacional multi-turno (etiqueta conversational).
- Comprensión de imagen y texto (pipeline image-text-to-text): el modelo acepta entradas visuales junto a texto.
- Capacidades multilingües en 16 idiomas: inglés, árabe, chino, francés, alemán, italiano, japonés, coreano, portugués, español, vietnamita, tailandés, indonesio, hindi, ruso y polaco.
- Despliegue en el borde (edge) gracias a su tamaño de ~1,73 B de parámetros y a los niveles GGUF de 738 MiB a 1761 MiB.
- Inferencia vía llama.cpp y gguf-py, con compatibilidad declarada con endpoints.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual en dispositivo: con el nivel Femto-21pc (738 MiB) o Pico-24pc (832 MiB), el modelo cabe en dispositivos con poca memoria y puede describir imágenes o responder preguntas sobre capturas y fotos sin conexión a la nube.
- Atención al cliente con soporte de imágenes: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta una captura de pantalla o una foto de un producto; el nivel Quality-36pc (1210 MiB) ofrece un equilibrio medido entre tamaño y divergencia (KLD 0,0174).
- Moderación de contenido visual en el borde: clasificación y descripción de imágenes en pasarelas locales antes de enviarlas a un servicio central, usando Nano-27pc (927 MiB) con KLD 0,0879.
- Extracción de información de documentos escaneados: lectura de facturas, tickets o formularios mediante entrada image-text-to-text, con el nivel Precision-42pc (1397 MiB) para priorizar fidelidad (KLD 0,0067).
- Asistentes multilingües locales: atención en 16 idiomas, incluidos español, árabe, hindi y tailandés, sin depender de APIs externas.
- Prototipado e investigación en cuantización: el repositorio sirve como banco de pruebas reproducible de la suite Paretrix, con métricas por nivel (PPL, KLD, RMS Δp, top-p) para comparar estrategias de cuantización.
- Aplicaciones de accesibilidad: descripción de escenas en tiempo real en hardware de consumo, usando niveles de 738 a 1021 MiB.

## Benchmarks y rendimiento

Los únicos datos publicados son las métricas de cuantización de la suite Paretrix frente a los logits en BF16, medidas a ctx 4096×8 con llama.cpp build 12420. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

| Nivel | MiB | PPL | ΔPPL | KLD | RMS Δp | top-p |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 (stock) | 1761 | 72,5538 | −0,2753 | 0,0023 | 1,01 % | 97,6 % |
| Fidelity-48pc | 1586 | 72,3604 | −0,4688 | 0,0037 | 1,24 % | 96,8 % |
| Precision-42pc | 1397 | 72,7719 | −0,0572 | 0,0067 | 1,70 % | 95,6 % |
| Q6_K-imx (stock) | 1362 | 71,6176 | −1,2116 | 0,0105 | 2,06 % | 94,9 % |
| Quality-36pc | 1210 | 72,6525 | −0,1766 | 0,0174 | 2,70 % | 93,2 % |
| Q5_K_M-imx (stock) | 1200 | 74,2463 | +1,4172 | 0,0292 | 3,58 % | 91,7 % |
| Compact-33pc | 1116 | 70,1715 | −2,6577 | 0,0304 | 3,67 % | 91,4 % |
| Mini-30pc | 1021 | 71,9673 | −0,8619 | 0,0559 | 4,86 % | 88,4 % |
| IQ4_XS-imx (stock) | 957 | 81,4097 | +8,5806 | 0,1524 | 7,95 % | 82,0 % |
| Nano-27pc | 927 | 68,1664 | −4,6627 | 0,0879 | 6,24 % | 85,4 % |
| Pico-24pc | 832 | 69,7715 | −3,0576 | 0,1687 | 8,71 % | 80,3 % |
| IQ3_M-imx (stock) | 829 | 77,6518 | +4,8226 | 0,2685 | 10,71 % | 75,6 % |
| Femto-21pc | 738 | 68,7865 | −4,0426 | 0,2755 | 10,74 % | 74,3 % |

El autor declara 25 dominaciones estrictas de Pareto de los niveles Paretrix sobre las cuantizaciones estándar. Destaca el caso de Nano-27pc (927 MiB, KLD 0,0879) frente a IQ4_XS-imx (957 MiB, KLD 0,1524): menor tamaño y menor divergencia.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~0,8 GB y ~1,9 GB según el nivel GGUF elegido (738 MiB a 1761 MiB de pesos), más overhead de contexto y del codificador visual.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para los niveles pequeños; RTX 3060, RTX 4060, RTX 4090 y GPUs integradas recientes pueden ejecutar los niveles de 738 a 1210 MiB. Para Q8_0 (1761 MiB) se recomienda al menos 4-6 GB de VRAM.
- Cabe en GPU de consumo: sí, todos los niveles caben en GPUs de consumo e incluso en iGPUs y dispositivos de borde, dado el rango de 738 a 1761 MiB.
- Opciones de despliegue: llama.cpp (build 12420 usado en los benchmarks), gguf-py, y cualquier runtime compatible con GGUF; el modelo base usa transformers con custom_code.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Paretrix-GGUF (este) | ~1,73 B | no disponible | GGUF (múltiples niveles) | lfm1.0 | Cuantización multimodal con métricas Paretrix |
| LiquidAI/LFM3-VL-2B (base) | ~1,73 B | no disponible | safetensors | lfm1.0 | Modelo original sin cuantizar |
| Q8_0 stock de este modelo | ~1,73 B | no disponible | GGUF | lfm1.0 | Referencia estándar de llama.cpp (1761 MiB) |
| IQ4_XS-imx stock de este modelo | ~1,73 B | no disponible | GGUF | lfm1.0 | Referencia estándar de 4 bits (957 MiB, KLD 0,1524) |

No se dispone de datos de benchmarks de tareas que permitan comparar con modelos de otros autores de tamaño similar; la comparación se limita a los niveles de cuantización del propio repositorio.

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de tareas (razonamiento, código, matemáticas, visión) en la información disponible; las métricas publicadas miden fidelidad de cuantización, no calidad de tarea.
- La licencia lfm1.0 es "other" y puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en producción.
- Los niveles más agresivos (Femto-21pc, Pico-24pc, Nano-27pc) presentan KLD de 0,2755, 0,1687 y 0,0879 respectivamente, con top-p entre 74,3 % y 85,4 %, lo que implica degradación medible frente a BF16.
- El modelo base es de ~1,73 B de parámetros y está orientado a borde; no debe esperarse el rendimiento de razonamiento de modelos de mayor escala.
- Riesgo de alucinación: inherente a los modelos generativos; no cuantificado en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada.
- La longitud de contexto del modelo base no está especificada; los benchmarks se midieron a 4096 tokens, pero no se confirma que ese sea el máximo.
- El repositorio es una cuantización de terceros (Soulfate24), no una publicación oficial de Liquid AI; la responsabilidad de validación recae en el usuario.
- El tamaño del repo (19,0 GB) incluye todos los niveles; descargar un único archivo GGUF requiere seleccionar el fichero concreto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-VL-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Suite de cuantización Paretrix: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- llama.cpp: https://github.com/ggml-org/llama.cpp

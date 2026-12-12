# s3t4/LFM3-1.7B-Multi-Teacher-Distill-Indonesian-v2-GGUF

## Resumen

LFM3-1.7B-Multi-Teacher-Distill-Indonesian-v2-GGUF es una versión destilada y cuantizada del modelo LiquidAI/LFM3-1.7B, un transformer de 1.728.801.600 parámetros (1,73B) con una ventana de contexto de 256K tokens según la model card. El autor, identificado como s3t4, ha aplicado destilación de conocimiento multi-profesor tomando como referencia google/gemma-4-31B-it y Qwen/Qwen3.8-27B, con el objetivo de mejorar el rendimiento en indonesio sin sacrificar las capacidades generales del modelo base. El resultado se distribuye en formato GGUF con calibración imatrix específica para indonesio.

El modelo resuelve un problema concreto: el LFM3-1.7B original rinde de forma limitada en indonesio (25,33% en IndoMMLU según la model card), y esta variante eleva esa cifra a 50,67% en cuantización Q5_K_M, un incremento de 25,34 puntos porcentuales. Al mismo tiempo, el autor reporta una retención del 98,0% de las capacidades generales, incluyendo razonamiento con etiquetas think, seguimiento de instrucciones, tool calling de un solo turno, código y contexto de 128K.

Su relevancia actual radica en que ofrece un modelo pequeño (1,26 GB en la cuantización indicada) con velocidades superiores a 360 tok/s, ejecutable en local mediante Ollama, llama.cpp, LM Studio y AnythingLLM. Está pensado para desarrolladores que necesitan un modelo ligero con buen soporte de indonesio e inglés y despliegue en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM3-1.7B; detalles internos no disponibles) |
| Parámetros totales | 1.728.801.600 (1,73B) |
| Parámetros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 256K tokens según la model card; retención de 128K reportada en la auditoría |
| Tipos de cuantización | GGUF, con Q5_K_M como cuantización de referencia en los benchmarks; otras cuantizaciones no detalladas |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | lfm1.0 (license: other, license_name: lfm1.0) |
| Formato de pesos | GGUF (calibración imatrix para indonesio) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/LFM3-1.7B, un transformer de 1,73B parámetros con 256K de contexto. Sobre esa base se aplicó destilación de conocimiento multi-profesor, usando google/gemma-4-31B-it y Qwen/Qwen3.8-27B como profesores. El dataset de destilación es s3t4/LFM3-Indonesian-Multi-Teacher-Distill-v2-Dataset, complementado con indolem/IndoMMLU, cambridgeltl/xcopa, CohereLabs/aya_dataset y AksaraLLM/aksara-sft-clean-v1. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica destacable es la cuantización GGUF con calibración imatrix específica para indonesio, que busca preservar el rendimiento en ese idioma tras la compresión. El autor reporta que el proceso de destilación mantiene el 98,0% de las capacidades generales del modelo base, incluyendo el modo de razonamiento con etiquetas think y el tool calling de un solo turno. No se especifica si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en indonesio e inglés.
- Razonamiento con modo thinking (etiquetas think) según la model card.
- Seguimiento de instrucciones, evaluado con IFEval e IFBench.
- Tool calling / function calling de un solo turno, evaluado con BFCL-v4.
- Capacidades de código según la retención reportada por el autor.
- Contexto largo: 256K tokens en la model card y retención de 128K en la auditoría.
- Soporte de agentes y razonamiento multi-paso no confirmado explícitamente; la evaluación de tool use se limita a un solo turno.
- Capacidades multilingües limitadas a indonesio e inglés.
- No se mencionan capacidades de visión ni audio.

## Casos de uso

- Atención al cliente en indonesio: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 256K tokens y a la mejora de 25,34 pp en IndoMMLU, adecuado para soporte local sin depender de la nube.
- Asistentes locales en dispositivos de consumo: con 1,26 GB en Q5_K_M y más de 360 tok/s, puede desplegarse en portátiles mediante Ollama o LM Studio para tareas de generación de texto y respuesta a preguntas.
- Procesamiento de documentos largos en indonesio: la ventana de contexto extendida permite resumir o extraer información de contratos, informes o expedientes extensos en ese idioma.
- Integración en pipelines de código: la retención de capacidades de coding y el soporte de tool calling de un solo turno permiten usarlo en asistentes de edición o generación de fragmentos dentro de flujos de CI/CD.
- Clasificación y extracción de información estructurada: su rendimiento en IndoMMLU (50,67%) lo hace viable para tareas de comprensión lectora y respuesta a preguntas sobre textos en indonesio.
- Prototipado rápido de agentes conversacionales: al ser compatible con llama.cpp, Ollama y LM Studio, permite iterar en local con latencia baja antes de escalar a modelos mayores.
- Educación y tutoría en indonesio: puede emplearse para generar explicaciones y responder preguntas de conocimiento general, aunque con las cautelas propias de un modelo de 1,73B.

## Benchmarks y rendimiento

La model card presenta una auditoría comparativa frente a LiquidAI/LFM3-1.7B-GGUF en Q5_K_M, con 333 tareas por modelo y la configuración de decodificación oficial de Liquid AI con etiquetas think activadas (greedy para BFCL-v4).

| Benchmark | Muestras | Base Q5_K_M | v2 Distilled Q5_K_M | Delta |
|---|---|---|---|---|
| IFEval (prompt strict) | 100 | 79,00% | 84,00% | +5,00 pp |
| IFBench (prompt strict) | 50 | 56,00% | 54,00% | -2,00 pp |
| GPQA Diamond | 40 | 50,00% | 50,00% | 0,00 pp |
| BFCL-v4 Single-Turn (4 subsets) | 80 | 92,50% | no disponible en el extracto | no disponible |
| IndoMMLU (Bahasa Indonesia) | no disponible | 25,33% | 50,67% | +25,34 pp |

El autor reporta además una retención del 98,0% de las capacidades generales y una velocidad superior a 360 tok/s en la cuantización de referencia.

## Requisitos de hardware

- VRAM estimada: aproximadamente 1,26 GB para la cuantización Q5_K_M según la model card; otras cuantizaciones no detalladas.
- GPU recomendadas: no se especifican modelos concretos; por tamaño, cabe en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, dado el tamaño de 1,26 GB en Q5_K_M.
- Opciones de despliegue: Ollama, llama.cpp, LM Studio y AnythingLLM, según la model card; también compatible con endpoints (tag endpoints_compatible).
- Latencia y throughput: más de 360 tok/s reportados por el autor en la cuantización de referencia; no se detalla el hardware empleado para esa medición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | IndoMMLU | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B-Multi-Teacher-Distill-Indonesian-v2 | 1,73B | 256K | 50,67% (Q5_K_M) | lfm1.0 | GGUF |
| LiquidAI/LFM3-1.7B (base) | 1,73B | 256K | 25,33% (Q5_K_M) | lfm1.0 | safetensors, GGUF |
| google/gemma-4-31B-it (profesor) | 31B (no confirmado) | no disponible | no disponible | no disponible | no disponible |
| Qwen/Qwen3.8-27B (profesor) | 27B (no confirmado) | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo base LiquidAI/LFM3-1.7B, del que hereda arquitectura y licencia. Los modelos profesores se incluyen como referencia del proceso de destilación, pero no se dispone de sus resultados en IndoMMLU en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; al entrenarse con datasets como aya_dataset e IndoMMLU, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: propio de un modelo de 1,73B; la model card no reporta evaluaciones específicas de factualidad.
- Limitaciones de contexto o idioma: solo indonesio e inglés; el rendimiento en otros idiomas no está evaluado. La ventana de 256K puede no mantenerse íntegra en todas las cuantizaciones.
- Restricciones de licencia: licencia lfm1.0 (license: other); es necesario revisar los términos en el enlace de licencia del modelo base antes de uso comercial.
- Caveat para producción: la auditoría se realizó con 333 tareas y muestras pequeñas por benchmark (40-100), por lo que los intervalos de confianza son amplios; IFBench muestra una caída de 2 pp.
- El soporte de tool calling evaluado es de un solo turno; el rendimiento en agentes multi-paso no está confirmado.
- El modelo es una destilación de terceros, no una versión oficial de Liquid AI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/s3t4/LFM3-1.7B-Multi-Teacher-Distill-Indonesian-v2-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- GGUF oficial del modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-GGUF
- Licencia lfm1.0: https://huggingface.co/LiquidAI/LFM3-1.7B/blob/main/LICENSE
- Profesor Gemma: https://huggingface.co/google/gemma-4-31B-it
- Profesor Qwen: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset de destilación: https://huggingface.co/datasets/s3t4/LFM3-Indonesian-Multi-Teacher-Distill-v2-Dataset
- Dataset IndoMMLU: https://huggingface.co/datasets/indolem/IndoMMLU
- Dataset XCOPA: https://huggingface.co/datasets/cambridgeltl/xcopa
- Dataset Aya: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset Aksara SFT: https://huggingface.co/datasets/AksaraLLM/aksara-sft-clean-v1

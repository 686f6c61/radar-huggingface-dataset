# SLT-AI/vodka-llm-30M-GGUF

## Resumen
vodka-llm-30M-GGUF es la colección de cuantizaciones GGUF de vodka-llm-30M, un modelo de lenguaje de 29,39 millones de parámetros desarrollado por SLT-AI y especializado en conversación en ruso con un registro informal, humorístico y deliberadamente tóxico. Se trata de un modelo de escala muy pequeña, orientado a experimentación y despliegue ligero mediante llama.cpp, no a tareas de propósito general.

El modelo parte de una versión anterior de 25 millones de parámetros, de la que el autor indica una expansión mediante Depth Upcycling con un esquema de 12 a 12 capas, hasta alcanzar los 29.390.208 parámetros, con val_loss=3.8041 y ppl=44.89. La publicación ofrece seis ficheros GGUF con cuantizaciones desde Q4_K_M hasta F16, todos de tamaño reducido (entre 21,99 MB y 56,77 MB), lo que permite ejecutarlo en prácticamente cualquier equipo.

Su relevancia reside en su nicho: es un caso extremo de bajo coste computacional aplicado a un dominio lingüístico concreto (ruso coloquial y de humor) bajo licencia Apache 2.0, útil para pruebas de pipelines de cuantización, evaluación de tokens de chat y generación de texto corto en entornos sin GPU.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (según la model card, expansión Depth Upcycling de 12 a 12 capas; familia vodka-llm) |
| Parámetros totales | 29.390.208 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (21,99 MB), Q5_K_S (22,77 MB), Q5_K_M (23,41 MB), Q6_K (29,15 MB), Q8_0 (30,51 MB), F16 (56,77 MB) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento
La model card describe el modelo como una expansión Depth Upcycling del vodka-llm-25M con esquema de 12 a 12 capas y 29.390.208 parámetros, entrenado hasta un val_loss=3.8041 y una perplejidad (ppl) de 44.89. No se detallan en la información disponible el volumen total de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

El autor indica explícitamente que el modelo fue ajustado deliberadamente sobre un corpus ruso informal, tóxico y humorístico, lo que define tanto su comportamiento lingüístico como su dominio de aplicación. Las cuantizaciones GGUF se han generado con llama.cpp: la versión Q4_K_M combina tensores Q5_0 (66), F32 (25), Q8_0 (7), Q6_K (6) y Q4_K (6); la Q8_0 mezcla Q8_0 (85) y F32 (25); y la F16 mantiene F16 (85) y F32 (25).

## Capacidades
- Generación de texto conversacional en ruso, con estilo coloquial y humorístico.
- Producción de chistes y respuestas breves (la model card muestra un ejemplo de invocación con 64 tokens de generación).
- Inferencia ligera mediante llama.cpp (gracias a los ficheros GGUF de 22 a 57 MB).
- Compatible con endpoints del Hub (etiqueta endpoints_compatible) y marcado como conversacional.
- No se ha documentado soporte de tool calling, function calling ni de razonamiento multi-paso.
- No se ha documentado capacidad multilingüe más allá del ruso.
- No se ha documentado soporte de visión, audio u otras modalidades.

## Casos de uso
- Despliegue embebido en aplicaciones de chat en ruso: el modelo cabe en gráficos GGUF de 22-31 MB, por lo que puede integrarse en dispositivos con VRAM o RAM limitada para respuestas cortas y de tono coloquial.
- Prototipado de interfaces conversacionales: sirve como backend de demostración para probar la integración con llama.cpp (llama-cli, llama-server) y pipelines de cuantización antes de escalar a modelos mayores.
- Generación de contenido de humor en ruso: tareas de chistes cortos o réplicas irónicas, aprovechando el entrenamiento del modelo sobre corpus humorístico.
- Evaluación de técnicas de cuantización: comparar la degradación de calidad entre Q4_K_M, Q5_K_M, Q6_K, Q8_0 y F16 con un modelo de 29M parámetros permite caracterizar el impacto de la cuantización sin coste de GPU.
- Reproducción de исследований de Depth Upcycling: el modelo documenta su proceso de expansión de 25M a 30M con 12 a 12 capas, útil para estudiar el impacto de esta técnica a pequeña escala.
- Generación de datos sintéticos de tono informal para entrenamiento: puede utilizarse en experimentos de augmentation de corpus rusos coloquiales, siempre supervisando el contenido sensible.
- Docencia y demostraciones de LLM: por su tamaño (21-57 MB), puede ejecutarse en portátiles sin GPU para ilustrar conceptos de inferencia y cuantización.

## Benchmarks y rendimiento
La model card solo reporta métricas de entrenamiento/validación: val_loss=3.8041 y ppl=44.89. No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

| Métrica | Valor |
|---|---|
| val_loss | 3.8041 |
| Perplejidad (ppl) | 44.89 |

## Requisitos de hardware
- VRAM para inferencia: entre ~22 MB (Q4_K_M) y ~57 MB (F16) de pesos; el runtime de llama.cpp añade overhead mínimo, por lo que cabe en cualquier equipo.
- GPU recomendadas: ninguna específica; el modelo puede ejecutarse en CPU, y en GPU en cualquier tarjeta con más de ~100 MB de VRAM (por ejemplo, cualquier RTX o incluso iGPU modernas).
- Cabe en GPU de consumo: sí, en todas las GPU de consumo actuales (RTX 4090, RTX 3060, etc.), e incluso en Raspberry Pi o móviles con llama.cpp.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server); la model card no menciona vLLM, Ollama o TGI, aunque el formato GGUF es compatible con ecosistemas basados en llama.cpp.
- Latencia y throughput: no disponibles. Cabe esperar generación en milisegundos por token en CPU moderna, pero no se han publicado mediciones.

## Comparativa con modelos similares
No se han identificado modelos comparables en la información disponible. Únicamente se referencia al modelo base de 25M (SLT-AI/vodka-llm-25M) y a la versión 30M (SLT-AI/vodka-llm-30M).

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| vodka-llm-30M-GGUF | 29.390.208 | no disponible | Apache 2.0 | GGUF | Cuantizaciones Q4_K_M a F16 |
| vodka-llm-30M (base) | 29.390.208 | no disponible | Apache 2.0 | no disponible | Modelo original |
| vodka-llm-25M | no disponible | no disponible | no disponible | no disponible | Versión anterior |

## Limitaciones y advertencias
- Sesgos: el modelo ha sido entrenado internamente sobre un corpus ruso "tóxico y humorístico", lo que previsiblemente introduce sesgos, lenguaje soez y contenido ofensivo en sus salidas; no es apto para producción sin filtrado.
- Alucinaciones: con 29M parámetros y ppl=44.89, la perplejidad es muy alta, lo que anticipa generación poco fiable e incoherencias frecuentes fuera de su dominio.
- Contexto e idioma: no se documenta la longitud de contexto; el modelo solo está entrenado en ruso, sin capacidades multilingües declaradas.
- Licencia: Apache 2.0 permite uso comercial, pero el contenido generado y el comportamiento tóxico del modelo son responsabilidad del desplegador.
- Producción: no hay datos de benchmarks, latencia ni estabilidad; no se recomienda como modelo generalista ni para tareas sensibles.
- Tamaño y calidad: la cuantización Q4_K_M (21,99 MB) reduce aún más la fidelidad; la model card recomienda Q8_0 o F16 para minimizar pérdidas a escala 30M.
- Metadatos: la pipeline aparece como "no disponible" y las descargas registradas son 0 en el momento de la consulta.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SLT-AI/vodka-llm-30M-GGUF
- Modelo base (30M): https://huggingface.co/SLT-AI/vodka-llm-30M
- Model base (25M, versión anterior): https://huggingface.co/SLT-AI/vodka-llm-25M
- GGUF anterior (según la model card): https://huggingface.co/SLT-AI/vodka-llm-25M-GGUF

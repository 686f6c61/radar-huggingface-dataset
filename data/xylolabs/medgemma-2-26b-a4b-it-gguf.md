# Xylolabs/medgemma-2-26B-A4B-it-GGUF

## Resumen
Xylolabs/medgemma-2-26B-A4B-it-GGUF es la familia de cuantizaciones GGUF de google/medgemma-2-26B-A4B-it, un modelo multimodal de Google (MedGemma 2) para comprensión de texto e imagen en el ámbito sanitario. El modelo base emplea una arquitectura Mixture of Experts (MoE) derivada de Gemma 4 sin modificaciones estructurales, con 26.000 millones de parámetros totales (la nomenclatura A4B indica unos 4.000 millones activos) y viene afinado para instrucciones. Esta versión de Xylolabs aplica cuantización OBS/GPTQ con calibración imatrix para llama.cpp y ggml, incluyendo proyectores multimodales `mmproj-BF16.gguf` y `mmproj-Q8_0.gguf`.

El modelo resuelve el problema del despliegue sanitario local: permite ejecutar un modelo médico multimodal de gran tamaño en GPU de consumo y en servidores modestos sin depender de APIs externas. Sus GGUF van de 9,92 GB (IQ2_XXS) a 27,47 GB (Q8_K_XL), con ajustes excelentes en términos de divergencia KL respecto a BF16, lo que facilita elegir el equilibrio entre memoria y fidelidad. Con 38.164 descargas y actualización reciente (diciembre de 2026), es una alternativa práctica y popular para desarrolladores que necesitan evaluar modelos médicos abiertos con razonamiento y visión.

Es relevante ahora porque MedGemma 2 supone un salto de Google hacia modelos sanitarios "reasoning-capable" con soporte para despliegues en servidor y en el edge (la variante E4B es una opción paralela de 4B efectivos), y porque las cuantizaciones de Xylolabs permiten integrar el modelo en entornos clínicos con hardware limitado mediante llama.cpp u Ollama. La licencia HAI-DEF exige revisar las restricciones de uso antes de llevarlo a producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en Gemma 4 |
| Parámetros totales | 25.233.142.046 (~26B) |
| Parámetros activos | ~4B (según la nomenclatura A4B; dato exacto no disponible) |
| Longitud de contexto | Hasta 128K tokens (según la configuración de cuantización y memoria; no especificado por archivo) |
| Tipos de cuantización | IQ2_XXS, IQ2_M, Q2_K_XL, IQ3_XXS, IQ3_S, Q3_K_M, Q3_K_XL, Q4_K_XL, Q5_K_XL, Q6_K_XL, Q8_K_XL; proyectores mmproj BF16 y Q8_0 |
| Idiomas soportados | No disponibles en los metadatos |
| Licencia | Health AI Developer Foundations Terms of Use (HAI-DEF) |
| Formato de pesos | GGUF (safetensors disponible en el modelo base) |

## Arquitectura y entrenamiento
El modelo base google/medgemma-2-26B-A4B-it es una variante de Gemma 4 con arquitectura MoE: activa aproximadamente 4.000 millones de parámetros por token sobre un total de 26.000 millones, lo que reduce el coste de inferencia frente a un dense equivalente. Según la documentación de Google, no se han introducido modificaciones sobre la arquitectura base de Gemma 4 y se ha afinado con instrucciones para tareas clínicas y de razonamiento multimodal (texto e imágenes médicas). El contexto alcanza hasta 128K tokens en la variante E4B y en el modelo base; en las cuantizaciones GGUF el contexto efectivo depende de la memoria disponible en el host.

No se han publicado en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron RLHF o DPO. La cuantización de Xylolabs usa GPTQ con criterio OBS (basado en información de los pesos) y calibración imatrix, comparando la salida frente a BF16 en WikiText-2, chat y texto held-out; el changelog de diciembre de 2026 reconstruyó Q8_K_XL con atención densa BF16 y tensores FFN compartidos. El modelo incluye proyectores multimodales separados (`mmproj`) para procesar imágenes, y la inferencia se hace con llama.cpp o backend compatible con GGUF.

## Capacidades
- Generación de texto y razonamiento clínico en conversaciones multi-turno.
- Comprensión de imagen médica y respuesta imagen-texto (pipeline `image-text-to-text`).
- Capacidad de razonamiento y multi-step reasoning, orientada a flujos clínicos.
- Integración con llama.cpp mediante `--jinja` para aplicar plantilla de chat.
- Despliegue con agentes: la model card ofrece una instrucción rápida para que un agente de código ejecute el modelo en llama.cpp.
- Multilingüismo: no disponibles datos explícitos sobre idiomas; el modelo base es multilingüe por herencia de Gemma, pero no se detalla en la información proporcionada.
- Tool calling / function calling: no indicado en la información disponible.
- Capacidades especiales: modo razonamiento (según la descripción de MedGemma 2 como "reasoning-capable"); no se mencionan etiquetas think ni modo visión especial más allá del procesamiento de imagen.

## Casos de uso
- Atención al paciente y triaje conversacional: el modelo puede gestionar conversaciones multi-turno con contexto amplio (hasta 128K en configuraciones adecuadas) para recoger síntomas y orientar, usando su razonamiento clínico.
- Análisis de radiografías y otras imágenes médicas: la integración con `mmproj` permite clasificar o describir hallazgos en imágenes dentro de un pipeline local sin enviar datos sensibles a la nube.
- Asistente de documentación clínica: generación de resúmenes de historia clínica, codificación de diagnósticos o resúmenes de notas de pacientes a partir de texto e imágenes (por ejemplo, informes escaneados).
- Búsqueda y respuesta sobre literatura médica: preguntas de conocimiento médico con razonamiento y citas usando el contexto largo; adecuado para prototipos de investigación que requieren privacidad.
- Investigación en IA médica: evaluación comparativa de cuantizaciones y estudio de degradación por cuantización con datos fidelidad (KL) ya medidos por Xylolabs.
- Despliegue en entornos de bajos recursos: la variante IQ3_S (11,4 GB) o Q4_K_XL (17 GB) permite inferencia en GPU de 16-24 GB, útil para hospitales o clínicas con hardware modesto.
- Integración en agentes de salud: construir flujos multi-paso que combinen lectura de imagen, consulta a bases de datos y generación de recomendaciones, usando llama-server como endpoint compatible.

## Benchmarks y rendimiento
Los benchmarks publicados por Xylolabs comparan la divergencia KL y top-1 frente a BF16 en WikiText-2, chat y texto held-out (medido en NVIDIA H200 con `llama.cpp -ngl 99`):

| Cuantización | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Held-out KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs IQ2_XXS | 9,92 GB | 1,010404 | 65,46% | 0,380163 | 0,587043 | 77,18% |
| Xylolabs IQ2_M | 10,01 GB | 0,991370 | 65,79% | 0,371791 | 0,578754 | 77,58% |
| Xylolabs Q2_K_XL | 10,55 GB | 0,875959 | 67,98% | 0,346711 | 0,495832 | 79,08% |
| Xylolabs IQ3_XXS | 11,29 GB | 0,738836 | 71,42% | 0,240049 | 0,387317 | 82,12% |
| Xylolabs IQ3_S | 11,42 GB | 0,716924 | 71,72% | 0,240192 | 0,388511 | 81,94% |
| Xylolabs Q3_K_M | 12,73 GB | 0,583902 | 75,48% | 0,160717 | 0,299577 | 84,78% |
| Xylolabs Q3_K_XL | 12,91 GB | 0,583988 | 75,12% | 0,161485 | 0,291064 | 84,56% |
| Xylolabs Q4_K_XL | 17,01 GB | 0,333959 | 82,21% | 0,085929 | 0,150341 | 89,96% |
| Xylolabs Q5_K_XL | 21,22 GB | 0,268752 | 84,53% | 0,056443 | 0,119820 | 91,43% |
| Xylolabs Q6_K_XL | 23,30 GB | 0,246846 | 84,90% | 0,047523 | 0,108044 | 92,41% |
| Xylolabs Q8_K_XL | 27,47 GB | 0,169647 | 88,87% | 0,028431 | 0,062713 | 94,01% |

No se han publicado resultados en la información disponible de benchmarks estándar como MMLU, HumanEval o GSM8K para este modelo o su base.

## Requisitos de hardware
- VRAM estimada: de ~10 GB (IQ2) a ~28 GB (Q8_K_XL) solo para los pesos; hay que sumar el KV cache, el proyector de imagen y ~1 GB de buffers. La tabla del autor relaciona memoria y archivo:
  - 16 GB: IQ3_S (11,4 GB), contexto hasta 64K.
  - 24 GB: Q4_K_XL (17,0 GB), contexto hasta 128K.
  - 32 GB o más: Q8_K_XL (27,5 GB), contexto hasta 64K.
- GPU recomendadas: NVIDIA H200 para las mediciones de referencia; para producción, A100, H100 o RTX 4090 (24 GB) permiten Q4_K_XL y 128K de contexto. En consumer, RTX 4090/3090 (24 GB) y GPUs de 16 GB (RTX 4080, A4000) con IQ3_S.
- Cabe en GPU de consumo: sí, desde 16 GB (IQ3_S); en 24 GB cabe Q4_K_XL.
- Despliegue: llama.cpp (`llama-server -hf ... --jinja`), ggml/llama.cpp, Ollama y compatibles con GGUF; no se mencionan vLLM ni TGI para esta cuantización.
- Latencia y throughput: no disponibles en la información; las mediciones de KL/top-1 son de calidad, no de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs medgemma-2-26B-A4B-it-GGUF | 26B totales, ~4B activos | 128K (según memoria) | KL/top-1 frente a BF16; sin benchmarks estándar | HAI-DEF | GGUF en Hugging Face |
| google/medgemma-2-26B-A4B-it (base) | 26B MoE, ~4B activos | 128K | BF16 de referencia | HAI-DEF | safetensors |
| MedGemma 2 4B (E4B) | 4B efectivos | hasta 128K | no disponible | HAI-DEF | modelo multimodal compacto |
| MedGemma 1.5 / MedGemma 1 | no disponible | no disponible | no disponible | HAI-DEF | variantes anteriores |

No se dispone de comparativas de rendimiento frente a otros modelos médicos abiertos en la información proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados en la información disponible; como modelo entrenado con datos médicos, puede reflejar sesgos poblacionales y de fuentes clínicas.
- Riesgo de alucinación: alto en un modelo de razonamiento médico; cualquier salida debe validarse por profesionales. No sustituye el juicio clínico.
- Contexto e idioma: el contexto depende de la cuantización y de la memoria disponible (64K-128K según el caso); no hay datos explícitos de idiomas soportados, así que el multilingüismo no está garantizado en la información proporcionada.
- Licencia: HAI-DEF Terms of Use con restricciones en la Sección 3.2 y una "Prohibited Use Policy" que aplica a quien use o redistribuya los pesos; revisar antes de uso comercial o clínico.
- Caveat de cuantización: las cuantizaciones muy bajas (IQ2/IQ3) degradan notablemente la fidelidad (top-1 de 65,46% en IQ2_XXS frente a 88,87% en Q8_K_XL en WikiText-2); para aplicaciones médicas sensibles se recomienda Q4_K_XL o superior.
- La cuantización de Xylolabs modifica los pesos; no es una copia exacta del BF16 de Google. Para auditorías regulatorias, usar el modelo base si es posible.
- La inferencia con imagen requiere cargar además el `mmproj` (BF16 o Q8_0), lo que consume VRAM adicional no incluida en el tamaño del archivo de pesos.
- No hay datos de benchmark estándar (MMLU, HumanEval, GSM8K) que permitan comparar directamente con otros modelos médicos.

## Enlaces
- [Hugging Face: Xylolabs/medgemma-2-26B-A4B-it-GGUF](https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF)
- [Modelo base: google/medgemma-2-26B-A4B-it](https://huggingface.co/google/medgemma-2-26B-A4B-it)
- [Model Zoo run guide](https://modelzoo.xylolabs.com/m/medgemma-2-26b-a4b-it-gguf/)
- [ggml-org/llama.cpp](https://github.com/ggml-org/llama.cpp)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/medgemma-2-26B-A4B-it-GGUF/blob/main/BENCHMARKS.md)
- [Licencia HAI-DEF Terms of Use](https://developers.google.com/health-ai-developer-foundations/terms)
- [Google Model Garden: medgemma2](https://console.cloud.google.com/agent-platform/publishers/google/model-garden/medgemma2)
- [Colección Hugging Face de MedGemma 2](https://huggingface.co/collections/google/medgemma-2)
- [GitHub google-health/medgemma](https://github.com/google-health/medgemma)
- [Blog de lanzamiento de MedGemma 2](https://blog.google/innovation-and-ai/technology/health/medgemma-2)
- [Research Blog de MedGemma 2](https://research.google/blog/introducing-medgemma-2-our-most-capable-open-model-for-health-ai-developers)
- [Documentación de MedGemma](https://developers.google.com/health-ai-developer-foundations/medgemma)
- [Model card de MedGemma 1.5](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1.5)
- [Model card de MedGemma 1](https://developers.google.com/health-ai-developer-foundations/medgemma/model-card-v1)

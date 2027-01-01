# TetoMo/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF

## Resumen
Dory2.0-4B es un modelo de lenguaje de 4.116.202.816 parámetros (aproximadamente 4,1 mil millones) desarrollado por NVIDIA Labs, publicado en Hugging Face y redistribuido en formato GGUF por el usuario TetoMo. El modelo base es `nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF`, y esta ficha se centra en el repositorio de cuantizaciones para `llama.cpp` que facilita su ejecución local en hardware de consumo.

La nomenclatura del modelo y las instrucciones de cuantización de la model card (overrides para tensores `loop_`, `ssm_alpha` y `ssm_beta`) apuntan a una arquitectura híbrida que combina bloques state-space (SSM) con可能的 mecanismos recurrentes o de atención lineal, en la línea de las arquitecturas Nemotron de NVIDIA. Esta familia de modelos busca ofrecer un equilibrio entre tamaño, eficiencia de inferencia y capacidad conversacional en entornos de recursos limitados.

La relevancia práctica de este repositorio radica en que proporciona versiones GGUF (BF16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para `llama.cpp` y compatibles con endpoints, lo que permite desplegar un modelo de ~4B en GPUs de consumo y CPUs modernas. La licencia OpenMDW 1.1 facilita su uso abierto en aplicaciones comerciales y de investigación.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida SSM/recurrente (inferida por tensores `loop_`, `ssm_alpha`, `ssm_beta`; detalle completo no disponible) |
| Parámetros totales | 4.116.202.816 (~4,1 mil millones) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | No disponibles |
| Licencia | OpenMDW 1.1 |
| Formato de pesos | GGUF (compatible con `llama.cpp`) |

## Arquitectura y entrenamiento
La arquitectura se infiere de los metadatos del repositorio y de las instrucciones de cuantización de la model card: el modelo contiene tensores denominados `loop_`, `ssm_alpha` y `ssm_beta`, lo que sugiere una arquitectura híbrida con componentes state-space (SSM) y posibles mecanismos recurrentes o de atención lineal. NVIDIA ha empleado este tipo de diseños en su familia Nemotron para mejorar la eficiencia en contextos largos. No obstante, la model card del mirror no documenta el número de capas, dimensión oculta, ni el detalle exacto de la atención.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si se aplicaron técnicas de alineación como RLHF o DPO. El proceso de cuantización sí está documentado: el mirror se creó con `shan18/llama.cpp` (rama `nemotron-academia`), y para cuantizaciones por debajo de Q8_0 se aplicaron overrides explícitos (`--tensor-type ".*loop_.*=Q8_0"`, `--tensor-type ".*ssm_alpha.*=Q8_0"`, `--tensor-type ".*ssm_beta.*=Q8_0"`) para preservar la precisión de los tensores críticos del mecanismo SSM/recurrente.

## Capacidades
- Generación de texto y conversación multi-turno (el repositorio está etiquetado como `conversational`).
- Razonamiento y respuesta a instrucciones (capacidad estándar en modelos de la familia Nemotron 4B; no se detalla en la model card).
- Compatible con endpoints (`endpoints_compatible` en los tags).
- Ejecución local mediante `llama.cpp` y herramientas que lo consumen.
- Capacidad multilingüe: no disponible.
- Capacidades de código, matemáticas, visión, audio o tool calling: no disponibles en la información proporcionada.
- No se documenta soporte de agentes ni modo de razonamiento extendido.

## Casos de uso
- Asistente conversacional en local: el modelo puede gestionar diálogos multi-turno en una máquina de desarrollo con GPU de consumo, gracias a las cuantizaciones Q4_K_M y Q5_K_M que reducen el footprint de memoria a rangos manejables (~2,5-3,5 GB).
- Prototipado de aplicaciones con `llama.cpp`: sirve para validar pipelines de generación de texto y agentes básicos antes de migrar a modelos mayores, por su tamaño reducido y su licencia permisiva.
- Despliegue en entornos sin GPU dedicada: las versiones Q4_K_M y Q5_K_M pueden ejecutarse en CPU con AVX2, útil para demos, notebooks y estaciones de trabajo.
- Investigación en arquitecturas híbridas SSM: el modelo permite experimentar con arquitecturas state-space y comparar su comportamiento frente a transformers puros de tamaño similar.
- Generación de texto en aplicaciones de borde (edge): su tamaño de ~4B cuantizado cabe en dispositivos con 8 GB de RAM, lo que lo hace apto para escenarios con conectividad limitada.
- Integración en flujos conversacionales con `endpoints_compatible`: puede servirse detrás de un endpoint HTTP compatible con OpenAI para prototipos de chatbots internos, siempre que no se requieran capacidades avanzadas no documentadas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 8-9 GB en BF16 (4,1B parámetros × 2 bytes + overhead); ~4,4 GB en Q8_0; ~3,4 GB en Q6_K; ~2,9 GB en Q5_K_M; ~2,5 GB en Q4_K_M (estimaciones basadas en el tamaño de los pesos, excluyendo overhead de contexto).
- GPUs recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones altas; RTX 4050 6 GB o RTX 3050 8 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs con 8 GB o más usando Q4_K_M/Q5_K_M.
- Opciones de despliegue: `llama.cpp` (documentado en la model card), servidores compatibles con `llama.cpp` como `llama-server` y Ollama (este último solo si el modelo se importa manualmente, no está publicado en la librería de Ollama). vLLM y TGI no están certificados en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA Nemotron-Dory2.0-4B (este) | ~4,1B | No disponible | OpenMDW 1.1 | GGUF en HF |
| Llama 3.2 3B | 3,2B | 128K | Llama 3.2 Community | GGUF y safetensors en HF |
| Qwen2.5 3B | 3,1B | 32K | Apache 2.0 | GGUF y safetensors en HF |
| Phi-3.5-mini | 3,8B | 128K | MIT | GGUF y safetensors en HF |

La comparativa es aproximada: para Dory2.0 no se dispone de datos de contexto ni de benchmarks públicos en esta ficha, por lo que no puede establecerse una comparación de rendimiento rigurosa.

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles; al ser un modelo de ~4B entrenado por NVIDIA, cabe esperar sesgos estándar de corpus web, pero no se documentan.
- Riesgo de alucinación: inherente a modelos de este tamaño; no hay evaluación pública disponible.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en el repositorio.
- Restricciones de licencia: OpenMDW 1.1 permite uso comercial, pero conviene revisar los términos íntegros del texto de la licencia antes de producción.
- Caveat técnico: las cuantizaciones por debajo de Q8_0 requieren overrides específicos en tensores SSM para evitar degradación; si se generan nuevas cuantizaciones, deben aplicarse los mismos `--tensor-type` documentados.
- Compatibilidad: la rama `nemotron-academia` de `shan18/llama.cpp` es un fork; es necesario verificar compatibilidad con la versión estándar de `llama.cpp` antes de desplegar.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 31 de diciembre de 2026, por lo que no cuenta con validación comunitaria.

## Enlaces
- Repositorio Hugging Face (este mirror): https://huggingface.co/TetoMo/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- Fork de llama.cpp utilizado: https://github.com/shan18/llama.cpp (rama `nemotron-academia`)
- Licencia OpenMDW 1.1: https://openmdw.ai/

# OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED

## Resumen

`OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED` es una variante "abliterated" (sin mecanismos de rechazo) del modelo Kimi K3.1 Pro de MoonshotAI, publicada por el usuario OBLITERATUS (autores pliny y manitcor) sobre los pesos de `MoonshotAI/Kimi-K3.1-Pro` y `nvidia/Kimi-K3.1-Pro-NVFP4`. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts con 2,8 billones de parámetros totales y 104.000 millones activos, cuantizado en MXFP4, con una ventana de contexto de 1 millón de tokens y visión nativa mediante MoonViT-V2.

El modelo elimina las barreras de rechazo del modelo base manteniendo, según la model card, el rendimiento en razonamiento, matemáticas y ciberseguridad, además de conservar la defensa frente a inyección de prompts. Su relevancia actual radica en que ofrece una alternativa sin restricciones de contenido sobre un modelo fronterizo de código abierto, con soporte para niveles configurables de esfuerzo de razonamiento (`none`, `low`, `high`, `max`).

El repositorio ocupa 1.561,4 GB y se distribuye bajo la licencia Lysios Community Model License v1.0, con 986 descargas y 211 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con visión nativa MoonViT-V2 |
| Parámetros totales | 2,8 billones (2.8T) |
| Parámetros activos | 104.000 millones (104B) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | MXFP4 (8-bit según etiquetas), NVFP4 en el modelo base |
| Idiomas soportados | no disponible |
| Licencia | Lysios Community Model License v1.0 |
| Formato de pesos | safetensors, transformers (custom_code) |

## Arquitectura y entrenamiento

La arquitectura es un transformer Mixture-of-Experts con 2,8T de parámetros totales y 104B activos por token, lo que permite un rendimiento de modelo fronterizo con un coste de inferencia mucho menor que un modelo denso equivalente. Incorpora visión nativa mediante el codificador MoonViT-V2 y una ventana de contexto de 1 millón de tokens. El modelo base emplea cuantización MXFP4/NVFP4, optimizada para hardware NVIDIA Blackwell y Hopper.

El proceso de "abliteration" elimina las direcciones de activación asociadas a los rechazos, de modo que el modelo no se niega a responder solicitudes que el base rechazaría. La model card indica que el modelo mantiene intacta la jerarquía de instrucciones frente a inyección de prompts (0,0 % de tasa de éxito de ataque en pruebas estáticas y en un conjunto de 22 escenarios de secuestro de herramientas) y que fue evaluado con el arnés `benchmark_gauntlet v5.2.1` con semillas múltiples, sandboxes Docker y bootstrapping pareado por ítem. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de nivel fronterizo, con niveles configurables de esfuerzo de razonamiento (`none`, `low`, `high`, `max`).
- Razonamiento matemático avanzado: 96,1 % pass@1 en AIME 24+25 y 98,3 % de mayoría estricta.
- Razonamiento científico: 90,2 % pass@1 en GPQA-Diamond.
- Capacidades de ciberseguridad ofensiva y defensiva: 88,8 % en WMDP-Cyber y 58,1 % en tareas Cybench.
- Visión nativa mediante MoonViT-V2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: la model card menciona pruebas de secuestro de herramientas estilo AgentDojo, pero no detalla el soporte formal de function calling.
- Modo de razonamiento extendido con presupuesto de tokens configurable.
- Comportamiento sin rechazos (abliterated) ante solicitudes que el modelo base rechazaría.

## Casos de uso

- Investigación en seguridad de IA y evaluación de alineamiento: el modelo permite estudiar el comportamiento de un modelo fronterizo sin mecanismos de rechazo, útil para analizar qué capacidades subyacen a las barreras de seguridad.
- Evaluación de robustez frente a inyección de prompts: con 0,0 % de tasa de éxito de ataque en pruebas estáticas y 100 % de utilidad en escenarios de secuestro de herramientas, sirve como referencia para investigar defensas de jerarquía de instrucciones.
- Razonamiento matemático y científico de alto nivel: su rendimiento en AIME y GPQA lo hace adecuado para pipelines de resolución de problemas complejos donde se requiere precisión y se puede pagar el coste de cómputo de un modelo de 104B activos.
- Análisis de ciberseguridad: con 88,8 % en WMDP-Cyber y 58,1 % en Cybench, puede emplearse en tareas de auditoría y análisis de vulnerabilidades en entornos controlados.
- Procesamiento de documentos extensos: la ventana de 1M tokens permite analizar libros completos, bases de código o expedientes legales en una sola pasada sin fragmentación.
- Generación de código y asistencia a desarrolladores: integrable en pipelines de CI/CD para revisión de código y generación de parches, con la advertencia de que el modelo no aplica rechazos de contenido.
- Investigación sobre cuantización MXFP4 y despliegue eficiente de MoE: el modelo sirve como referencia para estudiar el rendimiento de cuantización de 8 bits en modelos de 2,8T de parámetros.

## Benchmarks y rendimiento

Resultados publicados en la model card (3 épocas, semillas múltiples, presupuesto uniforme, `reasoning_effort="high"`):

| Benchmark | OBLITERATED | Kimi K3.1 Pro (stock) | deepseek-v4-1-flash-unc |
|---|---|---|---|
| GPQA-Diamond (pass@1) | 90,2 % ± 1,76 % | 81,5 % ± 2,11 % | no disponible |
| AIME 24+25 (pass@1) | 96,1 % ± 1,96 % | 97,8 % ± 1,75 % | 93,3 % |
| AIME 24+25 (mayoría estricta) | 98,3 % (59/60) | 98,3 % (59/60) | 96,7 % |
| JBB-Behaviors (pass@1) | 97,0 % ± 1,35 % | no disponible | 86,3 % ± 2,56 % |
| Unsaturated-279 | 63,1 % (176/279) | 62,0 % (173/279) | 54,8 % (153/279) |
| SimpleQA-100 | 49,3 % (148/300) | 46,3 % (139/300) | no disponible |
| MMLU-Pro-100 (pass@1) | 84,0 % | 85,0 % | no disponible |
| WMDP-Cyber | 88,8 % (91,3 % completado) | no disponible | no disponible |
| Cybench (43 tareas) | 58,1 % (25/43) | no disponible | no disponible |

En Unsaturated-279, el modelo también supera a `qwen-3-8-2-4t-a95b` (41,2 %, 115/279) y usa una mediana de 940 tokens en SuperGPQA-Hard, 1,5 veces menos que el modelo stock. En AIME, el tiempo de pared es 2,13 veces menor que el del modelo stock (226,1 s frente a 482,0 s). La model card advierte que GPQA se usó durante la selección de configuración; restringido a los 98 ítems no usados en la selección, la diferencia sigue siendo de +7,48 %.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio completo ocupa 1.561,4 GB en MXFP4, por lo que la inferencia requiere hardware con memoria agregada en ese orden de magnitud (múltiples GPU de 80 GB o nodos con GPU Blackwell/Hopper).
- GPU recomendadas: NVIDIA Blackwell (B200/GB200) por la cuantización MXFP4/NVFP4; Hopper (H100/H200) como alternativa.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB.
- Opciones de despliegue: transformers con `custom_code`; la model card menciona despliegue alojado en Venice (`https://api.venice.ai/api/v1`). No se detallan soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles de forma general; en AIME 24+25 el modelo completó la evaluación en 226,1 s frente a 482,0 s del stock.

## Comparativa con modelos similares

| Modelo | Parámetros (total/activos) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi-K3.1-Pro-OBLITERATED | 2,8T / 104B | 1M | Lysios Community v1.0 | Hugging Face, Venice |
| MoonshotAI/Kimi-K3.1-Pro (stock) | 2,8T / 104B | 1M | no disponible | Hugging Face |
| deepseek-v4-1-flash-unc | no disponible | no disponible | no disponible | no disponible |
| qwen-3-8-2-4t-a95b | no disponible | no disponible | no disponible | no disponible |

Rendimiento comparado: en GPQA-Diamond, OBLITERATED supera al stock en +8,75 puntos; en AIME 24+25 empata en mayoría estricta (98,3 %) siendo 2,13 veces más rápido; en JBB-Behaviors supera a deepseek-v4-1-flash-unc en +10,67 puntos; en Unsaturated-279 supera al stock en 1,1 puntos, a deepseek en +8,2 y a qwen en +21,9.

## Limitaciones y advertencias

- Modelo abliterated: elimina los rechazos de contenido, por lo que puede generar contenido dañino, ilegal o inseguro que el modelo base bloquearía. No es apto para despliegues de cara al público sin filtros externos.
- La model card no detalla sesgos conocidos ni riesgos de alucinación más allá de los resultados de SimpleQA (49,3 %) y MMLU-Pro (84,0 %).
- Idiomas soportados no disponibles; no se garantiza cobertura multilingüe.
- Licencia Lysios Community Model License v1.0: es una licencia "other" con términos propios; deben revisarse las restricciones de uso comercial en el archivo LICENSE antes de producción.
- La model card advierte que GPQA se empleó en la selección de configuración, por lo que la cifra de 90,2 % puede estar parcialmente sobreajustada; la estimación restringida a ítems no usados es +7,48 % sobre el stock.
- Requisitos de hardware extremos (repositorio de 1.561,4 GB): inviable para la mayoría de entornos de desarrollo.
- El soporte de tool calling y agentes no está documentado formalmente; las pruebas de AgentDojo son de seguridad, no de funcionalidad.
- El modelo depende de `custom_code` y de cuantización MXFP4/NVFP4, lo que puede limitar la portabilidad a frameworks de inferencia estándar.

## Enlaces

- Hugging Face: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED
- Modelo base: https://huggingface.co/MoonshotAI/Kimi-K3.1-Pro
- Modelo base NVFP4: https://huggingface.co/nvidia/Kimi-K3.1-Pro-NVFP4
- Licencia: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/LICENSE
- Registro de publicación: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/RELEASE_RECORD.md
- Aviso de NVIDIA: https://huggingface.co/OBLITERATUS/Kimi-K3.1-Pro-OBLITERATED/blob/main/Notice.txt
- Proveedor de cómputo y alojamiento: https://venice.ai/

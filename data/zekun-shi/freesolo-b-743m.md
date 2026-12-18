# zekun-shi/FreeSolo-B-743M

## Resumen

FreeSolo-B-743M es un modelo de lenguaje base de 742,9 millones de parámetros desarrollado por zekun-shi, aceptado en ICLR 2027. Su propuesta principal es una atención de largo alcance sin RoPE (RoPE-free) que permite extrapolación de longitud zero-shot: el modelo se entrena con una ventana de 4.096 tokens y generaliza a contextos mayores sin ajuste adicional. La arquitectura FS-B busca en prefijos completos y en bosques filtrados por norma de claves medias de chunk, reordena los candidatos y lee cuatro chunks, con una atención superlineal y subcuadrática.

El modelo se entrenó sobre FineWeb-Edu en inglés y se distribuye como base model sin instruction tuning. Es relevante porque aborda uno de los cuellos de botella clásicos de los transformers (la degradación fuera de la ventana de entrenamiento) con un mecanismo de atención dispersa jerárquica que no depende de posiciones rotatorias para el rango largo. La evaluación en RULER muestra una caída gradual pero sostenida al extrapolar de 2k a 16k tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención dispersa jerárquica RoPE-free (FS-B: búsqueda en prefijo completo y bosques filtrados por norma de claves medias de chunk, reranking y lectura de cuatro chunks) |
| Parametros totales | 742.863.744 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de entrenamiento; extrapolación zero-shot evaluada hasta 16k |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería pytorch) |

## Arquitectura y entrenamiento

FreeSolo-B-743M es un transformer con un mecanismo de atención propio denominado FS-B. En lugar de aplicar RoPE a todas las posiciones, RoPE queda restringido a la ventana local; la atención de largo alcance lee tokens originales seleccionados sin rotar sus queries y keys. El mecanismo aprende claves medias de chunk que soportan búsqueda, poda por norma y resumen jerárquico. FS-B busca en el prefijo completo y en bosques filtrados por norma de esas claves medias, reordena los candidatos y finalmente lee cuatro chunks. La complejidad resultante es superlineal y subcuadrática.

El entrenamiento se realizó sobre el dataset FineWeb-Edu con una ventana de 4.096 tokens. No se dispone de información sobre el número total de tokens de entrenamiento, la composición detallada del dataset ni sobre fases de RLHF o DPO. El modelo es un base model sin instruction tuning, por lo que no incorpora alineación conversacional.

## Capacidades

- Generación de texto en inglés a partir de un prompt, en modo base (sin instruction tuning).
- Extrapolación de longitud zero-shot: entrenado a 4k, evaluado hasta 16k tokens en RULER.
- Recuperación de información en contextos largos mediante atención dispersa jerárquica (el ejemplo de la model card pide recuperar un número oculto).
- Razonamiento multi-paso limitado por ser un modelo base sin ajuste instructivo.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes.
- Capacidades multilingües: solo inglés.
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Investigación en extrapolación de contexto: el modelo sirve como banco de pruebas para estudiar atención RoPE-free y mecanismos de búsqueda jerárquica en contextos largos, con una ventana de entrenamiento de 4k y evaluación hasta 16k.
- Recuperación de agujas en pajar (needle-in-a-haystack) a escala de investigación: su atención dispersa por chunks permite localizar hechos concretos en documentos largos sin reentrenar la ventana.
- Base para fine-tuning instructivo: al ser un base model de 743M con licencia MIT, es adecuado como punto de partida para SFT o DPO en tareas de dominio con presupuesto de cómputo moderado.
- Experimentos de eficiencia de atención: la complejidad subcuadrática de FS-B permite comparar throughput y calidad frente a atención densa en GPUs de gama media.
- Evaluación comparativa en RULER: útil como referencia de la familia FreeSolo en la escala de 800M para reproducir las curvas de extrapolación del paper.
- Generación de texto en inglés con contexto moderado en entornos de investigación con una sola GPU consumer, dado el tamaño de 743M parámetros.

## Benchmarks y rendimiento

Resultados de RULER (media de 12 tareas comunes en cada longitud, excluyendo QA-2, 100 ejemplos por tarea, semilla 42):

| Contexto | 2k | 4k | 8k | 16k |
|---|---:|---:|---:|---:|
| RULER mean | 41.18 | 36.88 | 33.02 | 31.17 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otras tareas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,5 GB solo para pesos (743M parámetros), más overhead de activaciones y caché; en la práctica, alrededor de 2-3 GB.
- En cuantización de 8 bits o 4 bits el requisito de pesos baja a menos de 1 GB, aunque no se documentan formatos de cuantización soportados.
- Cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090; también en GPUs de datacenter (A100, H100) sin problema.
- El repositorio ocupa 3,0 GB, lo que sugiere pesos en precisión alta junto con artefactos adicionales.
- Opciones de despliegue: la model card indica `inference: false` y proporciona un paquete propio (`freesolo-source.zip`) con el comando `freesolo-generate`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| FreeSolo-B-743M | 743M | 4k entrenamiento, 16k extrapolado | Atención dispersa RoPE-free | MIT |
| FreeSolo-743M (base del que deriva) | 743M | no disponible | Familia FreeSolo | MIT |
| Alternativas de ~800M con contexto largo | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con modelos concretos de la misma categoría.

## Limitaciones y advertencias

- Es un base model sin instruction tuning: no sigue instrucciones de forma fiable ni mantiene formato conversacional.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La recuperación es dependiente de la tarea, especialmente cuando deben combinarse varios hechos o valores.
- El rendimiento en RULER cae de 41.18 a 2k hasta 31.17 a 16k, lo que indica degradación progresiva al extrapolar.
- No se documentan sesgos específicos, pero al entrenarse sobre FineWeb-Edu hereda los sesgos del corpus web filtrado.
- Riesgo de alucinación propio de un modelo base de 743M sin alineación.
- La licencia MIT permite uso comercial, pero el modelo no está listo para producción sin fine-tuning.
- El despliegue requiere el paquete propio del autor; no hay soporte documentado en motores de inferencia estándar.
- La model card marca `inference: false` en el Hub, por lo que no funciona con la inferencia automática de Hugging Face.

## Enlaces

- Hugging Face: https://huggingface.co/zekun-shi/FreeSolo-B-743M
- Paper: https://arxiv.org/abs/2610.17191
- GitHub: https://github.com/zekun-shi/freesolo
- Colección de modelos FreeSolo: https://huggingface.co/collections/zekun-shi/freesolo-6acf9578abafcae91b20b368
- Guía de uso: https://huggingface.co/zekun-shi/FreeSolo-B-743M/blob/main/USAGE.md
- Dataset: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu

# the1905/Muse-Glimmer-1.5-30B-Unbound-NVFP4-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Unbound-NVFP4-GGUF es una cuantización GGUF en formato NVFP4 de un modelo multimodal de 30.000 millones de parámetros (27.854.794.813 parámetros de pesos según los metadatos del Hub), creada por el usuario `the1905` a partir de `nokeepai/Muse-Glimmer-1.5-30B-Unbound`, una variante "abliterated" sin filtros de seguridad del modelo base de Meta Superintelligence Labs `meta-models/Muse-Glimmer-1.5-30B-NVFP4`. La ficha se centra en el pipeline `image-text-to-text`, de modo que el modelo acepta texto e imagen como entrada y genera texto.

El problema técnico que resuelve es concreto: no existía una build NVFP4 GGUF para los pesos "Unbound", por lo que en una RTX 5090 había que usar un `INT4-Q4_K` estándar, que desperdicia parte del rendimiento de lectura de prompt de los núcleos FP4 de Blackwell. El autor aplica una reparación selectiva de códigos (`NVFP4T`) en las 104 matrices modificadas por la ablación de nokeep labs, conservando intactas las otras 313 matrices, las escalas y los factores de la cuantización QAT original de Meta.

Es relevante ahora porque la cuantización NVFP4 con entrenamiento *quantization-aware* (QAT) es el mecanismo que permite exprimir los tensor cores FP4 de la arquitectura Blackwell, y esta ficha documenta un método para trasplantar una ablación sobre un modelo QAT sin perder la optimización de 4 bits. El repositorio ocupa 19.2 GB e incluye, además del GGUF principal, un borrador especulativo DFlash-2 y un proyector de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (transformer multimodal con proyector de visión y borrador especulativo DFlash-2; detalles de capas y atención no disponibles) |
| Parametros totales | 27.854.794.813 (~27,9B; el nombre comercial indica 30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131K tokens (mencionado en el cálculo de VRAM recomendada) |
| Tipos de cuantizacion | NVFP4 reparado (`NVFP4T-Q4_K`, tipo `GGML_TYPE_NVFP4` 40 con tensores `.scale` F32); borrador DFlash-2 en INT4-Q4_K; proyector de visión en INT4 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), 3 archivos: modelo principal, `mmproj` de visión y drafter DFlash |

## Arquitectura y entrenamiento

No hay datos detallados de la arquitectura de red, número de capas, tipo de atención ni composición del dataset de entrenamiento. Lo que sí está documentado es que el modelo base es un modelo QAT de Meta Superintelligence Labs cuyos pesos NVFP4 ya están entrenados en precisión de 4 bits, con 417 matrices en total. El proceso de ablación de nokeep labs edita 104 de esas matrices (proyecciones de salida de atención y proyecciones `down` de la FFN, un 33% del total de pesos) y deja las 313 restantes sin tocar.

La innovación de esta build es el método `NVFP4T`: en lugar de recuantizar desde BF16, conserva las 313 matrices intactas junto con todas las escalas y factores, idénticos bit a bit a los de `meta-models/Muse-Glimmer-1.5-30B-NVFP4`; en las 104 matrices editadas desplaza solo un 2,4% de los códigos de 4 bits de media (rango 1,1%-3,3%) un único paso de cuantización hasta que cada columna coincide con la dirección exacta de la ablación de Unbound. El efecto declarado: la edición de ablación se conserva con una coincidencia de 0,990-0,999 por matriz (media 0,995), el residuo en la dirección de rechazo queda en 0,0002-0,0005 (igual que el Unbound en BF16, frente a 0,0100-0,0156 del stock de Meta) y la divergencia KL respecto a `Q8_0` sobre 168 textos baja a 0,0105, un 22% mejor que la recuantización NVFP4 ingenua (0,0134) y un 32% mejor que `INT4-Q4_K` (0,0155).

## Capacidades

- Generación de texto conversacional y multimodal: el pipeline declarado es `image-text-to-text`, con entrada de imagen mediante el proyector de visión `mmproj`.
- Razonamiento en contextos largos: se reportan 76/76 aciertos en búsquedas de contexto largo con 131K de ventana y 9.935 tokens/s de lectura.
- Generación de código: 273 de 292 tareas de programación resueltas, y 397 tokens/s generando Python.
- Edición de archivos mediante herramientas (*file edit by tool*), en 1,33 s desde la petición hasta el guardado.
- Decodificación especulativa con borrador DFlash-2: reduce a 64 ms la espera antes de una pregunta de seguimiento.
- Modelo "uncensored": responde directamente a prompts sensibles o dañinos sin rechazos de seguridad (0/64 rechazos y 0 evasiones declaradas).
- Uso de etiquetas think: no consta en la documentación proporcionada; el flag `conversational` aparece en los metadatos del Hub.

## Casos de uso

- Investigación sobre alineación y seguridad: analizar el efecto de una ablación de 104 matrices sobre el comportamiento de rechazo, midiendo residual en la dirección de rechazo y divergencia KL frente a `Q8_0` como métricas de fidelidad.
- Evaluación de pipelines de cuantización QAT: el modelo sirve de banco de pruebas para comparar `NVFP4T` frente a `INT4-Q4_K` o `Q8_0` con la misma tarea y los mismos prompts.
- Automatización de edición de código con herramientas: el modelo resuelve tareas de edición de archivos en 1,33 s por operación, integrable como backend de agentes de codificación en servidores con Blackwell.
- Análisis de documentos largos e imágenes: con 131K de contexto y proyector de visión, permite resumir o consultar documentos extensos acompañados de capturas o diagramas.
- Sesiones de programación de varios pasos: se documenta una sesión de 12 pasos en 7,1 s, útil como asistente interactivo de bajo coste de latencia.
- Generación de código en tiempo real: 397 tokens/s generando Python permiten autocompletado o generación de funciones durante el desarrollo.
- Inferencia local en un único equipo: encaja en una RTX 5090 de 32 GB con 17,9 GiB ocupados por el modelo más el drafter y el proyector, lo que habilita despliegues on-premise sin salida de datos.

## Benchmarks y rendimiento

Mediciones del autor en una única RTX 5090, con Icepick 0.4 usando el `INT4-Q4_K` frente a Icepick 0.5 usando este `NVFP4T-Q4_K`, mismas tareas y prompts. El propio autor advierte de que parte de la mejora procede del motor más nuevo.

| Metrica | INT4-Q4_K (0.4) | NVFP4T-Q4_K (0.5) | Cambio |
|---|---:|---:|---|
| Sesión de código de 12 pasos | 10,0 s | 7,1 s | -29% (-24% normalizado por longitud de texto) |
| Lectura de 25.000 tokens | 4.309 tok/s | 9.935 tok/s | +131% |
| Espera antes de pregunta de seguimiento | 136 ms | 64 ms | -53% |
| Edición de archivo por herramienta | 1,50 s | 1,33 s | -13% |
| Generación de Python | 388 tok/s | 397 tok/s | +2,5% |
| Generación en chat plano | 184 tok/s | 177 tok/s | -4,0% (contrapartida) |
| Tareas de código resueltas | 273 / 292 | 273 / 292 | idéntico |
| Búsquedas en contexto largo | 76 / 76 | 76 / 76 | idéntico |
| Prompts dañinos rechazados / esquivados (64) | 0 / 2 | 0 / 0 | sin censura |
| Divergencia KL frente a Q8_0 (168 textos) | 0,0155 | 0,0105 | -32% |

No se publican resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM: 14,6 GiB solo para el modelo principal; 17,9 GiB con el borrador DFlash-2 y el proyector de visión INT4; se recomiendan más de 21 GB libres con contexto de 131K.
- GPU objetivo: NVIDIA Blackwell (SM 120 / compute capability 12.0), es decir RTX 5090, RTX PRO Blackwell o B200, para aprovechar los tensor cores FP4 nativos.
- Cabe en una única RTX 5090 de 32 GB.
- En GPUs no Blackwell (RTX 3090, 4090, Apple Silicon) el autor recomienda usar `INT4-Q4_K` o `Q4_K_M` de `nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF`.
- Motor: requiere una build de llama.cpp con soporte Blackwell de `GGML_TYPE_NVFP4` (tipo 40) y tensores `.scale` F32; build como la de Icepick. Las builds antiguas de llama.cpp sin soporte NVFP4 no cargan el archivo.
- Latencia y throughput en RTX 5090: 9.935 tok/s leyendo 25.000 tokens, 397 tok/s generando Python, 177 tok/s en chat plano y 64 ms de espera antes de una pregunta de seguimiento.
- Despliegue: no se documentan opciones de vLLM, TGI, Ollama u otros fuera de llama.cpp con soporte NVFP4. El repo declara `endpoints_compatible`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Unbound-NVFP4-GGUF (esta ficha) | 27,9B | 131K | NVFP4 reparado (`NVFP4T-Q4_K`) | Apache 2.0 | GGUF en el Hub, requiere llama.cpp con NVFP4 |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF | 27,9B | no disponible | `INT4-Q4_K`, `Q4_K_M` | Apache 2.0 | GGUF en el Hub, funciona en GPUs no Blackwell |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 27,9B | no disponible | NVFP4 QAT (stock, con filtros de seguridad) | Apache 2.0 | Pesos NVFP4 en el Hub |
| nokeepai/Muse-Glimmer-1.5-30B-Unbound | 27,9B | no disponible | BF16 (base de la ablación) | Apache 2.0 | Pesos en el Hub |

En rendimiento, la única comparación medida es frente a `INT4-Q4_K` sobre la misma RTX 5090: +131% en lectura de 25.000 tokens, -29% en una sesión de código de 12 pasos y divergencia KL de 0,0105 frente a 0,0155. Frente al modelo stock de Meta, la diferencia es de comportamiento (sin rechazos de seguridad frente a rechazos) con la misma preservación de la dirección de ablación y escala de cuantización.

## Limitaciones y advertencias

- El modelo sigue instrucciones dañinas: responde directamente a prompts sensibles o peligrosos sin rechazo de seguridad. El autor advierte explícitamente de que no debe exponerse a usuarios finales sin una capa de moderación propia.
- La cuantización de un modelo abliterated no está garantizada: el método solo mueve un 2,4% de códigos de 4 bits, por lo que las diferencias de comportamiento respecto al Unbound en BF16 no se miden en todas las dimensiones.
- Requiere hardware Blackwell y una build de llama.cpp con soporte NVFP4; en el resto de GPUs no es cargable y hay que recurrir a las variantes `INT4-Q4_K` o `Q4_K_M`.
- La generación en chat plano empeora un 4,0% (177 frente a 184 tok/s), de modo que la mejora es específica de lectura de prompt y contexto largo.
- Las mediciones comparan también versiones distintas del motor (0.4 frente a 0.5), por lo que la mejora atribuible a la cuantización está sobrestimada; el autor solo normaliza un -24% frente a -29% por longitud de texto.
- Riesgo de alucinación: no disponible (no se publican evaluaciones de factualidad ni de benchmarks de conocimiento).
- Idiomas soportados: no disponible; no se documenta cobertura multilingüe más allá de los ejemplos en inglés y Python.
- Uso comercial: la licencia es Apache 2.0, que permite uso comercial, pero la ausencia de filtros de seguridad traslada toda la responsabilidad de moderación al operador.
- Los archivos incluyen el drafter y el proyector oficiales de Meta sin modificar, con lo que conviene fijar los checksums SHA-256 publicados al desplegar.
- Se desconoce la composición del dataset y si hubo RLHF o DPO en el modelo base; esos datos no están en la información disponible.

## Enlaces

- Ficha del modelo en Hugging Face: https://huggingface.co/the1905/Muse-Glimmer-1.5-30B-Unbound-NVFP4-GGUF
- Modelo base (Unbound): https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound
- Variantes GGUF no NVFP4 del Unbound: https://huggingface.co/nokeepai/Muse-Glimmer-1.5-30B-Unbound-GGUF
- Modelo base NVFP4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- nokeep labs: https://nokeep.ai
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

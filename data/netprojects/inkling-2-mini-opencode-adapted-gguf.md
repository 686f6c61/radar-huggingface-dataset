# netprojects/Inkling-2-Mini-opencode-adapted-GGUF

## Resumen

Inkling 2 Mini OpenCode-adapted GGUF es una distribución cuantizada del modelo multimodal Inkling 2 Mini de Thinking Machines Lab, publicada por el usuario netprojects. El modelo parte del checkpoint base de Thinking Machines, incorpora un adaptador LoRA orientado a OpenCode (entorno de programación asistida por agentes) desarrollado por Harness Hub y ha sido fusionado y cuantizado a formato GGUF para su uso con llama.cpp y derivados. Se trata, por tanto, de una variante lista para inferencia local con soporte de imagen y texto.

Con aproximadamente 26.070 millones de parámetros, el modelo mantiene la arquitectura del base original, del cual no se detallan especificaciones técnicas en la información disponible. La relevancia de esta ficha radica en que ofrece pesos GGUF ya fusionados con el adaptador, eliminando la necesidad de aplicar adaptadores por separado, e incluye cuantizaciones desde Q2_K (10,86 GB) hasta Q5_K_M (19,91 GB), además de un proyector de visión BF16 independiente de 0,64 GB necesario para entrada de imágenes.

La licencia Apache 2.0 facilita su adopción comercial, aunque la información publicada se limita a detalles de cuantización y a una prueba de humo de visión; no se han publicado benchmarks de calidad ni validaciones de uso de herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base multimodal image-text-to-text; detalles no publicados) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q2_K, IQ3_XXS, Q3_K_M, Q4_K_M, Q5_K_M (más proyector de visión BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Inkling 2 Mini (tipo de transformer, uso de MoE, mecanismos de atención o composición del dataset de entrenamiento). Lo que sí documenta la model card es el proceso de esta distribución: se fusionó un adaptador LoRA F16 de OpenCode (revisión GGUF `4b8e61ec...`) sobre el checkpoint BF16 de ggml-org (`0bdc5806...`) antes de la cuantización. El registro de fusión indica 96 proyecciones adaptadas, y el proyector de visión se mantiene sin cambios respecto al BF16 original de ggml-org.

Las cuantizaciones IQ3_XXS y Q2_K se generaron con una importance matrix calibrada sobre el checkpoint fusionado. Las cinco cuantizaciones superaron una prueba de humo de imagen única en `llama-mtmd-cli` 1.1.0 (build 12774), identificando correctamente un cuadrado rojo y un círculo azul. El autor advierte explícitamente que esta prueba no constituye una validación de cliente OpenCode, de uso de herramientas ni un benchmark de calidad. Se reportan además valores de perplejidad en texto sobre 24 fragmentos reservados: Q3_K_M 9,15, IQ3_XXS 9,26 y Q2_K 9,46 (menor es mejor).

## Capacidades

- Generación de texto conversacional en formato multimodal (entrada de imagen y texto, salida de texto).
- Procesamiento de imágenes mediante el proyector de visión BF16 incluido por separado.
- Adaptación específica al entorno OpenCode (harness de programación asistida), fruto de la fusión del LoRA correspondiente.
- Soporte de tool calling y agentes: no validado ni documentado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación local con OpenCode: el modelo incorpora el adaptador de Harness Hub pensado para este harness, por lo que puede emplearse como backend de un agente de código en local sin necesidad de aplicar adaptadores adicionales.
- Descripción y análisis de imágenes en local: con el proyector BF16 y una cuantización Q4_K_M o superior, permite tareas de image-to-text (descripción, OCR aproximado, respuesta a preguntas sobre imágenes) en hardware de consumo.
- Prototipado de pipelines multimodales con llama.cpp: la disponibilidad de cinco niveles de cuantización permite ajustar el equilibrio entre precisión y memoria según el hardware disponible.
- Despliegue en entornos con recursos limitados: la variante Q2_K (10,86 GB) posibilita ejecutar un modelo de ~26B en GPUs de 12-16 GB de VRAM, a costa de mayor perplejidad (9,46 frente a 9,15 de Q3_K_M).
- Evaluación comparativa de cuantizaciones: los valores de perplejidad publicados permiten seleccionar la cuantización adecuada para un presupuesto de memoria concreto.
- Integración en aplicaciones de escritorio o servidores sin GPU de datacenter: el formato GGUF es compatible con llama.cpp, Ollama y otros runners ligeros, facilitando su empaquetado en herramientas locales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos publicados son de perplejidad en texto:

| Cuantizacion | Perplejidad (24 fragmentos, menor es mejor) | Tamano |
|---|---|---|
| Q3_K_M | 9,15 | 13,72 GB |
| IQ3_XXS | 9,26 | 11,75 GB |
| Q2_K | 9,46 | 10,86 GB |
| Q4_K_M | No disponible | 17,48 GB |
| Q5_K_M | No disponible | 19,91 GB |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo más overhead. Q2_K ~10,86 GB, IQ3_XXS ~11,75 GB, Q3_K_M ~13,72 GB, Q4_K_M ~17,48 GB, Q5_K_M ~19,91 GB; añadir ~0,64 GB para el proyector de visión si se usa entrada de imagen.
- GPU recomendadas: no especificadas por el autor. Por tamaño, Q2_K e IQ3_XXS encajan en GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 Ti Super); Q4_K_M y Q5_K_M requieren 20-24 GB (RTX 3090, RTX 4090) o GPUs de datacenter (A100, H100).
- Cabe en GPU consumer: sí, en función de la cuantización elegida (ver arriba).
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli`, `llama-server`), y por compatibilidad GGUF, otros runners basados en llama.cpp como Ollama o LM Studio (no validados explícitamente por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- No se han publicado benchmarks de calidad, evaluaciones de tool calling ni validaciones como cliente OpenCode; la única prueba documentada es una de humo de imagen con dos formas geométricas.
- La prueba de visión superada no garantiza un rendimiento fiable en tareas visuales complejas (OCR, gráficos, documentos).
- El adaptador OpenCode se ha fusionado en los pesos; no debe aplicarse un adaptador separado sobre estas cuantizaciones.
- La perplejidad aumenta en las cuantizaciones más agresivas (Q2_K 9,46 frente a Q3_K_M 9,15), lo que puede degradar la calidad en tareas sensibles.
- Sesgos conocidos: no disponibles; al no documentarse el dataset de entrenamiento del modelo base, no es posible evaluar sesgos.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.
- Idiomas soportados: no disponibles; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto: no disponible; el ejemplo de la model card usa `-c 4096`, pero no confirma el máximo del modelo.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo `LICENSE` del repositorio y las condiciones del modelo base de Thinking Machines Lab.
- El repositorio tiene 650 descargas y 0 likes en el momento de la consulta, lo que indica una adopción aún muy limitada y escasa validación por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-opencode-adapted-GGUF
- Modelo base (Thinking Machines Lab): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo con adaptador (Harness Hub): https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted
- Checkpoint BF16 de ggml-org (referencia en la model card): https://huggingface.co/ggml-org (revisión `0bdc580634ceac4c4d921f452777bf44228de9af`)

# WootzappLab/fara-9b-baseline-eval

## Resumen

Fara 1.5-9B baseline eval es un repositorio de preservación y reproducibilidad publicado por WootzappLab que contiene una copia exacta del checkpoint `microsoft/Fara1.5-9B`, fijado a la revisión `1a93677cd89d5601bc2ed759791e981f3a520032`. No se trata de un modelo nuevo ni de un fine-tune: los pesos son un espejo byte a byte del checkpoint original de Microsoft, y el autor lo declara explícitamente. Su función es servir como referencia congelada para dos evaluaciones baseline de un agente de navegador basado en DOM (denominadas W8), de modo que los resultados publicados puedan auditarse y reproducirse sin depender de que el repositorio upstream cambie.

El modelo subyacente es un transformer multimodal de 9.409.813.744 parámetros (9,4 mil millones) orientado a computer use y automatización de navegador: recibe imagen y texto y produce texto, incluyendo acciones estructuradas sobre el DOM. El contexto máximo configurado en la evaluación es de 32.768 tokens, con pesos en BF16 y una ventana de inferencia servida mediante vLLM 0.19.1 sobre una única NVIDIA H100 de 80 GB.

La relevancia de este repositorio es metodológica más que de modelado: documenta con hashes SHA256 el checkpoint, el adaptador DOM desplegado, el script de serving, el harness de navegador, las revisiones de los datasets de tareas y los artefactos de evaluación. Para investigadores que comparan agentes de navegador, proporciona una línea base inmutable con métricas Pass@1 publicadas (6,67 % en 90 tareas y 20,0 % en 40 tareas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), tag de librería `qwen3_5`; detalles internos no disponibles en la información proporcionada |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (maximum model length en la configuración de serving) |
| Tipos de cuantizacion | no disponible en el repositorio; los pesos se publican en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), más tokenizer, processor y chat template |
| Modelo base | microsoft/Fara1.5-9B (revisión 1a93677cd89d5601bc2ed759791e981f3a520032) |
| Pipeline | image-text-to-text |
| Tipo de KV-cache | BF16 (vLLM `auto`) |
| Tensor parallel size | 1 |
| Runtime de referencia | vLLM 0.19.1, PyTorch 2.10.0, Transformers 5.6.2 |
| Hardware de referencia | 1x NVIDIA H100 80 GB HBM3 |
| Tamano del repo | 18,8 GB |
| Descargas / likes | 14 / 1 |

## Arquitectura y entrenamiento

El repositorio no entrena ni ajusta nada: es un espejo del checkpoint de Microsoft Fara 1.5-9B, con los mismos ficheros de configuración, tokenizer, processor, chat template y pesos safetensors. La arquitectura corresponde a la familia indicada por el tag `qwen3_5`, un transformer multimodal que acepta entrada de imagen y texto y genera texto; la información disponible no detalla número de capas, dimensión oculta, mecanismo de atención ni composición del dataset de preentrenamiento o de alineación del modelo original.

La innovación técnica documentada aquí no está en el modelo sino en el contrato de evaluación. El adaptador DOM desplegado traduce el contrato OpenAI Responses del grabador al endpoint de inferencia de Fara sin modificar los pesos, y se publican las identidades de blob Git y los hashes LFS de cada fichero del checkpoint (`CHECKPOINT_FILES.json`), un manifiesto legible por máquina (`MANIFEST.json`), una recepción de procedencia (`PROVENANCE.md`) y checksums del propio metadata de reproducibilidad (`CHECKSUMS.sha256`). Se fijan además las revisiones del harness (`tokenbender/w8-cua-bench`, rama `environment-work`) y de los datasets de tareas.

## Capacidades

- Generación de texto multimodal: entrada de imagen y texto, salida de texto.
- Computer use y automatización de navegador: el modelo está orientado a operar interfaces web y emitir acciones sobre el DOM.
- Razonamiento multi-paso orientado a tareas: la evaluación mide ejecución de tareas completas en un navegador, no respuestas de un turno.
- Conversación multi-turno: pipeline etiquetado como `conversational` y chat template incluido en el repositorio.
- Integración con endpoints compatibles con la API de OpenAI Responses a través del adaptador DOM del harness (no es una capacidad del checkpoint en sí, sino de la integración de serving).
- Tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponibles; el repositorio no declara idiomas.
- Modo thinking, visión adicional, audio: no disponibles en la información proporcionada.

## Casos de uso

- Reproducción de baselines de agentes de navegador: cargar este checkpoint con la revisión fijada y el harness `w8-cua-bench` permite replicar exactamente las métricas Pass@1 publicadas (6,67 % en 90 tareas, 20,0 % en 40 tareas), lo que es útil para comparar nuevos adaptadores DOM contra una referencia estable.
- Auditoría de resultados publicados: los artefactos incluyen grabaciones crudas, logs, rúbricas, salidas del verificador y manifiestos de integridad, de modo que un revisor puede reconstruir por qué una tarea se marcó como aprobada, fallida o con error de ejecución.
- Control experimental en investigación de computer use: al ser un espejo sin fine-tune, sirve como condición de control frente a variantes ajustadas, aislando el efecto del adaptador o del prompt del efecto del aprendizaje.
- Evaluación de infraestructura de serving: con una configuración de referencia conocida (vLLM 0.19.1, una H100, tensor parallel 1, contexto 32.768), se puede medir si un cambio de runtime o de versión de Transformers altera la tasa de éxito del agente.
- Desarrollo de harness y verificadores: los datasets `cua-bench` y `cua-bench-baseline-40` con revisiones fijas permiten iterar sobre el verificador sin que cambien las tareas de entrada.
- Docencia y divulgación sobre agentes web: un checkpoint público con licencia MIT y artefactos completos facilita demostrar cómo se mide un agente de navegador de extremo a extremo, incluyendo el tratamiento de errores de ejecución en el denominador.

## Benchmarks y rendimiento

Los únicos resultados publicados son las dos evaluaciones baseline del agente de navegador sobre el harness W8, no benchmarks académicos estándar (MMLU, HumanEval, GSM8K no aparecen en la información disponible).

| Evaluación | Tareas | Aprobadas | Fallos verificados | Errores de ejecución | Errores de infraestructura | Pass@1 | Pass rate sobre tareas verificadas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Baseline 90 tareas (2026-09-25) | 90 | 6 | 60 | 24 | 0 | 6,67 % | 9,09 % |
| Baseline 40 tareas (2026-09-28) | 40 | 8 | 24 | 8 | 0 | 20,0 % | 25,0 % |

Los errores de ejecución se mantienen en el denominador en ambas evaluaciones, lo que hace que el Pass@1 publicado sea conservador respecto a la tasa sobre tareas verificadas. No se han publicado resultados de benchmarks académicos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18,8 GB solo para pesos (9,41 mil millones de parámetros a 2 bytes), más KV-cache y activaciones; el despliegue de referencia usa una H100 de 80 GB con contexto de 32.768 tokens.
- GPU recomendadas: NVIDIA H100 80 GB HBM3 es la configuración validada. Por tamaño de pesos, cabría en A100 40 GB y A100 80 GB, aunque no se documenta en la información disponible.
- GPU de consumo: los pesos en BF16 no caben en GPUs de 24 GB; se requeriría cuantización (no publicada en este repositorio) para intentarlo en una RTX 4090. No hay datos de cuantización disponibles.
- Opciones de despliegue: vLLM 0.19.1 es el runtime documentado, con tensor parallel size 1 y KV-cache BF16. Otros runtimes (llama.cpp, Ollama, TGI) no están documentados en la información disponible.
- Latencia y throughput: no disponibles. La evaluación se ejecuta sobre un único H100 con una instancia GCP concreta, pero no se publican métricas de tokens por segundo ni latencia por acción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WootzappLab/fara-9b-baseline-eval | 9,41 B | 32.768 tokens | Espejo de evaluación para agente de navegador | MIT | Hugging Face, 14 descargas |
| microsoft/Fara1.5-9B | 9,41 B (mismo checkpoint) | 32.768 tokens en la configuración de evaluación | Computer use / automatización de navegador | MIT | Hugging Face (upstream) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es contra el propio upstream: este repositorio no aporta pesos distintos, solo una revisión congelada con metadatos de procedencia. No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo nuevo: cualquier mejora de calidad debe buscarse en `microsoft/Fara1.5-9B`; aquí solo hay una copia fijada.
- Rendimiento absoluto bajo en las evaluaciones publicadas: Pass@1 de 6,67 % en 90 tareas y 20,0 % en 40 tareas; no debe interpretarse como un agente de navegador listo para producción.
- Alta proporción de errores de ejecución (24 de 90 y 8 de 40): parte del fallo puede atribuirse a la integración, no al modelo, y el Pass@1 los incluye en el denominador.
- Sesgos conocidos: no documentados en la información disponible; al ser un espejo, hereda los del checkpoint original de Microsoft, cuya model card no se ha consultado aquí.
- Riesgo de alucinación: no cuantificado en la información disponible; en tareas de computer use, una acción alucinada puede tener efectos reales sobre el navegador y los sistemas accedidos.
- Idiomas: no declarados; no hay garantía de comportamiento multilingüe.
- Contexto limitado a 32.768 tokens en la configuración de serving; tareas con DOM o historial más largos requerirían truncado o estrategias de resumen no documentadas.
- Licencia MIT en los pesos, pero el uso comercial debe verificarse contra la model card del upstream y contra las licencias de los datasets y del harness, que se distribuyen en repositorios separados.
- Repositorio de bajo uso (14 descargas, 1 like): no hay evidencia de validación comunitaria independiente de los resultados.
- El adaptador DOM y el script de serving se referencian por SHA256 pero su código no forma parte de este repositorio de modelo; la reproducibilidad depende de que esos artefactos sigan accesibles.

## Enlaces

- Repositorio del modelo: https://huggingface.co/WootzappLab/fara-9b-baseline-eval
- Modelo base: https://huggingface.co/microsoft/Fara1.5-9B
- Artefactos de la evaluación de 90 tareas: https://huggingface.co/datasets/WootzappLab/fara-baseline-artifact/tree/eval-fara15-dom-baseline
- Artefactos de la evaluación de 40 tareas: https://huggingface.co/datasets/WootzappLab/Fara-40-baseline-artifact/tree/eval-fara15-fresh-40-provenance-complete
- Dataset de tareas: https://huggingface.co/datasets/WootzappLab/cua-bench
- Dataset de tareas baseline-40: https://huggingface.co/datasets/WootzappLab/cua-bench-baseline-40
- Harness de evaluación: https://github.com/tokenbender/w8-cua-bench/tree/environment-work

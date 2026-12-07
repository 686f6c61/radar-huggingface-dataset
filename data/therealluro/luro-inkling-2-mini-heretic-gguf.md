# therealluro/Luro-Inkling-2-Mini-Heretic-GGUF

## Resumen

Luro-Inkling-2-Mini-Heretic-GGUF es una cuantización GGUF híbrida del modelo DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI, publicada por el usuario therealluro. El modelo base es a su vez un fine-tune "abliterated" (sin censura) del modelo thinkingmachines/Inkling-2-Mini, de 26.070 millones de parámetros y arquitectura de mezcla de expertos (MoE). El objetivo de esta publicación es preservar el comportamiento del modelo original en formato NVFP4 nativo, manteniendo en precisión exacta las partes que el fine-tune Heretic modificó, de modo que quepa en una GPU de 12 GB.

La propuesta técnica es un GGUF híbrido de 5,9 bits por peso (bpw) que combina los pesos NVFP4 originales del modelo con correcciones exactas para los 262 expertos editados por el fine-tune, distribuidas en un fichero LoRA adicional (`luro.lora.gguf`) que debe cargarse obligatoriamente. Según el autor, el resultado conserva el 97,7 % de los siguientes tokens idénticos respecto al modelo completo en BF16, con una divergencia KL de 0,0044.

El modelo está orientado a generación de texto, razonamiento con modo thinking, escritura creativa sin restricciones y programación, con soporte declarado para inglés y chino. La licencia es Apache 2.0. La publicación se marca explícitamente como "work in progress" y requiere una build de llama.cpp con soporte para la arquitectura `inkling2_loop` y para NVFP4.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con capas medias en bucle (`inkling2_loop`) |
| Parámetros totales | 26.070.390.272 (26,07 mil millones) |
| Parámetros activos | no disponible |
| Longitud de contexto | 65.536 tokens (configuración recomendada con `-c 65536`) |
| Tipos de cuantización | NVFP4 híbrido, 5,9 bpw; fichero LoRA auxiliar en GGUF |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero LoRA GGUF separado) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Inkling-2-Mini de thinkingmachines: un transformer de mezcla de expertos con capas intermedias que se ejecutan en bucle (tres pasadas por token según la configuración de offload indicada en la model card, capas 6 a 17). El fine-tune de DavidAU añade lo que el autor denomina "Turbo-Brilliance", con 27 modos de razonamiento, 27 modos instruct, 15 "AI Constructs", 5 "Super AI Constructs" y 21 "AGI Constructs", además de 9 modos de razonamiento de alta exigencia (Xhigh). No se dispone de información sobre el volumen de tokens de entrenamiento ni sobre la composición del dataset del fine-tune.

La innovación de esta publicación concreta es el esquema de cuantización híbrida: la mayor parte del modelo conserva los códigos NVFP4 nativos del modelo original, mientras que los 262 expertos editados por el fine-tune Heretic y las capas más sensibles al redondeo se mantienen en precisión exacta mediante un fichero LoRA que se aplica en carga. El autor reporta que, con `GGML_CUDA_MMQ_PREC=q8` (activaciones a 8 bits en lugar de 4 por defecto en GPUs Blackwell), la divergencia respecto al modelo BF16 de referencia se reduce a una KLD de 0,0044, frente a 0,0073 de una cuantización NVFP4 simple. La evaluación se realizó con unos 41.000 tokens (20 secuencias de 2.048) de código y documentación técnica usando la herramienta de divergencia KL de llama.cpp. El modelo base está marcado como "abliterated" (sin censura) y "heretic".

## Capacidades

- Generación de texto general y conversación multi-turno.
- Razonamiento explícito con modo thinking; la plantilla de chat lanza un error si se desactiva el razonamiento desde el servidor.
- Modos de razonamiento e instrucción configurables mediante comandos en el prompt (por ejemplo, `{REASON:help}` para listar los modos disponibles).
- Generación de código y explicaciones técnicas.
- Escritura creativa: ficción, relato, roleplaying y todos los géneros, sin filtros de censura.
- Comportamiento "uncensored" y "abliterated": el autor reporta cero rechazos en 6 prompts de prueba (frente a 2 rechazos en la cuantización Q4 de Unsloth).
- Soporte de plantilla Jinja (`--jinja`) y compatibilidad con endpoints OpenAI (`/v1`), lo que habilita su uso desde clientes como opencode.
- Capacidades multilingües limitadas a inglés y chino.
- No se documentan capacidades de visión, audio ni tool calling nativo en la información disponible.

## Casos de uso

- Escritura creativa y ficción sin restricciones: el modelo está afinado específicamente para relato, novela y roleplaying sin filtros de contenido, con 27 modos instruct y de razonamiento que permiten ajustar el tono y el estilo de la generación.
- Asistencia a guionistas y autores en local: al caber en una GPU de 12 GB con el esquema de offload recomendado, permite generar y revisar textos largos (hasta 65.536 tokens de contexto) en hardware de consumo sin depender de servicios en la nube.
- Programación asistida: los prompts de prueba del autor incluyen tareas de código y explicación técnica, y el modelo puede integrarse en clientes compatibles con la API OpenAI, como opencode, apuntando a un servidor local en `http://127.0.0.1:8080/v1`.
- Razonamiento multi-paso con modo thinking: útil para depuración, análisis de documentación técnica y tareas que se benefician de cadenas de razonamiento explícitas, activables mediante los modos `{REASON:...}`.
- Experimentación en investigación sobre alineación y censura: al ser un modelo "abliterated" con rechazos nulos reportados, sirve como referencia para estudiar el comportamiento de modelos sin filtros y comparar con variantes alineadas.
- Despliegue en estaciones de trabajo con una sola GPU: el autor reporta unos 34 tok/s en escritura sobre una RTX 5070 de 12 GB, lo que lo hace viable para prototipado y uso personal interactivo.
- Generación de contenido en chino e inglés: para equipos que necesiten ambas lenguas en un mismo pipeline de generación textual.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad respecto al modelo completo en BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Métrica | luro | NVFP4 simple | Unsloth Q4 (aprox.) |
|---|---|---|---|
| Mismo siguiente token | 97,7 % | 96,9 % | ~92 % |
| Diferencia KLD (menor es mejor) | 0,0044 | 0,0073 | ~0,045 |
| Rechazos (de 6 prompts) | 0 | 0 | 2 |
| Tamaño | 19,3 GB | 17,6 GB | 17,6 GB |
| Coincidencia literal media | 355 caracteres | 188 caracteres | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el autor indica que funciona en una GPU de 12 GB con el esquema de offload recomendado; con 24 GB o más se puede prescindir del offload y mantener todo el modelo en GPU.
- GPU recomendadas: RTX 5070 de 12 GB (medición reportada de ~34 tok/s en escritura); cualquier GPU con 24 GB o más permite carga completa. En GPUs Blackwell (serie RTX 50) es importante usar `GGML_CUDA_MMQ_PREC=q8`.
- Cabe en GPU de consumo: sí, en tarjetas de 12 GB o más con offload parcial de expertos a RAM del sistema.
- Opciones de despliegue: llama.cpp con soporte para `inkling2_loop` y NVFP4 (probado con la build de Unsloth `b12649-mix-c7059d6`, CUDA 13); servidor compatible con API OpenAI mediante `llama-server`.
- Configuración de offload recomendada para 12 GB: `-ot "blk\.(0|1|2|3|4|5|18|19|20|21|22|23)\.ffn_.*_exps\.=CPU"`, manteniendo en GPU las capas en bucle 6-17.
- Contexto y caché: `-c 65536 -ctk q8_0 -ctv q8_0 -fa on -ub 1024`.
- Throughput estimado: ~34 tok/s en escritura sobre RTX 5070 12 GB (dato del autor).
- Requisito crítico: cargar siempre `luro.lora.gguf` con `--lora`; sin él falta parte del fine-tune Heretic.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| luro (esta ficha) | 26,07 mil M (MoE) | 65.536 | GGUF NVFP4 híbrido + LoRA | Apache 2.0 | 97,7 % mismo token que el BF16, 19,3 GB, ~34 tok/s en RTX 5070 |
| DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI | 26,07 mil M (MoE) | no disponible | safetensors (BF16) | Apache 2.0 | Modelo de referencia completo; mayor calidad pero requiere mucha más VRAM |
| Cuantización NVFP4 simple del mismo modelo | 26,07 mil M (MoE) | no disponible | GGUF NVFP4 | Apache 2.0 | 96,9 % mismo token, KLD 0,0073, 17,6 GB |
| Cuantización Q4 de Unsloth (aprox.) | 26,07 mil M (MoE) | no disponible | GGUF Q4 | Apache 2.0 | ~92 % mismo token, KLD ~0,045, 17,6 GB, 2 rechazos en pruebas |

No se dispone de comparativas con modelos de otros autores de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Estado "work in progress": el autor advierte que es una versión temprana, aún en pruebas y sujeta a mejoras.
- Requiere una build específica de llama.cpp con soporte para `inkling2_loop` y NVFP4; las builds estándar no servirán.
- Sin el fichero LoRA cargado con `--lora`, el modelo queda incompleto y pierde parte del fine-tune Heretic.
- La plantilla de chat lanza un error si se desactiva el razonamiento; no debe usarse `--reasoning off`.
- En GPUs Blackwell es necesario `GGML_CUDA_MMQ_PREC=q8`; con el valor por defecto la divergencia respecto al modelo completo se duplica.
- Modelo "uncensored" y "abliterated": no aplica filtros de contenido, lo que implica riesgos de generar material inapropiado, ofensivo o dañino y responsabilidad plena del operador sobre el uso.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de veracidad.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento sin censura puede incumplir políticas de plataformas o normativas según el contexto de despliegue.
- El offload de expertos a RAM en GPUs de 12 GB implica latencia dependiente del ancho de banda de la memoria del sistema.
- No hay datos de benchmarks de tareas estándar que permitan evaluar su calidad objetiva frente a otros modelos.

## Enlaces

- Hugging Face: https://huggingface.co/therealluro/Luro-Inkling-2-Mini-Heretic-GGUF
- Modelo base: https://huggingface.co/DavidAU/Inkling-2-Mini-26B-Heretic-Uncensored-Turbo-Brilliance-50X-V2-AGI
- Modelo original de referencia: thinkingmachines/Inkling-2-Mini (referenciado en la model card; sin URL directa en la información disponible)
- Build de llama.cpp de Unsloth `b12649-mix-c7059d6` (referenciada en la model card; sin URL directa en la información disponible)

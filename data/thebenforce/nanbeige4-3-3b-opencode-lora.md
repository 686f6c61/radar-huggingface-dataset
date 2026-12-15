# theBenForce/Nanbeige4.3-3B-opencode-lora

## Resumen

Nanbeige4.3-3B-opencode-lora es un adaptador LoRA de PEFT publicado por el usuario theBenForce sobre el modelo base Nanbeige/Nanbeige4.3-3B. El adaptador ha sido ajustado específicamente para el bucle agéntico de OpenCode, es decir, para que el modelo emita correctamente llamadas a herramientas de ingeniería de software (shell, read, edit con oldString/newString, write, grep, glob, subagent y skill) manteniendo las trazas de razonamiento con etiquetas think.

El adaptador se entrenó con 166 ventanas multiturno anonimizadas de trayectorias de ingeniería de software (32 de validación), aplicando pérdida de entropía cruzada solo sobre los turnos del asistente y con una longitud máxima de secuencia de 2048 tokens. La pérdida de evaluación bajó de 1,9495 en el modelo base a 1,6335 tras dos épocas, lo que indica una mejora medible en la modelización de esas trayectorias.

Es relevante porque demuestra un patrón replicable de especialización de un modelo de 3B para uso agéntico en un IDE o agente de código concreto, con un coste de entrenamiento bajo (LoRA de rango 16 sobre 22 capas) y publicación en formato PEFT compatible con el stack oMLX. El repositorio ocupa 0,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre un transformer decoder-only denso; el modelo base tiene 22 capas decoder compartidas |
| Parametros totales | No disponible (el adaptador LoRA con r=16 sobre 7 módulos por capa y 22 capas; los parámetros del modelo base no se detallan) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens durante el entrenamiento (max_seq_len=2048); la ventana del modelo base no se especifica |
| Tipos de cuantizacion | No disponible en el adaptador; el modelo base dispone de GGUF y de cuantización oQ8e (8 bits) en oMLX |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA en safetensors (librería peft) |

## Arquitectura y entrenamiento

El adaptador es un LoRA estándar de PEFT con r=16, lora_alpha=32, lora_dropout=0,05 y bias="none". Los módulos objetivo son q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, aplicados sobre las 22 capas decoder compartidas del modelo base Nanbeige4.3-3B. Esto cubre tanto la atención como el bloque MLP de cada capa, un patrón habitual para adaptar el comportamiento de generación sin tocar los pesos originales.

El entrenamiento se realizó sobre 166 ventanas multiturno anonimizadas de trayectorias de ingeniería de software en el conjunto de entrenamiento y 32 en validación. La pérdida de entropía cruzada se aplicó únicamente sobre los turnos del asistente, con max_seq_len=2048. Todos los rutas de fichero, repositorios e identificadores personales fueron eliminados o anonimizados. La pérdida de evaluación pasó de 1,9495 (baseline) a 1,6597 en la época 1 y a 1,6335 en la época 2 (final). No se mencionan técnicas de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Generación de llamadas a herramientas de OpenCode: shell, read, edit (con oldString/newString), write, grep, glob, subagent y skill.
- Razonamiento preservado mediante etiquetas think en las trazas de salida, con la opción preserve_thinking=true recomendada en la inferencia.
- Ejecución de tareas de ingeniería de software multiturno: lectura de ficheros, edición incremental, búsqueda en el repositorio y delegación a subagentes.
- Soporte de tool calling y function calling en el formato esperado por OpenCode.
- Capacidad de razonamiento multi-paso orientada a agentes de código.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Visión, audio y otras modalidades: no disponibles.

## Casos de uso

- Agente de código integrado en el IDE: el adaptador emite llamadas a shell, read, edit, write, grep y glob en el formato que espera OpenCode, de modo que un flujo de edición de repositorio puede ejecutarse sin post-procesado del texto generado.
- Edición incremental de ficheros: el formato edit con oldString/newString permite aplicar parches quirúrgicos sobre ficheros existentes en lugar de reescribirlos completos, lo que reduce el consumo de contexto en ventanas de 2048 tokens.
- Búsqueda y navegación de repositorios: el uso de grep y glob como herramientas permite localizar símbolos y ficheros antes de leerlos, un patrón útil en tareas de refactorización y depuración.
- Delegación a subagentes: la herramienta subagent permite dividir una tarea de ingeniería en subtareas ejecutadas por instancias separadas, útil en pipelines de revisión de código o generación de tests.
- Automatización de tareas repetitivas de mantenimiento: actualizaciones de dependencias, renombrado de símbolos o migraciones de API pueden modelarse como trayectorias multiturno que el adaptador ha visto durante el entrenamiento.
- Asistente de terminal para operaciones de shell: la herramienta shell permite al modelo proponer y encadenar comandos dentro de un flujo agéntico controlado por el orquestador de OpenCode.
- Evaluación de modelos pequeños en tareas agénticas: al ser un LoRA de 0,1 GB sobre un base de 3B, sirve como referencia para medir cuánto de la competencia agéntica se puede obtener con ajuste fino de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato cuantitativo es la pérdida de evaluación del ajuste:

| Metrica | Baseline | Epoca 1 | Epoca 2 (final) |
|---|---|---|---|
| Evaluation loss | 1,9495 | 1,6597 | 1,6335 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, un modelo base de 3B en cuantización de 8 bits ocupa del orden de 3-4 GB de pesos, más la caché KV; el adaptador LoRA añade una fracción pequeña de memoria.
- GPU recomendadas: no disponibles. El stack de despliegue mencionado es oMLX, orientado a Apple Silicon.
- Cabe en GPU de consumo: no confirmado en la información; un base de 3B en 8 bits es compatible con GPUs de consumo con 8 GB o más de VRAM, pero no se aporta medición.
- Opciones de despliegue: oMLX (adapter-download y profile-upsert con el perfil Nanbeige4.3-3B-oQ8e y el adaptador Nanbeige4.3-3B-opencode-lora); el modelo base dispone de GGUF, por lo que llama.cpp u Ollama podrían servir para el base, aunque la carga del adaptador LoRA no está documentada para esas herramientas en la información disponible.
- Latencia y throughput estimados: no disponibles.
- Parámetros de muestreo recomendados: temperature=1.0, top_p=0.95, top_k=20, preserve_thinking=true; caché KV en oQ8e con affine8 (8 bits).

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este adaptador frente a alternativas. A continuación se comparan únicamente los atributos documentados del adaptador y del modelo base con las referencias disponibles en la información.

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| theBenForce/Nanbeige4.3-3B-opencode-lora | LoRA PEFT sobre base 3B | No disponible (adaptador de 0,1 GB) | 2048 tokens de entrenamiento | Apache 2.0 | Hugging Face, librería peft |
| Nanbeige/Nanbeige4.3-3B | Modelo base denso | 3B (según nombre) | No disponible | No disponible | Hugging Face |
| Nanbeige/Nanbeige4.3-3B-GGUF | Modelo base cuantizado | 3B | No disponible | No disponible | Hugging Face, formato GGUF |

No se han identificado en la información proporcionada otros adaptadores LoRA para OpenCode con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El adaptador está especializado en el formato de herramientas de OpenCode; fuera de ese esquema de tool calling su comportamiento puede degradarse respecto al modelo base.
- La ventana de entrenamiento es de 2048 tokens, por lo que trayectorias largas de edición de código pueden exceder el contexto visto durante el ajuste.
- El conjunto de entrenamiento es pequeño (166 ventanas de entrenamiento y 32 de validación), lo que aumenta el riesgo de sobreajuste a los patrones concretos de esas trayectorias.
- La pérdida de evaluación de 1,6335 no equivale a una métrica de éxito en tareas agénticas; no se han publicado evaluaciones de resolución de tareas reales.
- Riesgo de alucinación en rutas de fichero, nombres de símbolos y comandos de shell, especialmente porque los datos de entrenamiento fueron anonimizados y el modelo no ha visto los repositorios reales del usuario.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se garantiza un buen rendimiento fuera del inglés técnico presente en las trayectorias de entrenamiento.
- Licencia Apache 2.0 en el adaptador; el uso comercial está permitido siempre que se respeten las condiciones de la licencia, pero conviene verificar la licencia del modelo base, que no se detalla en la información proporcionada.
- El adaptador requiere cargarse junto al modelo base Nanbeige/Nanbeige4.3-3B; no es un modelo autónomo.
- El repositorio no registra descargas ni likes, por lo que no hay evidencia comunitaria de validación independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/theBenForce/Nanbeige4.3-3B-opencode-lora
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo base en GGUF (referenciado en la model card): https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF

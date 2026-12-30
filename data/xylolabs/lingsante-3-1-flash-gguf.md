# Xylolabs/LingSante-3.1-flash-GGUF

## Resumen

LingSante-3.1-flash es un modelo de lenguaje de tipo mezcla de expertos (MoE) de pesos abiertos desarrollado por inclusionAI, especializado en razonamiento médico complejo, comunicación profesional sanitaria, investigación basada en evidencia y tareas médicas de largo horizonte. Se construye sobre Ling-3.1-flash y combina 560.000 millones de parámetros totales con 25.000 millones de parámetros activados por token, además de una ventana de contexto de un millón de tokens. Esta ficha documenta la versión GGUF Q8_0 publicada por Xylolabs para llama.cpp, con un tamaño de repositorio de 608,3 GB.

El modelo aborda un problema concreto: las tareas médicas reales incluyen información sanitaria incompleta, heterogeneidad entre pacientes y requisitos estrictos de operación y cumplimiento que un modelo generalista no cubre de forma fiable. LingSante-3.1-flash se entrena para unificar razonamiento médico y ejecución de flujos de trabajo mediante preentrenamiento médico mixto nativo, mid-training, ajuste supervisado, aprendizaje por refuerzo específico de tarea y destilación on-policy con múltiples profesores.

La relevancia de esta publicación radica en que permite ejecutar un modelo médico de escala masiva en llama.cpp mediante cuantización Q8_0, con soporte para plantillas Jinja, modo de pensamiento activado por defecto y una ventana de 32.000 tokens en el ejemplo de despliegue proporcionado. La licencia MIT declarada por inclusionAI facilita el uso comercial, aunque el requisito de memoria de 768 GB para Q8_0 a 32K de contexto limita su despliegue a infraestructura de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida lineal (63 capas KDA + 9 capas Gated MLA, proporción 7:1; 4 capas densas) |
| Parametros totales | 560.000 millones (572.120.680.768 según metadatos del Hub) |
| Parametros activos | 25.000 millones por token |
| Longitud de contexto | 1.000.000 de tokens en el modelo original; 32.000 tokens en el ejemplo de despliegue GGUF |
| Tipos de cuantizacion | Q8_0 (única cuantización publicada por Xylolabs en este repositorio) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp); el modelo original se distribuye en FP8 |

Detalles adicionales de arquitectura: 512 expertos enrutados, 1 experto compartido, 8 expertos enrutados activados por token, 64 cabezas de atención, tamaño oculto de 4096, tamaño intermedio de experto de 1280 y tamaño intermedio denso de 10240. El tamaño de vocabulario aparece truncado en la model card («1») y no puede confirmarse.

## Arquitectura y entrenamiento

LingSante-3.1-flash conserva la arquitectura de Ling-3.1-flash: una MoE híbrida que alterna capas de atención lineal KDA con capas de Gated MLA en proporción 7:1 (63 y 9 capas respectivamente), más 4 capas densas. Con 512 expertos enrutados y 1 compartido, activa 8 expertos por token, lo que da lugar a 25.000 millones de parámetros activos sobre un total de 560.000 millones. Esta relación de activación reducida es lo que hace viable, en términos de coste computacional por token, un modelo de esta escala.

El entrenamiento combina varias fases: preentrenamiento médico mixto nativo, mid-training, ajuste supervisado, aprendizaje por refuerzo específico de tarea y destilación on-policy con múltiples profesores. La model card describe tres marcos de trabajo propios: un marco de alineación entre evidencia médica y razonamiento, un marco de tareas médicas de largo horizonte con entornos interactivos y verificación estructurada, y un marco de alineación de comportamiento profesional sanitario. No se especifican el número de tokens de entrenamiento ni la composición del dataset. La versión documentada aquí es una cuantización Q8_0 realizada por Xylolabs a partir del checkpoint FP8 original.

## Capacidades

- Razonamiento médico complejo: identificación de factores determinantes en decisiones clínicas, validación de evidencia de soporte y resolución de conflictos entre fuentes.
- Tareas médicas de largo horizonte: ejecución de flujos de trabajo multi-etapa con coordinación de herramientas e información dentro de un mismo proceso.
- Investigación médica basada en evidencia y verificación de fuentes en contextos extensos.
- Comportamiento profesional sanitario alineado con estándares clínicos: respuestas contextualizadas, profesionales y accionables ante información incompleta.
- Uso de herramientas (tool calling) en entornos sanitarios interactivos, según el marco de tareas de largo horizonte descrito por el autor.
- Modo de pensamiento activado por defecto; puede desactivarse con `--chat-template-kwargs '{"enable_thinking": false}'`.
- Conversación multi-turno mediante plantilla Jinja (`--jinja`) en llama-server.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Triaje clínico asistido: el modelo puede procesar historiales extensos de hasta un millón de tokens en el original y razonar sobre evidencia dispersa para priorizar casos, gracias a su entrenamiento en alineación evidencia-razonamiento.
- Resumen de historia clínica longitudinal: con ventanas de contexto muy grandes, permite condensar años de notas clínicas, analíticas e informes en un resumen estructurado sin perder trazabilidad de las fuentes.
- Apoyo a la decisión terapéutica: el modelo contrasta guías clínicas y evidencia publicada, y señala conflictos entre fuentes antes de proponer una recomendación, algo útil en comités clínicos.
- Automatización de flujos administrativos sanitarios: tareas de largo horizonte como verificación de documentación, comprobación de requisitos de cumplimiento y coordinación de pasos entre sistemas mediante tool calling.
- Generación de comunicación profesional al paciente: redacción de explicaciones adaptadas al nivel de comprensión del paciente, con alineación a estándares de comportamiento profesional sanitario.
- Investigación secundaria y revisión de literatura: consultas sobre corpus extensos de artículos y guías con necesidad de validar afirmaciones contra las fuentes citadas.
- Evaluación de calidad y auditoría de respuestas médicas: uso del modo de pensamiento para exponer la cadena de razonamiento y auditar decisiones antes de su publicación.

## Benchmarks y rendimiento

La model card original incluye una imagen de resumen de benchmarks y el repositorio de la cuantización enlaza a `BENCHMARKS.md` y `accuracy-by-size.csv`, pero no se han proporcionado en la información disponible los valores numéricos concretos de dichos benchmarks. La única referencia cualitativa indicada por el autor es que el modelo ocupa el segundo puesto global en benchmarks de comportamiento profesional médico, solo por detrás de GPT-6 Astra.

No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- Memoria para Q8_0: 768 GB para contexto de 32K, según la tabla de hardware de la model card.
- Opción de offload: 24 GB de memoria con offload de expertos a CPU (`--cpu-moe`), sin contexto especificado («n/a»).
- GPU recomendadas: no disponibles de forma explícita; por el volumen de Q8_0 (608,33 GB) el despliegue completo exige nodos con memoria agregada muy superior a una GPU consumer.
- GPU consumer: no cabe en tarjetas de 24 GB sin offload; con `--cpu-moe` y 24 GB de VRAM el modelo puede arrancar con rendimiento degradado.
- Despliegue: llama.cpp con soporte CUDA y arquitectura `bailingmoe3`, en el commit `cd959bae` o posterior; comando de referencia: `llama-server -hf Xylolabs/LingSante-3.1-flash-GGUF:Q8_0 --jinja -ngl 99 --cpu-moe --fit off --spec-type none -fa on -c 32768`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato disponible | Notas |
|---|---|---|---|---|---|
| LingSante-3.1-flash (esta ficha, GGUF Q8_0) | 560B / 25B | 1M (32K en ejemplo GGUF) | MIT | GGUF Q8_0 | Especializado en dominio médico |
| LingSante-3.1-flash (original, inclusionAI) | 560B / 25B | 1M | MIT | FP8 | Checkpoint de referencia |
| Ling-3.1-flash | No disponible en la información | No disponible | No disponible | No disponible | Modelo base sobre el que se construye |
| GPT-6 Astra | No disponible | No disponible | Propietaria | API | Referencia citada por el autor en comportamiento profesional médico |

No se dispone de datos de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Dominio médico: el modelo está entrenado para asistencia y razonamiento clínico, no sustituye el juicio de un profesional sanitario; cualquier uso en atención real debe contemplar supervisión humana.
- Riesgo de alucinación en citas y evidencia: aunque el entrenamiento refuerza la verificación de fuentes, no hay garantía de que las referencias generadas sean reales o estén correctamente atribuidas.
- Idiomas: la información disponible no especifica los idiomas soportados, por lo que el comportamiento en castellano no está verificado.
- Contexto efectivo: aunque el modelo original anuncia 1M de tokens, el ejemplo de despliegue GGUF usa 32K; el rendimiento más allá de ese valor no está documentado para esta cuantización.
- Requisitos de licencia: la licencia MIT declarada por inclusionAI permite uso comercial, pero conviene revisar las condiciones del modelo base y de posibles datos de entrenamiento sanitarios.
- Compatibilidad de runtime: la cuantización exige una versión de llama.cpp con soporte `bailingmoe3` (commit `cd959bae` o posterior) y CUDA; versiones anteriores no cargarán el modelo.
- Modo de pensamiento: activado por defecto, lo que incrementa el consumo de tokens y la latencia si no se desactiva explícitamente.
- Tamaño de descarga: 608,33 GB en Q8_0, lo que implica tiempos de descarga y almacenamiento considerables.
- Sesgos: no se documentan análisis de sesgos en la información disponible.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-flash
- Guía de ejecución de Model Zoo: https://modelzoo.xylolabs.com/m/lingsante-3.1-flash-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Commit de llama.cpp con soporte `bailingmoe3`: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks de la cuantización: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF/blob/main/BENCHMARKS.md
- Precisión por tamaño: https://huggingface.co/Xylolabs/LingSante-3.1-flash-GGUF/blob/main/accuracy-by-size.csv
- Licencia del modelo original: https://huggingface.co/inclusionAI/LingSante-3.1-flash/blob/9d92993a197c21d43e3866bccae22a44c3a8966f/README.md
- Ling-3.1-flash (modelo base de la familia): https://huggingface.co/inclusionAI/Ling-3.1-flash

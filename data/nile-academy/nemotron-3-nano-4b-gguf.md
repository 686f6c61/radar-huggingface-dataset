# nile-academy/nemotron-3-nano-4b-gguf

## Resumen

Nemotron-3-Nano-4B es un modelo de lenguaje de 3.973.556.832 parámetros (aproximadamente 4B) desarrollado originalmente por NVIDIA Corporation. Esta ficha concreta corresponde a la reproducción publicada por nile-academy en Hugging Face, que distribuye una conversión al formato GGUF del checkpoint oficial en BF16 (`nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16`), fijado a la revisión `dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f`. No se ha realizado entrenamiento adicional: se trata de un espejo de artefacto o conversión de formato explícitamente registrada.

El modelo se enmarca en la familia Nemotron 3 de NVIDIA, orientada a generación de texto conversacional con soporte de razonamiento en modo thinking y no-thinking, y con capacidades de tool calling (evaluadas mediante BFCL-V3). Su tamaño compacto lo hace apto para despliegue en hardware de consumo y en entornos con VRAM limitada, especialmente en las cuantizaciones Q4_K_M (2,837 GB) y Q8_0 (4,234 GB).

La relevancia de esta publicación radica en que ofrece los pesos en formato GGUF listos para llama.cpp y runtimes compatibles, además de preservar el checkpoint original en BF16 bajo el directorio `original/`. La licencia es la NVIDIA Nemotron Open Model License, que impone condiciones específicas para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base NVIDIA Nemotron 3 Nano; detalles de arquitectura no incluidos en la información proporcionada) |
| Parámetros totales | 3.973.556.832 (incluye embeddings y modalidades de origen) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_K_M (exportación oficial de NVIDIA), Q8_0 (conversión Wekala desde BF16), BF16 original (referencia GGUF de solo texto) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | GGUF (safetensors en el checkpoint original BF16) |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de detalles sobre la arquitectura interna del modelo base (tipo de transformer, uso de atención lineal, mezcla de expertos u otras innovaciones). La model card de esta reproducción no documenta la composición del dataset de entrenamiento, el número de tokens utilizados ni las etapas de alineación (RLHF, DPO u otras). Lo único confirmado es que el checkpoint original fue publicado por NVIDIA el 16 de marzo de 2026 y que esta reproducción no añade entrenamiento alguno.

La aportación técnica de esta ficha es la conversión de formato: se ofrece Q4_K_M como exportación oficial del publicador y Q8_0 como conversión realizada por Wekala desde el BF16 oficial, con receptor de conversión y hashes SHA-256 registrados en `model-metadata.json`. Según la model card, la cuantización Q4_K_M oficial reduce IFEval-Instruction del 88,0 % al 83,9 % (4,1 puntos), por lo que no cumple un margen de pérdida de 2 puntos. La cualificación amplia de calidad de cuantización por parte de Wekala figura como "not qualified".

## Capacidades

- Generación de texto conversacional multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento en dos modos: thinking y no-thinking, con resultados diferenciados en benchmarks (por ejemplo, IFEval-Prompt 87,9 % en thinking frente a 82,8 % en no-thinking).
- Razonamiento matemático: evaluación en AIME25 (78,5 %) y MATH500 (95,4 %) en modo thinking.
- Conocimiento científico y de propósito general: GPQA 53,2 % en modo thinking.
- Tool calling / function calling: evaluado mediante BFCL-V3 con 61,1 % en modo no-thinking.
- Seguimiento de instrucciones: IFEval-Prompt con 82,8 % (no-thinking) y 87,9 % (thinking).
- Capacidades multilingües: no disponibles en la información proporcionada (la model card menciona tareas multilingües/árabe como pendientes de evaluación, sin resultados publicados).
- Capacidades de agente multi-paso: no documentadas explícitamente; el soporte de tool calling es el indicio disponible.

## Casos de uso

- Asistente conversacional en local: el modelo puede gestionar diálogos multi-turno en un equipo de sobremesa con GPU de consumo, usando la cuantización Q4_K_M (2,837 GB) para minimizar el uso de VRAM y memoria.
- Razonamiento matemático asistido: con el modo thinking activado, sus resultados en MATH500 (95,4 %) y AIME25 (78,5 %) lo hacen adecuado para tutoría de problemas y verificación de cálculos paso a paso.
- Automatización de tool calling en aplicaciones: el 61,1 % en BFCL-V3 permite integrarlo como planificador de llamadas a funciones en flujos donde las herramientas se validan y admiten por la aplicación consumidora, dado que las llamadas son propuestas sujetas a permisos.
- Generación de texto y resumen en pipelines de CI/CD documental: al ser un GGUF compatible con llama.cpp, puede desplegarse en contenedores sin dependencias de CUDA pesadas para tareas de redacción y transformación de texto.
- Evaluación y prototipado de investigación: la disponibilidad de Q8_0 y BF16 original permite comparar el impacto de la cuantización en tareas de instrucción, conocimiento y matemáticas con una referencia de mayor precisión.
- Despliegue en entornos con VRAM limitada: la versión Q4_K_M cabe en GPUs de consumo de 8 GB o menos en cuanto a pesos, aunque la model card advierte que el ajuste sostenido en 8 GB de VRAM requiere perfiles medidos propios (el tamaño de pesos excluye estado de contexto, buffers y margen del driver).
- Seguimiento de instrucciones en aplicaciones de productividad: con IFEval-Prompt cercano al 88 % en modo thinking, es utilizable para tareas de formato estricto y extracción estructurada, siempre con validación posterior.

## Benchmarks y rendimiento

Resultados reportados por el publicador original (NVIDIA), no mediciones de Wekala sobre estos archivos cuantizados. Los arneses, la precisión y los ajustes de razonamiento difieren, por lo que no deben tratarse como una clasificación normalizada entre modelos.

| Benchmark | Puntuación (%) | Modo / ajustes |
|---|---:|---|
| BFCL-V3 | 61,1 | no-thinking |
| IFEval-Prompt | 82,8 | no-thinking |
| IFEval-Prompt | 87,9 | thinking |
| AIME25 | 78,5 | thinking |
| MATH500 | 95,4 | thinking |
| GPQA | 53,2 | thinking |

Adicionalmente, la model card indica que la cuantización Q4_K_M oficial reduce IFEval-Instruction del 88,0 % al 83,9 % (4,1 puntos).

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): Q4_K_M 2,837 GB; Q8_0 4,234 GB; BF16 de referencia 7,957 GB. El tamaño de pesos excluye estado de contexto, buffers de trabajo y margen del driver.
- GPU recomendadas: no disponibles de forma específica en la información proporcionada. Por tamaño de pesos, las cuantizaciones Q4_K_M y Q8_0 son compatibles con GPUs de consumo; el BF16 requiere GPUs con al menos 8 GB de VRAM solo para pesos.
- ¿Cabe en GPU de consumo? Sí en cuanto a pesos para Q4_K_M y Q8_0. La model card advierte que el funcionamiento sostenido en 8 GB de VRAM requiere perfiles medidos propios y que la cualificación en móvil/navegador sigue pendiente.
- Opciones de despliegue: llama.cpp (el archivo Q8_0 se generó con la build `4413a19`), runtimes compatibles con GGUF y backends CPU y CUDA sobre el mismo archivo de pesos. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La model card indica que las pruebas de fidelidad de chat, herramientas y plantilla, así como el ajuste sostenido en GPU y la cualificación móvil/navegador, siguen pendientes.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos comparables (parámetros, contexto, rendimiento, licencia y disponibilidad de alternativas). Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias

- La cualificación amplia de calidad de cuantización por parte de Wekala figura como "not qualified"; no se formula ninguna afirmación general de "sin pérdida significativa de calidad".
- Q8_0 es una opción de mayor precisión derivada de BF16, pero aún no cualificada en calidad.
- Q4_K_M oficial pierde 4,1 puntos en IFEval-Instruction (de 88,0 % a 83,9 %), por lo que no cumple un margen de pérdida de 2 puntos.
- Los benchmarks publicados son del modelo fuente según el publicador y no mediciones de Wekala sobre los archivos cuantizados; no deben usarse como ranking normalizado entre modelos.
- Solo BF16 y Q8 superaron una prueba de carga y cribado numérico de texto sin formato en CPU Windows; la fidelidad de chat, herramientas y plantilla, el ajuste sostenido en GPU y la cualificación móvil/navegador están pendientes.
- El tamaño de pesos no equivale al uso total de RAM/VRAM: hay que sumar estado de contexto, buffers y margen del driver.
- Las llamadas a herramientas son propuestas sujetas a los permisos y a la admisión del controlador de la aplicación consumidora.
- El modelo puede producir salidas incorrectas o inseguras.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; aplican las precauciones habituales en producción.
- Idiomas soportados y limitaciones de contexto: no disponibles.
- Licencia: NVIDIA Nemotron Open Model License; el uso comercial está sujeto a las condiciones de dicha licencia. Esta reproducción no concede derechos sobre el SDK de Wekala.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nile-academy/nemotron-3-nano-4b-gguf
- Modelo base original: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Model card exacta del modelo fuente: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16/blob/dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f/README.md
- Checkpoint original BF16 preservado: https://huggingface.co/nile-academy/nemotron-3-nano-4b-gguf/tree/main/original/dfaf35de3e30f1867dd8dbc38a7fc9fb52d3914f
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/

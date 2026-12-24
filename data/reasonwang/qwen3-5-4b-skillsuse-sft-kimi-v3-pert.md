# reasonwang/Qwen3.5-4B-SkillsUse-SFT-kimi-v3-pert

## Resumen

Qwen3.5-4B-SkillsUse-SFT-kimi-v3-pert es un ajuste fino completo de Qwen/Qwen3.5-4B, publicado por el usuario reasonwang en Hugging Face. El modelo está especializado en "skill use" agéntico: ejecutar tareas de terminal fundamentadas en un catálogo de habilidades (skill listings) potencialmente perturbado, dentro del entorno de evaluación SkillGym. Resuelve el problema de dotar a un modelo de 4B parámetros de la capacidad de seleccionar y aplicar habilidades de forma robusta cuando la lista de habilidades presentada contiene perturbaciones.

El entrenamiento se realizó con trayectorias exitosas generadas por Kimi-K3 sobre tareas de terminal con skills, usando los arneses mini-swe-agent y OpenCode. Es relevante ahora porque los modelos pequeños orientados a agentes y uso de herramientas son cada vez más demandados para despliegues locales con bajo coste de inferencia, y este modelo aporta un checkpoint concreto (4.539.265.536 parámetros, repositorio de 9,1 GB en safetensors) orientado a ese nicho.

No se dispone de información publicada sobre licencia, idiomas soportados, longitud de contexto oficial ni benchmarks; la ficha refleja únicamente los datos disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el entrenamiento usó conversaciones de 65.536 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se ha sometido a un ajuste fino completo (full fine-tuning) durante 2 épocas. La receta declarada en la model card es: conversaciones de 65.536 tokens, learning rate de 1e-5 y tamaño de batch de 128. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset.

Los datos de entrenamiento son trayectorias exitosas de Kimi-K3 sobre tareas de terminal fundamentadas en habilidades (skill-grounded terminal tasks), con listados de habilidades perturbados (el conjunto denominado kimi_v3), ejecutadas a través de los arneses mini-swe-agent y OpenCode. No se menciona el uso de RLHF, DPO ni decodificación especulativa. La innovación destacable es precisamente el entrenamiento con listados perturbados para mejorar la robustez en la selección de habilidades frente a ruido o inconsistencias en el catálogo. Se recomienda usar la plantilla de chat incluida en el repositorio.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de agente.
- Uso de habilidades (skill use): selección y aplicación de skills a partir de un listado, incluyendo listados perturbados.
- Ejecución de tareas en terminal mediante arneses de agente como mini-swe-agent y OpenCode.
- Razonamiento multi-paso en entornos agénticos.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Agentes de terminal automatizados: el modelo puede interpretar un listado de habilidades y elegir la adecuada para resolver tareas de línea de comandos, gracias a que fue entrenado con arneses como mini-swe-agent y OpenCode.
- Robustez frente a catálogos ruidosos: en escenarios donde el inventario de herramientas disponibles está incompleto, desordenado o contiene entradas perturbadas, el ajuste específico con listados perturbados (kimi_v3) debería ofrecer mejor comportamiento que el modelo base.
- Despliegue local de agentes de bajo coste: con unos 4.539 millones de parámetros, puede ejecutarse en GPU de consumo (ver sección de hardware) para tareas de automatización que no requieren un modelo de frontera.
- Automatización de tareas de mantenimiento de sistemas: resolución de tareas repetitivas de shell donde exista un catálogo de scripts o skills documentado que el agente deba consultar y aplicar.
- Prototipado e investigación en agentes: sirve como checkpoint de referencia para experimentos sobre selección de habilidades, comparando contra el base Qwen/Qwen3.5-4B con la misma plantilla de chat.
- Integración en entornos de evaluación tipo SkillGym: evaluación y desarrollo de pipelines de benchmark de uso de skills con tareas de terminal.
- Pipelines de asistencia a desarrolladores: generación y ejecución de comandos de terminal asistida por skills, siempre con supervisión humana en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4.539 millones de parámetros en fp16/bf16 el peso ocupa unos 9,1 GB, y en cuantização de 8 bits aproximadamente 4,5 GB, en 4 bits alrededor de 2,5 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no disponible. Por tamaño, modelos de 4B caben en GPU de consumo, pero no se incluyen recomendaciones oficiales.
- Cabe en consumer GPU: previsiblemente sí (por ejemplo, GPUs con 8-16 GB de VRAM), aunque no está confirmado en la información.
- Opciones de despliegue: no disponibles. El repositorio está en formato safetensors y se indica usar la plantilla de chat incluida.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-SkillsUse-SFT-kimi-v3-pert | 4.539.265.536 | no disponible | no disponible | no disponible | HF (reasonwang) |
| Qwen/Qwen3.5-4B (base) | no disponible | no disponible | no disponible | no disponible | HF |
| Alternativas comparables de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer comparativas numéricas con modelos alternativos de la misma categoría.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: inherente a los modelos de lenguaje; en tareas de terminal puede traducirse en comandos incorrectos, por lo que se recomienda supervisión en producción.
- Limitaciones de contexto e idioma: no disponibles; el entrenamiento utiliza ventanas de 65.536 tokens, pero la longitud de contexto efectiva y la cobertura idiomática no están documentadas.
- Restricciones de licencia: la licencia no está indicada en el repositorio; verificar con el autor antes de cualquier uso comercial.
- Uso específico: el ajuste está orientado a skill use en terminal; su rendimiento general fuera de ese dominio no está evaluado.
- Requisito de plantilla: hay que usar la plantilla de chat incluida en el repositorio para resultados coherentes.
- Procedencia del fine-tuning: no hay métricas publicadas ni validación independiente; descargas y likes en 0 en el momento de la consulta.
- Repositorio de 9,1 GB: requiere espacio de almacenamiento y ancho de banda considerables para su descarga.

## Enlaces

- Hugging Face: https://huggingface.co/reasonwang/Qwen3.5-4B-SkillsUse-SFT-kimi-v3-pert
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Arneses mencionados (sin enlace proporcionado): mini-swe-agent, OpenCode
- Otros enlaces (paper, blog, demo): no disponibles en la información proporcionada.

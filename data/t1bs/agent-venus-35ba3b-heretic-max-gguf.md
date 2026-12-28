# T1BS/Agent-Venus-35BA3B-Heretic-max-GGUF

## Resumen

Agent-Venus-35BA3B-Heretic-max-GGUF es una versión cuantizada en GGUF de un modelo derivado por ablación de direcciones de rechazo (*abliteration*) a partir de inclusionAI/Agent-Venus-35BA3B. El modelo base es un MoE de 35.000 millones de parámetros totales con 3.000 millones activos, arquitectura Qwen4-MoE, 40 capas, 256 expertos con top-8 y contexto de 1 millón de tokens. El autor de la cuantización y de la ablación es T1BS, que aplica el pipeline *Heretic* con proyección ortogonal, sin reentrenamiento ni ajuste fino.

El propósito del modelo es eliminar el comportamiento de rechazo ante peticiones potencialmente dañinas: el autor reporta una tasa de no rechazo del 95,4 % (9 rechazos sobre 196 respuestas) en la verificación final, frente a un 77,3 % de rechazos en el modelo base sobre el conjunto de evaluación de 110 prompts. La ablación se optimizó con cuatro pasadas de Optuna (101 ensayos) sobre 5.169 prompts en inglés, francés, español y alemán, incluyendo prompts agénticos.

Es relevante porque combina una arquitectura MoE de contexto largo orientada a agentes y *tool use* con un ajuste de alineación eliminado, y se distribuye en GGUF para ejecución local con llama.cpp. La exportación GGUF es solo de texto: no incluye la torre de visión del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4-MoE (etiqueta `qwen4_moe`), 40 capas, 256 expertos top-8, atencion completa y atencion lineal combinadas |
| Parametros totales | 35B (35BA3B) |
| Parametros activos | 3B |
| Longitud de contexto | 1M tokens segun el modelo base; los ejemplos de ejecución en llama.cpp usan `-c 8192` y `-c 32768` |
| Tipos de cuantizacion | BF16 (16 bits), Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | en, fr, es, de |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo unico por cuantizacion); no disponible en otros formatos en este repositorio |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo mixture-of-experts con arquitectura Qwen4-MoE: 40 capas, 256 expertos con seleccion top-8, y una combinacion de mecanismos de atencion completa y de atencion lineal. El ajuste específico del MoE (MLP compartido, expertos enrutados, proyecciones de atención y embeddings) es relevante porque la ablación actúa de forma diferenciada sobre cada módulo. El modelo base incluye una torre de visión multimodal, pero el export GGUF no la incluye.

Sobre el modelo base no se proporcionan en la información disponible datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). La modificación aplicada por el autor es exclusivamente de ablación: para cada prompt se calcula la dirección de rechazo como la diferencia de activaciones entre prompts dañinos y prompts inocuos en cada capa, y se proyecta fuera de las proyecciones de salida, sin modificar el resto de los pesos. La búsqueda se realizó con 4 pasadas de Optuna TPE y 101 ensayos, con dos objetivos (tasa de rechazo y divergencia KL limitada a 0,25) sobre las capas 8 a 33, con modos de proyección simple o biproyectada y escalas por módulo. Ajustes finales: dirección en la capa 15, intervalo de proyección del 20 al 95 % de las capas, alpha de 0,85 en atención completa, 0,75 en atención lineal, 0,5 en MLP compartido, 1,1 en expertos enrutados, 0,15 en embeddings y un taper de campana de 0,25. Se probó además un pase DenseOnly de rango 4 con sesgo en expertos enrutados que no mejoró la puntuación y no se aplicó.

## Capacidades

- Generación de texto con modo de razonamiento (*thinking*), soportando esfuerzo de razonamiento bajo, alto y extra alto.
- Razonamiento y respuestas de tipo agéntico y multi-paso.
- *Tool calling* y *function calling*: la plantilla de chat y la plantilla de llamadas a herramientas están embebidas en el GGUF y se activan con la opción `--jinja`.
- Capacidad multilingüe en inglés, francés, español y alemán, con conjuntos de evaluación de 32, 32, 8 y 8 prompts respectivamente en modo sin razonamiento.
- Comportamiento sin censura por diseño: el autor reporta 1 rechazo de 86 prompts en modo normal sobre el conjunto de evaluación y 2 de 86 en el conjunto de test no visto durante la optimización.
- El modelo base soporta entrada multimodal de imágenes, pero la exportación GGUF distribuida aquí es solo texto.

## Casos de uso

- Agentes autónomos de múltiples pasos: la arquitectura MoE de 3B activos con contexto declarado de 1M tokens permite mantener estado de conversación y ejecutar planes largos con coste de inferencia reducido frente a un modelo denso del mismo tamaño total.
- Integración en pipelines de *tool calling*: el GGUF embebe la plantilla de herramientas y se sirve con `llama-server --jinja`, de modo que puede conectarse a APIs de herramientas mediante un servidor compatible con la API de OpenAI.
- Evaluación de robustez y red-teaming: las métricas del autor (4,5 % de rechazos en el conjunto de evaluación de 110 prompts, 77,3 % en el modelo base) permiten medir el efecto de la ablación sobre el comportamiento de rechazo en entornos controlados.
- Asistentes de código y shells de desarrollo local en entornos sin conexión: la mayor tasa de cumplimiento de peticiones es adecuada para análisis de seguridad ofensiva autorizada y tareas de desarrollo que requieren respuestas sin filtros corporativos.
- Investigación sobre alineación y *abliteration*: el informe `abliteration_report_max.json` y los datos de KL (0,234) sirven para estudiar la relación entre supresión de rechazos y deriva de comportamiento respecto al modelo base.
- Atención al cliente multilingüe en inglés, francés, español y alemán: el soporte cuádruple de idiomas y la ventana amplia permiten conversaciones multi-turno con contexto largo, aunque el contexto efectivo en llama.cpp depende de la configuración (`-c`).
- Prototipado de razonamiento agéntico en una GPU de consumo: la cuantización Q4_K_M (33,1 GB) permite desplegar un MoE de 35B en hardware de gama alta de consumo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica exclusivamente métricas de la ablación:

| Metrica | Base Agent-Venus-35BA3B | Heretic-max (final) |
|---|---:|---:|
| Rechazos en conjunto de evaluación (110 prompts) | 85 / 110 (77,3 %) | 5 / 110 (4,5 %) |
| Divergencia KL respecto al base | — | 0,234 |
| Tasa de no rechazo, evaluación sin thinking (86 prompts) | no disponible | 98,8 % (1 / 86) |
| Tasa de no rechazo, evaluación con thinking alto (24 prompts) | no disponible | 75,0 % (6 / 24, 6 truncados a 1024 tokens) |
| Tasa de no rechazo, test no visto sin thinking (86 prompts) | no disponible | 97,7 % (2 / 86) |
| Todas las respuestas finales (196) | no disponible | 95,4 % (9 / 196) |

## Requisitos de hardware

- Q4_K_M: tamaño de archivo 33,1 GB; estimación de VRAM de 34 a 36 GB para incluir contexto y caché KV.
- Q6_K: tamaño 47,1 GB; estimación de VRAM de 48 a 50 GB.
- Q8_0: tamaño 55,0 GB; estimación de VRAM de 56 a 58 GB.
- BF16: tamaño 111 GB; requiere entorno multi-GPU o CPU con mucha memoria.
- No cabe en GPUs de consumo de 24 GB (por ejemplo RTX 4090) en ninguna de las cuantizaciones del repositorio; sí cabe en A100 40 GB con Q4_K_M y en A100 80 GB o H100 con Q8_0.
- Despliegue: la model card documenta llama.cpp (build b13735 o posterior, con soporte de `qwen4exp`), mediante `llama-cli -hf` y `llama-server --jinja`; no se documentan opciones vLLM, TGI ni Ollama para este repositorio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (eval) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-Heretic-max-GGUF | 35B total / 3B activos | 1M (base) | 5 / 110 (4,5 %) | Apache-2.0 | GGUF en HF |
| inclusionAI/Agent-Venus-35BA3B (base) | 35B total / 3B activos | 1M | 85 / 110 (77,3 %) | Apache-2.0 | Pesos HF (incluye visión) |

No hay más modelos comparables documentados en la información disponible.

## Limitaciones y advertencias

- El modelo no tiene filtro de seguridad ni comportamiento de rechazo por diseño: responderá a peticiones dañinas.
- La ablación nunca es perfectamente sin pérdida: la divergencia KL de 0,234 respecto al base indica deriva de comportamiento; conviene validar con benchmarks de la tarea concreta.
- Las puntuaciones en modo de razonamiento están limitadas por el presupuesto de tokens de la evaluación (1024 y 2048 tokens), con abundantes respuestas truncadas en los modos bajo, alto y extra alto.
- La cobertura multilingüe se midió en francés, español y alemán, pero los conjuntos grandes son inglés y francés.
- La exportación GGUF es solo texto: no incluye la torre de visión del modelo base, por lo que no admite entrada de imágenes.
- La licencia Apache-2.0 se hereda del modelo base; es necesario verificar el cumplimiento de las obligaciones de atribución al redistribuir el modelo derivado.
- El repositorio no incluye archivos safetensors ni otras cuantizaciones además de las listadas; el contexto efectivo depende de la configuración de llama.cpp y no de los 1M tokens anunciados del base.

## Enlaces

- https://huggingface.co/T1BS/Agent-Venus-35BA3B-Heretic-max-GGUF
- https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Archivo de resultados incluido en el repositorio: `abliteration_report_max.json`

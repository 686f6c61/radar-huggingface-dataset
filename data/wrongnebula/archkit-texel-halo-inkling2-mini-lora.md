# wrongnebula/archkit-texel-halo-inkling2-mini-lora

## Resumen

ArchKit Texel Halo Inkling2 Mini LoRA es un adaptador LoRA de post-entrenamiento publicado por wrongnebula sobre el modelo base thinkingmachines/Inkling-2-Mini. No es un modelo completo, sino un conjunto de pesos delta (0,1 GB en el repositorio) que se carga sobre el modelo base y lo especializa en dos tareas concretas: generación de recetas de arquitectura 3D multimodales y cumplimiento de restricciones en gráficos en tiempo real (shaders). La licencia declarada es Apache 2.0.

El adaptador se construyó en dos etapas: un ajuste supervisado LoRA (SFT) ejecutado en una sola GPU H200, seguido de un entrenamiento de refuerzo offline con GRPO en la variante DAPO sobre pares de contraste puntuados por verificador en Nebius Token Factory. Según la model card, la segunda etapa eleva la tasa de acierto exacto en la tarea ArchKit 3D del 60% al 100% sobre un conjunto de evaluación de solo cinco casos, manteniendo la mejora de la etapa SFT en la prueba adversaria TexelAtlas.

La relevancia es acotada: se trata de un artefacto ligado a una competición (White Circle Halo) con métricas de evaluación de muestra muy pequeña (n=5 y n=24) y sin datos publicados sobre composición del dataset de entrenamiento, idiomas o rendimiento general. Resulta útil como referencia metodológica de post-entrenamiento con RL verificado, más que como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre transformer multimodal Inkling-2-Mini |
| Parametros totales | no disponible (el repo ocupa 0,1 GB; los parametros del adaptador no se detallan) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, sin especificar) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite las cuantizaciones que soporte) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Etapas de entrenamiento | LoRA SFT v2 (93 pasos, 1xH200) + Halo DAPO v1 (102 pasos adicionales) |
| Datos de RL | 72 grupos de contraste puntuados por verificador generados con Qwen/Qwen3-30B-A3B-Instruct-2507 en Nebius Token Factory |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Inkling-2-Mini, un modelo multimodal de Thinking Machines. La model card no describe la arquitectura interna del modelo base (número de capas, dimensiones, mecanismo de atención ni tokenizador), por lo que esos detalles quedan como no disponibles. El adaptador en sí es un LoRA de rango bajo cuyo directorio raíz es directamente cargable sobre el modelo base, y el repositorio incluye además un subdirectorio dapo_nebius_lora con la etapa 2.

El entrenamiento consta de dos fases. La primera es un SFT LoRA de 93 pasos ejecutado en una única GPU H200. La segunda es un GRPO offline en la variante DAPO, de 102 pasos, sobre 72 grupos de pares de contraste puntuados por un verificador; esos pares se generaron con Qwen3-30B-A3B-Instruct-2507 en Nebius Token Factory y se usan como señal de recompensa para el ajuste. La innovación metodológica destacable es el uso de recompensas verificadas externas (verifier-scored contrast pairs) en lugar de preferencias humanas, lo que permite optimizar directamente el cumplimiento de restricciones geométricas y de shaders.

## Capacidades

- Generación de recetas de arquitectura 3D: produce especificaciones y restricciones geométricas verificables para escenas arquitectónicas.
- Cumplimiento de restricciones en gráficos en tiempo real: genera y valida shaders evitando construcciones prohibidas (forbidden traps) definidas en el conjunto TexelAtlas.
- Razonamiento multimodal: hereda del modelo base Inkling-2-Mini la capacidad de procesar entradas multimodales, aunque la model card no detalla qué modalidades concretas.
- Verificación de restricciones: el post-entrenamiento con DAPO está orientado a que el modelo respete constraints explícitos en lugar de solo producir texto plausible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking explícito, visión o audio: no disponible en la información proporcionada (la model card no menciona etiquetas think ni modalidades adicionales).

## Casos de uso

- Generación asistida de recetas arquitectónicas 3D: el adaptador produce especificaciones geométricas con restricciones verificables, adecuado para pipelines que necesitan descripciones estructuradas de escenas en lugar de texto libre.
- Validación de shaders en tiempo real: dado que la etapa DAPO reduce las trampas prohibidas de 4/24 a 1/24 en TexelAtlas, puede usarse como primer filtro automático de shaders candidatos antes de la compilación.
- Herramienta de autoría en motores gráficos: integrado en un editor, puede sugerir variantes de shader que cumplan un conjunto de restricciones de rendimiento o compatibilidad.
- Prototipado de escenas arquitectónicas: útil para generar borradores de layouts 3D que luego se refinan manualmente, aprovechando la tasa de acierto exacto reportada en ArchKit 3D.
- Investigación en post-entrenamiento con RL verificado: sirve como ejemplo reproducible de pipeline SFT + DAPO con recompensas externas para quienes diseñan sus propios adaptadores.
- Evaluación comparativa de adaptadores: al tener métricas de referencia sobre TexelAtlas y ArchKit 3D, puede emplearse como baseline en experimentos de especialización de Inkling-2-Mini.
- Filtrado de contenido en herramientas de generación gráfica: el sesgo hacia el cumplimiento de restricciones permite usarlo como capa de rechazo de propuestas que violen reglas del dominio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre conjuntos held-out:

| Etapa | TexelAtlas Adversarial Pass@1 (n=24) | TexelAtlas Forbidden Traps | ArchKit 3D Exact Pass (n=5) | ArchKit 3D Avg Geometric Reward |
|---|---:|---:|---:|---:|
| Base Inkling-2-Mini | 58,3% (14/24) | 16,7% (4/24) | 0,0% (0/5) | 0,000 |
| Halo LoRA SFT v2 (93 pasos) | 70,8% (17/24) | 4,2% (1/24) | 60,0% (3/5) | 0,780 |
| Halo DAPO v1 (+102 pasos) | 70,8% (17/24) | 4,2% (1/24) | 100,0% (5/5) | 1,000 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K ni similares) en la información disponible. Los tamaños de muestra (n=5 y n=24) son reducidos, por lo que las diferencias porcentuales deben interpretarse con cautela.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador; depende del modelo base Inkling-2-Mini y de su cuantización, datos no publicados.
- GPU de entrenamiento documentada: 1xH200 para la etapa SFT LoRA.
- GPU recomendadas: no disponible; el adaptador en sí es pequeño (0,1 GB) y su huella vendrá determinada por el modelo base.
- ¿Cabe en GPU de consumo? No disponible; no se especifica el tamaño del modelo base.
- Opciones de despliegue: no disponible; al ser un adaptador LoRA sobre safetensors, requiere un runtime compatible con PEFT/LoRA y con el modelo base (vLLM, TGI, transformers con PEFT u otras, sin confirmación en la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros adaptadores comparables sobre Inkling-2-Mini ni métricas de modelos de la misma categoría. Como referencia interna, la comparación relevante es contra el propio modelo base:

| Modelo | TexelAtlas Pass@1 | Forbidden Traps | ArchKit 3D Exact Pass | Licencia |
|---|---:|---:|---:|---|
| Inkling-2-Mini (base) | 58,3% | 16,7% | 0,0% | no disponible |
| Halo LoRA SFT v2 | 70,8% | 4,2% | 60,0% | apache-2.0 |
| Halo DAPO v1 | 70,8% | 4,2% | 100,0% | apache-2.0 |

## Limitaciones y advertencias

- Tamaños de evaluación muy reducidos: n=5 para ArchKit 3D y n=24 para TexelAtlas; un solo caso cambia varias decenas de puntos porcentuales.
- Sin información sobre el dataset de entrenamiento: no se publican número de tokens, composición ni procedencia de los datos de SFT.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma y hereda las limitaciones, sesgos y licencia efectiva de Inkling-2-Mini.
- Idiomas no especificados: no se puede garantizar un comportamiento correcto fuera del idioma o idiomas usados en el entrenamiento.
- Riesgo de alucinación: no evaluado en la model card; las métricas se centran en cumplimiento de restricciones, no en veracidad general.
- Sesgos conocidos: no documentados.
- Licencia: el adaptador declara apache-2.0, pero el uso comercial del conjunto depende también de los términos del modelo base, que no se detallan en la información disponible.
- Madurez: repositorio con 0 descargas y 0 likes, creado y actualizado en diciembre de 2026 en el contexto de una competición; sin evidencia de uso en producción.
- Especialización estrecha: el ajuste está orientado a arquitectura 3D y shaders; no hay garantía de que conserve el rendimiento general del modelo base en otras tareas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wrongnebula/archkit-texel-halo-inkling2-mini-lora
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo generador de pares de contraste: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Nebius Token Factory: https://nebius.com/token-factory (referenciado en la model card)
- White Circle Halo Competition: no disponible (mencionada en la model card sin URL)
- Paper o blog técnico del adaptador: no disponible
- Repositorio de código o demo: no disponible

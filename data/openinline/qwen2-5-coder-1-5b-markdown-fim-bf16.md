# OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16

## Resumen

OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16 es un ajuste fino (finetune) del modelo base Qwen2.5-Coder-1.5B de Alibaba, desarrollado por el proyecto OpenInline. Su propósito es especializar al modelo en la tarea de fill-in-the-middle (FIM) sobre documentos en Markdown en inglés: completar un hueco corto en un README, nota o informe utilizando el texto que aparece a ambos lados del cursor. El modelo está pensado como componente opcional de escritura para el editor OpenInline y otros editores que implementen FIM.

Se distribuye en precisión BF16 con los pesos del adaptador LoRA ya fusionados en el modelo base, lo que permite cargarlo directamente con Transformers sin necesidad de aplicar el adaptador por separado. El modelo tiene 1.543.714.304 parámetros (aproximadamente 1.5B), un tamaño de repositorio de 3.1 GB y licencia Apache 2.0. Es una versión experimental (v0.1.0-rc1) orientada a la generación de inserciones cortas con revisión humana obligatoria.

La relevancia de este modelo radica en su enfoque acotado: en lugar de competir en capacidades generales de código o razonamiento, se especializa en una tarea concreta de edición asistida (FIM en Markdown) y publica una evaluación específica de esa tarea, incluyendo métricas de errores factuales y comportamiento ante evidencia ausente o contradictoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 28 capas |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (este repo); MLX-8bit, MLX-4bit y GGUF en repos separados |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-1.5B Base, un transformer decoder-only de 28 capas. Sobre él se entrenó un adaptador LoRA con rango 16, alpha 32 y siete proyecciones de atención y feed-forward por capa, con 18.464.768 parámetros entrenables. El adaptador R5 (step 52 de 104) se fusionó en el modelo base en FP32 y el resultado se redondeó a BF16.

El entrenamiento utilizó entropía cruzada sobre tokens de completado con semilla 702. Hasta el step 52, el optimizador vio 4.120 ejemplos con 29.040 tokens supervisados: 2.444 inserciones naturales, 1.451 respuestas autorales y 225 paradas inmediatas. Los datos provienen de los datasets OpenInline/OpenInline-FIM y OpenInline/Markdown-Decisions. El checkpoint se seleccionó con un panel de desarrollo de 120 prompts; el step 104 tenía menor pérdida de validación pero produjo menos sugerencias útiles.

La inferencia esperada usa los marcadores FIM nativos de Qwen (`<|fim_prefix|>`, `<|fim_suffix|>`, `<|fim_middle|>`), decodificación greedy y un límite corto de generación (24 tokens en los ejemplos). No se debe aplicar formato de chat.

## Capacidades

- Completado fill-in-the-middle (FIM) de huecos cortos en documentos Markdown en inglés, usando contexto a ambos lados del cursor.
- Generación de texto corto orientada a documentación, notas e informes.
- Soporte de parada inmediata (respuestas vacías) cuando no hay evidencia suficiente, aunque con fiabilidad limitada.
- Compatibilidad con el pipeline text-generation de Transformers y con text-generation-inference (TGI) según los tags del Hub.
- No dispone de capacidades de visión, audio, tool calling, agentes ni razonamiento multi-paso documentadas.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Edición asistida en README y documentación: el modelo completa rutas, comandos o fragmentos cortos entre texto existente, por ejemplo insertar `var/snapshots/` entre "open `" y "` and sort the files". Es adecuado porque el entrenamiento se centró en inserciones naturales de documentos Markdown.
- Autocompletado en editores FIM: integrado en OpenInline u otros editores que envíen prefijo y sufijo con los marcadores FIM de Qwen, con inserción manual y revisión obligatoria.
- Borradores de notas técnicas: generar frases o fragmentos breves en notas en inglés mientras el autor revisa cada sugerencia.
- Relleno de plantillas de informes: completar campos cortos en informes estructurados en Markdown, siempre con validación humana de números, fechas y enlaces.
- Evaluación de pipelines FIM: servir como checkpoint de referencia para comparar filtros de completado (límite de 24 tokens, rechazo de repeticiones, parada en end-of-text).
- Conversión y cuantización: usar el BF16 como modelo padre para generar versiones GGUF, MLX-8bit o MLX-4bit en despliegues locales.
- No es adecuado para entrada de datos desatendida, extracción factual ni resolución de conflictos, según advierte el propio autor.

## Benchmarks y rendimiento

| Modelo | Huecos naturales /72 | Huecos autorales /36 | Total útil /108 | Errores factuales /108 |
|---|---:|---:|---:|---:|
| Base (MLX Q8) | 28 | 17 | 45 | 25 |
| BF16 (este modelo) | 35 | 19 | 54 | 26 |

La evaluación se realizó sobre 72 documentos en inglés ausentes de las recetas de entrenamiento y validación R5, más 36 prompts nuevos, equilibrados entre documentación, notas e informes. Un revisor de IA vio el contexto y las sugerencias anonimizadas. El adaptador de 1.5B ganó 15 y perdió 8 sugerencias útiles frente al base sin adaptar (p exacta pareada = 0.21). El adaptador de 7B obtuvo 69/108 en el mismo panel.

En una comprobación separada con 18 briefs ficticios con evidencia ausente o contradictoria, el modelo BF16 ofreció texto en 72/72 casos no resueltos y acertó 94/216 respuestas soportadas. La generación fue serial con decodificación greedy, límite de 24 tokens y los filtros de completado de OpenInline 0.10.0.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 3.1 GB de pesos más overhead de activaciones y KV cache; el repositorio ocupa 3.1 GB.
- GPU recomendadas: cualquier GPU con soporte BF16 y al menos ~4-6 GB de VRAM; el ejemplo del autor usa CUDA o MPS (Apple Silicon).
- Cabe en GPU de consumo: sí, en tarjetas con 6 GB o más en BF16; las versiones MLX-8bit, MLX-4bit y GGUF reducen aún más el requisito.
- Opciones de despliegue: Transformers (PyTorch), text-generation-inference (TGI), llama.cpp (vía GGUF), MLX (vía builds MLX), y endpoints compatibles según los tags del Hub.
- Latencia y throughput: no disponibles. El autor indica que la comparativa de modelos no mide latencia de despliegue.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento FIM (panel /108) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16 | ~1.5B | No disponible | 54 útil, 26 errores factuales | Apache 2.0 | Hugging Face |
| Qwen2.5-Coder-1.5B Base (MLX Q8) | ~1.5B | No disponible | 45 útil, 25 errores factuales | Apache 2.0 | Hugging Face |
| OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA | ~7B | No disponible | 69 útil | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Riesgo alto de alucinación: el modelo "casi siempre adivina" cuando falta evidencia o esta es contradictoria; ofreció texto en 72/72 casos no resueltos en la comprobación de desarrollo.
- No es fiable para entrada de datos desatendida, extracción factual ni resolución de conflictos.
- Puede sugerir acciones destructivas: en desarrollo sugirió borrar una carpeta compartida cuando el usuario solo quería quitar un acceso directo de la barra lateral.
- Puede entrar en bucles de dígitos incluso con respuestas de 24 tokens; se recomienda rechazar secuencias largas del mismo dígito y repeticiones.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Requiere revisión humana de números, comandos, enlaces y fechas antes de aceptar cualquier sugerencia; mantener la inserción automática desactivada.
- Hay que leer la oración completa, incluido el texto posterior al cursor, para validar la inserción.
- No aplicar el LoRA sobre el modelo fusionado: duplicaría la actualización.
- Versión experimental (v0.1.0-rc1); el tamaño y la dirección de la ventaja frente al base son inciertos (p = 0.21).
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-BF16
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B/tree/df3ce67c0e24480f20468b6ef2894622d69eb73b
- Adaptador LoRA: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-LoRA
- Versión MLX-8bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-8bit
- Versión MLX-4bit: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-MLX-4bit
- Versión GGUF: https://huggingface.co/OpenInline/Qwen2.5-Coder-1.5B-Markdown-FIM-GGUF
- Adaptador 7B: https://huggingface.co/OpenInline/Qwen2.5-Coder-7B-Markdown-FIM-LoRA/tree/v0.1.0-rc1
- Dataset OpenInline FIM: https://huggingface.co/datasets/OpenInline/OpenInline-FIM/tree/86f00b1089089f98441ad9105dd3a1475f1926dc
- Dataset Markdown Decisions: https://huggingface.co/datasets/OpenInline/Markdown-Decisions/tree/294804040390f78853808f6e389fa7e356254cfe
- Repositorio OpenInline: https://github.com/OpenInline/OpenInline

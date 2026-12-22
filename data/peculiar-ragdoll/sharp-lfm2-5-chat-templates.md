# peculiar-ragdoll/Sharp-LFM2.5-Chat-Templates

## Resumen

Sharp LFM2.5 Chat Templates es una plantilla de chat (chat template) en formato Jinja para el modelo LiquidAI/LFM2.5-24B-A2B, publicada por el usuario peculiar-ragdoll. No es un modelo de pesos, sino un conjunto de ficheros de plantilla que sustituye a la plantilla oficial de Liquid AI para corregir cuatro errores de renderizado y anadir un prompt de concision denominado Sharp.

La plantilla mantiene intactos los tokens de control de LFM2.5, la codificacion Pythonica de llamadas a herramientas y la apertura automatica de la etiqueta think en el prompt de generacion. Las correcciones afectan al mapeo del rol developer a system, al truncado de respuestas pasadas que mencionan la etiqueta de cierre think, a la reproduccion de trazas de razonamiento sin etiqueta de apertura y a la fuga de adjuntos multimodales en el prompt.

Es relevante para desarrolladores que despliegan LFM2.5-24B-A2B en servidores que no remapean roles (transformers, vLLM, MLX) o que necesitan respuestas mas concisas sin modificar el system prompt del usuario. El autor indica que la compatibilidad esta verificada pero que el efecto de la concision aun no se ha medido en este modelo concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (plantilla de chat Jinja para LFM2.5-24B-A2B; el modelo base es un transformer MoE de Liquid AI) |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del modelo base indica 24B totales) |
| Parametros activos | No disponible en la informacion proporcionada (el nombre del modelo base indica 2B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el autor verifica sobre el GGUF Q4_K_M del proveedor) |
| Idiomas soportados | No disponibles |
| Licencia | lfm1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | No aplica (repositorio de plantillas Jinja; el modelo base se distribuye en safetensors y GGUF) |

## Arquitectura y entrenamiento

Este repositorio no contiene pesos ni un proceso de entrenamiento. Contiene una plantilla de chat Jinja pensada para ser usada con el modelo LiquidAI/LFM2.5-24B-A2B, un modelo MoE de Liquid AI con 24B parametros totales y 2B activos segun la nomenclatura del identificador. La plantilla respeta la arquitectura de tokens de control de LFM2.5, su codificacion Pythonica de tool calls y la apertura automatica de la etiqueta think en el prompt de generacion.

Las cuatro correcciones aplicadas son: (1) los mensajes con rol developer se renderizan como system, lo que afecta a clientes OpenAI modernos como Codex o la Responses API; (2) las respuestas pasadas que mencionan la etiqueta de cierre think ya no se truncan, y las trazas de razonamiento en linea se cortan en la primera etiqueta de cierre en lugar de la ultima; (3) las trazas de razonamiento en bruto se reproducen con su etiqueta de apertura think para evitar etiquetas de cierre huerfanas; (4) los adjuntos multimodales (imagen, audio, video, fichero) se sustituyen por marcadores como [image omitted] o [attachment omitted] en lugar de volcarse como JSON o como token especial image.

Ademas, se anade el prompt Sharp de concision, identico palabra por palabra al de la plantilla Qwen Sharp v22.5.0, insertado despues del system prompt del usuario y antes de la lista de herramientas. No se modifica el kwarg preserve_thinking de Liquid, ni los hooks de generation y continue-final-message de transformers, ni el comportamiento de error ante argumentos de herramienta en formato JSON string.

## Capacidades

- Generacion de texto y razonamiento con modo thinking siempre activo en LFM2.5 (la plantilla abre la etiqueta think en el prompt de generacion).
- Soporte de tool calling y function calling mediante la codificacion Pythonica propia de LFM2.5.
- Compatibilidad con clientes OpenAI que envian el system prompt con rol developer (Codex, Responses API).
- Renderizado correcto de conversaciones multi-turno que contienen menciones literales a la etiqueta de cierre think en respuestas anteriores.
- Manejo seguro de adjuntos multimodales en prompts de texto: se omiten con marcadores explicitos en lugar de filtrar base64 o tokens especiales.
- Reproduccion de trazas de razonamiento en bruto con etiqueta de apertura think, evitando etiquetas de cierre huerfanas en el turno actual.
- Compatibilidad con llama.cpp, vLLM, MLX y transformers (el autor verifica el comportamiento en ambos sentidos con check_template.py).
- Prompt de concision Sharp integrado que reduce preambulos y relleno sin sustituir el system prompt del usuario.
- Capacidades multimodales: no aplica, LFM2.5-24B-A2B es un modelo solo de texto y la plantilla omite los adjuntos.

## Casos de uso

- Despliegue de LFM2.5-24B-A2B en vLLM o transformers con clientes OpenAI modernos: la plantilla remapea el rol developer a system, evitando que el system prompt se renderice con un rol no visto en entrenamiento y que la lista de herramientas acabe en un turno system separado.
- Servidores de agentes con tool calling: la codificacion Pythonica de llamadas a herramientas se mantiene intacta, por lo que pipelines de function calling existentes siguen funcionando sin cambios en el codigo del cliente.
- Aplicaciones con historial conversacional que discuten la propia etiqueta think (documentacion, soporte tecnico sobre prompting): las respuestas pasadas que mencionan la etiqueta de cierre ya no se truncan al reproducirse, preservando el contexto.
- Clientes que reproducen la salida en bruto del modelo (reasoning-format none o almacenamiento literal de content): la plantilla anade la etiqueta de apertura think para que el turno actual no quede con una etiqueta de cierre huerfana.
- Integracion con APIs que envian partes image_url, input_text u output_text: los adjuntos se renderizan como [image omitted] o [attachment omitted] en lugar de volcar base64 en el prompt o emitir un token especial image sin imagen.
- Reduccion de longitud de respuesta en produccion: el prompt Sharp insertado tras el system prompt reduce preambulos y relleno sin eliminar advertencias ni incertidumbres, pensado para agentes que priorizan concision.
- Evaluacion comparativa entre familias: el prompt Sharp es identico al de Qwen Sharp v22.5.0, lo que permite comparar resultados entre LFM2.5 y Qwen con la misma instruccion de concision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que la compatibilidad esta verificada pero que el efecto del prompt de concision sobre longitud y calidad de respuesta en LFM2.5 aun no se ha medido; hay una ejecucion de Claw-Eval terse on/off preparada y pendiente de publicacion. Como referencia de otra familia, el autor cita que en Qwen el mismo prompt midio +7.4 en answer score y -59% en tokens de respuesta en Claw-Eval, pero no es un dato de LFM2.5.

## Requisitos de hardware

- Este repositorio no requiere hardware: es una plantilla Jinja que se carga en el servidor de inferencia.
- Los requisitos dependen del modelo base LiquidAI/LFM2.5-24B-A2B (24B parametros totales, 2B activos segun el identificador). No se dispone de datos de VRAM en la informacion proporcionada.
- El autor verifica la plantilla sobre el GGUF Q4_K_M del proveedor, lo que sugiere que el despliegue de referencia usa llama.cpp con cuantizacion Q4_K_M.
- Opciones de despliegue compatibles segun las etiquetas y la model card: llama.cpp, vLLM, MLX y transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | Sharp LFM2.5 Chat Templates | Qwen-Sharp-Chat-Templates | Plantilla oficial de Liquid AI (LFM2.5) |
|---|---|---|---|
| Tipo | Plantilla Jinja para LFM2.5-24B-A2B | Plantilla Jinja para modelos Qwen | Plantilla Jinja oficial de LFM2.5 |
| Rol developer a system | Si | Si (misma idea, aplicada a Qwen) | No |
| Truncado de respuestas con etiqueta think | Corregido | No disponible | Trunca en la ultima etiqueta de cierre |
| Reproduccion de traza en bruto | Anade etiqueta de apertura think | No disponible | Etiqueta de cierre huerfana |
| Adjuntos multimodales | Marcadores [image omitted] / [attachment omitted] | No disponible | Vuelca JSON o token especial image |
| Prompt de concision Sharp | Si (identico a Qwen Sharp v22.5.0) | Si | No |
| Licencia | lfm1.0 | No disponible | lfm1.0 |

## Limitaciones y advertencias

- El efecto del prompt Sharp sobre longitud y calidad de respuesta en LFM2.5 no esta medido; el autor no hace afirmaciones de ahorro de tokens ni de precision para este modelo.
- La plantilla solo es aplicable a LFM2.5-24B-A2B y familia; no es portable a otros modelos sin adaptar tokens de control y codificacion de tool calls.
- LFM2.5-24B-A2B es un modelo solo de texto: los adjuntos multimodales se omiten, no se procesan.
- La licencia lfm1.0 (etiquetada como "other") puede imponer restricciones de uso comercial; es necesario revisar el fichero LICENSE del repositorio antes de desplegar en produccion.
- El repositorio tiene 0 descargas y 24 likes en el momento de la consulta; no hay evidencia de adopcion en produccion.
- La plantilla asume que el modelo siempre piensa (etiqueta think abierta en el prompt de generacion); el prompt Sharp usa la variante "after thinking" en consecuencia.
- Los ejemplos de la model card oficial de LFM2.5 muestran argumentos con comillas dobles y la llamada antes del texto; la plantilla renderiza comillas simples, texto primero y literales JSON en argumentos anidados. El autor indica que la plantilla refleja lo que el modelo genera realmente y que el ejemplo de la card es anterior a LFM2.5.
- El comportamiento de la plantilla puede variar entre servidores: llama.cpp ya remapea el rol developer antes de renderizar, mientras que transformers, vLLM y los servidores MLX no lo hacen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/peculiar-ragdoll/Sharp-LFM2.5-Chat-Templates
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-24B-A2B
- Plantilla Qwen Sharp (referencia): https://huggingface.co/peculiar-ragdoll/Qwen-Sharp-Chat-Templates

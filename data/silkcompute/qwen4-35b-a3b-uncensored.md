# silkcompute/Qwen4-35B-A3B-Uncensored

## Resumen
Qwen4-35B-A3B-Uncensored es una version abliterada del modelo multimodal Qwen4-35B-A3B de Qwen, publicada por el usuario silkcompute en Hugging Face. Se trata de un transformer de tipo Mixture of Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos, disenado para generacion de codigo, razonamiento y uso de herramientas, con soporte de entradas de texto, imagen y video. La abliteracion elimina el comportamiento de rechazo directamente de los pesos, de modo que el modelo no aplica filtros de contenido adicionales; silkcompute indica ademas que su API alojada no anade filtrado.

El hecho relevante es que, en el momento de redactar esta ficha, los pesos no estan subidos al repositorio de Hugging Face: la model card indica que se publicaran cuando esten listos y que el modelo solo puede usarse a traves de la API alojada de Silk Compute con el ID `qwen4-35b-a3b-uncensored`. La precision declarada es NVFP4, el contexto alcanza 1.048.576 tokens y la salida maxima es de 131.072 tokens, con niveles de esfuerzo de razonamiento `low`, `high` y `max`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) basada en transformer, derivada de Qwen/Qwen4-35B-A3B |
| Parametros totales | 35.000 millones |
| Parametros activos | 3.000 millones |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | NVFP4 (precision declarada por el autor); no disponible el detalle de otras cuantizaciones |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | no disponible (no hay pesos publicados en el repositorio) |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un MoE derivado de transformer con 35.000 millones de parametros totales y 3.000 millones activos por token, orientado a tareas de codigo, agentes de herramientas y razonamiento multimodal (texto, imagen y video). Sobre esa base se aplica una abliteracion, tecnica de edicion de pesos que identifica la direccion representacional asociada al rechazo y la elimina de las matrices de proyeccion, de forma que el modelo deja de mostrar el comportamiento de negativa aprendido durante el ajuste de alineamiento.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre innovaciones tecnicas especificas del modelo base. La model card unicamente menciona la precision NVFP4, el contexto de 1.048.576 tokens, la salida maxima de 131.072 tokens y la existencia de tres niveles de esfuerzo de razonamiento (`low`, `high`, `max`).

## Capacidades
- Generacion de texto y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `max`).
- Generacion y asistencia en codigo, segun los tags del repositorio (`coding`) y los ejemplos de uso de la model card (scripts CLI, validadores de JSON Schema en paralelo).
- Soporte de tool calling y function calling, orientado a agentes y razonamiento multi-paso.
- Capacidades multimodales de tipo `image-text-to-text`: entradas de texto, imagenes y video.
- Conversacion multi-turno con memoria larga gracias al contexto de 1.048.576 tokens.
- Salida de hasta 131.072 tokens, adecuada para generacion extensa y tareas agenticas largas.
- Capacidades multilingues: la model card declara unicamente ingles como idioma soportado.
- Sin filtros de contenido: la abliteracion elimina el comportamiento de rechazo en los pesos y el proveedor alojado no aplica filtro adicional.

## Casos de uso
- Generacion de codigo en pipelines de CI/CD: el modelo recibe fragmentos de repositorio, ejecuta razonamiento en modo `high` o `max` y puede invocar herramientas para validar, formatear o comprobar resultados antes de proponer un parche.
- Agentes autonomos con uso de herramientas: los 3.000 millones de parametros activos y el soporte de function calling permiten ciclos multi-paso con varias llamadas a herramienta por peticion sin un coste de inferencia proporcional a los 35.000 millones totales.
- Analisis de documentos e imagenes de gran tamano: con 1.048.576 tokens de contexto puede procesar repositorios completos, transcripciones extensas o conjuntos de capturas y diagramas en una sola ventana.
- Asistencia en tareas de seguridad ofensiva y analisis de codigo malicioso: al no aplicar rechazo, es util en laboratorios de analisis de muestras, revision de exploits y formacion en seguridad donde el modelo alineado se negaria a responder.
- Procesamiento de video e imagen para extraccion estructurada: el soporte de entradas `image-text-to-text` con texto, imagen y video permite generar descripciones, transcripciones o salidas en JSON schema sobre material audiovisual.
- Entornos de desarrollo asistido con integracion por API compatible con OpenAI o Anthropic: la model card documenta su uso desde Claude Code, Codex, OpenCode, Cursor o Hermes Agent mediante `npx silkcompute`.
- Generacion de contenido sin restricciones editoriales: casos de escritura creativa o documental donde el comportamiento de rechazo del modelo base resulta un obstaculo, siempre bajo responsabilidad del operador.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a una entrada de blog de silkcompute para benchmarks y comparativas, pero los numeros no aparecen en el contenido proporcionado.

## Requisitos de hardware
- Pesos publicados: no hay pesos en el repositorio, por lo que no puede ejecutarse en local en la fecha de esta ficha; solo esta disponible la API alojada `https://api.silkcompute.com`.
- VRAM estimada si se publicaran los pesos en NVFP4: aproximadamente 17-19 GB para los 35.000 millones de parametros a 4 bits, mas memoria adicional para el contexto KV, que con 1.048.576 tokens de ventana puede ser muy elevada y obliga a reducir el contexto o usar atencion eficiente.
- GPU recomendadas para inferencia local (estimacion no confirmada por el autor): RTX 5090 o RTX 4090 (24-32 GB) en cuantizacion 4 bits con contexto moderado; A100 o H100 (80 GB) para contextos largos.
- Caberia en consumer GPU de 24 GB o mas en cuantizacion 4 bits, siempre que se limite la longitud efectiva de contexto.
- Opciones de despliegue: no disponibles en el repositorio al no haber pesos. La model card solo documenta acceso mediante API con clientes compatibles con OpenAI o Anthropic.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (silkcompute) | 35B totales, 3B activos | 1.048.576 tokens | Texto, imagen y video | no disponible | Solo API alojada; sin pesos en HF |
| Qwen/Qwen4-35B-A3B | 35B totales, 3B activos | no disponible en la informacion | Texto, imagen y video | no disponible | Repositorio base en HF |
| Otras variantes abliteradas de modelos MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado de ninguna de las opciones, por lo que no puede establecerse una comparativa cuantitativa.

## Limitaciones y advertencias
- Los pesos no estan publicados: a fecha de actualizacion del repositorio (23 de diciembre de 2026) no existe descarga local ni despliegue propio posible, solo la API alojada.
- Licencia no disponible: no se puede asumir permiso para uso comercial, red de distribucion ni rediseno del modelo hasta que el autor publique el termino legal.
- La abliteracion elimina el comportamiento de rechazo de los pesos, lo que incrementa el riesgo de producir contenido danino, ilegal o sensible; el operador debe anadir sus propias politicas y moderacion de entrada y salida.
- El proveedor alojado afirma no almacenar prompts ni salidas, pero el operador debe verificar esa afirmacion con sus propios requisitos de cumplimiento antes de usar datos personales o confidenciales.
- Idioma: la model card declara unicamente ingles, por lo que el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion no cuantificado: no hay datos de evaluacion de fidelidad, y el modo de razonamiento `max` con contextos largos puede aumentar el consumo de tokens y la latencia.
- El contexto declarado de 1.048.576 tokens depende de la implementacion del servidor; en uso local con pesos NVFP4 la memoria KV puede ser prohibitiva.
- No se dispone de informacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad del modelo base.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/silkcompute/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pagina del modelo en Silk Compute: https://silkcompute.com/models/qwen4-35b-a3b-uncensored
- Documentacion de inicio rapido: https://silkcompute.com/docs/quickstart
- Guia de CLI: https://silkcompute.com/docs/cli
- Notas y benchmarks (segun la model card): https://silkcompute.com/blog/qwen-4-uncensored

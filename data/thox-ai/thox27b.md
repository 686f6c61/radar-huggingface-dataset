# Thox-ai/Thox27B

## Resumen

Thox27B es un paquete de inferencia local de 27.000 millones de parametros publicado por Thox-ai (THOX.ai) para ThoxFlash, su motor de inferencia nativo para Apple silicon. No es un checkpoint convencional de Transformers ni de MLX: el repositorio agrupa en un unico paquete de 17,4 GB el modelo objetivo cuantizado a 4 bits, un modelo borrador de decodificacion especulativa, el codificador de vision y el tokenizador, todo empaquetado para cargarse exclusivamente en ThoxFlash.

El modelo parte de `incoai/Qwen3.8-27B-DFlash2` y de su version cuantizada `mlx-community/Qwen3.8-27B-4bit`, lo que lo situa en la familia Qwen3.8 con 27B de parametros y cuantizacion de 4 bits. Su relevancia radica en el enfoque de despliegue: kernels Metal especializados, planificacion automatica de memoria y decodificacion especulativa integrada para ejecutar un modelo de 27B en un Mac con memoria unificada de 36 GB (48 GB recomendados), algo que en la practica exige soluciones muy optimizadas.

La licencia declarada es Apache-2.0, aunque la model card original lo describia como un paquete interno no destinado a redistribucion; una nota de visibilidad de diciembre de 2026 confirma que el repositorio es publico en Hugging Face y que los terminos de licencia y las limitaciones de uso siguen aplicando.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.8, segun el modelo base); no se detalla la configuracion interna |
| Parametros totales | 27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (cuantizacion del modelo objetivo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (los componentes conservan sus propias licencias) |
| Formato de pesos | Paquete propietario de ThoxFlash (no es safetensors ni GGUF estandar; el repo pesa 17,4 GB) |

## Arquitectura y entrenamiento

El paquete se construye sobre `incoai/Qwen3.8-27B-DFlash2` como modelo base y `mlx-community/Qwen3.8-27B-4bit` como referencia cuantizada, con relacion `quantized`. La arquitectura subyacente es la de la familia Qwen3.8 (transformer denso de 27B), pero la model card no aporta detalles sobre numero de capas, dimensiones, cabezas de atencion ni ventana de contexto. Tampoco se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable no esta en el entrenamiento sino en el empaquetado para inferencia: el repositorio incluye un modelo borrador para decodificacion especulativa junto al modelo objetivo de 4 bits, kernels Metal especializados y planificacion automatica de memoria. El motor expone razonamiento configurable mediante `reasoning_effort` con los niveles `low`, `medium`, `xhigh` y `none`, activado por defecto en `xhigh`, y devuelve el razonamiento en el campo `reasoning_content`. No se publica informacion sobre la arquitectura del borrador ni sobre el factor de aceleracion conseguido.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento configurable (`low`, `medium`, `xhigh`, `none`).
- Procesamiento de imagenes y PDF en linea: el paquete incluye codificador de vision y la API acepta imagenes y PDFs inline.
- Tool calling y function calling mediante API compatible con OpenAI Chat Completions y Responses, y con Anthropic Messages.
- Salida estructurada con JSON Schema.
- Streaming de respuestas.
- Integracion con agentes: la CLI permite conectar clientes como opencode, claude, codex o hermes contra el servidor local.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa integrada en el motor para acelerar la generacion.

## Casos de uso

- Asistente de programacion local en Mac: el servidor expone una API compatible con OpenAI y Anthropic, de modo que herramientas de codigo ya instaladas (opencode, claude, codex) pueden apuntar a `127.0.0.1:8000` y trabajar contra el modelo sin salir del equipo, con tool calling y salida JSON Schema para editar ficheros y ejecutar comandos.
- Procesamiento de documentos con vision: la API acepta imagenes y PDFs inline, por lo que el modelo puede resumir facturas, extraer campos de contratos escaneados o responder preguntas sobre documentacion tecnica en local, sin enviar los documentos a servicios externos.
- Agentes multi-paso con razonamiento controlado: el nivel `reasoning_effort` permite usar `xhigh` para tareas de planificacion compleja y `low` o `none` para tareas mecanicas, ajustando coste y latencia en flujos de varios pasos.
- Generacion estructurada de datos: con JSON Schema en la API, el modelo sirve para extraer entidades, clasificar tickets o rellenar formularios devolviendo siempre JSON valido, integrable en pipelines de datos internos.
- Chat interno con contexto sensible: al ejecutarse en el propio Mac con el servidor ligado a `127.0.0.1`, encaja en escenarios donde los datos no pueden salir del dispositivo, como borradores legales o analisis de codigo propietario.
- Prototipado de aplicaciones de IA en Apple silicon: el paquete permite desarrollar y probar aplicaciones con un modelo de 27B en un portatil con 36-48 GB de memoria unificada antes de decidir un despliegue en servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay ningun resultado de THOX GATE49 publicado para este paquete.

## Requisitos de hardware

- Memoria unificada: 36 GB minimos; 48 GB o mas recomendados.
- Hardware: Mac con Apple silicon reciente y macOS actualizado; no se especifica la generacion minima de chip.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas, el paquete carga unicamente en ThoxFlash sobre Metal.
- Opciones de despliegue: exclusivamente ThoxFlash (`brew install thoxflash` y `thoxflash serve --model Thox-ai/Thox27B`); no es compatible con vLLM, llama.cpp, Ollama, TGI ni MLX.
- Latencia y throughput: no disponibles; la decodificacion especulativa y los kernels Metal estan orientados a reducir la latencia, pero no se publican cifras.
- Descarga inicial: 17,4 GB, con verificacion del paquete y comprobacion de memoria disponible al arrancar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Thox27B | 27B | no disponible | no disponible | Apache-2.0 | Paquete publico, solo ThoxFlash |
| incoai/Qwen3.8-27B-DFlash2 (modelo base) | 27B | no disponible | no disponible | no disponible | Hugging Face |
| mlx-community/Qwen3.8-27B-4bit | 27B (4-bit) | no disponible | no disponible | no disponible | Hugging Face, runtime MLX |
| Otros modelos de 27B de la familia Qwen | 27B | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los modelos de los que se tiene referencia directa en la informacion proporcionada; no hay datos de rendimiento ni de contexto para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- El paquete carga unicamente en ThoxFlash; otros runtimes (Transformers, MLX, llama.cpp, vLLM) no pueden utilizarlo.
- La cuantizacion a 4 bits sacrifica precision a cambio de tamano, segun la propia model card.
- Es una compilacion interna: el comportamiento y el empaquetado pueden cambiar sin aviso.
- La model card original lo describia como repositorio privado y no destinado a redistribucion; la nota de visibilidad de 2026-12-23 confirma que es publico, pero las limitaciones de uso y los terminos de licencia siguen vigentes.
- El servidor se liga a `127.0.0.1` y la autenticacion esta desactivada por defecto; hay que definir `THOXFLASH_API_KEY` antes de exponerlo fuera del Mac.
- Los componentes del paquete conservan sus propias licencias; los kernels GGUF de ThoxFlash incluyen material de llama.cpp bajo licencia MIT.
- No hay datos publicados sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto, por lo que estos aspectos no pueden evaluarse con la informacion disponible.
- No se ha publicado ninguna evaluacion de calidad (THOX GATE49 u otra) para este paquete.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Thox-ai/Thox27B
- Modelo base: https://huggingface.co/incoai/Qwen3.8-27B-DFlash2
- Version cuantizada de referencia: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit

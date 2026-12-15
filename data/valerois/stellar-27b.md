# Valerois/Stellar-27B

## Resumen

Stellar 27B es un ajuste fino (finetune) del modelo Qwen/Qwen3.8-27B desarrollado por Valerois, orientado a la generacion de codigo web, escenas interactivas de Three.js y funciones de Python a partir de prompts cortos. Se distribuye unicamente en formato GGUF cuantizado en precision mixta IQ3_XXS (12,44 GB), pensado para ejecutarse en local sobre una unica GPU, con soporte para llama.cpp y LM Studio.

El modelo hereda la arquitectura y el conocimiento del Qwen3.8-27B base, e incorpora una plantilla de chat con modo de razonamiento configurable (Thinking on/off y niveles de esfuerzo Low, Medium y Extra High), soporte de tool calling y entrada multimodal mediante un proyector de vision separado en F16. Su ventana de contexto nativa llega a 128K tokens, con una configuracion recomendada de arranque de 32K.

Es relevante porque propone un flujo de trabajo muy concreto: convertir una frase en una interfaz web o una escena 3D ejecutable en navegador, con un peso lo suficientemente reducido como para caber en GPUs de consumo de gama alta, y con licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B; detalles internos no disponibles) |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (configuracion de 32K recomendada para arranque) |
| Tipos de cuantizacion | GGUF IQ3_XXS en precision mixta (12,44 GB); proyector de vision F16 (928 MB) |
| Idiomas soportados | Ingles (en), turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio) |

## Arquitectura y entrenamiento

Stellar 27B es un finetune del modelo Qwen/Qwen3.8-27B, segun los metadatos del Hub (`base_model_relation: finetune`). No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card no detalla la arquitectura interna mas alla de la herencia del modelo base.

Los elementos tecnicos destacables que si aparecen son: una plantilla de chat embebida que soporta entrada de imagenes y llamadas a herramientas, un modo de razonamiento con niveles de esfuerzo (Low, Medium, Extra High, mapeado a `xhigh`), y una cuantizacion en precision mixta IQ3_XXS con fichero imatrix. La distribucion se hace exclusivamente en GGUF, lo que implica que el modelo esta pensado para inferencia con llama.cpp y runtimes compatibles, no para PyTorch o vLLM en su forma actual.

## Capacidades

- Generacion de codigo web: HTML, CSS y JavaScript a partir de prompts cortos en lenguaje natural.
- Generacion de escenas interactivas en Three.js, con ejemplos publicados de escena de tranvia, exposicion botanica, escuela de surf y lavanderia en miniatura.
- Generacion de funciones de Python, evaluada en HumanEval y en un conjunto adicional de 12 tareas.
- Razonamiento configurable: modo Thinking activable y desactivable, con niveles de esfuerzo Low, Medium y Extra High.
- Tool calling / function calling mediante plantilla de chat compatible con clientes que la soporten.
- Entrada multimodal de imagenes mediante proyector de vision F16 separado (no evaluado en esta revision).
- Contexto largo: hasta 128K tokens, con una prueba sintetica de recuperacion con 130.958 tokens de entrada.
- Capacidades multilingues limitadas a ingles y turco segun los metadatos del modelo.
- Compatible con endpoints y con LM Studio (`lms get valerois/stellar-27b`).

## Casos de uso

- Prototipado rapido de interfaces web: el modelo convierte una frase como "disena una web para una exposicion botanica" en un documento HTML completo, util para generar maquetas y primeras versiones antes de pasar a un desarrollo formal.
- Generacion de escenas Three.js para demos y presentaciones: a partir de una descripcion breve produce codigo ejecutable en navegador, adecuado para pruebas de concepto de visualizacion 3D.
- Asistente de programacion en Python para funciones aisladas: con HumanEval en torno al 90% (148-150 de 164), es util como generador de funciones pequenas en entornos de desarrollo local.
- Automatizacion con tool calling: la plantilla soporta llamadas a funciones, lo que permite integrarlo en agentes que consulten APIs o ejecuten acciones, siempre validando funcion y argumentos antes de ejecutar.
- Procesamiento de documentos largos con contexto de 128K: la prueba sintetica de recuperacion con 130.958 tokens indica que puede usarse para busqueda y extraccion sobre entradas muy extensas, aunque con consumo de memoria elevado.
- Analisis de imagenes con el proyector de vision: entrada de capturas o diagramas para generar codigo o descripciones, con la advertencia de que esta capacidad no fue evaluada en esta revision.
- Despliegue local en estaciones de trabajo con una sola GPU: al distribuirse en GGUF IQ3_XXS de 12,44 GB, cabe en GPUs de consumo de gama alta y permite trabajar sin conexion a servicios externos.

## Benchmarks y rendimiento

| Prueba interna | Stellar 1.5 | Qwen3.8 27B IQ3_XXS |
|---|---:|---:|
| HumanEval, primera ejecucion | 148/164 | 158/164 |
| HumanEval, ejecucion repetida | 150/164 | 155/164 |
| Tareas adicionales de Python | 10/12 | 9/12 |

Las pruebas se realizaron con una respuesta por problema, Thinking desactivado y temperatura 0. La ejecucion repetida uso semilla 708 y contexto de 65.536 tokens por peticion. En los 147 problemas de HumanEval que ambos modelos resolvieron en esa ejecucion, Stellar produjo menos lineas normalizadas en 67 soluciones, las mismas en 70 y mas en 10 (tras eliminar comentarios, docstrings y diferencias de formato).

Comprobaciones visuales: los 24 prompts cortos produjeron documentos HTML o SVG completos. Se registraron errores de navegador en 2 de 10 escenas Three.js y en 1 de 2 animaciones. La galeria publicada es una seleccion, no una tasa de exito.

Fallos conocidos: en HumanEval #10 Stellar genero un palindromo mas largo de lo necesario; en #130 enumero casos durante 65.257 tokens hasta llenar el contexto.

## Requisitos de hardware

- VRAM estimada: el fichero GGUF IQ3_XXS ocupa 12,44 GB; el proyector de vision F16 anade 928 MB. Con contexto de 128K y cache KV Q4_0 se midieron 14.586 MiB de memoria de proceso tras la generacion en una RTX PRO 6000 de 96 GB. Con cache KV Q8 se alcanzaron 16.606 MiB incluso con una entrada corta.
- GPU recomendadas: RTX PRO 6000 (96 GB) para la configuracion de 128K verificada. El uso en una GPU fisica de 16 GB no esta verificado por el autor.
- GPU de consumo: el peso de 12,44 GB sugiere que puede caber en GPUs de 16 GB o superiores, pero el autor indica explicitamente que el funcionamiento en 16 GB no esta verificado, y hay que dejar margen para el escritorio y otras aplicaciones.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -fa on -ctk q4_0 -ctv q4_0 -c 32768 -np 1 -b 256 -ub 128 --jinja --reasoning off`) y LM Studio (`lms get valerois/stellar-27b`). No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. El autor solo reporta memoria, no velocidad de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | HumanEval (referencia) | Licencia | Formato |
|---|---|---|---|---|---|
| Stellar 27B (Valerois) | 27,3B | 128K | 148-150/164 | Apache 2.0 | GGUF IQ3_XXS |
| Qwen3.8 27B (base, IQ3_XXS) | 27,3B | No disponible en la informacion | 155-158/164 | Apache 2.0 (heredada) | GGUF IQ3_XXS |
| Otras alternativas de ~27B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa con datos es frente al modelo base Qwen3.8-27B en la misma cuantizacion: Stellar rinde ligeramente por debajo en HumanEval (148-150 frente a 155-158) pero por encima en las 12 tareas adicionales de Python (10/12 frente a 9/12), y genera codigo mas conciso en la mayoria de soluciones compartidas. No se dispone de datos de benchmarks frente a otros modelos de la misma categoria.

## Limitaciones y advertencias

- Riesgo de alucinacion y errores en codigo: se documentan fallos concretos en HumanEval (#10 y #130, este ultimo con enumeracion hasta llenar 65.257 tokens de contexto). En aplicaciones desatendidas conviene fijar un presupuesto de respuesta y probar las funciones generadas con casos limite.
- Codigo generado no verificado: los documentos HTML o SVG completos pueden tener recursos ausentes, estilos deficientes o controles que no funcionan. Se recomienda revisar dependencias y ejecutar el codigo en un navegador aislado.
- Capacidades no evaluadas: la entrada de imagenes y el tool calling dependen del runtime y no fueron evaluadas en esta revision. Hay que validar funcion y argumentos antes de ejecutar cualquier llamada.
- Idiomas: solo ingles y turco segun los metadatos; el rendimiento en castellano no esta documentado.
- Contexto: la configuracion de 128K exige `--fit off --cache-ram 0` y consume alrededor de 14,5-16,6 GB de memoria, con el riesgo de no caber en GPUs de 16 GB junto con el escritorio.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3.8-27B impone sus propios terminos que conviene revisar antes de redistribuir.
- Madurez: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, y la version publicada es la 1.5; se trata de un modelo reciente con poca validacion externa.
- Cuantizacion agresiva: IQ3_XXS es una cuantizacion de 3 bits; el rendimiento puede degradarse frente a cuantizaciones mayores, especialmente en tareas de razonamiento largo.

## Enlaces

- Hugging Face: https://huggingface.co/Valerois/Stellar-27B
- Descarga GGUF IQ3_XXS: https://huggingface.co/Valerois/Stellar-27B/resolve/main/Stellar-27B-v1.5-IQ3_XXS.gguf?download=true
- Proyector de vision F16: https://huggingface.co/Valerois/Stellar-27B/resolve/main/mmproj-Stellar-27B-F16.gguf?download=true
- LM Studio: https://lmstudio.ai/valerois/stellar-27b
- Checksums SHA-256: https://huggingface.co/Valerois/Stellar-27B/blob/main/SHA256SUMS
- Configuracion de runtime: https://huggingface.co/Valerois/Stellar-27B/blob/main/model.yaml
- Manifiesto del paquete: https://huggingface.co/Valerois/Stellar-27B/blob/main/manifest.json
- Ejemplos: https://huggingface.co/Valerois/Stellar-27B/tree/main/examples
- Escena de tranvia: https://huggingface.co/Valerois/Stellar-27B/blob/main/examples/tram.html.txt
- Exposicion botanica: https://huggingface.co/Valerois/Stellar-27B/blob/main/examples/botanical.html.txt
- Escuela de surf: https://huggingface.co/Valerois/Stellar-27B/blob/main/examples/surf.html.txt
- Lavanderia en miniatura: https://huggingface.co/Valerois/Stellar-27B/blob/main/examples/laundromat.html.txt

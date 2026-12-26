# Outlier-Ai/Outlier-Code-27B-MLX-4bit

## Resumen

Outlier Code 27B (MLX 4-bit) es una configuracion afinada para codigo de los pesos Core 27B de Outlier, derivados a su vez del modelo base Qwen/Qwen3.6-27B. El artefacto lo publica Outlier-Ai como checkpoint de investigacion, no como modelo distribuido en su aplicacion Outlier, y consiste en una conversion a cuantizacion de 4 bits en formato MLX destinada a ejecucion local en Apple Silicon (M1, M2, M3 y M4), sin nube y completamente offline.

Segun la model card, no se trata de un entrenamiento nuevo: comparte los mismos tensores safetensors que Core 27B y se diferencia por una plantilla de chat especifica para codigo, temperatura mas baja y un system prompt especializado en programacion. El modelo esta orientado a generacion y completado de codigo, edicion consciente de repositorio, razonamiento con modo de pensamiento (etiquetas think), uso de herramientas y function calling, y cubre 16 idiomas.

Su relevancia actual reside en que permite desplegar un modelo de 27B cuantizado a 4 bits en ordenadores Mac con memoria unificada, mediante `mlx-lm`, con licencia Apache 2.0 heredada del modelo base. El repositorio ocupa 15,2 GB y registra 83 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Qwen3.6 (tag `qwen3_5`), convertida a MLX; detalles internos de la arquitectura no disponibles |
| Parametros totales | 27B (segun denominacion del modelo y modelo base Qwen/Qwen3.6-27B; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit (4bit) |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (16 idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), repositorio de 15,2 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su identificador Qwen/Qwen3.6-27B y del tag `qwen3_5` incluido en el repositorio. El artefacto publicado es una conversion a MLX con cuantizacion de 4 bits, etiquetada como `qwen3_5` y compatible con la libreria `mlx-lm`. No se indica si el modelo base emplea mezcla de expertos, atencion lineal ni otras innovaciones especificas.

Respecto al entrenamiento, la model card indica explicitamente que Outlier Code 27B comparte los mismos pesos safetensors que Outlier Core 27B y que la diferencia estriba en la plantilla de chat, una temperatura de muestreo mas baja y un system prompt orientado a codigo. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo se presenta como checkpoint de investigacion cuyas cifras proceden de experimentos internos y no de las pruebas de publicacion de Outlier.

## Capacidades

- Generacion de texto conversacional en 16 idiomas (ingles, chino, frances, espanol, portugues, aleman, italiano, ruso, japones, coreano, arabe, vietnamita, tailandes, neerlandes y polaco).
- Generacion y autocompletado de codigo, con especializacion declarada en tareas de programacion.
- Edicion de codigo consciente de repositorio, segun la model card ("repo-aware editing").
- Razonamiento con modo de pensamiento activado mediante etiquetas think.
- Soporte de tool calling y function calling.
- Flujos agente y razonamiento multi-paso, indicados por los tags `agentic` y `tool-use`.
- Ejecucion local y offline en Apple Silicon sin dependencia de la nube (tags `edge-ai`, `no-cloud`, `on-device`, `private-ai`).
- Carga directa mediante `mlx-lm` en Python o por linea de comandos.

## Casos de uso

- Asistente de programacion local en un Mac: el modelo puede generar funciones, explicar codigo y proponer refactorizaciones desde `mlx-lm` sin enviar codigo propiedad de la empresa a servicios externos, gracias a su ejecucion offline en Apple Silicon.
- Edicion consciente de repositorio: con los pesos cargados en un portatil o Mac Studio, se puede usar como copiloto para modificar varios ficheros de un proyecto y mantener coherencia con el contexto del repositorio, funcion para la que la model card indica que esta afinado.
- Autocompletado de codigo en IDE o editor: el modelo, configurado con temperatura baja, resulta adecuado para sugerencias de completado de linea y bloque en herramientas de desarrollo que acepten un backend local MLX.
- Generacion de tests y documentacion: dado su enfoque en codigo, puede producir pruebas unitarias y comentarios a partir de funciones existentes, integrándose en scripts de pre-produccion ejecutados en la estacion del desarrollador.
- Prototipado de agentes con tool calling: su soporte de function calling y razonamiento multi-paso permite construir agentes que invoquen APIs locales o herramientas de linea de comandos antes de emitir una respuesta final.
- Atencion a usuarios tecnicos multilingues: la cobertura de 16 idiomas permite responder dudas de programacion o soporte en espanol, frances, aleman y otros idiomas desde una misma instancia local.
- Analisis de codigo en entornos con requisitos de privacidad: empresas que no pueden usar servicios en la nube pueden desplegar el modelo en Mac Mini o Mac Studio para revisar codigo y resolver dudas internas sin salida de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a outlier.host/data para los benchmarks de los modelos distribuidos en la aplicacion Outlier, pero aclara que las cifras de este checkpoint son de experimentos internos y no de las pruebas de publicacion; esos datos no figuran en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 15,2 GB en cuantizacion 4-bit; el consumo real de memoria unificada durante la inferencia no esta especificado en la documentacion disponible.
- Hardware recomendado: chips Apple Silicon M1, M2, M3 y M4, segun los tags del repositorio; tambien se mencionan Mac Mini, Mac Studio, MacBook Air y MacBook Pro.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente para cargar 15,2 GB de pesos mas el estado de inferencia; no hay datos sobre compatibilidad con GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx-lm` para linea de comandos y Python; la aplicacion Outlier Desktop para Mac (instalable via `brew install --cask outlier-host/tap/outlier`), aunque la model card indica que este checkpoint no se distribuye en dicha aplicacion. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Outlier Code 27B (MLX 4-bit) | 27B (no verificado) | no disponible | MLX 4-bit | Apache 2.0 | Checkpoint de investigacion, afinado para codigo sobre Core 27B |
| Outlier Core 27B (MLX 4-bit) | 27B (no verificado) | no disponible | MLX 4-bit | Apache 2.0 | Mismos pesos safetensors, plantilla de chat generalista |
| Outlier Quick 26B (MLX 4-bit) | 26B (no verificado) | no disponible | MLX 4-bit | Apache 2.0 | Variante Pro para Mac, sin detalle de benchmarks |
| Qwen/Qwen3.6-27B | 27B (segun denominacion) | no disponible | Original sin cuantizar | Apache 2.0 (segun se infiere de la licencia heredada) | Modelo base del que derivan los anteriores |

## Limitaciones y advertencias

- La model card advierte de que se trata de un checkpoint de investigacion no distribuido en la aplicacion Outlier, con cifras procedentes de experimentos internos, por lo que su comportamiento no esta validado al mismo nivel que los modelos publicados.
- No se dispone de datos verificados de benchmarks; no se puede asegurar el rendimiento real en HumanEval u otras pruebas pese a que el tag `humaneval` aparece en el repositorio.
- La longitud de contexto no se indica; tareas que requieran ventanas largas de codigo o conversaciones extensas no pueden dimensionarse con la informacion disponible.
- El recuento de parametros (27B) procede de la denominacion del modelo y no ha sido verificado; no debe usarse para inferir el tamano exacto de los pesos.
- La cuantizacion de 4 bits puede degradar la calidad frente al modelo base sin cuantizar, especialmente en tareas de razonamiento y generacion de codigo complejo.
- La ejecucion esta ligada al ecosistema Apple (MLX y Metal); no se ofrece soporte documentado para CUDA, ROCm ni CPU generica.
- La licencia Apache 2.0 se hereda del modelo base; la model card indica que es un artefacto de conversion y que los pesos subyacentes se rigen por la licencia del modelo base, por lo que conviene revisar los terminos de Qwen/Qwen3.6-27B antes de uso comercial.
- Riesgo de alucinacion y sesgos: no disponible; no se han publicado evaluaciones de sesgo ni de fiabilidad en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Code-27B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Outlier Nano 4B: https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Vision 3.8 27B: https://huggingface.co/mlx-community/Qwen3.8-27B-4bit
- Sitio de Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Datos y benchmarks publicados por Outlier: https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard

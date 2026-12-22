# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit es una cuantizacion a 3 bits en formato MLX del modelo denso Muse-Glimmer-1.5-30B de Meta, preparada por netprojects para su ejecucion en Macs con Apple Silicon. El modelo base es un transformer denso de 30.000 millones de parametros orientado a programacion y flujos agente, con razonamiento de esfuerzo ajustable y una ventana de contexto de 1 millon de tokens. Esta variante mantiene las capacidades de vision y de invocacion de herramientas (tool calling) del original.

La relevancia de esta ficha reside en la tecnica de cuantizacion empleada: LayerFit v3, una receta propia de NetProjects que busca el rango de redondeo de cada grupo de pesos segun la importancia de cada entrada en texto de muestra y despues ajusta las escalas de los pesos redondeados contra las respuestas del modelo original. El resultado es un artefacto de 13,9 GB que cabe en un Mac de 24 GB de memoria unificada, con una perdida de calidad medida (KL de 0,220 sobre documentos frente a 0,330 del redondeo independiente) sustancialmente menor que la de un redondeo ingenuo a la misma profundidad de bits.

El encoder de vision conserva los pesos de 4 y 8 bits originales de Meta sin modificar, y el build es MLX estandar, sin necesidad de runtime personalizado. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B de Meta) |
| Parametros totales | 30.000 millones (modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 de tokens |
| Tipos de cuantizacion | 3 bits LayerFit v3 (todas las capas); encoder de vision con pesos originales de 4 y 8 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (repo de 27,8 GB; descarga de 13,9 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30.000 millones de parametros disenado por Meta para tareas de codigo y agentes, con un mecanismo de esfuerzo de razonamiento ajustable y una ventana de contexto de 1 millon de tokens. Esta variante no reentrena el modelo: aplica la receta LayerFit v3 de NetProjects, que para cada grupo de pesos explora el rango de redondeo usando la importancia de cada entrada sobre texto de muestra, redondea los pesos y a continuacion ajusta las escalas de los pesos redondeados contra las respuestas del modelo original. Todas las capas de este build usan 3 bits, segun el archivo `layerfit-recipe.json`.

La evaluacion del proceso se hizo comparando contra la version BF16 de Meta ejecutada en MLX, con dos conjuntos de referencia: 5.142 tokens generados por el modelo BF16 para 32 prompts de chat ("respuestas propias") y 13.845 posiciones de tokens de prosa, codigo, matematicas y otros idiomas no usados durante la construccion ("documentos"). El encoder de vision no se cuantiza con LayerFit: conserva los pesos de 4 y 8 bits de Meta sin cambios. El modelo requiere una version especifica de MLX-VLM (commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`) porque Muse Glimmer 1.5 lee las posiciones de imagen en un orden distinto al de la version 1.0.

## Capacidades

- Generacion de texto conversacional en formato image-text-to-text.
- Razonamiento con esfuerzo ajustable (modo de razonamiento configurable).
- Generacion y comprension de codigo.
- Entrada de imagenes (vision) mediante MLX-VLM; el encoder de vision se mantiene en 4 y 8 bits.
- Invocacion de herramientas y funciones (tool calling), verificado en los tests del build.
- Flujos agente y razonamiento multi-paso.
- Contexto de hasta 1 millon de tokens para documentos largos y conversaciones extensas.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo con tool calling integrado, ejecutandose integramente en un Mac de 24 GB sin enviar codigo a la nube, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Agente autonomo de desarrollo: con 1 millon de tokens de contexto y soporte de tool calling, puede mantener el estado de una tarea de refactorizacion sobre un repositorio grande y encadenar llamadas a herramientas en varios pasos.
- Analisis de documentos e imagenes combinados: al aceptar entrada image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados junto a texto de contexto largo.
- Atencion al cliente automatizada: la ventana de 1M tokens permite gestionar conversaciones multi-turno con historial extenso y documentacion de producto adjunta sin truncar.
- Procesamiento de documentacion tecnica: el modelo puede resumir o responder preguntas sobre manuales y especificaciones extensas en local, aprovechando el contexto largo y el rendimiento medido en documentos (80,7% de coincidencia de siguiente token frente al BF16).
- Prototipado de agentes en Apple Silicon: desarrolladores que necesitan validar pipelines de agentes con vision y herramientas antes de desplegar en infraestructura GPU pueden usar este build como entorno de desarrollo con huella de memoria de 15,3 GB pico.
- Automatizacion de tareas de matematicas y razonamiento: en la prueba de GSM8K con 200 preguntas y decodificacion voraz obtuvo 195/200, por lo que es util para calculo asistido y verificacion de pasos.

## Benchmarks y rendimiento

Datos medidos por el autor del build en un MacBook Pro M5 Max (128 GB) del 19 al 21 de diciembre de 2026, comparando siempre contra la version BF16 de Meta ejecutada en MLX. "Respuestas propias" son 5.142 tokens generados por el BF16 para 32 prompts de chat; "documentos" son 13.845 posiciones de tokens de prosa, codigo, matematicas y otros idiomas ajenos al proceso de construccion. Menor KL indica mayor cercania al original. GSM8K se ejecuto con decodificacion voraz y respuesta directa, sin razonamiento privado.

| Build | Tamano | Coincidencia siguiente token (respuestas propias) | Coincidencia siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit | 24,3 GB | 98,1% | 95,4% | 0,021 | 193/200 | 25,6 GB |
| 5-bit LayerFit | 20,9 GB | 97,1% | 92,9% | 0,042 | 193/200 | 22,1 GB |
| 4-bit LayerFit | 17,4 GB | 94,0% | 88,4% | 0,086 | 193/200 | 18,8 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3% | 84,4% | 0,133 | 194/200 | 17,9 GB |
| 4-bit LayerFit TCQ | 16,2 GB | 96,0% | 91,3% | 0,061 | 194/200 | 18,2 GB |
| **3-bit LayerFit (este build)** | **13,9 GB** | **88,2%** | **80,7%** | **0,220** | **195/200** | **15,3 GB** |
| 3-bit LayerFit TCQ | 12,7 GB | 92,5% | 85,6% | 0,129 | 192/200 | 14,2 GB |
| 2,5-bit LayerFit TCQ | 10,8 GB | 89,0% | 81,3% | 0,207 | 192/200 | 12,1 GB |
| 2-bit LayerFit TCQ | 9,2 GB | 83,5% | 76,6% | 0,322 | 187/200 | 10,6 GB |

Nota del autor: a igual tamano, LayerFit reduce el KL en documentos de 0,330 a 0,220 frente al redondeo independiente de cada peso. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval u otros) en la informacion disponible.

## Requisitos de hardware

- Memoria pico medida para este build: 15,3 GB en las pruebas del autor, por lo que encaja en Macs de 24 GB de memoria unificada.
- Recomendacion del autor por memoria del Mac: 16 GB usa el build 2-bit TCQ solo texto (7,5 GB, requiere `--trust-remote-code`); 24 GB usa este 3-bit LayerFit (13,9 GB); 32 GB usa 4-bit LayerFit (17,4 GB); 36 GB usa 5-bit (20,9 GB); 48 GB usa 6-bit (24,3 GB); 64 GB o mas usa 8-bit (33,4 GB).
- Plataforma: exclusivamente Apple Silicon mediante MLX y MLX-VLM; no esta pensado para GPU NVIDIA/AMD.
- Despliegue: libreria `mlx` con `mlx-vlm` (commit especifico `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`), mas `torch` y `torchvision` solo para el procesador de imagenes. El autor publica tambien una variante GGUF para llama.cpp en `netprojects/Muse-Glimmer-1.5-30B-GGUF`.
- Los builds solo texto (2-bit y 2,5-bit TCQ) se ejecutan en `mlx-lm` con menos memoria; para imagenes se anade el complemento de vision de 1,7 GB (`netprojects/Muse-Glimmer-1.5-30B-Vision-MLX`), que se descarga y carga al enviar la primera imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. La unica comparativa disponible es interna, entre los distintos builds de cuantizacion del mismo modelo base (tabla de la seccion de benchmarks), donde este 3-bit LayerFit ocupa el punto de 13,9 GB y 15,3 GB de memoria pico, con 88,2% de coincidencia en respuestas propias y KL de 0,220 en documentos.

## Limitaciones y advertencias

- La cuantizacion a 3 bits degrada la fidelidad respecto al BF16: 88,2% de coincidencia de siguiente token en respuestas propias y 80,7% en documentos, con KL de 0,220. Para tareas sensibles a matices conviene usar los builds de 4 bits o superiores.
- El modelo esta empaquetado exclusivamente para Apple Silicon con MLX; no se puede ejecutar en GPU NVIDIA sin convertir o recurrir a la variante GGUF.
- Requiere una version concreta de MLX-VLM (commit `fe418e09cfbade5e3629ef0c4b3961571c6c8ebf`) por el cambio en el orden de lectura de posiciones de imagen respecto a la version 1.0; versiones distintas pueden fallar con entradas de imagen.
- Los builds TCQ y los de solo texto requieren `--trust-remote-code`; este build de 3 bits LayerFit no lo necesita.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; como en cualquier modelo de 30B cuantizado, se recomienda validacion en produccion.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base es de Meta y conviene revisar los terminos del repositorio original.
- El recuento de parametros del repositorio no esta verificado; no deben inferirse tamanos de pesos ni de VRAM a partir de el.
- Las mediciones proceden de un unico equipo (MacBook Pro M5 Max de 128 GB); el rendimiento en otros chips puede variar.

## Enlaces

- Repositorio de este build: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Variante GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Complemento de vision: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 5-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- Build 4-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-4bit
- Build 3-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-3bit
- Build 2,5-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit
- Build 2-bit LayerFit TCQ: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit
- Build 2,5-bit LayerFit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2.5bit-text
- Build 2-bit LayerFit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- MLX-VLM (commit de referencia): https://github.com/Blaizzy/mlx-vlm/tree/fe418e09cfbade5e3629ef0c4b3961571c6c8ebf
- Catalogo de builds para Mac de NetProjects: https://huggingface.co/netprojects
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

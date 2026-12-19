# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo Muse Glimmer 1.5 30B de Meta Superintelligence Labs, publicada por netprojects para ejecucion en Apple Silicon. El modelo base es un transformer denso de 30.000 millones de parametros orientado a programacion y tareas de agente, con razonamiento ajustable (reasoning_effort) y una ventana de contexto de hasta 1 millon de tokens. Esta build ocupa 24,3 GB en disco y anade entrada de imagen y tool calling mediante MLX-VLM.

La relevancia de esta ficha radica en la receta de cuantizacion LayerFit v3, que combina busqueda del rango de redondeo por grupo de pesos con retroalimentacion de error GPTQ (Frantar et al., ICLR 2023). Segun la model card, la build de 6 bits conserva un 98,1% de coincidencia en el siguiente token frente al BF16 original sobre las propias respuestas del modelo y un 95,4% sobre documentos externos, con un KL de 0,021 y 193/200 aciertos en GSM8K. El modelo base se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Muse Glimmer 1.5) con encoder de vision |
| Parametros totales | 30B (segun el nombre del modelo base; recuento no verificado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1.000.000 tokens (segun la model card) |
| Tipos de cuantizacion | 6 bits (LayerFit v3 con GPTQ); encoder de vision en 4 y 8 bits originales de Meta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors), 24,3 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros de Meta Superintelligence Labs, disenado para programacion y flujos de agente, con razonamiento privado configurable mediante el parametro reasoning_effort (low, medium, high, xhigh; por defecto xhigh). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. El encoder de vision procesa las posiciones de imagen en un orden distinto al de la version 1.0, lo que exige una version concreta de MLX-VLM (commit fe418e09).

La innovacion tecnica de esta build es LayerFit v3, receta de netprojects que busca el rango de redondeo de cada grupo de pesos ponderando la importancia de cada entrada sobre texto de muestra, redondea con retroalimentacion de error GPTQ y evalua si asignar mas bits a determinadas capas mejora el resultado. En Muse Glimmer 1.5, la asignacion uniforme de bits por capa resulto optima en 3 y 4 bits, por lo que esta build usa 6 bits en todas las capas. Los pesos del encoder de vision se mantienen en los formatos 4 y 8 bits originales de Meta sin modificar.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento privado ajustable (reasoning_effort: low, medium, high, xhigh).
- Generacion de codigo y resolucion de problemas matematicos (193/200 en GSM8K con decodificacion greedy).
- Entrada de imagen y texto (pipeline image-text-to-text) mediante MLX-VLM.
- Tool calling y function calling, segun las etiquetas y la model card.
- Flujos de agente y razonamiento multi-paso.
- Contexto largo de hasta 1M tokens para documentos extensos.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con servidor compatible OpenAI via `python -m mlx_vlm server`.
- Ejecucion solo texto con mlx-lm (probado con 0.32.2).

## Casos de uso

- Asistente de programacion en local: el modelo genera funciones y explica codigo con razonamiento ajustable; con reasoning_effort bajo se reduce la latencia en tareas sencillas y con xhigh se obtiene un analisis mas profundo en refactorizaciones complejas.
- Revision de capturas de pantalla y errores: la entrada de imagen permite pasar un screenshot y preguntar por el error mostrado, util para depuracion interactiva en entornos de escritorio Mac.
- Agente con tool calling: las etiquetas de tool-calling y la ventana de 1M tokens permiten construir agentes que encadenan llamadas a herramientas sobre repositorios o documentacion extensa.
- Analisis de documentos largos: el contexto de hasta 1M tokens admite resumir o consultar libros tecnicos, logs o bases de codigo completas sin troceado agresivo.
- Automatizacion de atencion al cliente multi-turno: el modelo mantiene conversaciones con historial largo y puede invocar herramientas para consultar estado de pedidos o tickets.
- Generacion de codigo en pipelines de CI/CD: mediante el servidor compatible OpenAI se integra en herramientas de revision automatica de pull requests o generacion de tests.
- Prototipado de asistentes multimodales en Apple Silicon: al ejecutarse en MLX sin runtime personalizado, sirve para validar productos de vision-lenguaje en MacBook con 48 GB o mas.

## Benchmarks y rendimiento

Resultados comparativos de las builds de netprojects frente al BF16 de Meta en MLX, medidos en un MacBook Pro M5 Max (128 GB) el 19 de diciembre de 2026:

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL en documentos | GSM8K (200 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|
| 8-bit | 33,4 GB | 99,1% | 97,1% | 0,011 | 193/200 | 34,6 GB |
| 6-bit LayerFit (esta build) | 24,3 GB | 98,1% | 95,4% | 0,021 | 193/200 | 25,6 GB |
| 4-bit LayerFit | 17,4 GB | 93,1% | 87,9% | 0,100 | 194/200 | 18,8 GB |
| 4-bit INT4 de Meta | 16,5 GB | 93,3% | 84,4% | 0,133 | 194/200 | 17,9 GB |
| 3-bit LayerFit | 13,9 GB | 85,5% | 79,3% | 0,247 | 190/200 | 15,3 GB |

Las respuestas propias corresponden a 5.142 tokens generados por el BF16 para 32 prompts de chat; los documentos son 13.845 posiciones de token de prosa, codigo, matematicas y otros idiomas no usados en la construccion. GSM8K se ejecuto con decodificacion greedy y respuesta directa sin razonamiento privado. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- Memoria pico medida para esta build: 25,6 GB, por lo que requiere un Mac con 48 GB de memoria unificada o superior.
- Builds alternativas de netprojects: 3-bit (13,9 GB, 15,3 GB pico) para Mac de 24 GB; 4-bit (17,4 GB, 18,8 GB pico) para 32 GB; 8-bit (33,4 GB, 34,6 GB pico) para 64 GB o mas.
- GPU recomendadas: Apple Silicon exclusivamente (MLX); el modelo no esta pensado para GPUs NVIDIA. Para llama.cpp existe una version GGUF separada.
- Despliegue: MLX-VLM (commit fe418e09 o posterior) para imagen y texto; mlx-lm 0.32.2 o posterior para solo texto; servidor compatible OpenAI con `python -m mlx_vlm server`.
- Dependencias: PyTorch y torchvision solo para el procesador de imagen.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit | 30B densos | 1M tokens | 98,1% coincidencia next-token, GSM8K 193/200 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B densos | 1M tokens | 99,1% coincidencia, GSM8K 193/200 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit | 30B densos | 1M tokens | 93,1% coincidencia, GSM8K 194/200 | Apache 2.0 | Hugging Face, MLX |
| Muse-Glimmer-1.5-30B-GGUF | 30B densos | 1M tokens | No disponible | Apache 2.0 | Hugging Face, llama.cpp |

No se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base incluye una Usage Policy de Meta adicional a la licencia Apache 2.0; conviene revisarla antes de uso comercial.
- La cuantizacion a 6 bits introduce una perdida medible: 98,1% de coincidencia en respuestas propias y 95,4% en documentos, con KL de 0,021 frente a BF16.
- El modo de razonamiento privado consume tokens adicionales; con reasoning_effort alto o xhigh hay que ampliar max_tokens para evitar respuestas truncadas.
- La entrada de imagen requiere una version especifica de MLX-VLM (commit fe418e09) porque el orden de posiciones de imagen cambio respecto a la version 1.0.
- En mlx-lm, la salida incluye razonamiento y respuesta juntos; hay que separar la respuesta con el delimitador correspondiente.
- Riesgo de alucinacion y sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede garantizar calidad fuera del ingles sin evaluacion previa.
- El recuento de parametros no esta verificado y el tamano de pesos no debe inferirse de el.
- El modelo es de diciembre de 2026 y tiene 0 descargas y 0 likes en Hugging Face; el soporte de la comunidad es inexistente por el momento.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Build 3-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 4-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 4-bit INT4 de Meta: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-4bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Otros modelos de netprojects: https://huggingface.co/netprojects
- Paper GPTQ: https://arxiv.org/abs/2210.17323
- Codigo GPTQ: https://github.com/IST-DASLab/gptq
- MLX-VLM (commit de referencia): https://github.com/Blaizzy/mlx-vlm@fe418e09cfbade5e3629ef0c4b3961571c6c8ebf
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

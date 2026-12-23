# netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit

## Resumen

Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit es una cuantizacion de 5 bits en formato MLX del modelo Muse-Glimmer-1.5-30B de Meta, preparada por netprojects para su ejecucion en Macs con Apple Silicon. El modelo base es un transformer denso de 30.000 millones de parametros orientado a programacion y tareas de agente, con ventana de contexto de 1 millon de tokens y esfuerzo de razonamiento ajustable. Esta variante concreta ocupa 20,9 GB en disco y conserva tanto la entrada de imagen como el soporte de llamadas a herramientas.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 30B con capacidades de vision y tool calling en un Mac de 36 GB de memoria unificada, algo inviable con los pesos BF16 originales. La receta LayerFit v3 de netprojects ajusta el rango de redondeo de cada grupo de pesos segun la importancia de sus entradas en texto de muestra, y el resultado es una reduccion del KL de 0,057 a 0,042 en documentos frente al redondeo independiente de cada peso, manteniendo 193/200 aciertos en GSM8K.

El modelo se publica bajo licencia Apache 2.0, usa safetensors como formato de pesos y se distribuye a traves de la libreria MLX. No se dispone de informacion sobre los idiomas soportados ni sobre la composicion del dataset de entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Muse-Glimmer-1.5-30B) |
| Parametros totales | 30B (segun la model card del modelo base) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | 5 bits (LayerFit v3); el encoder de vision usa pesos de 4 y 8 bits de Meta sin modificar |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 30B parametros disenado por Meta para programacion y trabajo de agente, con esfuerzo de razonamiento ajustable y contexto de 1M tokens. Esta build concreta no modifica la arquitectura: aplica cuantizacion de 5 bits a todos los grupos de pesos mediante la receta LayerFit v3, que busca el rango de redondeo optimo de cada grupo ponderando la importancia de sus entradas sobre texto de muestra y evalua si asignar mas bits a ciertas capas mejora el resultado. En Muse Glimmer 1.5, la asignacion uniforme de bits por capa resulto mejor en 3 y 4 bits, por lo que esta build emplea 5 bits en todas las capas.

El encoder de vision conserva los pesos de 4 y 8 bits publicados por Meta sin cambios. La build es MLX estandar y no requiere runtime personalizado. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con esfuerzo ajustable.
- Generacion y edicion de codigo.
- Entrada de imagen (image-text-to-text) mediante el encoder de vision incluido.
- Llamadas a herramientas (tool calling) y function calling.
- Razonamiento multi-paso y flujos de agente.
- Contexto de hasta 1M tokens para documentos largos y conversaciones extensas.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede completar y revisar codigo en el editor sin salida a la nube, aprovechando el contexto de 1M tokens para cargar repositorios completos y el soporte de tool calling para ejecutar comandos y leer archivos.
- Agente de automatizacion de escritorio: con tool calling y vision, el modelo puede interpretar capturas de pantalla y decidir la siguiente accion en flujos de automatizacion sobre macOS, ejecutandose integramente en el equipo del usuario.
- Analisis de documentos extensos con imagenes: informes, contratos o papers con figuras y tablas pueden procesarse en una sola pasada gracias a la ventana de 1M tokens y a la entrada multimodal.
- Atencion al cliente con contexto largo: conversaciones multi-turno de larga duracion con historial completo y capacidad de consultar herramientas internas mediante function calling.
- Revision de codigo en pipelines de CI/CD: integrado en un runner con Apple Silicon, el modelo puede analizar diffs, ejecutar herramientas de lint y proponer correcciones antes del merge.
- Extraccion estructurada de informacion: a partir de documentos e imagenes, el modelo genera JSON validado mediante tool calling para alimentar bases de datos o sistemas de facturacion.
- Prototipado de agentes de investigacion: con razonamiento ajustable, permite alternar entre respuestas rapidas y cadenas de razonamiento mas largas segun la tarea, todo en local.

## Benchmarks y rendimiento

Los datos disponibles son mediciones de la propia build frente al modelo BF16 de Meta ejecutado en MLX, realizadas en un MacBook Pro M5 Max de 128 GB entre el 19 y el 21 de diciembre de 2026. "Propias respuestas" son 5.142 tokens generados por el modelo BF16 para 32 prompts de chat; "documentos" son 13.845 posiciones de token de prosa, codigo, matematicas y otros idiomas no usados para construir la build.

| Metrica | 5-bit LayerFit (esta build) | 4-bit LayerFit | 8-bit | 4-bit INT4 de Meta |
|---|---|---|---|---|
| Tamano | 20,9 GB | 17,4 GB | 33,4 GB | 16,5 GB |
| Mismo siguiente token (propias respuestas) | 97,1% | 94,0% | 99,1% | 93,3% |
| Mismo siguiente token (documentos) | 92,9% | 88,4% | 97,1% | 84,4% |
| KL en documentos | 0,042 | 0,086 | 0,011 | 0,133 |
| GSM8K (200 preguntas) | 193/200 | 193/200 | 193/200 | 194/200 |
| Memoria pico en las pruebas | 22,1 GB | 18,8 GB | 34,6 GB | 17,9 GB |

GSM8K se ejecuto con decodificacion greedy y respuesta directa sin razonamiento privado. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 22,1 GB de pico medidos en las pruebas; el autor recomienda un Mac de 36 GB para esta build de 20,9 GB.
- GPU recomendadas: Apple Silicon con al menos 36 GB de memoria unificada (MacBook Pro M-series, Mac Studio). No aplica a GPU NVIDIA o AMD, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en Macs con Apple Silicon de 36 GB o mas; para 16 GB existe la build de 2 bits TCQ solo texto (7,5 GB), para 24 GB la de 3 bits (13,9 GB) y para 32 GB la de 4 bits (17,4 GB).
- Opciones de despliegue: MLX-VLM (version concreta del commit fe418e09cfbade5e3629ef0c4b3961571c6c8ebf, necesaria porque Muse Glimmer 1.5 lee las posiciones de imagen en un orden distinto a 1.0) y mlx-lm para las builds solo texto. Existe tambien una version GGUF para llama.cpp publicada por el mismo autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit | 30B denso | 1M | MLX safetensors 5 bits | Apache 2.0 | Hugging Face (netprojects) |
| Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit | 30B denso | 1M | MLX safetensors 4 bits | Apache 2.0 | Hugging Face (netprojects), 17,4 GB |
| Muse-Glimmer-1.5-30B-MLX-8bit | 30B denso | 1M | MLX safetensors 8 bits | Apache 2.0 | Hugging Face (netprojects), 33,4 GB |
| Muse-Glimmer-1.5-30B-GGUF | 30B denso | 1M | GGUF | Apache 2.0 | Hugging Face (netprojects), para llama.cpp |
| Muse-Glimmer-1.5-30B (BF16 de Meta) | 30B denso | 1M | safetensors BF16 | Apache 2.0 | Hugging Face (meta-models) |

No se dispone de datos sobre modelos de otros fabricantes comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 5 bits introduce perdida de fidelidad: 97,1% de coincidencia en el siguiente token sobre las propias respuestas y 92,9% sobre documentos, con KL de 0,042 frente a 0,011 de la build de 8 bits.
- Las builds TCQ de menor bit (2, 2,5 y 3 bits) requieren `--trust-remote-code`, lo que implica ejecutar codigo del repositorio; esta build de 5 bits no lo necesita.
- Muse Glimmer 1.5 lee las posiciones de imagen en un orden distinto a 1.0, por lo que exige la version concreta de MLX-VLM indicada; versiones anteriores pueden producir resultados incorrectos con imagenes.
- El formato MLX limita el despliegue a hardware Apple Silicon; para otros entornos hay que usar la version GGUF u otra build.
- Los idiomas soportados no estan documentados en la informacion disponible.
- Riesgo de alucinacion y sesgos conocidos del modelo base: no documentados en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base de Meta por si anaden condiciones adicionales.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-5bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio LayerFit: https://github.com/internet-projects/layerfit
- Build 4-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-4bit
- Build 3-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-3bit
- Build 6-bit LayerFit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-MLX-6bit
- Build 8-bit: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-MLX-8bit
- Build 2-bit TCQ solo texto: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-LayerFit-TCQ-MLX-2bit-text
- Version GGUF para llama.cpp: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-GGUF
- Add-on de vision: https://huggingface.co/netprojects/Muse-Glimmer-1.5-30B-Vision-MLX
- Repositorio MLX-VLM: https://github.com/Blaizzy/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

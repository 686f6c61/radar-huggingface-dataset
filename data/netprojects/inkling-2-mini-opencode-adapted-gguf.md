# netprojects/Inkling-2-Mini-opencode-adapted-GGUF

## Resumen

Inkling 2 Mini OpenCode-adapted GGUF es una cuantizacion en formato GGUF del modelo multimodal Inkling 2 Mini, desarrollado originalmente por Thinking Machines Lab. Esta variante concreta, publicada por netprojects, incorpora un adaptador LoRA de OpenCode creado por Harness Hub que se ha fusionado con los pesos base antes de la cuantizacion, de modo que no es necesario aplicar ningun adaptador externo al usar estos ficheros. El resultado es un modelo de tipo image-text-to-text listo para su uso en llama.cpp y entornos compatibles con GGUF.

El modelo resuelve el problema de desplegar un modelo conversacional con capacidad de vision en hardware de consumo mediante cuantizaciones estandar Q4_K_M y Q5_K_M, acompanadas de un proyector de vision BF16 separado que es obligatorio para el procesamiento de imagenes. Con aproximadamente 26.000 millones de parametros, se situa en la gama media-alta de modelos abiertos y combina entrada de imagen y texto con generacion conversacional.

Su relevancia actual radica en que ofrece una ruta de despliegue local practica para un modelo multimodal con licencia Apache 2.0, algo poco habitual en esta franja de tamano. La ficha se centra en los datos disponibles en la model card, que es deliberadamente escueta respecto a benchmarks y composicion de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), base GGUF de ggml-org; detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (aprox. 26,1 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `-c 4096`) |
| Tipos de cuantizacion | Q4_K_M (17,48 GB), Q5_K_M (19,91 GB); proyector de vision BF16 (0,64 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones llama.cpp estandar, no imatrix ni mixed UD) |

## Arquitectura y entrenamiento

El modelo base es Inkling 2 Mini de Thinking Machines Lab, un modelo multimodal de tipo image-text-to-text. Sobre el se aplico un adaptador LoRA de OpenCode (F16, revision `4b8e61ec007e285a7c108aa3df8d9a5d21277039`) desarrollado por Harness Hub, que se fusiono con los pesos base BF16 de ggml-org (revision `0bdc580634ceac4c4d921f452777bf44228de9af`) antes de la cuantizacion. El registro de la fusion documenta 96 proyecciones adaptadas. El proyector de vision se mantiene como el BF16 original de ggml-org, sin modificaciones.

Las cuantizaciones se generaron con llama.cpp (commit `33aeb17f85869279e3821f746bc645357139bc2c`) usando recetas estandar, no imatrix ni mezclas UD. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La unica validacion publicada es una prueba de humo de imagen con `llama-mtmd-cli` 1.1.0 (build 12774), en la que ambas cuantizaciones identificaron correctamente un cuadrado rojo y un circulo azul; el propio autor advierte que no es una validacion de cliente OpenCode, de uso de herramientas ni un benchmark de calidad.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Entrada de imagen y texto (image-text-to-text) mediante el proyector de vision BF16.
- Descripcion y comprension basica de imagenes (validado con una prueba de humo minima).
- Integracion con el adaptador OpenCode, orientado a flujos de trabajo de agentes de codigo.
- Compatibilidad con `llama-mtmd-cli` y la pila de llama.cpp mediante plantilla Jinja (`--jinja`).
- Soporte de tool calling: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponible.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Despliegue local de un asistente multimodal: gracias a las cuantizaciones Q4_K_M y Q5_K_M, el modelo puede ejecutarse en estaciones de trabajo con GPU de consumo para tareas de descripcion de imagenes y dialogo, usando el proyector BF16 junto con el fichero principal.
- Prototipado de agentes de codigo: el adaptador OpenCode fusionado sugiere un uso orientado a asistentes de programacion dentro de entornos tipo OpenCode, aunque la validacion de tool use queda pendiente por parte del usuario.
- Analisis de capturas y diagramas: el modelo puede recibir una imagen y responder preguntas sobre ella, util para revision de interfaces, diagramas de arquitectura o capturas de error en documentacion tecnica.
- Experimentacion e investigacion: al ser Apache 2.0 y estar en GGUF, sirve como base para comparativas de cuantizacion y pruebas de calidad en pipelines de evaluacion propios.
- Educacion y demos: su ejecucion con llama.cpp permite montar demostraciones offline de vision-lenguaje sin depender de APIs externas.
- Integracion en herramientas de escritorio: al no requerir adaptador separado, se puede empaquetar como un unico par de ficheros (modelo + proyector) en aplicaciones locales compatibles con GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica evaluacion mencionada es una prueba de humo cualitativa con una imagen (identificacion de un cuadrado rojo y un circulo azul) en `llama-mtmd-cli` 1.1.0, que el autor recalca que no constituye un benchmark de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-20 GB para Q4_K_M y 20-22 GB para Q5_K_M, sumando el proyector BF16 de 0,64 GB y el contexto.
- GPU recomendadas: A100, H100 o RTX 6000 Ada para despliegue comodo; en gama de consumo, RTX 4090 (24 GB) es la opcion mas realista para Q4_K_M y Q5_K_M.
- GPU de consumo: cabe en RTX 4090; en GPUs de 16 GB requeriria cuantizaciones mas agresivas no publicadas en este repo o descarga parcial a CPU.
- Opciones de despliegue: llama.cpp (`llama-mtmd-cli` con `--jinja` y `--mmproj`), y por extension los entornos que consumen GGUF compatibles con llama.cpp; vLLM, TGI u Ollama no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan una comparacion rigurosa con alternativas de la misma categoria.

## Limitaciones y advertencias

- La validacion publicada es minima (una prueba de humo de imagen); no hay evidencia de calidad en tareas reales ni de uso de herramientas.
- El adaptador OpenCode se ha fusionado en los pesos: no debe aplicarse ningun adaptador adicional sobre estas cuantizaciones.
- El proyector de vision BF16 es obligatorio para entrada de imagen; sin el, el modelo solo procesa texto.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion medido.
- La longitud de contexto no esta documentada; el ejemplo de la model card usa 4096 tokens, por lo que contextos mayores deben validarse antes de usarse en produccion.
- Aunque la licencia es Apache 2.0, conviene revisar el fichero `LICENSE` del repo y las condiciones del modelo base y del adaptador para uso comercial.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-opencode-adapted-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo con adaptador: https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted

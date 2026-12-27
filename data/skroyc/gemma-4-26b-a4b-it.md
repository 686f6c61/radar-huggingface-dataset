# SkrOYC/gemma-4-26B-A4B-it

## Resumen

SkrOYC/gemma-4-26B-A4B-it es una version ajustada por instrucciones (fine-tune) del modelo Mixture-of-Experts google/gemma-4-26B-A4B, publicado en Hugging Face por el usuario SkrOYC con licencia Apache 2.0. El modelo base, desarrollado por Google DeepMind, forma parte de la familia Gemma 4 y combina una arquitectura MoE de 25,2B de parametros totales con 3,8B de parametros activos, pensada para desplegarse en GPUs de consumo y estaciones de trabajo.

El modelo original procesa texto e imagen (pipeline image-text-to-text) y genera texto, con una ventana de contexto de 256K tokens, un vocabulario de 262K tokens y soporte explicito de razonamiento con modos de "thinking" configurables y function calling nativo. La variante de SkrOYC conserva los pesos base (25.805.936.206 parametros segun los metadatos del Hub) y se presenta como un checkpoint conversacional listo para usar con transformers.

Resulta relevante porque ofrece capacidades de razonamiento multimodal y agentes con solo 3,8B de parametros activos, lo que reduce el coste de inferencia frente a modelos densos de tamano equivalente, y porque la licencia Apache 2.0 (segun los metadatos del repo) facilita ampliamente su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) con atencion hibrida: ventana deslizante local de 1024 tokens intercalada con atencion global; p-RoPE y claves/valores unificados en capas globales |
| Parametros totales | 25,2B (metadatos del Hub: 25.805.936.206) |
| Parametros activos | 3,8B |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Mas de 140 idiomas (segun la model card del modelo base); lista exacta no disponible |
| Licencia | Apache 2.0 (enlace en la model card a los terminos de Gemma 4) |
| Formato de pesos | safetensors (biblioteca transformers) |

Otros datos de la model card del base: 30 capas, 8 expertos activos de 128 totales mas 1 compartido, vocabulario de 262K tokens, modalidades texto e imagen, codificador de vision de ~550M de parametros.

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 30 capas con 8 expertos activos de un total de 128, mas un experto compartido, lo que da 3,8B de parametros activos sobre 25,2B totales. Utiliza atencion hibrida que intercala capas de atencion local con ventana deslizante de 1024 tokens y capas de atencion global, garantizando que la ultima capa sea siempre global; en las capas globales emplea claves y valores unificados y Proportional RoPE (p-RoPE) para reducir el coste de memoria en contextos largos. La entrada de imagen se procesa mediante un codificador de vision de aproximadamente 550M de parametros; en este modelo no hay soporte de audio (el audio solo esta en E2B, E4B y 12B de la familia).

En cuanto al entrenamiento, la informacion disponible no detalla el numero de tokens, la composicion del dataset ni si se uso RLHF o DPO en el modelo base. Esta variante se presenta como un fine-tune (base_model:finetune) de google/gemma-4-26B-A4B, pero la model card del repositorio de SkrOYC no especifica los datos, el metodo ni los hiperparametros del ajuste. La familia Gemma 4 anade respecto a versiones previas soporte nativo del rol system, modos de razonamiento configurables y function calling nativo, segun la documentacion citada.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 256K tokens.
- Comprension de imagenes con relacion de aspecto y resolucion variables, integrada con la entrada de texto.
- Razonamiento con modos de "thinking" configurables (etiquetas think).
- Generacion y comprension de codigo, con mejoras declaradas en benchmarks de programacion por parte de la familia.
- Function calling / tool calling nativo.
- Flujos agenteicos y razonamiento multi-paso, segun la documentacion de la familia.
- Soporte multilinguaje en mas de 140 idiomas.
- Soporte nativo del rol system para control estructurado de la conversacion.
- Sin soporte de audio en esta variante (solo texto e imagen).

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno largas (hasta 256K tokens) e interpretar capturas o fotos enviadas por el usuario, manteniendo el historial de la conversacion en un unico contexto.
- Extraccion de informacion de documentos e imagenes: dado que acepta texto e imagen y tiene 256K tokens de contexto, es adecuado para analizar formularios, facturas o capturas y devolver datos estructurados, combinado con tool calling para volcar los resultados a una API.
- Asistentes de codigo en local o en CI/CD: con function calling nativo y 3,8B de parametros activos, puede integrarse en pipelines de revision de codigo o generacion de parches con un coste de inferencia bajo.
- Agentes autonomos multi-paso: el soporte de razonamiento configurable y llamada a herramientas permite orquestar tareas como busqueda, edicion y verificacion en varios pasos sobre un estado persistente en contexto largo.
- Analisis de imagenes tecnicas en estaciones de trabajo: con ~550M de parametros de vision y despliegue en una sola GPU de gama alta de consumo, puede usarse para inspeccion visual de capturas de interfaz o fotos de producto.
- Clasificacion y enrutado de tickets multilingues: la cobertura de mas de 140 idiomas permite atender solicitudes en distintos idiomas sin modelos adicionales.
- Generacion aumentada por recuperacion (RAG) con contexto largo: 256K tokens permiten incluir grandes conjuntos de fragmentos recuperados en el prompt, reduciendo la necesidad de reranking agresivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio incluye la etiqueta eval-results y cita el informe tecnico de Gemma 4 (arXiv:2607.02770), pero no se proporcionan cifras concretas de MMLU, HumanEval, GSM8K ni de otros benchmarks en la informacion disponible, por lo que no se presenta tabla comparativa de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma concreta en la informacion proporcionada. Como referencia, los pesos en safetensors ocupan 51,6 GB (el repositorio contiene 25,8B parametros, probablemente en precision bf16/fp16); con cuantizacion a 8 bits o 4 bits el uso de memoria se reduciria aproximadamente a la mitad o a un cuarto, pero no se han publicado cifras oficiales para esta variante.
- GPU recomendadas: no disponible en la documentacion para esta variante. La model card del base indica que el modelo 26B A4B esta orientado a GPUs de consumo y estaciones de trabajo.
- Cabe en GPU de consumo: si, segun la orientacion de la familia para el tamano 26B A4B; no se especifican modelos concretos (RTX 4090 u otros) en la informacion disponible.
- Opciones de despliegue: biblioteca transformers (etiqueta de libreria) y compatibilidad con endpoints (etiqueta endpoints_compatible); no se detallan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible. El formato de pesos publicado es safetensors, no GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SkrOYC/gemma-4-26B-A4B-it (esta variante) | 25,2B | 3,8B | 256K | Texto, imagen | Apache 2.0 (metadatos del repo) | Hugging Face, transformado con transformers |
| google/gemma-4-26B-A4B | 25,2B | 3,8B | 256K | Texto, imagen | Apache 2.0 (enlace de licencia Gemma 4) | Hugging Face, modelo base |
| Gemma 4 31B Dense | 30,7B | densidad completa | 256K | Texto, imagen | Apache 2.0 (enlace de licencia Gemma 4) | Hugging Face, familia Gemma 4 |
| Gemma 4 12B Unified | 11,95B | densidad completa | 256K | Texto, imagen, audio | Apache 2.0 (enlace de licencia Gemma 4) | Hugging Face, familia Gemma 4 |

No se dispone de datos de rendimiento comparado (benchmarks) en la informacion proporcionada. Se desconoce tambien si el fine-tune de SkrOYC altera de forma medible el rendimiento respecto al modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo entrenado con datos web a gran escala, es previsible que herede sesgos de esos datos, pero no hay evidencia documentada en la ficha.
- Riesgo de alucinacion: no se documenta evaluacion especifica para esta variante; como todo modelo generativo, puede producir contenido incorrecto, especialmente sin verificacion externa o sin uso de herramientas.
- Contexto e idioma: la ventana es de 256K tokens, pero no se especifica el comportamiento de la atencion efectiva mas alla de la ventana deslizante de 1024 tokens ni la calidad por idioma; se declara soporte para mas de 140 idiomas sin listado.
- Licencia: los metadatos del repositorio indican Apache 2.0, pero la model card enlaza a los terminos de licencia de Gemma 4 (https://ai.google.dev/gemma/docs/gemma_4_license), lo que puede introducir condiciones adicionales para uso comercial; conviene revisar ambos antes de produccion.
- Caveats de produccion: el repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-27, por lo que no hay evidencia publica de validacion comunitaria; el tamanio del repo (51,6 GB) implica requisitos de almacenamiento y transferencia considerables; no se documentan cuantizaciones ni formato GGUF.
- Esta variante no soporta audio (solo el modelo 12B y los E2B/E4B de la familia lo incluyen).
- No se especifican diferencias de entrenamiento o evaluacion entre este fine-tune y el modelo base google/gemma-4-26B-A4B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SkrOYC/gemma-4-26B-A4B-it
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv:2607.02770): https://arxiv.org/abs/2607.02770
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina de modelos Gemma en Google DeepMind: https://deepmind.google/models/gemma/

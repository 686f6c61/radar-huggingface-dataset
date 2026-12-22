# netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit es una cuantizacion en 2,5 bits en formato MLX del modelo base nvidia/Nemotron-Labs-Cascade-3-30B-A3B, distribuida por el usuario netprojects para Macs con Apple Silicon. El modelo original es un mixture-of-experts (MoE) de NVIDIA con 30.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, disenado para programacion agentica, uso de herramientas y razonamiento, con una ventana de contexto de 1 millon de tokens.

La relevancia de esta build radica en que reduce el peso descargable a 13,4 GB mediante la receta LayerFit v3 de NetProjects, que busca el rango de redondeo optimo de cada grupo de pesos segun la importancia de las entradas sobre texto de calibracion. En los 46 grupos de pesos de expertos, 24 quedan en 3 bits y 22 en 2 bits, mientras que atencion, Mamba, expertos compartidos, embeddings y capa de salida se mantienen en 8 bits, y routers y normas en BF16. Con este esquema, el modelo cabe en Macs de 24 GB con margen para contexto y funciona con la version estandar de mlx-lm, incluyendo tool calling.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H hibrida: Mamba + atencion + mixture-of-experts (128 expertos en cada una de las 23 capas de expertos) |
| Parametros totales | 30B (segun la model card del modelo base; recuento del repo sin verificar) |
| Parametros activos | ~3B por token (MoE) |
| Longitud de contexto | 1M tokens (segun la model card) |
| Tipos de cuantizacion | 2,5 bits LayerFit v3 (24 grupos de expertos en 3 bits, 22 en 2 bits; atencion, Mamba, expertos compartidos, embeddings y salida en 8 bits; routers y normas en BF16) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX); existe tambien una version GGUF para llama.cpp |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Nemotron-H, una combinacion hibrida de capas Mamba (modelos de espacio de estados) y capas de atencion, con 23 capas de expertos MoE de 128 expertos cada una y unos 3.000 millones de parametros activos por token. Esta mezcla busca combinar la eficiencia de Mamba en secuencias largas con la precision de la atencion, lo que permite sostener una ventana de contexto de 1 millon de tokens sin el coste cuadratico puro de un transformer clasico.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovacion destacable de esta build concreta es la receta LayerFit v3: en lugar de redondear cada peso de forma independiente, se busca el rango de redondeo de cada grupo de pesos usando la importancia de las entradas sobre texto de calibracion que mezcla respuestas del propio modelo, texto general, codigo y varios idiomas (incluido el conjunto de calibracion de oMLX, Apache-2.0). Cada experto se redondea sobre el texto que realmente se enruta hacia el y se elige el redondeo mas cercano al original en texto reservado. Segun la model card, a igual tamano esto reduce la divergencia KL de 0,095 a 0,046 en respuestas propias del modelo y de 0,218 a 0,142 en documentos, frente al redondeo independiente.

## Capacidades

- Generacion de texto conversacional en formato instructivo.
- Razonamiento y resolucion de problemas de varios pasos (etiquetas think segun los tags de la model card).
- Generacion de codigo y programacion agentica, proposito declarado del modelo base.
- Soporte de tool calling / function calling; la model card afirma explicitamente que las llamadas a herramientas funcionan en esta build.
- Uso en agentes con contexto muy largo gracias a la ventana de 1M tokens.
- Capacidades multilingues: no disponibles como lista; la calibracion incluye varios idiomas, pero no se documentan los idiomas soportados.
- Ejecucion nativa en Apple Silicon mediante mlx-lm, sin necesidad de codigo remoto personalizado en esta build.

## Casos de uso

- Asistente de programacion local en Mac: el modelo puede generar y revisar codigo en un flujo conversacional ejecutado integramente en el equipo, lo que evita enviar codigo propietario a servicios en la nube. Es adecuado por su entrenamiento orientado a codigo agentico y su soporte de tool calling.
- Agente de automatizacion con herramientas: con function calling operativo y 1M tokens de contexto, puede encadenar llamadas a APIs, lectura de ficheros y ejecucion de comandos en tareas de varios pasos, manteniendo el historial completo de la sesion.
- Analisis de documentos extensos en local: la ventana de 1M tokens permite cargar manuales, contratos o bases de codigo completas y hacer preguntas sobre ellas sin trocear en exceso; la penalizacion de calidad en documentos es mayor que en respuestas propias (KL 0,142 frente a 0,046), por lo que conviene validar resultados.
- Asistencia de razonamiento offline para investigadores: permite experimentar con un MoE de 30B en un portatil de 24 GB, util para prototipos de pipelines agenticos antes de escalar a GPU.
- Chatbot de atencion tecnica con contexto largo: puede mantener conversaciones multi-turno con historial extenso y consultar documentacion inyectada en el prompt, aunque la cuantizacion agresiva exige revisar respuestas criticas.
- Evaluacion comparativa de cuantizaciones: esta build sirve como referencia para medir el impacto de LayerFit frente al redondeo plano a igual tamano (KL 0,046 frente a 0,095 en respuestas propias), util en estudios de compresion de modelos.

## Benchmarks y rendimiento

Datos publicados en la model card para esta build y las de la misma familia (GSM8K con 50 preguntas, coincidencia del siguiente token y divergencia KL):

| Build | Tamano | Mismo siguiente token (respuestas propias) | Mismo siguiente token (documentos) | KL respuestas propias | KL documentos | GSM8K (50 preguntas) | Memoria pico |
|---|---|---|---|---|---|---|---|
| LayerFit 8-bit | 33,6 GB | 97,8% | 95,1% | 0,0058 | 0,0155 | 47/50 | 35,5 GB |
| LayerFit 6-bit | 26,2 GB | 97,8% | 94,5% | 0,006 | 0,019 | 47/50 | 28,2 GB |
| LayerFit 4-bit | 18,9 GB | 96,7% | 92,2% | 0,012 | 0,040 | 46/50 | 20,8 GB |
| LayerFit 3-bit | 15,2 GB | 95,2% | 88,9% | 0,026 | 0,083 | 47/50 | 17,2 GB |
| LayerFit 2.5-bit (esta build) | 13,4 GB | 93,7% | 85,8% | 0,046 | 0,142 | 47/50 | 15,4 GB |
| Redondeo plano 2.5-bit | 13,4 GB | 90,8% | 82,0% | 0,095 | 0,218 | 46/50 | 15,4 GB |
| LayerFit TCQ 2.5-bit | 11,4 GB | 94,1% | 86,8% | 0,036 | 0,114 | 47/50 | 13,5 GB |
| LayerFit 2-bit | 11,5 GB | 91,2% | 81,9% | no disponible en el fragmento | no disponible en el fragmento | no disponible en el fragmento | no disponible en el fragmento |

No se han publicado en la informacion disponible resultados de benchmarks estandar del modelo base (MMLU, HumanEval u otros) ni comparativas con modelos de terceros.

## Requisitos de hardware

- Memoria pico medida en las pruebas de la model card: 15,4 GB para esta build de 2,5 bits.
- Recomendacion del autor: Mac de 24 GB, con margen adicional para contexto; el autor la situa como alternativa a la build de 3 bits (15,2 GB) cuando se necesita mas espacio de contexto.
- Tamano de descarga: 13,4 GB (13,5 GB segun el repositorio de Hugging Face).
- Plataforma: exclusivamente Apple Silicon mediante MLX y la libreria mlx-lm en su version estandar.
- No se documentan requisitos para GPU NVIDIA/AMD ni opciones de despliegue como vLLM, TGI u Ollama; para llama.cpp existe una build GGUF independiente del mismo autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (GSM8K 50 preguntas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LayerFit 2.5-bit (esta build) | 30B MoE, ~3B activos | 1M tokens | 47/50 | openmdw-1.1 | MLX, Apple Silicon, 13,4 GB |
| Redondeo plano 2.5-bit | 30B MoE, ~3B activos | 1M tokens | 46/50 | openmdw-1.1 | MLX, 13,4 GB |
| LayerFit TCQ 2.5-bit | 30B MoE, ~3B activos | 1M tokens | 47/50 | openmdw-1.1 | MLX, 11,4 GB, requiere trust-remote-code |
| LayerFit 3-bit | 30B MoE, ~3B activos | 1M tokens | 47/50 | openmdw-1.1 | MLX, 15,2 GB |
| LayerFit 8-bit | 30B MoE, ~3B activos | 1M tokens | 47/50 | openmdw-1.1 | MLX, 33,6 GB |

Las alternativas son todas cuantizaciones del mismo modelo base; no se dispone de datos para comparar con modelos de otros autores de tamano o tarea equivalentes.

## Limitaciones y advertencias

- La cuantizacion a 2,5 bits degrada la fidelidad frente al original: la coincidencia del siguiente token baja al 93,7% en respuestas propias y al 85,8% en documentos, con KL de 0,046 y 0,142 respectivamente. En tareas sensibles a la precision conviene usar builds de mayor bit depth.
- Riesgo de alucinacion aumentado por la compresion agresiva de los pesos de expertos; la model card recomienda validar en produccion.
- La build esta limitada a Apple Silicon y MLX; no es portable directamente a CUDA ni a servidores Linux con GPU.
- Licencia openmdw-1.1: es necesario revisar sus terminos antes de uso comercial, ya que la etiqueta de Hugging Face figura como "other".
- No se documentan los idiomas soportados ni sesgos conocidos del modelo base.
- El recuento de parametros del repositorio no esta verificado; los datos de tamano y memoria proceden de la model card del autor de la cuantizacion.
- Las pruebas de calidad publicadas se basan en GSM8K con solo 50 preguntas, muestra pequena que limita la significacion estadistica de las diferencias entre builds.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Receta LayerFit: https://github.com/internet-projects/layerfit
- Conjunto de calibracion oMLX: https://github.com/jundot/omlx
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Build GGUF para llama.cpp: https://huggingface.co/netprojects/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Builds alternativas del mismo autor: https://huggingface.co/netprojects

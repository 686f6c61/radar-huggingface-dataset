# OpenExplorer/gemma-4-26B-A4B-it

## Resumen

Gemma 4 26B A4B es un modelo multimodal de tipo Mixture-of-Experts (MoE) desarrollado por Google DeepMind y distribuido en este repositorio por el usuario OpenExplorer. Está ajustado con instrucciones (instruction-tuned) y acepta entradas de texto e imagen para generar texto, cubriendo tareas de generación, razonamiento, código y comprensión visual. El modelo declara 25,2 mil millones de parámetros totales, de los que activa aproximadamente 3,8 mil millones por token, lo que lo sitúa en la categoría de MoE de activación dispersa.

La relevancia de esta ficha radica en dos aspectos: por un lado, la arquitectura MoE reduce el coste computacional de inferencia frente a un modelo denso de tamaño equivalente; por otro, la model card incluye métricas de despliegue medidas sobre un dispositivo AIPC con chip S6P, con cuantización W4A8, lo que aporta datos concretos de latencia y throughput poco habituales en fichas de modelos. El repositorio de este espejo ocupa 27,7 GB y no registra descargas ni interacciones en el momento de la consulta.

Conviene señalar que la información disponible es limitada: no se publican datos de entrenamiento, benchmarks de calidad (MMLU, HumanEval, GSM8K), lista de idiomas ni términos concretos de la licencia más allá de la etiqueta «other». Esta ficha refleja exclusivamente lo que la model card proporciona y marca como «no disponible» todo aquello que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal, transformer con codificador visual ViT |
| Parametros totales | 25,2B (aproximadamente 25.200 millones) |
| Parametros activos | 3,8B (aproximadamente 3.800 millones) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 (pesos de 4 bits, activaciones de 8 bits) segun las metricas de despliegue publicadas; no se detallan otros formatos |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no especificados en la informacion disponible) |
| Formato de pesos | no disponible (el repositorio ocupa 27,7 GB; no se indica safetensors, GGUF ni otro formato) |

Desglose de parametros segun la model card: codificador visual (ViT) de aproximadamente 550M y modelo de lenguaje de aproximadamente 24,65B. El recuento del LM excluye el codificador visual.

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts multimodal: un codificador visual de tipo ViT (aproximadamente 550M de parametros) procesa las imagenes y las proyecta como tokens visuales hacia un modelo de lenguaje de aproximadamente 24,65B de parametros totales, del cual se activan unos 3,8B por token. La model card no detalla el numero de expertos, la estrategia de enrutamiento, la funcion de activacion ni el mecanismo de atencion empleado.

Tampoco se publican datos sobre el corpus de entrenamiento (numero de tokens, composicion, proporciones de codigo, matematicas o multimodalidad), ni sobre las fases de alineacion (RLHF, DPO u otras). La unica informacion tecnica adicional proviene de las metricas de despliegue: el modelo se ha validado en cuantizacion W4A8 sobre un chip S6P, con escenarios de texto, imagen y video, y con un limite de tokens visuales («soft tokens») de 266 por imagen en los escenarios de imagen y 64 en el escenario de video de 60 imagenes.

## Capacidades

- Generacion de texto y razonamiento: el modelo esta ajustado con instrucciones y orientado a tareas de generacion y razonamiento.
- Codigo: la model card menciona explicitamente tareas de codificacion entre sus casos de uso previstos.
- Comprension visual: acepta imagenes como entrada y genera texto; el escenario de imagen con 4, 8, 16 y 32 imagenes esta medido en la tabla de rendimiento.
- Procesamiento de video: la tabla incluye un escenario de video con 60 imagenes de entrada, lo que indica soporte de secuencias visuales multiples.
- Capacidades multilingues: no disponible; la model card no enumera idiomas.
- Tool calling / function calling: no disponible; no se menciona en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no se menciona explicitamente.
- Modo de razonamiento extendido (etiquetas think): no disponible; no se menciona.
- Entrada de audio: no disponible; solo se documentan texto e imagen.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir varias imagenes junto con texto y generar una respuesta unica; la tabla de rendimiento cubre escenarios de 4 a 32 imagenes, lo que permite procesar lotes de capturas, diagramas o paginas escaneadas en una sola peticion.
- Asistencia en codigo: dado su ajuste por instrucciones y la mencion explicita a tareas de codificacion, puede emplearse para explicar fragmentos, generar funciones o revisar cambios, integrandose en editores o pipelines de revision.
- Procesamiento de video por muestreo de fotogramas: el escenario de 60 imagenes de la model card sugiere su uso para resumir o describir secuencias de video tratadas como fotogramas independientes, util en moderacion de contenido o catalogacion de archivos audiovisuales.
- Despliegue en dispositivos de borde y AIPC: con cuantizacion W4A8 el modelo ocupa aproximadamente 24,3 GB de memoria BPU en escenarios de texto y 25,9 GB en escenarios de imagen, con 3,2 GB de memoria de CPU; esto lo hace viable en equipos con acelerador dedicado y no solo en servidores.
- Generacion de descripciones de producto a partir de fotos: la entrada multimodal permite pasar una o varias imagenes de un articulo y obtener texto descriptivo o fichas tecnicas, con latencia de prefill del orden de 2.000 tokens por segundo en el hardware medido.
- Extraccion de informacion de capturas y formularios: combinando texto e imagen en una misma peticion, puede transcribir y estructurar datos de documentos visuales, con un TTFT de aproximadamente 1,6 s para 4 imagenes en el dispositivo de referencia.
- Chat multi-turno con contexto visual: aunque la longitud de contexto no se publica, la tabla muestra escenarios con cache KV de 10K y 40K tokens, lo que indica que el modelo esta preparado para conversaciones con historial extenso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente incluye metricas de despliegue medidas en un dispositivo AIPC con chip S6P y cuantizacion W4A8:

| Escenario | Entrada | Tokens visuales | Cache KV | Latencia ViT (ms) | TTFT (ms) | Prefill (tok/s) | Decode (tok/s) | Memoria BPU (GB) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| LLM | 2K tokens | - | 0 | - | 981 | 2.124,7 | 32,83 | 24,3 |
| LLM | 5K tokens | - | 10K | - | 3.022 | 2.001,3 | 31,18 | 24,3 |
| LLM | 10K tokens | - | 40K | - | 7.052 | 1.450,1 | 28,50 | 24,3 |
| Imagen | 4 imagenes | 266 | 1K | 612 | 1.612 | 2.224,7 | 33,0 | 25,9 |
| Imagen | 8 imagenes | 266 | 1K | 1.230 | 3.087 | 2.338,7 | 32,8 | 25,9 |
| Imagen | 16 imagenes | 266 | 1K | 2.447 | 5.259 | 2.244,3 | 32,6 | 25,9 |
| Imagen | 32 imagenes | 266 | 1K | 4.902 | 9.863 | 2.141,6 | 32,0 | 25,9 |
| Video | 60 imagenes | 64 | 1K | 1.942 | 4.869 | 2.298,1 | 32,3 | 24,1 |

Observaciones a partir de los datos: el throughput de decodificacion se mantiene estable entre 28,5 y 33 tokens por segundo en todos los escenarios, mientras que el TTFT crece de forma aproximadamente lineal con el numero de imagenes (de 1,6 s con 4 imagenes a 9,9 s con 32). La latencia del codificador visual escala de 612 ms a 4.902 ms entre 4 y 32 imagenes.

## Requisitos de hardware

- VRAM/memoria estimada: en cuantizacion W4A8 el modelo requiere aproximadamente 24,3 GB de memoria del acelerador en escenarios de texto y 25,9 GB en escenarios de imagen, mas 3,2 GB de memoria de CPU, segun las mediciones sobre S6P.
- GPU recomendadas: no se especifican GPU en la informacion disponible; las metricas publicadas corresponden a un chip S6P de clase AIPC, no a una GPU de centro de datos.
- Compatibilidad con GPU de consumo: con 24,3-25,9 GB de memoria necesaria en W4A8, el modelo no cabe en GPU de consumo de 16 GB ni en una RTX 4090 de 24 GB en el escenario de imagen; en el escenario de texto queda en el limite del 4090 y requeriria cuantizaciones mas agresivas para tarjetas menores. No se confirma compatibilidad con ninguna GPU concreta.
- Opciones de despliegue: no disponible; la model card no menciona vLLM, llama.cpp, Ollama, TGI ni otros motores. El despliegue validado es sobre el runtime del chip S6P.
- Latencia y throughput: en el hardware medido, TTFT de 981 ms para 2K tokens de entrada y decodificacion de 28,5-33 tokens por segundo; el prefill se mantiene por encima de 1.450 tokens por segundo incluso con 10K tokens de entrada y 40K de cache KV.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad ni de especificaciones completas (contexto, idiomas, licencia) de este modelo, por lo que una comparacion rigurosa con alternativas no es posible con la informacion proporcionada. Como referencia estructural, se indica la relacion con el modelo original:

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| gemma-4-26B-A4B-it (este repo) | 25,2B | 3,8B | no disponible | other | Hugging Face (espejo de OpenExplorer) |
| google/gemma-4-26B-A4B-it (original) | 25,2B | 3,8B | no disponible | no disponible en esta ficha | Hugging Face (repositorio oficial) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ausencia de benchmarks de calidad: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones multimodales, por lo que el rendimiento real en tareas no puede verificarse a partir de la informacion publicada.
- Licencia ambigua: la etiqueta es «other» y no se detallan los terminos. Antes de un uso comercial es imprescindible consultar la licencia del repositorio original de Google, ya que este es un espejo de terceros.
- Espejo no oficial: el repositorio pertenece a OpenExplorer, no a Google DeepMind; no hay garantia de que los pesos coincidan con el modelo original ni de que se actualicen.
- Sin datos de sesgos ni de alineacion: no se documentan sesgos conocidos, filtros de seguridad, ni el proceso de ajuste (RLHF/DPO), lo que dificulta evaluar el riesgo de respuestas toxicas o sesgadas.
- Riesgo de alucinacion: inherente a los modelos generativos; sin evaluaciones publicadas no puede acotarse su magnitud en dominios factuales.
- Idiomas no documentados: se desconoce que lenguas estan soportadas oficialmente y con que calidad, incluido el castellano.
- Contexto no documentado: aunque la tabla muestra caches KV de hasta 40K tokens, no se especifica la longitud maxima de contexto soportada.
- Coste de memoria elevado para uso local: 24-26 GB en W4A8 limita el despliegue a equipos con aceleradores de gran capacidad o a cuantizaciones mas agresivas no documentadas.
- Escalado del coste visual: el TTFT crece de forma casi lineal con el numero de imagenes (hasta 9,9 s con 32 imagenes), lo que penaliza casos de uso con muchas entradas visuales.
- Datos de rendimiento acotados a un unico hardware: todas las metricas provienen de un chip S6P; no hay mediciones en GPU, por lo que la extrapolacion a otros entornos no esta respaldada.

## Enlaces

- Repositorio en Hugging Face (espejo): https://huggingface.co/OpenExplorer/gemma-4-26B-A4B-it
- Repositorio original: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper, blog, repositorio de codigo o demo: no disponible en la informacion proporcionada.

# voodooquant/Eval-AtomicChat-Inkling-2-Mini-GGUF

## Resumen

Inkling-2-Mini es un modelo multimodal de tipo image-text-to-text desarrollado originalmente por Thinking Machines Lab. Esta ficha corresponde a una copia de evaluacion publicada por el usuario voodooquant bajo el identificador `voodooquant/Eval-AtomicChat-Inkling-2-Mini-GGUF`, que fija los pesos de la cuantizacion AD-IQ4_XS publicada por AtomicChat para un experimento comparativo de tecnicas de cuantizacion (PTQR). No se trata de un modelo nuevo, sino de una reempaquetado de los pesos originales en formato GGUF.

El modelo cuenta con aproximadamente 26.070 millones de parametros (26,07 B) segun los datos de safetensors del repositorio, lo que lo situa en la gama de modelos densos de tamano medio-grande. El pipeline declarado es image-text-to-text, por lo que admite entradas de imagen y texto y genera texto. La licencia declarada es Apache 2.0, aunque el autor remite a la politica de uso aceptable del modelo original.

La relevancia de esta publicacion es limitada y de caracter tecnico: sirve como referencia reproducible para comparar el rendimiento de la cuantizacion dinamica AD-IQ4_XS frente a otras estrategias. No aporta mejoras funcionales sobre el modelo base y no debe confundirse con un lanzamiento oficial. El tamano del repositorio (336,4 GB) sugiere que contiene multiples variantes o ficheros de evaluacion ademas del GGUF citado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; detalles no publicados en la informacion disponible) |
| Parametros totales | 26.070.385.152 (26,07 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizacion AD-IQ4_XS (Atomic Dynamic IQ4_XS); otras variantes no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con politica de uso aceptable del modelo original) |
| Formato de pesos | GGUF (fichero `Inkling-2-Mini-AD-IQ4_XS.gguf`) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. El pipeline image-text-to-text indica que el modelo procesa imagenes y texto de forma conjunta, lo que implica algun tipo de encoder visual acoplado a un decoder de lenguaje, pero no se especifica si se trata de un transformer denso, un modelo con atencion lineal o una arquitectura hibrida. Tampoco se detallan el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO.

La unica innovacion tecnica documentada en esta copia es el esquema de cuantizacion AD-IQ4_XS (Atomic Dynamic IQ4_XS), una variante de cuantizacion de 4 bits con escalas dinamicas e imatrix, tal como indica la etiqueta `imatrix` del repositorio. Esta tecnica busca preservar la calidad del modelo original reduciendo el peso de los pesos a aproximadamente 4 bits por parametro. El resto de decisiones de entrenamiento corresponden al modelo original de Thinking Machines Lab y no se recogen en esta ficha.

## Capacidades

- Generacion de texto a partir de entradas multimodales (imagen y texto), segun el pipeline image-text-to-text declarado.
- Conversacion multi-turno: la etiqueta `conversational` indica soporte para dialogos.
- Procesamiento de imagenes: al ser un modelo image-text-to-text, puede describir, interpretar o razonar sobre contenido visual, aunque no se detallan las tareas concretas soportadas.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que puede desplegarse en infraestructuras de inferencia compatibles con la API de Hugging Face.
- Capacidades de razonamiento, codigo, matematicas, tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (no se declaran idiomas).

## Casos de uso

- Evaluacion de tecnicas de cuantizacion: el proposito declarado de esta copia es servir de referencia reproducible en el experimento PTQR para comparar AD-IQ4_XS frente a otras cuantizaciones; se usaria cargando el GGUF en un runtime compatible y midiendo perplejidad y calidad en tareas controladas.
- Despliegue local de un modelo multimodal de 26 B: al estar en GGUF, puede ejecutarse en estaciones de trabajo con llama.cpp u Ollama para prototipos de descripcion de imagenes o asistencia conversacional con entrada visual.
- Pruebas de integracion en pipelines de inferencia: la etiqueta `endpoints_compatible` permite validar el modelo en servidores compatibles con la API de Hugging Face antes de adoptar la version oficial.
- Prototipado de asistentes con vision: en entornos de investigacion se puede usar para experimentar con dialogos que combinan imagenes y texto sin depender de APIs propietarias.
- Benchmarking interno de hardware: al ser una cuantizacion de 4 bits, sirve para medir throughput y latencia de un modelo de 26 B en GPUs de consumo o servidores modestos.
- Reproducibilidad de experimentos: al fijar un commit concreto de los pesos de AtomicChat, permite repetir resultados de evaluacion en entornos academicos o de auditoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con cuantizacion IQ4_XS (aproximadamente 4,5 bits por parametro incluyendo metadatos), un modelo de 26,07 B requiere del orden de 14-16 GB de VRAM solo para los pesos; hay que anadir el espacio para el contexto KV y el encoder visual, por lo que en la practica se recomienda al menos 20-24 GB.
- GPU recomendadas: RTX 3090/4090 (24 GB) para la variante IQ4_XS con contexto moderado; A100 40/80 GB o H100 para contexto largo o mayor precision.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (RTX 3090, 4090, y potencialmente en 16 GB con contextos muy reducidos y offloading parcial a CPU).
- Opciones de despliegue: llama.cpp, Ollama y otros runtimes compatibles con GGUF; para la variante original en safetensors, vLLM o TGI si el modelo base lo soporta (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Esta publicacion es una copia de evaluacion no oficial; no debe tratarse como el lanzamiento canonico del modelo ni como una version validada por Thinking Machines Lab.
- La model card no documenta sesgos conocidos, tasas de alucinacion ni limitaciones de contexto o idioma; se desconoce el comportamiento real en produccion.
- La cuantizacion IQ4_XS introduce perdida de precision respecto a los pesos originales; la degradacion de calidad no esta cuantificada en la informacion disponible.
- Aunque la licencia es Apache 2.0, el autor remite a la politica de uso aceptable del modelo original, que puede imponer restricciones adicionales al uso comercial.
- El repositorio ocupa 336,4 GB, muy por encima del tamano del fichero GGUF citado, lo que sugiere la presencia de artefactos de evaluacion adicionales; conviene revisar el contenido antes de descargarlo completo.
- No se declaran idiomas soportados, por lo que el rendimiento en castellano es desconocido.
- El modelo tiene cero descargas y cero likes en el momento de la consulta, lo que reduce la evidencia de uso real y validacion por la comunidad.

## Enlaces

- Repositorio de esta copia: https://huggingface.co/voodooquant/Eval-AtomicChat-Inkling-2-Mini-GGUF
- Model card del publicador de la cuantizacion: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF/blob/c598e1f549dbd06b8a5bb3141ca82db88258cfc5/README.md
- Ficheros originales en el commit fijado: https://huggingface.co/AtomicChat/Inkling-2-Mini-GGUF/tree/c598e1f549dbd06b8a5bb3141ca82db88258cfc5
- Registro de experimentos PTQR: https://github.com/curvedinf/ptqr/tree/main/experiments
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Politica de uso aceptable del modelo original: https://thinkingmachines.ai/model-acceptable-use-policy/

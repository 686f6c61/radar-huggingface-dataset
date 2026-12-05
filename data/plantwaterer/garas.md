# plantwaterer/garas

## Resumen

garas es un adaptador LoRA de rango 16 desarrollado por el usuario plantwaterer sobre el modelo base google/gemma-4-31B-it. Su funcion no es la generacion de texto libre, sino la resolucion de preguntas de decision de tipo multiple-choice devolviendo una distribucion de probabilidad sobre cada opcion. El adaptador se entrena para leer la letra correspondiente a la mejor opcion directamente de los logits del siguiente token, lo que permite obtener probabilidades calibradas por opcion en lugar de una respuesta generativa.

El modelo resuelve un problema concreto: convertir un modelo de lenguaje generalista de 31.000 millones de parametros en un motor de decision que puntua alternativas. Para ello se apoya en el kit Decision Index, que estandariza la construccion de prompts, el orden de las opciones y la lectura de logits. Incluye ademas una clase PyTorch propia (GarasForDecision) y un motor de inferencia (GarasEngine) que reproducen el mismo procedimiento.

Es relevante porque ofrece una via ligera (0,5 GB de pesos de adaptador) para anadir capacidades de decision probabilistica a un modelo grande sin reentrenarlo por completo, con soporte de hasta 52 opciones por pregunta y una ventana de contexto de 32.768 tokens. La licencia es Apache 2.0, lo que facilita su uso comercial, aunque hereda las limitaciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (gemma-4-31B-it) |
| Parametros totales | 31B en el modelo base; adaptador LoRA de rango 16 sobre 410 proyecciones lineales del language model (vision tower congelado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (limite del motor; peticiones mayores se reportan como no soportadas) |
| Tipos de cuantizacion | no disponible (el adaptador se evalua en bf16; el modelo base admite las cuantizaciones habituales de transformers) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con lora_alpha = 32 y lora_dropout = 0.0, aplicado sobre 410 proyecciones lineales del language model del modelo base google/gemma-4-31B-it (revision 842da3794eaa0b77d5f08bae87a17459d91ff475). La torre de vision permanece congelada y se usa atencion causal estandar. El entrenamiento se realizo desde el modelo base sin modificaciones previas, con un esquema de 18.000 actualizaciones (la model card se interrumpe en ese punto y no detalla el resto del schedule, el numero de tokens ni la composicion del dataset).

La innovacion principal no esta en la arquitectura sino en el procedimiento de inferencia. Cada pregunta se formula en un unico prompt y la respuesta se obtiene leyendo los logits del siguiente token en las posiciones correspondientes a las letras de las opciones (A, B, C... hasta 52 opciones usando mayusculas y minusculas). Las probabilidades se calculan con softmax sobre esos logits. El orden de presentacion de las opciones para preguntas de eleccion se deriva de un hash de la peticion, lo que evita sesgos posicionales. Las preguntas de si/no usan las opciones Yes y No en ese orden y pueden incluir definiciones de criterios. Para mas de 52 opciones se realizan dos rondas. No se aplica truncacion: si la peticion no cabe en 32.768 tokens se declara no soportada. Los prompts de una misma peticion se agrupan en lotes con padding a la derecha. El adaptador debe cargarse con autocast_adapter_dtype=False para mantener la actualizacion LoRA en bf16, que es la aritmetica de entrenamiento y evaluacion.

## Capacidades

- Decision multiple-choice con probabilidad por opcion: devuelve una distribucion softmax sobre las letras de las opciones en lugar de texto generado.
- Preguntas de si/no con soporte de definiciones de criterios (Yes: <definicion> / No: <definicion>).
- Hasta 52 opciones por pregunta mediante letras mayusculas y minusculas; mas alla se resuelve en dos rondas.
- Multiples preguntas por peticion: un estado compartido con varias preguntas nombradas, cada una con su propia distribucion de probabilidad.
- Calculo de entropia cruzada sobre las opciones cuando se proporcionan etiquetas de letra correcta (util para evaluacion).
- Procesamiento por lotes de prompts con padding a la derecha y mascaras de atencion.
- Compatibilidad con torch.compile (con dynamic=True), aunque los kernels compilados redondean bf16 de forma distinta y no reproducen exactamente las cifras reportadas.
- Integracion con el kit Decision Index mediante el motor GarasEngine.
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, vision (pese a que el modelo base la incluye), tool calling ni agentes multi-paso.

## Casos de uso

- Toma de decisiones operativas con incertidumbre: dado un estado del mundo (por ejemplo, una previsión meteorologica) y una pregunta con opciones, el modelo devuelve la probabilidad de cada accion, lo que permite a un sistema aguas abajo elegir con umbrales o con un criterio de riesgo.
- Validacion y conciliacion de documentos: comprobar si una factura es coherente con una orden de compra usando preguntas de si/no con criterios definidos, aprovechando el contexto de 32.768 tokens para incluir documentos completos.
- Enrutamiento y clasificacion con opciones multiples: asignar una peticion a una de hasta 52 categorias obteniendo la probabilidad de cada una, util en triaje de tickets o moderacion.
- Sistemas de recomendacion con puntuacion calibrada: presentar varias alternativas y usar las probabilidades como ranking, con el orden de opciones derivado de un hash para eliminar el sesgo de posicion.
- Evaluacion de politicas o escenarios: plantear varias preguntas de decision sobre un mismo estado (por ejemplo, un caso simulado) y obtener un vector de probabilidades por decision para analisis comparativo.
- Investigacion en calibracion y decision-making: usar la clase GarasForDecision y el calculo de entropia cruzada para medir el rendimiento del adaptador frente al modelo base en tareas de eleccion.
- Automatizacion de arbitrajes simples: preguntas de si/no con definiciones de criterios para decidir si una solicitud cumple una politica, integrable en pipelines mediante el motor de Decision Index.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador pesa 0,5 GB, pero requiere cargar el modelo base gemma-4-31B-it completo para la inferencia.
- VRAM estimada para el modelo base en bf16: aproximadamente 62 GB solo para pesos, mas memoria para activaciones y cache KV; en cuantizacion de 8 bits rondaria 31 GB y en 4 bits unos 16 GB, aunque estas cifras no estan confirmadas en la informacion disponible.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; en consumer GPU solo cabria con cuantizaciones agresivas y posible descarga a CPU, no confirmado.
- Opciones de despliegue: transformers con peft (procedimiento documentado), el motor Decision Index (garas_engine.py) y la clase PyTorch GarasForDecision. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El motor procesa un forward pass por prompt con lotes con padding a la derecha y un maximo de 32.768 tokens por lote (tokens_per_batch=32768 en el ejemplo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| garas | 31B base + LoRA r16 | 32.768 | Decision multiple-choice con probabilidades | Apache 2.0 | Hugging Face (130 descargas) |
| google/gemma-4-31B-it | 31B | no disponible | Generacion de texto generalista | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de decision multiple-choice | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de garas ni de modelos comparables de la misma categoria en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible.

## Limitaciones y advertencias

- El adaptador solo responde preguntas de eleccion o de si/no; no esta pensado para generacion de texto libre y su uso fuera de ese formato no esta validado.
- Hereda los sesgos y el riesgo de alucinacion del modelo base gemma-4-31B-it, aunque el formato de lectura de logits reduce la generacion libre.
- Las peticiones que superan los 32.768 tokens se declaran no soportadas; no hay truncacion ni resumen automatico.
- El orden de las opciones se deriva de un hash de la peticion; cambios en la implementacion del hash o en el formato del prompt pueden alterar los resultados.
- Es necesario cargar el adaptador con autocast_adapter_dtype=False y usar modo eager para reproducir las cifras reportadas; torch.compile altera el redondeo de bf16.
- Los idiomas soportados no estan documentados; el rendimiento fuera del ingles es desconocido.
- La licencia Apache 2.0 cubre el adaptador, pero el uso del modelo base gemma-4-31B-it queda sujeto a los terminos de Google, que no se detallan en la informacion disponible.
- El modelo tiene 130 descargas y 0 likes, con documentacion de entrenamiento incompleta (el schedule se corta en 18.000 actualizaciones), lo que limita la confianza para produccion sin evaluacion propia.
- No se documentan garantias de calibracion de las probabilidades fuera del conjunto de evaluacion del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plantwaterer/garas
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Decision Index kit: https://github.com/apolinario/decision-index

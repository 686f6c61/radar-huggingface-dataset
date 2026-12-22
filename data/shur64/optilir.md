# shur64/OptiLIR

## Resumen

OptiLIR es un adaptador LoRA publicado por el usuario shur64 sobre el modelo base Qwen/Qwen3-8B. Su funcion no es la generacion de texto general, sino la traduccion de peticiones de optimizacion formuladas en lenguaje natural (coreano, ingles o mezcla de ambos) a OptiLIR (Optimization-oriented Language Intermediate Representation), una representacion intermedia orientada a operaciones que se escribe con un elemento por linea. El adaptador cubre tres dominios concretos: enrutamiento de vehiculos, planificacion de turnos de enfermeria e inventario minorista.

El modelo se entrena mediante supervisado (SFT) con perdida solo sobre los tokens de la IR, usando el dataset omelet-ai/OptiLIR-Instruct-v1 y la libreria PEFT. El adaptador ocupa 0,4 GB en el repositorio y contiene 87.293.952 parametros en 504 tensores. Su relevancia practica reside en que actua como capa de comprension dentro de un pipeline mayor: un grounder determinista, no incluido en el adaptador, mapea la IR generada sobre las capacidades declaradas del servidor de optimizacion y decide si ejecutar, pedir aclaracion al usuario o rechazar la peticion por no soportada.

La ficha se basa exclusivamente en la informacion publicada en la model card y en los metadatos de Hugging Face; cualquier dato no presente se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-8B) con adaptador LoRA; LoRA r=32, alpha=64, dropout=0.05, bias=none |
| Parametros totales | 87.293.952 parametros de adaptador en 504 tensores (F32); el modelo base Qwen/Qwen3-8B no se detalla en la informacion disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 4096 tokens durante el entrenamiento (longitud maxima de secuencia); la ventana de inferencia del base no se detalla |
| Tipos de cuantizacion | no disponible (el adaptador se publica en F32; el base se usa en bf16 en el ejemplo) |
| Idiomas soportados | ko, en (coreano e ingles, incluida mezcla de ambos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el base Qwen/Qwen3-8B se distribuye aparte |
| Modulos objetivo LoRA | down_proj, gate_proj, k_proj, o_proj, q_proj, up_proj, v_proj |
| Libreria | peft |
| Tamano del repositorio | 0,4 GB |
| Dataset de entrenamiento | omelet-ai/OptiLIR-Instruct-v1 (split train; validation para evaluacion) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen/Qwen3-8B, un transformer decoder-only, y aplica LoRA de rango 32 y alpha 64 sobre las proyecciones de atencion y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj), sin bias y con dropout 0,05. El entrenamiento se realizo con TRL SFTTrainer en precision bf16, con gradient checkpointing y atencion SDPA, durante 3 epocas, tasa de aprendizaje 1e-4 con schedule coseno y 10 pasos de warmup, batch efectivo de 16 y semilla 41. La perdida es completion-only: solo se puntuan los tokens de la IR, no el prompt ni la conversacion previa.

La entrada de entrenamiento incluye el prompt de sistema del dominio (prompts/<domain>.txt) como turno de sistema, con su listado de vocabulario barajado por fila de forma determinista segun el id de fila, seguido de la conversacion aplicada con la plantilla de chat de Qwen3 y thinking desactivado. En inferencia se debe usar el archivo prompts/<domain>.txt sin modificar. El adaptador espera conversaciones de un turno o de tres turnos tras una pregunta de aclaracion, y produce unicamente la IR, una entrada por linea. La IR mas larga del dataset ronda los 400 tokens con el tokenizador de Gemma 4 y los 330 con el de Qwen3, por lo que se recomienda fijar el limite de salida en 512 tokens y decodificar de forma voraz (sin muestreo). El dataset incluye gramaticas EBNF por dominio (grammar/<domain>.ebnf) compatibles con xgrammar y GBNF para decodificacion restringida por gramatica, que garantiza la sintaxis de la IR pero no su correccion semantica.

## Capacidades

- Traduccion de peticiones de optimizacion en lenguaje natural a una representacion intermedia estructurada (OptiLIR) con un elemento por linea.
- Cobertura de tres dominios: enrutamiento de vehiculos, planificacion de turnos de enfermeria e inventario minorista.
- Comprension de peticiones en coreano, ingles o mezcla de ambos.
- Gestion de conversaciones de un turno o de tres turnos cuando media una pregunta de aclaracion.
- Generacion de IR con restricciones de sintaxis mediante decodificacion guiada por gramatica (EBNF, xgrammar/GBNF).
- Modo de razonamiento desactivado de forma obligatoria (thinking desactivado en la plantilla de chat); el modelo no debe usarse con thinking activado.
- No es un modelo generalista: no se documenta soporte de tool calling, agentes, vision, audio ni matematicas fuera del dominio de optimizacion.

## Casos de uso

- Enrutamiento de vehiculos desde lenguaje natural: un operador describe restricciones ("minimizar la distancia total y mantener cada ruta por debajo de 80 km") y el adaptador produce la IR que el grounder convierte en una peticion ejecutable contra el servidor de optimizacion. Es adecuado porque el dominio de routing es uno de los tres entrenados y la IR evita ambiguedades en la formulacion.
- Planificacion de turnos de enfermeria: el personal describe turnos, disponibilidad y preferencias; el modelo genera la IR de planificacion. El adaptador esta entrenado especificamente para este dominio, aunque presenta una debilidad conocida en peticiones de carga equitativa sin metrica explicita (ver limitaciones).
- Inventario minorista: peticiones de reposicion, niveles de stock o restricciones de almacenamiento se traducen a IR para su resolucion por el servidor. Aprovecha que el dominio retail forma parte del entrenamiento.
- Deteccion de peticiones incompletas mediante aclaracion: cuando la peticion carece de un parametro (por ejemplo, la metrica de equidad), el modelo puede emitir una IR de aclaracion (UNSPECIFIED) que el grounder traduce en una pregunta al usuario, y luego procesar la respuesta en un turno adicional.
- Clasificacion de peticiones no soportadas: el grounder compara la IR con las capacidades declaradas del servidor y decide rechazar peticiones fuera del ambito; el adaptador facilita esa decision al estructurar la peticion en la IR.
- Integracion en asistentes conversacionales de operaciones: el adaptador actua como capa de comprension entre un chat de negocio y un motor de optimizacion, con salida determinista (decodificacion voraz) y sintaxis garantizada si se usa la gramatica EBNF.
- Evaluacion de pipelines de parseo semantico: al publicarse la IR, la gramatica y el codigo de evaluacion, sirve como componente reproducible para comparar adaptadores sobre el mismo dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta una metrica interna sobre el caso de debilidad conocido: en peticiones de enfermeria que piden carga equitativa sin especificar la metrica, el adaptador emitio RANGE en lugar de UNSPECIFIED en 8 de 19 filas de validacion y acerto en 20 de 21 filas de test; el adaptador de Gemma 4 12B entrenado con los mismos datos pregunto en las 40 filas.

## Requisitos de hardware

- El adaptador LoRA ocupa 0,4 GB en el repositorio, pero la inferencia requiere cargar el modelo base Qwen/Qwen3-8B en bf16; la VRAM estimada para el base en bf16 no se detalla en la informacion disponible.
- El ejemplo de la model card usa device_map="auto" con dtype bfloat16, lo que permite repartir el modelo entre varias GPU si no cabe en una.
- El ejemplo de despliegue con vLLM se verifico con vLLM 0.28.0 sobre una unica H100 de 80 GB, con --enable-lora, --max-lora-rank 32 y --max-num-seqs 256; si vLLM agota la memoria al arrancar, se recomienda reducir --max-num-seqs.
- No se documenta si el modelo cabe en GPU de consumo (RTX 4090 u otras) ni requisitos de VRAM por cuantizacion.
- Opciones de despliegue documentadas: transformers con PEFT (PeftModel), vLLM con servidor compatible con OpenAI y --enable-lora, y decodificacion restringida por gramatica mediante xgrammar (logits processor) o structured_outputs en vLLM.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OptiLIR (adaptador sobre Qwen3-8B) | 87,3 M de adaptador LoRA; base Qwen3-8B | 4096 tokens en entrenamiento | Sin benchmarks publicados; 20/21 en test en el caso de debilidad de enfermeria | apache-2.0 | Hugging Face (shur64/OptiLIR) |
| Adaptador Gemma 4 12B sobre el mismo dataset | no disponible | no disponible | 40/40 en el caso de debilidad de enfermeria | no disponible | mencionado en la model card; no se enlaza |
| Qwen/Qwen3-8B (modelo base sin adaptador) | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |

La unica comparacion con datos concretos que aparece en la model card es frente al adaptador de Gemma 4 12B entrenado con el mismo dataset, que supero al adaptador de Qwen3-8B en el caso de debilidad de enfermeria (40/40 frente a 8/19 en validacion y 20/21 en test). No hay datos comparativos con otros modelos de parseo semantico.

## Limitaciones y advertencias

- Debilidad conocida: en peticiones de enfermeria que piden carga equitativa sin especificar como se mide la equidad, el adaptador escribio RANGE en lugar de UNSPECIFIED en 8 de 19 filas de validacion (20 de 21 correctas en test).
- El adaptador no incluye el grounder; la decision de ejecutar, aclarar o rechazar depende de un componente externo determinista que debe integrarse aparte.
- Requiere usar el prompt de sistema del dominio sin modificar en inferencia; el listado de vocabulario se barajo por fila durante el entrenamiento, pero en produccion debe usarse el archivo original.
- Debe decodificarse de forma voraz (sin muestreo) y con thinking desactivado; no se documenta el comportamiento con sampling ni con thinking activado.
- La decodificacion restringida por gramatica garantiza la sintaxis de la IR, no su correccion semantica.
- El limite de salida recomendado es de 512 tokens; IRs mas largas no estan cubiertas por el dataset.
- Cobertura limitada a tres dominios (routing, nurse, retail) y a dos idiomas (coreano e ingles); no se documenta soporte de otros dominios ni de castellano.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de robustez fuera de los dominios entrenados.
- La licencia del adaptador es apache-2.0, pero el uso comercial depende tambien de la licencia del modelo base Qwen/Qwen3-8B, que no se detalla en la informacion disponible.
- La model card indica que, tras el entrenamiento, la pregunta de aclaracion del sistema se reformulo en 96 filas del dataset (84 de train, 6 de validacion, 6 de test), cambiando solo ese turno y manteniendo las IR; las metricas se calcularon con esa version.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shur64/OptiLIR
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset: https://huggingface.co/datasets/omelet-ai/OptiLIR-Instruct-v1
- Terminos de la IR (seccion del dataset): https://huggingface.co/datasets/omelet-ai/OptiLIR-Instruct-v1#terms
- Codigo (parser de IR, gramatica, grounder, entrenamiento y evaluacion): https://github.com/omelet-ai/OptiLIR
- Adaptador enlazado en el ejemplo de uso (omelet-ai/OptiLIR-Qwen3-8B): https://huggingface.co/omelet-ai/OptiLIR-Qwen3-8B

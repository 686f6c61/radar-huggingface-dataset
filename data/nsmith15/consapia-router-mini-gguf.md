# Nsmith15/consapia-router-mini-GGUF

## Resumen

Consapia router mini es un modelo de lenguaje especializado en enrutamiento de consultas, desarrollado por Nsmith15 y publicado como fine-tune de HuggingFaceTB/SmolLM2-360M-Instruct. Su funcion concreta es transformar una pregunta del usuario en un plan JSON compuesto por entre 2 y 6 sub-tareas tipadas, lo que lo convierte en un componente de orquestacion para sistemas de agentes y pipelines multi-paso mas que en un modelo de proposito general.

El modelo parte de la arquitectura transformer decoder-only de SmolLM2, con 361.821.120 parametros totales y un tamano de repositorio de 0,5 GB. Se distribuye exclusivamente en formato GGUF, cuantizado en Q4_K_M con calibracion mediante importance matrix (imatrix), lo que reduce la perdida de calidad en un modelo de este tamano. La publicacion esta troceada en partes de 64 MB para permitir descargas paralelas desde navegador, un detalle pensado para su uso con wllama (motor de llama.cpp compilado a WebAssembly).

La relevancia de este modelo es acotada pero clara: en lugar de competir en capacidades generales, ocupa un nicho de infraestructura, la descomposicion de consultas en sub-tareas estructuradas, con un coste computacional minimo que permite ejecutarlo en el cliente o en hardware muy modesto. La licencia Apache 2.0 facilita su integracion comercial, aunque hereda las condiciones del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de SmolLM2-360M-Instruct) |
| Parametros totales | 361.821.120 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M con importance matrix (imatrix); unica variante publicada |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (troceado en partes de 64 MB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de SmolLM2-360M-Instruct, un transformer decoder-only denso de 361,8 millones de parametros. Sobre esa base, el autor ha realizado un fine-tune orientado a una tarea unica: dado un texto de entrada (una pregunta), generar un objeto JSON con un plan de entre 2 y 6 sub-tareas tipadas. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset de ajuste ni si se emplearon tecnicas de RLHF o DPO; esa informacion no esta disponible.

La innovacion tecnica destacable no reside en la arquitectura, sino en el proceso de cuantizacion y empaquetado. La cuantizacion Q4_K_M se ha calibrado con una importance matrix, un metodo que pondera los pesos segun su relevancia para el dataset de calibracion y que resulta especialmente util en modelos pequenos, donde una cuantizacion agresiva sin calibracion degrada la fidelidad del formato de salida. Ademas, el repositorio divide los pesos en fragmentos de 64 MB para que un navegador pueda descargarlos en paralelo, con un manifiesto `consapia-gguf.json` que enumera todas las partes necesarias para cargar el modelo con llama.cpp o wllama.

## Capacidades

- Generacion de planes JSON estructurados: convierte una pregunta en 2-6 sub-tareas con tipado, que es su funcion principal y practicamente exclusiva.
- Salida en formato JSON consumible por programas, adecuada para encadenarse con un orquestador o un planificador de agentes.
- Conversacion basica heredada del modelo base SmolLM2-360M-Instruct, aunque no es el objetivo del fine-tune.
- Inferencia en navegador mediante wllama y en local mediante llama.cpp, gracias al formato GGUF troceado.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el repositorio).
- No se documenta soporte de tool calling nativo, vision, audio, modo thinking ni capacidades multilingues explicitas.

## Casos de uso

- Orquestacion de agentes en el cliente: el modelo recibe la pregunta del usuario y devuelve un plan de sub-tareas que un agente mayor ejecuta despues; su tamano permite correrlo en el navegador con wllama sin enviar la consulta a un servidor.
- Enrutamiento de consultas en pipelines RAG: clasificar y descomponer una pregunta en sub-consultas tipadas (busqueda, calculo, sintesis) antes de lanzarlas contra indices o APIs distintas.
- Preprocesado de bajo coste en produccion: al ocupar unos 0,5 GB en Q4_K_M, puede desplegarse en instancias CPU pequenas o en el edge para reducir la carga sobre el modelo principal.
- Descomposicion de tareas en asistentes conversacionales: dividir una peticion compuesta ("compara X e Y y redacta un resumen") en pasos discretos que cada herramienta del sistema pueda resolver por separado.
- Demo educativa de enrutamiento LLM: util para ensenar como funciona un planificador de agentes sin requerir GPU, dado que el modelo cabe en memoria de cualquier portatil.
- Prototipado rapido de sistemas multi-agente: usar el router como capa de planificacion barata mientras se evalua la viabilidad de una arquitectura antes de invertir en modelos mayores.
- Aplicaciones web offline-first: integrado via WebAssembly, permite planificar consultas sin conexion ni backend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en Q4_K_M (repositorio de 0,5 GB); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. Cualquier GPU con 2 GB o mas (GTX 1050, RTX 3050, RTX 4090, A100, H100) es mas que suficiente.
- Cabe en consumer GPU y en practicamente cualquier dispositivo: moviles de gama media, Raspberry Pi y navegadores via WebAssembly.
- Opciones de despliegue: llama.cpp, wllama (navegador), Ollama (previa conversion o importacion del GGUF), servidores compatibles con endpoints.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por el tamano del modelo, se espera inferencia en decenas de milisegundos en CPU moderna, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Consapia router mini | 361,8 M | no disponible | GGUF Q4_K_M | Apache 2.0 | Enrutamiento JSON de consultas |
| HuggingFaceTB/SmolLM2-360M-Instruct | 361,8 M | 8.192 tokens (modelo base) | safetensors, GGUF | Apache 2.0 | Instrucciones generales |
| SmolLM2-135M-Instruct | 135 M | 8.192 tokens (modelo base) | safetensors, GGUF | Apache 2.0 | Instrucciones generales, menor huella |
| Qwen2.5-0.5B-Instruct | 494 M | 32.768 tokens | safetensors, GGUF | Apache 2.0 | Instrucciones generales multilingues |

La comparacion con el modelo base es la mas directa: Consapia router mini sacrifica generalidad a cambio de una salida JSON de planificacion mas fiable. Frente a alternativas de tamano similar, su ventaja es el empaquetado para navegador y la especializacion; su desventaja, la ausencia de benchmarks publicados que permitan verificar la calidad del enrutamiento.

## Limitaciones y advertencias

- Modelo de nicho: fuera de la generacion de planes JSON, su calidad como asistente general es la de un modelo de 360 M de parametros, notablemente inferior a modelos mayores.
- Sin benchmarks publicados: no hay evidencia cuantitativa de la precision del enrutamiento ni de la validez del JSON generado; conviene validar la salida con un parser estricto en produccion.
- Riesgo de alucinacion y de JSON malformado: en modelos de este tamano es frecuente que la estructura de salida se rompa; se recomienda esquema de validacion y reintentos.
- Idiomas no declarados: la model card no especifica cobertura linguistica; el modelo base SmolLM2 esta entrenado mayoritariamente en ingles, por lo que el rendimiento en castellano es incierto.
- Contexto no documentado: se desconoce la ventana efectiva tras el fine-tune; no asumir la del modelo base sin verificacion.
- Licencia Apache 2.0 en el fine-tune, pero la model card remite a los archivos LICENSE y NOTICE del modelo base; conviene revisarlos antes de un uso comercial.
- Repositorio con 130 descargas y 0 likes: ecosistema minimo, sin garantias de mantenimiento ni soporte de la comunidad.
- Distribucion exclusiva en GGUF Q4_K_M: no hay pesos en precision completa ni otras cuantizaciones, lo que limita el reajuste fino posterior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Nsmith15/consapia-router-mini-GGUF
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- wllama: https://github.com/ngxson/wllama

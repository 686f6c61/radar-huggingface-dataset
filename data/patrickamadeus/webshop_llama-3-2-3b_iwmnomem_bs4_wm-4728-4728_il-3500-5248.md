# patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.3500.5248

## Resumen

webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.3500.5248 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus en el contexto del proyecto de investigacion imagined-experience. El modelo esta especializado en la resolucion de tareas de compra online dentro del entorno WebShop, un benchmark de agentes que simula una tienda en linea con objetivos sinteticos y catalogo de 1.000 productos.

El entrenamiento se estructura en dos etapas secuenciales: primero un "world model" de 18.911 filas que aprende la transicion (estado, accion) hacia la siguiente observacion, y despues un ajuste de imitacion sobre 15.678 filas expertas del dataset osunlp/early-experience. El checkpoint publicado corresponde al paso 3.500 de una programacion de 5.248 pasos, es decir, el 0,89 de una epoca sobre las filas expertas, por lo que los pesos son una instantanea intermedia y no un modelo final convergido.

Se trata de un artefacto de investigacion con 3.606.752.256 parametros y un repositorio de 7,2 GB en formato safetensors. Su relevancia es acotada: sirve como evidencia reproducible de una ablation concreta (brazo IWM sin memoria) y no como modelo de proposito general. La licencia llama3.2 impone las condiciones de uso de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16 publicados) |
| Idiomas soportados | no disponible (heredados de Llama 3.2, sin evaluacion especifica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parametros, un transformer decoder-only denso con atencion causal estandar. El ajuste es un fine-tune completo (no LoRA ni adaptadores) realizado con LlamaFactory SFT en bf16, con AdamW paginado de 8 bits, learning rate de 1e-5, programacion coseno con un 3 % de warmup por etapa, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso de optimizacion.

El entrenamiento se divide en dos etapas. La primera, etiquetada WM.4728.4728, cubre 18.911 filas de world model construidas a partir de transiciones expertas con la observacion real siguiente y de alternativas generadas por el propio Llama-3.2-3B-Instruct con el simulador sin memoria (MEMOSIM_MEMORY=none); se completa una epoca exacta en 4.728 pasos. La segunda, IL.3500.5248, parte de los pesos de la primera etapa y entrena sobre 15.678 filas expertas del fichero webshop/expert_sft.jsonl de osunlp/early-experience, con una programacion de 5.248 pasos de los que solo se han ejecutado 3.500 (0,89 epocas). El estado del optimizador no se publica; solo los pesos y, en la carpeta resume/, la configuracion exacta, los hashes del dataset y el commit de git.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecucion de acciones dentro del entorno WebShop: busqueda de productos, navegacion por resultados, seleccion de variantes y finalizacion de la compra.
- Modelado de transiciones (estado, accion) hacia la siguiente observacion, aprendido en la primera etapa de entrenamiento.
- Seguimiento de instrucciones multi-turno dentro de la ventana de 4.096 tokens.
- Soporte de tool calling y function calling: no verificado en este ajuste; el modelo base lo soporta, pero no hay evaluacion especifica tras el fine-tune.
- Capacidades de agente multi-paso: si, limitadas al dominio de compra simulado del benchmark WebShop.
- Capacidades multilingues: no evaluadas; se asumen las del modelo base.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en agentes web: el modelo sirve como punto de comparacion reproducible en experimentos sobre WebShop, ya que el nombre codifica la ablation, el batch y el paso exacto de cada etapa.
- Reproduccion de resultados: permite verificar la cifra reportada de exito 41,8 y puntuacion 64,0 sobre 256 episodios con las semillas y la configuracion descritas.
- Estudio de world models en agentes: la primera etapa de entrenamiento aisla el aprendizaje de transiciones, util para analizar como afecta el modelado del entorno al rendimiento posterior de imitacion.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones y observaciones para aumentar datos de entrenamiento de otros agentes de compra.
- Evaluacion de robustez de agentes: al ser una instantanea intermedia (paso 3.500 de 5.248), permite estudiar la evolucion del comportamiento a lo largo del entrenamiento comparandola con checkpoints posteriores.
- Docencia y divulgacion: ejemplo concreto de pipeline SFT en dos fases con LlamaFactory sobre un modelo de 3B, replicable en hardware modesto.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| WebShop | Tasa de exito | 41,8 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop | Puntuacion | 64,0 | Misma configuracion, pesos en la actualizacion 3.500 de 5.248 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas de proposito general en la informacion disponible. Tampoco se ofrecen cifras del modelo base ni de las ablaciones comparables dentro del mismo informe.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas cache KV y overhead; aproximadamente 9-10 GB en la practica.
- VRAM estimada en cuantizacion de 8 bits: unos 4 GB de pesos; en 4 bits, unos 2,2 GB, aunque no se han publicado versiones cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 en una sola tarjeta.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 y en tarjetas de 8 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama; al ser un Llama 3.2 estandar, la conversion a GGUF es directa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMnomem (este) | 3,6B | 4.096 | Agente WebShop, ablation IWM | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | Proposito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| osunlp/early-experience (checkpoints WebShop) | no disponible | no disponible | Agente WebShop | no disponible | Hugging Face |

La comparacion con el modelo base es la mas informativa: este ajuste reduce la ventana efectiva a 4.096 tokens y especializa el comportamiento en un unico entorno, a cambio de perder generalidad. Frente a otros checkpoints del ecosistema WebShop, la diferencia principal es la codificacion explicita de la ablation y del paso de entrenamiento en el nombre. No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Es una instantanea intermedia: los pesos corresponden al paso 3.500 de 5.248, por lo que el modelo no ha completado su programacion de entrenamiento.
- Dominio muy restringido: solo se ha evaluado en WebShop con 1.000 productos y objetivos sinteticos; el rendimiento fuera de ese entorno no esta caracterizado.
- Ventana de contexto reducida a 4.096 tokens, muy por debajo de los 128.000 del modelo base.
- Riesgo de alucinacion en la generacion de observaciones y acciones: la primera etapa entrena explicitamente transiciones generadas por el propio modelo, lo que puede reforzar errores del simulador.
- Sin evaluacion de sesgos, toxicidad ni capacidades multilingues tras el fine-tune.
- Uso comercial sujeto a la licencia llama3.2 de Meta, que impone restricciones adicionales (por ejemplo, la clausula de 700 millones de usuarios mensuales) y obligaciones de atribucion.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso externo ni de validacion independiente.
- El estado del optimizador no se publica, lo que dificulta reanudar el entrenamiento exactamente desde este punto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMnomem_bs4_WM.4728.4728_IL.3500.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Entorno WebShop: https://github.com/princeton-nlp/WebShop

# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd1760-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-opd1760-lora es un adaptador LoRA entrenado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba Qwen. El adaptador especializa al modelo base en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. Se entrenó mediante destilación on-policy (OPD) usando Qwen2.5-3B-Instruct como profesor congelado: el estudiante aprende de las probabilidades por token que genera el profesor sobre sus propias respuestas.

El modelo resuelve un problema concreto en el despliegue de agentes: que un modelo pequeño emita llamadas a funciones bien formadas y, sobre todo, que sepa no llamar a ninguna herramienta cuando la petición no lo requiere. Esto es relevante para pipelines de agentes en producción donde un falso positivo de tool calling rompe el flujo. El entrenamiento consistió en 1.760 actualizaciones OPD (0,7 horas en una GPU de consumo, según el autor).

El adaptador es muy ligero (repo de 0,0 GB según Hugging Face, pesos PEFT en safetensors) y se carga sobre el modelo base original. No es un modelo autónomo: requiere descargar Qwen2.5-0.5B-Instruct y aplicar el adaptador. La información pública disponible es escasa y proviene casi exclusivamente de la model card, por lo que muchos datos técnicos quedan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B en el modelo base; parametros del adaptador no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-0.5B-Instruct soporta 32.768 tokens segun su model card original, dato no verificado en esta ficha) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (segun la model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El entrenamiento emplea destilacion on-policy (OPD): el estudiante genera respuestas y aprende a partir de las distribuciones de probabilidad por token de un profesor congelado, Qwen2.5-3B-Instruct (3B parametros). A diferencia de la destilacion offline clasica, el estudiante entrena sobre trayectorias que el mismo produce, lo que reduce el desajuste entre distribucion de entrenamiento e inferencia.

El dataset es uygarkurt/xlam-tool-calling-mixed, una mezcla orientada a tool calling. El entrenamiento realizo 1.760 actualizaciones OPD en 0,7 horas, tiempos que excluyen carga de modelo, preparacion de datos y evaluacion externa. La innovacion principal no esta en la arquitectura sino en el procedimiento: especializar un modelo de 0,5B en comportamiento de tool calling y absteccion con un presupuesto de computo propio de una GPU de consumo, usando un profesor 6 veces mayor. Los hiperparametros de LoRA (rango, alpha, modulos objetivo) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas a funciones en formato valido, evaluado con xLAM ETC y FNA y con BFCL single-turn.
- Absteccion ante herramientas irrelevantes: el modelo puede decidir no invocar ninguna funcion cuando la consulta no encaja con las herramientas ofrecidas.
- Razonamiento basico y matematicas heredados del modelo base (MATH-500 del 15,80%).
- Seguimiento de instrucciones a nivel basico (IFEval del 25,88%).
- Capacidades multilingues limitadas: la model card declara solo ingles, aunque el modelo base Qwen2.5 tiene cobertura multilingue nativa.
- No se documentan capacidades de vision, audio ni modo thinking explicito.

## Casos de uso

- Enrutamiento de herramientas en agentes: el adaptador decide si una consulta requiere llamar a una API o responder directamente, reduciendo falsos positivos en pipelines con catalogo de funciones fijo.
- Prototipado de agentes en local: con 0,5B de parametros y un adaptador LoRA de pocos MB, permite iterar sobre disenos de tool calling en un portatil con GPU de consumo antes de escalar a modelos mayores.
- Clasificacion de intencion con salida estructurada: usar la llamada a funcion como formato de salida para extraer parametros de la consulta del usuario y encaminarla al servicio correspondiente.
- Asistente de soporte de primer nivel: gestiona turnos conversacionales y decide entre responder con texto o invocar herramientas de consulta de pedidos o estado de cuenta.
- Filtro de relevancia previo a un LLM mayor: actuar como modelo barato que descarta consultas que no necesitan herramientas y solo derivar al modelo grande las que si las requieren, reduciendo coste por peticion.
- Evaluacion y docencia: servir como referencia reproducible de destilacion on-policy y ajuste LoRA para tool calling, con dataset y scripts publicados en Post-Training Lab.
- Generacion de datos sinteticos de tool calling: usar el adaptador para producir pares consulta-llamada que alimenten el entrenamiento de modelos mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las cifras son porcentajes. La primera fila es el modelo base sin adaptador; la segunda, el adaptador OPD.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen2.5-0.5B-Instruct (base) | 42,04 | 15,80 | 26,80 | 62,61 | 86,57 | 50,28 | 77,78 | 66,93 |
| OPD (este adaptador) | 42,10 | 15,80 | 25,88 | 63,51 | 87,86 | 53,30 | 88,89 | 50,71 |

Notas de la model card: xLAM ETC es exactitud exacta de llamada a herramienta; xLAM FNA es exactitud del nombre de funcion. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 descartados por el limite de 640 tokens de prompt. BFCL single-turn FC agrega subconjuntos seleccionados de BFCL-v3; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa exactitud estricta a nivel de prompt. El autor advierte que son agregados especificos del estudio, no comparables directamente con los numeros oficiales de cada benchmark.

El patron es claro: el adaptador mejora tool calling (ETC +0,90, FNA +1,29, BFCL +3,02, Relevance +11,11) a costa de empeorar la deteccion de irrelevancia (Irrelevance -16,22) y el seguimiento de instrucciones (IFEval -0,92). Las capacidades generales (MMLU, MATH-500) quedan practicamente intactas.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base en fp16 ocupa aproximadamente 1 GB de pesos; en 4 bits, unos 0,3-0,4 GB. El adaptador LoRA anade una cantidad marginal. Con cache KV y overhead de framework, es viable por debajo de 2 GB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna sirve. RTX 3060, RTX 4060, RTX 4090, asi como T4 o L4 en cloud. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas de VRAM, e incluso en CPU con llama.cpp a velocidad reducida.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; vLLM y TGI admiten adaptadores LoRA; llama.cpp y Ollama requieren fusionar previamente el adaptador con el modelo base y convertir a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor solo reporta 0,7 horas para 1.760 actualizaciones de entrenamiento en una GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (sobre Qwen2.5-0.5B-Instruct) | 0,5B + LoRA | No disponible | Especializado (BFCL 53,30) | No disponible | Hugging Face, 39 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | 32.768 tokens (segun model card original) | Generico (BFCL 50,28) | Apache 2.0 (segun model card original) | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 tokens (segun model card original) | Generico | Apache 2.0 (segun model card original) | Hugging Face |
| xLAM-1B-fc-r | 1,2B | No disponible | Especializado en function calling | CC-BY-NC 4.0 (segun su model card) | Hugging Face |

La comparativa con xLAM-1B-fc-r es pertinente por categoria (modelos pequenos especializados en tool calling), pero no se dispone de resultados comparables en el mismo harness para establecer una comparacion numerica fiable.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; no se puede confirmar el uso comercial. Verificar la licencia del modelo base Qwen2.5-0.5B-Instruct (Apache 2.0 segun su model card original) antes de desplegar.
- El adaptador solo funciona cargado sobre Qwen2.5-0.5B-Instruct; no es un modelo autonomo.
- Idioma declarado: solo ingles. El rendimiento en castellano no esta evaluado y probablemente degrade el tool calling.
- El autor reporta una caida de 16,22 puntos en Irrelevance (de 66,93 a 50,71): el adaptador tiende a invocar herramientas cuando no deberia. Es el caveat mas importante para produccion.
- IFeval baja ligeramente (26,80 a 25,88), lo que indica seguimiento de instrucciones fragil, coherente con un modelo de 0,5B.
- Riesgo de alucinacion alto en conocimiento factual: MMLU de 42,04 y MATH-500 de 15,80 son propios de un modelo de este tamano.
- Las evaluaciones xLAM usan scripts propios del autor y un limite de prompt de 640 tokens que descarta 743 de 3.289 ejemplos; los numeros no son directamente comparables con los oficiales de BFCL o xLAM.
- El adaptador tiene 39 descargas y 0 likes: validacion externa practicamente nula.
- El contexto efectivo en la evaluacion se limito a 640 tokens de prompt, muy por debajo de la ventana teorica del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd1760-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio de entrenamiento: https://github.com/uygarkurt/post-training-lab
- Paper citado: https://doi.org/10.21203/rs.3.rs-11540864/v1

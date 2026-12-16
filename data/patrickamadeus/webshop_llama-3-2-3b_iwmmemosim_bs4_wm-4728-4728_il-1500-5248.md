# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.1500.5248

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el entorno WebShop, publicado por el usuario `patrickamadeus` como parte del proyecto de investigacion `imagined-experience`. El modelo pertenece a la rama experimental `IWMmemosim` y corresponde a una instantanea tomada en el paso 1.500 de una planificacion de 5.248 pasos de la segunda etapa de entrenamiento (etapa de comportamiento experto, IL), tras haber completado una primera etapa de modelado del mundo (WM) de 4.728 pasos.

Se trata, por tanto, de un modelo de investigacion orientado a agentes que operan en entornos de compra online simulados, no de un modelo de proposito general. Su relevancia es acotada: sirve para reproducir y auditar un experimento concreto de aprendizaje por imitacion combinado con modelado del mundo sobre datos de WebShop, con semilla 0 y configuracion documentada en el repositorio del proyecto.

El modelo tiene 3.606.752.256 parametros, ventana de entrenamiento de 4.096 tokens, licencia Llama 3.2 y pesos en formato safetensors (repositorio de 7,2 GB). En la evaluacion declarada por el autor sobre 256 episodios de WebShop obtiene una tasa de exito del 14,5 % y una puntuacion de 51,6.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo de Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; contexto nativo de Llama 3.2 no indicado en la informacion disponible) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en bf16 es convertible a GGUF/AWQ/GPTQ con herramientas estandar |
| Idiomas soportados | No disponibles (heredados de Llama 3.2 Instruct: ingles y varios idiomas europeos, segun la documentacion de Meta) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso del checkpoint | 1.500 de 5.248 en la etapa IL (0,38 epocas sobre 15.678 filas expertas) |
| Etapa previa | WM, 4.728 de 4.728 pasos (1,00 epoca sobre 18.911 filas de world model) |
| Batch efectivo | 4 filas por paso |
| Descargas / likes | 25 descargas, 0 likes |

## Arquitectura y entrenamiento

El modelo es un Llama 3.2 de 3B parametros con arquitectura transformer decoder-only, inicializado desde `meta-llama/Llama-3.2-3B-Instruct` y sometido a ajuste fino completo mediante LlamaFactory SFT. La configuracion de entrenamiento declarada es: learning rate 1e-5, planificador coseno con un 3 % de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento se estructura en dos etapas secuenciales. La primera (etiquetada `WM.4728.4728`) entrena al modelo como modelo del mundo sobre 18.911 filas que mapean pares (estado, accion) a la siguiente observacion; el conjunto mezcla transiciones expertas con la observacion real siguiente y alternativas generadas por Llama-3.2-3B-Instruct con MemoSim r2 (descrito en la model card como Qwen3.8-27B-FP8 con memoria completa). Esta etapa se completa tras una epoca. La segunda etapa (etiquetada `IL.1500.5248`) parte de los pesos de la primera y entrena sobre 15.678 filas expertas liberadas de WebShop (`osunlp/early-experience webshop/expert_sft.jsonl`); el checkpoint publicado es una instantanea en el paso 1.500 de una planificacion de 5.248 pasos, es decir, el 38 % de una epoca. El estado del optimizador no se publica; solo los pesos. El directorio `resume/` del repositorio contiene la configuracion exacta, los hashes del dataset y el commit de git.

No se documentan innovaciones de decodificacion especulativa, atencion lineal ni mecanismos de razonamiento extendido. La unica particularidad tecnica es el esquema de entrenamiento en dos fases (world model seguido de imitation learning) y la convencion de nombres que codifica etapa, paso y pasos planificados.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas heredados de Llama 3.2 Instruct.
- Razonamiento basico y respuesta a instrucciones, heredados del modelo base Instruct.
- Ejecucion de tareas de agente en el entorno WebShop: seleccion de acciones de busqueda y compra a partir de observaciones textuales.
- Modelado de transiciones (estado, accion) a siguiente observacion, adquirido durante la etapa WM.
- Seguimiento de instrucciones multi-turno dentro de un episodio de agente de hasta 15 pasos, segun la evaluacion declarada.
- No se documenta soporte explicito de tool calling, function calling, modo thinking, vision, audio ni capacidades multimodales en la informacion disponible.
- El ajuste fino sobre datos de WebShop puede degradar capacidades generales del modelo base; no hay evaluaciones que lo confirmen o desmientan.

## Casos de uso

- Investigacion reproducible en agentes WebShop: el checkpoint permite reproducir el experimento `IWMmemosim` con semilla 0 y comparar el efecto de la etapa de world model frente a un ajuste solo con IL, usando la configuracion de `resume/`.
- Evaluacion de politicas de agente en entornos simulados: sirve como punto de partida para medir tasa de exito y puntuacion en WebShop con 256 episodios y 15 pasos, tal como reporta el autor.
- Estudio de aprendizaje por imitacion con datos expertos: al estar en el 38 % de la primera epoca de IL, es util para analizar curvas de aprendizaje intermedias y el efecto del paso de entrenamiento en el rendimiento.
- Generacion de observaciones sinteticas para aumento de datos: la etapa WM entrenada sobre transiciones permite generar siguientes observaciones plausibles en tareas de planificacion de compras.
- Linea base para comparativas de metodos de memoria o simulacion en agentes: el nombre del brazo (`IWMmemosim`) lo situa como referencia dentro de una ablacion mas amplia del proyecto `imagined-experience`.
- Experimentos academicos de bajo coste: con 3,6B parametros y licencia Llama 3.2, puede ejecutarse en una unica GPU de 24 GB en bf16 o en GPU de consumo con cuantizacion, lo que facilita replicas en laboratorios con recursos limitados.
- Analisis de olvido catastrofico: al ser un full fine-tune sobre un dominio muy estrecho, es un caso de estudio util para medir la perdida de capacidades generales respecto al modelo base.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Configuracion |
|---|---|---|
| WebShop, tasa de exito | 14,5 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop, puntuacion | 51,6 | Misma configuracion que la anterior |
| MMLU, HumanEval, GSM8K u otros | No disponible | No se han publicado resultados de benchmarks en la informacion disponible |

No se han publicado resultados de benchmarks adicionales en la informacion disponible. Los datos de WebShop corresponden a los pesos en el paso 1.500 de 5.248.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo de pesos, mas cache KV; en la practica entre 8 y 10 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,5 GB.
- GPU recomendadas para produccion o evaluacion a escala: A100 40/80 GB, H100, L40S o A10G; para experimentacion individual, RTX 4090, RTX 3090 o RTX 4080.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bf16 y en tarjetas de 6-8 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: vLLM y TGI para servicio en GPU; llama.cpp y Ollama para cuantizacion GGUF en local; transformers con bitsandbytes para carga cuantizada.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (`webshop_Llama-3.2-3B_IWMmemosim`) | 3,6B | 4.096 en entrenamiento | Exito 14,5; puntuacion 51,6 | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K nativo | No disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Agentes WebShop de la literatura (p. ej. metodos IL sobre modelos de 3B-7B) | Variable | Variable | No disponible en la informacion proporcionada | Variable | Publicaciones y repositorios academicos |

La comparativa directa con otros agentes WebShop no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es el ajuste fino de dos etapas sobre datos de WebShop, que especializa el modelo en el dominio a costa de capacidades generales no medidas.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.248), no el modelo final de la planificacion; su rendimiento puede no representar el del entrenamiento completo.
- El rendimiento en WebShop es bajo en terminos absolutos (14,5 % de exito), adecuado para investigacion pero no para uso en produccion.
- Es un full fine-tune sobre un dominio muy estrecho; es esperable olvido catastrofico de capacidades generales del modelo base, aunque no se han publicado mediciones.
- Riesgo de alucinacion en generacion de observaciones y acciones, inherente a modelos de 3B y agravado por el ajuste sobre datos sinteticos generados por otro modelo.
- La model card no documenta sesgos, idiomas soportados ni evaluaciones de seguridad; se heredan los del modelo base Llama 3.2.
- Licencia llama3.2: el uso comercial esta permitido bajo los terminos de la Llama 3.2 Community License, que exige cumplir la politica de uso aceptable y, para empresas por encima de 700 millones de usuarios mensuales, solicitar licencia a Meta.
- No se publica el estado del optimizador; reanudar el entrenamiento exacto requiere reconstruirlo desde la configuracion de `resume/`.
- El pipeline no esta definido en los metadatos del Hub y no hay demos ni espacio asociado; la integracion requiere configuracion manual.
- La evaluacion se limita a 256 episodios con semillas y objetivos sinteticos, por lo que la varianza de la metrica no se reporta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.1500.5248
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de referencia citado en la model card: `osunlp/early-experience` (webshop/expert_sft.jsonl)
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

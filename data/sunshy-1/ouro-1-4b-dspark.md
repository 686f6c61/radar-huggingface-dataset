# sunshy-1/Ouro-1.4B-DSpark

## Resumen

Ouro-1.4B-DSpark es un modelo borrador (draft model) para decodificacion especulativa disenado especificamente para el modelo objetivo ByteDance/Ouro-1.4B, un transformer con arquitectura de capas en bucle (looped transformer). Lo desarrolla el usuario sunshy-1 como parte del trabajo *The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers* y de la coleccion LoopedSpec-Bench.

El modelo resuelve un problema concreto: acelerar la inferencia de transformers en bucle, donde las tecnicas convencionales de decodificacion especulativa funcionan peor porque el modelo objetivo reutiliza capas en varias iteraciones. DSpark predice multiples tokens en paralelo y adapta dinamicamente el numero de posiciones a verificar, lo que permite reducir el numero de llamadas al modelo objetivo manteniendo la distribucion de salida.

Es relevante porque la decodificacion especulativa es hoy una de las palancas principales de rendimiento en despliegues de LLM, y este trabajo extiende su aplicabilidad a una familia de arquitecturas (looped transformers) que hasta ahora no estaba bien cubierta. El repositorio ocupa 0,6 GB y contiene los pesos en safetensors junto con la configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador paralelo para decodificacion especulativa, disenado para el transformer en bucle Ouro-1.4B (looped transformer) |
| Parametros totales | 303.066.625 (segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (archivos `config.json` y `model.safetensors`) |

## Arquitectura y entrenamiento

DSpark es un draft model paralelo: en lugar de generar un unico token candidato por paso (como en la decodificacion especulativa clasica autoregresiva), predice varios tokens de forma simultanea y ajusta el numero de posiciones que se verifican contra el modelo objetivo. Esta verificacion adaptativa es la innovacion central del trabajo, orientada a que el coste de verificacion no crezca de forma lineal con la longitud de la propuesta y a que el ratio de aceptacion se mantenga alto.

El modelo se entrena especificamente para Ouro-1.4B, un transformer con arquitectura de capas en bucle (looped transformer), donde el mismo bloque se aplica repetidamente. El repositorio incluye la configuracion y los pesos safetensors; el codigo de entrenamiento, evaluacion y los scripts de benchmark estan en el repositorio GitHub LoopedSpec-Bench. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO (en un draft model de este tipo normalmente no aplica, pero no hay dato explicito).

## Capacidades

- Prediccion paralela de multiples tokens candidatos para decodificacion especulativa.
- Adaptacion dinamica del numero de posiciones a verificar en cada paso.
- Aceleracion de la inferencia del modelo objetivo Ouro-1.4B (transformer en bucle).
- Evaluacion de speedup y longitud media de aceptacion (mean acceptance length) tanto en peticiones individuales como en continuous batching.
- Integracion con el harness de LoopedSpec-Bench para tareas como GSM8K.
- No es un modelo de proposito general: no se documentan capacidades de generacion autonoma, tool calling, agentes, vision ni audio.

## Casos de uso

- Aceleracion de inferencia en produccion de Ouro-1.4B: desplegar DSpark junto al modelo objetivo para reducir la latencia por token en tareas de generacion de texto, aprovechando que el borrador propone varios tokens por paso y el objetivo solo verifica.
- Servicio con continuous batching: el benchmark del proyecto reporta speedup y longitud media de aceptacion en modo batching, por lo que es adecuado para endpoints con multiples peticiones concurrentes donde la decodificacion especulativa suele degradarse.
- Evaluacion comparativa de metodos de speculative decoding: usar el repositorio LoopedSpec-Bench para medir DSpark frente a otros metodos sobre Ouro-1.4B con tareas como GSM8K.
- Investigacion sobre transformers en bucle: sirve como pieza experimental para estudiar como interactuan las arquitecturas looped con tecnicas de decodificacion especulativa.
- Generacion de razonamiento matematico de baja latencia: al estar evaluado sobre GSM8K, encaja en pipelines que requieren respuestas de razonamiento cortas con latencia controlada.
- Prototipado de despliegues con memoria limitada: el borrador ocupa 0,6 GB en safetensors, por lo que puede co-alojarse con el modelo objetivo en GPUs de gama media sin consumir un presupuesto de VRAM significativo.

## Benchmarks y rendimiento

El repositorio documenta que el benchmark reporta speedup y mean acceptance length para peticiones individuales y continuous batching, pero no se publican cifras concretas en la informacion disponible.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,6 GB en safetensors (pesos en precision de entrenamiento); el consumo real depende de la precision y del framework de carga.
- VRAM total: debe sumarse la del modelo objetivo Ouro-1.4B, que no se detalla en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada; por el tamano del borrador, cabe en GPUs consumer, pero el requisito dominante es el del modelo objetivo.
- Cabe en GPU consumer: si, el borrador por si solo; el conjunto borrador + objetivo depende de la VRAM del objetivo.
- Opciones de despliegue: el flujo documentado usa el repositorio LoopedSpec-Bench (`code/run.sh --models ouro14 --tasks GSM8K --methods DSpark`) y descarga de pesos con `hf download`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se proporcionan cifras; el benchmark mide speedup y longitud media de aceptacion, pero los valores no aparecen en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ouro-1.4B-DSpark | Draft paralelo para Ouro-1.4B | 303.066.625 | No disponible | No disponible | Hugging Face (sunshy-1/Ouro-1.4B-DSpark) |
| ByteDance/Ouro-1.4B | Modelo objetivo (looped transformer) | No disponible en la informacion | No disponible | No disponible | Hugging Face (ByteDance/Ouro-1.4B) |
| Otros draft models de decodificacion especulativa | Borradores autoregresivos o paralelos para transformers estandar | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El modelo es un borrador especulativo: no genera texto de forma autonoma ni debe usarse como modelo de proposito general.
- Esta acoplado a Ouro-1.4B; no se documenta su uso con otros modelos objetivo.
- La licencia no esta indicada en la informacion disponible, por lo que no se puede confirmar el uso comercial sin consultar el repositorio original.
- No se documentan idiomas soportados ni longitud de contexto.
- No hay cifras publicadas de speedup ni de tasa de aceptacion en la informacion disponible, por lo que el beneficio real en produccion debe medirse con el harness del proyecto.
- El proyecto tiene muy poca traccion en el Hub (29 descargas, 0 likes) y fue creado en diciembre de 2026; conviene verificar la reproducibilidad de los resultados antes de adoptarlo.
- Al ser un modelo de investigacion, no se documentan garantias de soporte, mantenimiento ni estabilidad de la API.

## Enlaces

- Hugging Face: https://huggingface.co/sunshy-1/Ouro-1.4B-DSpark
- Modelo objetivo (Ouro-1.4B): https://huggingface.co/ByteDance/Ouro-1.4B/tree/574fa66cb8bf5abdc979642d01cf2b79b16bfab1
- Coleccion LoopedSpec-Bench: https://huggingface.co/collections/sunshy-1/loopedspec-bench
- Codigo (LoopedSpec-Bench): https://github.com/sunshy-1/LoopedSpec-Bench
- Paper (arXiv:2612.41996): https://arxiv.org/abs/2612.41996

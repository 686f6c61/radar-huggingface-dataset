# zouyee/Muse-Glimmer-1.5-30B-CUA-LoRA

## Resumen
Muse-Glimmer-1.5-30B-CUA-LoRA es un adaptador LoRA PEFT en BF16 publicado por el usuario zouyee sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. Su objetivo es especializar el modelo en tareas de Computer Use Agent (CUA) y GUI grounding de alta resolución, con enfasis en escritorios macOS y Linux, dentro del runtime de inferencia dmlx orientado a Apple Silicon.

El adaptador conserva el formato nativo de llamada a herramientas del modelo base (etiquetas sueltas de function_calls con la herramienta computer) y la convencion de coordenadas normalizadas en el rango [0, 1000), lo que permite integrarlo en pipelines existentes sin reescribir el protocolo de interaccion. El entrenamiento emplea un curriculo de multiples resoluciones (max_image_tokens de 1024, 1536 y 2048) y prompts de escritorio bilingues en ingles y chino, con el modo de razonamiento rapido (reasoning_effort="low").

Es relevante porque eleva de forma sustancial la precision de localizacion de elementos de interfaz en escritorios macOS frente al modelo base (de 40,59 % a 57,65 % en ScreenSpot-Pro macOS) y normaliza al 100 % la validez del formato de llamada a herramientas, que en el base era solo del 15,6 %. El repositorio ocupa 1,7 GB y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA PEFT (r=32, alpha=64) sobre transformer de 52 capas con vision encoder ViT congelado de 50 capas y vision_adapter + vision_projection entrenables |
| Parametros totales | No disponible (el adaptador se distribuye en safetensors, 1,7 GB; el modelo base tiene 30B segun su nombre) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Adaptador en BF16; no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles y chino (prompts de escritorio bilingues EN + ZH) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento
El adaptador se aplica sobre meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal con 52 capas en el LLM y un vision encoder ViT de 50 capas. Durante el fine-tune se entrenaron las 52 capas del LLM junto con vision_adapter y vision_projection, mientras que el ViT de 50 capas permanecio congelado. El adaptador LoRA usa rango 32 y alpha 64 en precision BF16 pura.

El entrenamiento emplea un curriculo multi-resolucion con max_image_tokens en {1024, 1536, 2048} y prompts de escritorio bilingues en ingles y chino bajo reasoning_effort="low". Los datos proceden de subconjuntos curados de escritorio y macOS de OS-Copilot/OS-Atlas-data, showlab/ShowUI-desktop y ServiceNow/GroundCUA, con solapamiento estrictamente nulo con ScreenSpot-v2 y ScreenSpot-Pro. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades
- GUI grounding de alta resolucion: localizacion de elementos de interfaz mediante la herramienta computer y coordenadas normalizadas en [0, 1000).
- Computer Use Agent (CUA): generacion de llamadas a herramientas en el formato nativo del modelo base (etiquetas sueltas de function_calls) para automatizar interacciones de escritorio.
- Flujos de escritorio en macOS y Linux (los datos de entrenamiento se centran en macOS y escritorio).
- Razonamiento rapido configurable: el adaptador se entreno y evaluo con reasoning_effort="low", lo que reduce la longitud media de salida a unos 84 tokens.
- Multilingue EN + ZH en prompts de escritorio.
- Salida estructurada de llamadas a herramientas con validez del 100 % en los benchmarks evaluados.
- Capacidad visual heredada del modelo base a traves del vision encoder ViT de 50 capas.

## Casos de uso
- Automatizacion de tareas repetitivas en macOS: el adaptador recibe capturas de pantalla en alta resolucion (hasta 2048 image tokens) y emite clics y acciones sobre controles concretos, con coordenadas normalizadas en [0, 1000) que se traducen directamente a posiciones de pantalla.
- RPA asistida por LLM en escritorios Linux: los datos de entrenamiento cubren escritorio, lo que permite integrar el adaptador en flujos de automatizacion de interfaz sin depender de selectores DOM o accesibilidad.
- Agentes de soporte remoto: con un formato de llamada valido al 100 %, el adaptador puede encadenar pasos multi-turno (observar pantalla, decidir accion, ejecutar) con menos fallos de parseo que el modelo base.
- Evaluacion de modelos de grounding: el adaptador sirve como referencia reproducible sobre ScreenSpot-Pro macOS y ScreenSpot-v2 desktop para comparar tecnicas de grounding.
- Pipelines bilingues EN/ZH: la especializacion en prompts de escritorio en ambos idiomas permite desplegar agentes en entornos con interfaz en ingles o chino.
- Prototipado en Apple Silicon: al estar disenado para dmlx, permite ejecutar un agente CUA local en un Mac con chip Apple Silicon sin infraestructura GPU dedicada.
- Generacion de datos de entrenamiento para agentes CUA: las trayectorias de clic producidas por el adaptador pueden usarse para ampliar datasets de grounding.

## Benchmarks y rendimiento
Evaluacion held-out con reasoning_effort="low":

| Benchmark | Variante | Precision | Formato valido | L2 medio | Tokens de salida medios |
|---|---|---:|---:|---:|---:|
| screenspot_pro_macos | Base Muse-Glimmer-1.5-30B | 40,59 % | 15,6 % | 0,0424 | 157,7 |
| screenspot_pro_macos (EN / ZH) | Base Muse-Glimmer-1.5-30B | EN 36,47 % / ZH 44,71 % | - | - | - |
| screenspot_pro_macos | CUA-LoRA (este adaptador) | 57,65 % | 100,0 % | 0,0801 | 84,3 |
| screenspot_pro_macos (EN / ZH) | CUA-LoRA (este adaptador) | EN 59,41 % / ZH 55,88 % | - | - | - |
| screenspot_v2_desktop | Base Muse-Glimmer-1.5-30B | 92,22 % | 70,7 % | 0,0278 | 145,7 |
| screenspot_v2_desktop | CUA-LoRA (este adaptador) | 95,81 % | 100,0 % | 0,0241 | 84,0 |

Observacion: el error L2 medio en ScreenSpot-Pro macOS es mayor en el adaptador (0,0801 frente a 0,0424), pero la validez del formato de llamada pasa de 15,6 % a 100 % y la longitud media de salida se reduce casi a la mitad.

## Requisitos de hardware
- VRAM estimada: no disponible; el adaptador pesa 1,7 GB, pero la inferencia requiere cargar el modelo base de 30B.
- GPU recomendadas: no disponibles; el autor indica un runtime especifico para Apple Silicon (dmlx), sin documentar hardware GPU NVIDIA.
- Encaje en GPU de consumo: no disponible; con un modelo base de 30B en BF16 se requiere aproximadamente 60 GB de memoria, por lo que no encaja en GPU de consumo sin cuantizacion.
- Opciones de despliegue: runtime dmlx para Apple Silicon segun el autor; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible, y los frameworks estandar suelen requerir soporte para adaptadores PEFT sobre el modelo base.
- Latencia y throughput: no disponibles; solo se publica la longitud media de salida (84,3 y 84,0 tokens) como indicador indirecto de coste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ScreenSpot-Pro macOS | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| Muse-Glimmer-1.5-30B (base) | 30B | no disponible | 40,59 % | Apache 2.0 (segun este repo) | Disponible en Hugging Face |
| Muse-Glimmer-1.5-30B-CUA-LoRA | 30B + adaptador (r=32) | no disponible | 57,65 % | Apache 2.0 | Disponible en Hugging Face |
| Alternativas tercera parte | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han documentado comparativas frente a otros modelos CUA como ShowUI o similares dentro de la informacion proporcionada.

## Limitaciones y advertencias
- El adaptador debe usarse con el modelo base exacto meta-models/Muse-Glimmer-1.5-30B; no es un modelo autonomo.
- El error L2 medio en ScreenSpot-Pro macOS empeora respecto al base (0,0801 frente a 0,0424): la precision top-1 mejora, pero la dispersion de las coordenadas es mayor.
- El modelo base tiene 30B, por lo que los requisitos de memoria son altos y el despliegue en entornos modestos es dificil.
- La especializacion se limita a escritorio macOS/Linux con prompts EN y ZH; el rendimiento en moviles, web u otros idiomas no esta documentado.
- El repo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validacion externa ni soporte comunitario documentado.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El formato de llamada a herramientas es el nativo del modelo base (etiquetas sueltas de function_calls con la herramienta computer); cualquier cambio de esquema puede romper la integracion.
- La licencia Apache 2.0 se declara en el repositorio, pero no se documenta la licencia del modelo base ni posibles restricciones adicionales de uso comercial.

## Enlaces
- Hugging Face: https://huggingface.co/zouyee/Muse-Glimmer-1.5-30B-CUA-LoRA
- Repositorio de entrenamiento y runtime (dmlx): https://github.com/zouyee/dmlx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B (referenciado en la model card; no verificado en la busqueda)
- Datasets de entrenamiento citados: OS-Copilot/OS-Atlas-data, showlab/ShowUI-desktop, ServiceNow/GroundCUA (referencias en la model card)
- Benchmarks citados: ScreenSpot-v2 y ScreenSpot-Pro (referencias en la model card)

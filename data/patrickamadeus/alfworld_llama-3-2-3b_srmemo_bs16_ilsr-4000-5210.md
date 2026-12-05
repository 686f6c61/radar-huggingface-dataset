# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4000.5210

## Resumen

alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4000.5210 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un punto de control intermedio: los pesos corresponden al paso 4.000 de un calendario de entrenamiento de 5.210 pasos, dentro de una ejecución experimental denominada srralfmemo (rama SRmemo, rama de codigo repro/srreal del repositorio github.com/patrickamadeus/imagined-experience). El modelo esta pensado para entornos ALFWorld, un banco de pruebas de agentes que resuelven tareas de manipulacion de objetos mediante instrucciones en lenguaje natural.

El modelo conserva la arquitectura del Llama-3.2-3B-Instruct original (transformer decoder-only denso, 3.212.749.824 parametros segun los pesos en safetensors) y se distribuye unicamente con los pesos, sin estado del optimizador. La model card indica que el directorio resume/ contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, aunque esa informacion no se detalla en la ficha publica.

Su relevancia es acotada: es un artefacto de investigacion con cero descargas y cero likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados, y con la licencia llama3.2 heredada del modelo base. Resulta util como referencia reproducible para experimentos de ajuste fino orientados a agentes, no como modelo de produccion generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (derivada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Llama-3.2-3B-Instruct soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 12,9 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 4.000 de 5.210 |
| Region | us |

## Arquitectura y entrenamiento

El checkpoint parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso de aproximadamente 3.200 millones de parametros con atencion causal estandar y normalizacion RMSNorm. El ajuste fino se realizo sobre el esquema de entrenamiento identificado como SRmemo (bs16, es decir, batch size de 16), dentro de la ejecucion srralfmemo y la rama de codigo repro/srreal del repositorio imagined-experience. El nombre del checkpoint incluye la referencia ILSR, asociada al paradigma de aprendizaje por refuerzo con recompensas intermedias (intermediate-level step rewards) empleado en experimentos de agentes sobre ALFWorld.

No se especifican en la informacion disponible el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron etapas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La model card unicamente confirma que se conservan los pesos finales del paso 4.000 y que el estado del optimizador permanece en la maquina de entrenamiento; el directorio resume/ del repositorio alberga la configuracion exacta, los hashes del dataset y el commit de git, pero esos ficheros no se reproducen en la ficha.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados de Llama-3.2-3B-Instruct.
- Razonamiento multi-paso orientado a la resolucion de tareas de agente en entornos tipo ALFWorld (manipulacion de objetos, navegacion entre habitaciones, cumplimiento de objetivos encadenados).
- Soporte de conversacion multi-turno con rol de asistente, gracias al ajuste instructivo del modelo base.
- Capacidad potencial de tool calling y function calling heredada del modelo base, aunque no se documenta un formato especifico en este checkpoint.
- Capacidades multilingues no verificadas: los idiomas soportados figuran como no disponibles.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Investigacion en agentes de entorno simulado: el checkpoint sirve como referencia reproducible para comparar curvas de aprendizaje en ALFWorld en el paso 4.000 frente a otros brazos del mismo experimento.
- Reproducibilidad de experimentos de RL: al conservar el directorio resume/ con configuracion, hashes de dataset y commit, permite reconstruir la ejecucion srralfmemo en la rama repro/srreal.
- Evaluacion de politicas de recompensa intermedia: util para medir el efecto de senales de recompensa por pasos (ILSR) en tareas de manipulacion de objetos.
- Generacion de trayectorias sinteticas para entrenamiento de agentes: el modelo puede producir secuencias de acciones en formato textual que luego se filtran y reutilizan en pipelines de datos.
- Prototipado de asistentes de instrucciones cortas: con 3.200 millones de parametros, cabe en GPUs de gama alta de consumo para pruebas de seguimiento de instrucciones en dominios acotados.
- Analisis de degradacion por sobreajuste: al ser un checkpoint intermedio de un calendario de 5.210 pasos, permite estudiar el equilibrio entre rendimiento en tarea y degradacion de capacidades generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,4 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 8-10 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 3,5-4 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 2-2,5 GB para pesos.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia comoda en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 6 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para conversiones a GGUF; el repositorio solo publica safetensors, por lo que la cuantizacion requeriria conversion previa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4000.5210 | 3.212.749.824 | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 tokens | llama3.2 | Hugging Face, ampliamente utilizado | Modelo base instructivo, sin ajuste de agente |
| Qwen2.5-3B-Instruct | aproximadamente 3.090 millones | 32.768 tokens (hasta 131.072 con RoPE) | Apache 2.0 | Hugging Face | Alternativa abierta con licencia permisiva |
| Phi-3.5-mini-instruct | aproximadamente 3.820 millones | 128.000 tokens | MIT | Hugging Face | Alternativa con licencia MIT y contexto largo |

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.000 de 5.210), no un modelo final; su rendimiento puede ser inferior al de un ajuste completo.
- El ajuste esta orientado a ALFWorld y puede degradar capacidades generales del modelo base fuera de ese dominio.
- No se documentan sesgos conocidos, pero al derivar de Llama-3.2-3B-Instruct hereda los sesgos del corpus original de Meta.
- Riesgo de alucinacion en tareas abiertas: el ajuste especifico de agente no elimina la tendencia a inventar acciones o estados del entorno.
- Idiomas soportados no disponibles; no se garantiza un comportamiento multilingue equivalente al del modelo base.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la licencia de Meta antes de cualquier despliegue en produccion.
- El repositorio no incluye estado del optimizador ni pipeline declarado, lo que limita la reanudacion del entrenamiento desde este artefacto.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion comunitaria del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.4000.5210
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de codigo del experimento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- ALFWorld (entorno de referencia): no disponible en la informacion proporcionada
- Paper o blog del autor: no disponible en la informacion proporcionada

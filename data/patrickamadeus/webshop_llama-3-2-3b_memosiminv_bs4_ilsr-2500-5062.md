# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2500.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2500.5062 es un checkpoint de ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de un punto intermedio de un entrenamiento mas largo: concretamente los pesos correspondientes al paso 2.500 de una programacion de 5.062 pasos. El nombre del repositorio sugiere un entrenamiento orientado a la tarea WebShop (entornos de compra simulados para agentes) con un brazo experimental denominado MemoSimInv y un tamano de batch de 4.

El modelo conserva la arquitectura y el tamano del Llama-3.2-3B-Instruct original (3.212.749.824 parametros segun los safetensors), por lo que hereda sus capacidades de generacion de texto, razonamiento e instruccion, pero con pesos modificados por el proceso de ajuste fino. La relevancia de esta publicacion es acotada: se trata de un artefacto de investigacion reproducible (el autor indica que `resume/` contiene la configuracion exacta, los hashes del dataset y el commit de git), no de un modelo listo para produccion.

No se dispone de informacion sobre evaluaciones, idiomas, cuantizaciones ni detalles del dataset utilizado mas alla de la referencia al repositorio github.com/patrickamadeus/imagined-experience y a la rama repro/srreal. Cualquier uso en produccion deberia partir del modelo base original salvo que se busque reproducir experimentalmente este ajuste concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base; no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la del Llama-3.2-3B-Instruct de Meta: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU. Este repositorio no redefine la arquitectura; unicamente sustituye los pesos mediante ajuste fino supervisado o por refuerzo (no se especifica el algoritmo exacto en la model card).

El entrenamiento se describe como un ajuste fino de 5.062 pasos sobre el modelo base, con tamano de batch 4 (bs4) y un brazo experimental denominado MemoSimInv dentro de la ejecucion NR_RUN=srrwsmemoqinv, en la rama repro/srreal del repositorio imagined-experience. El checkpoint publicado corresponde al paso 2.500, es decir, aproximadamente la mitad del entrenamiento. El autor conserva el estado del optimizador en su maquina de entrenamiento y publica en `resume/` la configuracion exacta, los hashes del dataset y el commit de git, lo que facilita la reproducibilidad. No se detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto e instrucciones: heredadas del Llama-3.2-3B-Instruct, aunque potencialmente alteradas por el ajuste fino.
- Razonamiento de multiples pasos: el nombre del experimento (WebShop, MemoSimInv) apunta a entrenamiento para tareas de agente en entornos simulados de compra.
- Seguimiento de instrucciones: capacidad base del modelo instruct, no verificada tras el ajuste.
- Soporte de tool calling / function calling: no confirmado en este checkpoint.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo base es solo texto.

## Casos de uso

- Reproduccion de experimentos de investigacion: cargar el checkpoint en el paso 2.500 para comparar curvas de aprendizaje con el paso final del mismo entrenamiento, usando la configuracion de `resume/`.
- Estudio de agentes en entornos WebShop: evaluar como un Llama-3.2-3B ajustado se comporta en tareas de compra simulada y comparar con el modelo base sin ajustar.
- Analisis de olvido catastrofico: medir la degradacion de capacidades generales (instrucciones, matematicas, codigo) en un checkpoint intermedio frente al modelo original.
- Ablacion de hiperparametros: el autor expone el brazo MemoSimInv y el tamano de batch, lo que permite replicar variantes y comparar resultados.
- Docencia y formacion: ejemplo realista de un fine-tune parcial con artefactos de reproducibilidad (hashes, commit, configuracion) para ensenar buenas practicas de MLOps.
- Punto de partida para ajustes posteriores: si el comportamiento en el paso 2.500 resulta prometedor en tareas de agente, puede servir como inicializacion para un entrenamiento adicional, siempre respetando la licencia Llama 3.2.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 8-10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: en torno a 3,5-4 GB; en 4 bits, alrededor de 2-2,5 GB (aunque no se publican cuantizaciones oficiales de este checkpoint).
- GPU recomendadas: A100 o H100 para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16.
- GPU de consumo: cabe en GPUs consumer con 8 GB o mas en fp16 (por ejemplo RTX 3070/4060 Ti) y en GPUs con 4-6 GB si se cuantiza.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama, siempre que se conviertan los pesos safetensors a GGUF para las dos ultimas.
- Latencia y throughput: no disponibles; dependen del hardware y del backend.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2500.5062 | 3,21 B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (segun model card de Meta) | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09 B | 32 K (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | Hugging Face |

La comparativa se limita a tamano y licencia: no hay datos de rendimiento publicados para este checkpoint que permitan contrastarlo con las alternativas.

## Limitaciones y advertencias

- Checkpoint intermedio: solo contiene los pesos del paso 2.500 de 5.062, por lo que no representa el resultado final del entrenamiento del autor.
- Sin evaluacion publicada: no hay benchmarks, por lo que se desconoce si el ajuste mejora o degrada las capacidades del modelo base.
- Riesgo de olvido catastrofico: un fine-tune de 2.500 pasos sobre un modelo de 3B puede deteriorar el seguimiento de instrucciones generales.
- Idiomas y contexto no documentados: no se confirma el soporte multilingue ni la ventana de contexto efectiva tras el ajuste.
- Sesgos y alucinaciones: heredados del modelo base Llama-3.2 y no mitigados de forma explicita en este checkpoint.
- Licencia Llama 3.2: restringe usos comerciales y exige el cumplimiento de la politica de uso aceptable de Meta; no es una licencia de codigo abierto permisiva.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Artefacto de investigacion: no se recomienda su uso en produccion sin una evaluacion previa frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.2500.5062
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Paper de WebShop (referencia del entorno): https://arxiv.org/abs/2207.01206
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

# XinchengTan/nsdl-8b-qwen3vl-sft-locus

## Resumen

NSDL 8B (SFT) es un checkpoint de ajuste supervisado (SFT) derivado de Qwen3-VL-8B-Instruct, publicado por XinchengTan como parte del trabajo "NSDL: Neuro-Symbolic Division of Labor for Multi-Robot Task Planning" (arXiv:2611.16671). El modelo se ha entrenado sobre el split de entrenamiento del dataset LOCUS para abordar la planificacion de tareas en entornos multi-robot, un problema en el que un planificador debe descomponer objetivos de alto nivel en subtareas asignables a distintos robots con capacidades heterogeneas. Se trata, por tanto, de un modelo especializado y no de un modelo de proposito general.

Arquitectura y tamano: al heredar de Qwen3-VL-8B-Instruct, mantiene la arquitectura multimodal vision-lenguaje de Qwen3-VL con 8.767.123.696 parametros totales almacenados en bfloat16 (17,5 GB de repositorio en cuatro shards safetensors). El modelo acepta entrada image-text-to-text y esta pensado para ejecutarse con la libreria transformers y con el codigo de evaluacion del repositorio del autor.

Su relevancia es acotada pero clara: sirve como referencia reproducible para investigacion en planificacion neuro-simbolica multi-robot y como punto de partida para quien quiera reproducir los resultados de la fila "Table II: NSDL 8B, Qwen3-VL (SFT)" del paper. No es un modelo para uso general en produccion, sino un artefacto de investigacion con un pipeline de evaluacion muy especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen3-VL) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal que procesa imagenes y texto de forma conjunta y que en este checkpoint se ha sometido a un ajuste supervisado (SFT) sobre el split de entrenamiento del dataset LOCUS. La entrada visual se limita a un maximo de 524288 pixeles durante el entrenamiento, segun la model card. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO adicionales.

La innovacion tecnica del trabajo no reside en la arquitectura del modelo, que es la de Qwen3-VL sin modificaciones estructurales conocidas, sino en el marco neuro-simbolico NSDL (Neuro-Symbolic Division of Labor) que combina el planificador neuronal con un componente simbolico para repartir tareas entre robots. El checkpoint se publica como pieza reproducible de ese pipeline: la model card indica explicitamente que debe cargarse y ejecutarse con el codigo del repositorio del autor (`nsdl/` y `scripts/eval_lnsdl_agentic_viki_l2.py`), con los flags de evaluacion descritos en el README de dicho repositorio. Los pesos se almacenan en bfloat16, el mismo dtype que usa el loader de evaluacion.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de entradas image-text-to-text.
- Planificacion de tareas multi-robot: descomposicion de objetivos en subtareas asignables a robots con capacidades distintas, segun el marco NSDL.
- Procesamiento de imagenes (entrada visual) junto con instrucciones en lenguaje natural, con el limite de 524288 pixeles usado en entrenamiento.
- Conversacion multi-turno (tag `conversational` en el repositorio).
- Integracion con el pipeline de evaluacion agentico del repositorio NSDL (`eval_lnsdl_agentic_viki_l2.py`).
- Capacidades de tool calling, function calling, agentes genericos, codigo, matematicas o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Reproduccion de resultados de investigacion: cargar el checkpoint con el codigo del repositorio NSDL y ejecutar el script de evaluacion para replicar la fila "Table II: NSDL 8B, Qwen3-VL (SFT)" del paper, comparando con las variantes neuro-simbolicas.
- Planificacion de tareas en flotas de robots heterogeneos: dado un objetivo de alto nivel y el estado del entorno (incluida informacion visual), el modelo propone una division del trabajo entre robots con capacidades distintas, que un componente simbolico valida y ejecuta.
- Linea base para ablaciones: usar este checkpoint SFT como referencia frente a variantes con componente simbolico o con otras estrategias de reparto, para medir la contribucion de cada pieza del marco NSDL.
- Investigacion en planificacion neuro-simbolica: emplear el modelo como planificador neuronal dentro de arquitecturas que combinan LLM/VLM con validadores simbolicos, sustituyendo o ampliando el componente de reparto de tareas.
- Evaluacion de robustez multimodal en entornos simulados: alimentar el modelo con observaciones visuales del entorno (limitadas a 524288 pixeles) y medir la calidad de los planes generados ante variaciones de escena.
- Prototipado academico de asistentes de planificacion: en un laboratorio, integrar el checkpoint en un bucle de simulacion multi-robot para generar y depurar planes antes de trasladarlos a hardware real.
- Estudio de ajuste fino sobre Qwen3-VL: partir de este checkpoint como ejemplo de SFT sobre un dominio concreto (LOCUS) para comparar estrategias de adaptacion de VLMs a tareas de planificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Table II del paper arXiv:2611.16671 para los resultados, pero no incluye cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para ejecucion comoda en precision nativa.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs con 16 GB requeririan cuantizacion, no documentada oficialmente para este checkpoint.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16 con margen ajustado; en GPUs de 16 GB solo mediante cuantizacion, que no se distribuye en el repositorio.
- Opciones de despliegue: transformers es la libreria indicada en la model card; el autor recomienda el codigo del repositorio NSDL para evaluacion. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI, y al no haber pesos GGUF publicados, llama.cpp/Ollama requeririan conversion propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrada | Licencia | Enfoque |
|---|---|---|---|---|---|
| NSDL 8B (SFT) | 8,77 B | no disponible | image-text-to-text | Apache-2.0 | Planificacion multi-robot (SFT sobre LOCUS) |
| Qwen3-VL-8B-Instruct | ~8 B (clase) | no disponible | image-text-to-text | Apache-2.0 | VLM de proposito general |
| Qwen3-VL-8B (base) | ~8 B (clase) | no disponible | image-text-to-text | Apache-2.0 | VLM base, sin ajuste instruct |

La comparacion relevante es con el modelo base Qwen3-VL-8B-Instruct: NSDL 8B (SFT) anade un ajuste supervisado sobre LOCUS orientado a planificacion multi-robot y pierde, en principio, parte de la generalidad del instruct original. Frente al base sin ajuste, el checkpoint NSDL incorpora el formato de tareas y el pipeline de evaluacion del paper. No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: la model card exige ejecutarlo con el codigo del repositorio del autor y los flags de evaluacion concretos; no se garantiza su funcionamiento fuera de ese pipeline.
- Dominio estrecho: entrenado sobre el split de entrenamiento de LOCUS para planificacion multi-robot; su rendimiento en tareas generales de VLM no esta documentado y probablemente sea inferior al del Qwen3-VL-8B-Instruct original.
- Entrada visual limitada a 524288 pixeles durante el entrenamiento; imagenes de mayor resolucion pueden degradar el comportamiento.
- Riesgo de alucinacion en la generacion de planes: los planes deben validarse con el componente simbolico del marco NSDL antes de ejecutarse en robots reales.
- Sesgos: no documentados en la informacion disponible.
- Idiomas: no disponibles; al heredar de Qwen3-VL se espera multilingue, pero no hay confirmacion en la model card.
- Licencia Apache-2.0 permite uso comercial, pero el modelo se distribuye sin garantias y con 55 descargas y 0 likes en el momento de la consulta, lo que refleja una validacion externa practicamente nula.
- No se publican pesos cuantizados (GGUF, AWQ, GPTQ) ni resultados de benchmarks en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/XinchengTan/nsdl-8b-qwen3vl-sft-locus
- Paper: https://arxiv.org/abs/2611.16671
- Codigo: https://github.com/Xincheng-Tan/NSDL
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct

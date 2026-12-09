# XinchengTan/nsdl-8b-qwen3vl-sft-viki

## Resumen

NSDL 8B (SFT) es un ajuste fino supervisado del modelo multimodal Qwen3-VL-8B-Instruct, desarrollado por Xincheng Tan, Ke Wang, Yining Di y Minfeng Zhu en el contexto del articulo "NSDL: Neuro-Symbolic Division of Labor for Multi-Robot Task Planning" (arXiv:2611.16671). El modelo esta especializado en planificacion de tareas para equipos multi-robot, combinando percepcion visual con generacion de planes de accion estructurados dentro de una arquitectura neuro-simbolica que divide el trabajo entre el modelo y un componente simbolico.

El checkpoint corresponde a la fila "Table I: NSDL 8B, Qwen3-VL (SFT)" del articulo y se distribuye en bfloat16, el mismo dtype que usa el cargador de evaluacion del repositorio oficial. Con 8.767.123.696 parametros y un repositorio de 17,5 GB repartido en cuatro ficheros safetensors, hereda del modelo base la torre de vision y el tokenizador de Qwen3-VL, junto con las capacidades conversacionales y de razonamiento multimodal.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de investigacion reproducible que solo tiene sentido junto al codigo de NSDL y el script de evaluacion `scripts/eval_lnsdl_agentic_viki_l2.py`. Para desarrolladores interesados en planificacion multi-robot con LLM/VLM, ofrece un punto de partida con licencia Apache-2.0 y pesos abiertos, aunque con escasa documentacion independiente y sin datos publicos de benchmarks fuera del propio articulo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL), vision-lenguaje |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen3-VL-8B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-8B-Instruct, un transformer multimodal con torre de vision y modelo de lenguaje acoplados, capaz de procesar imagenes y video junto con texto. Sobre esa base se aplica un ajuste fino supervisado (SFT) orientado a la tarea de planificacion multi-robot dentro del marco NSDL (Neuro-Symbolic Division of Labor), que combina el razonamiento del VLM con un planificador simbolico. El repositorio incluye `preprocessor_config.json` y `video_preprocessor_config.json`, lo que confirma el soporte de entrada de imagen y video heredado del modelo base.

No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion exacta del dataset de SFT ni si se aplicaron etapas de RLHF o DPO adicionales. El checkpoint se distribuye en bfloat16 y esta pensado para cargarse con el codigo del repositorio oficial (carpeta `nsdl/` y el script `scripts/eval_lnsdl_agentic_viki_l2.py`), que define las flags de evaluacion. La innovacion principal no reside en la arquitectura del modelo en si, sino en el esquema neuro-simbolico de division del trabajo que el SFT trata de alinear.

## Capacidades

- Generacion de texto y razonamiento multimodal a partir de imagenes y video, heredado de Qwen3-VL-8B-Instruct.
- Planificacion de tareas multi-robot: generacion de planes de accion estructurados para equipos de robots.
- Comprension de instrucciones en lenguaje natural combinadas con observaciones visuales del entorno.
- Conversacion multi-turno (tag `conversational` en el repositorio).
- Integracion con el planificador simbolico de NSDL para la resolucion de subtareas.
- Soporte de tool calling / function calling: no confirmado de forma explicita en la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking explicito: no confirmado en la informacion disponible.

## Casos de uso

- Planificacion de misiones multi-robot en simulacion: el modelo recibe observaciones visuales del entorno y genera planes de tareas que el planificador simbolico de NSDL valida y ejecuta, adecuado por su entrenamiento especifico en esta tarea.
- Reproduccion de experimentos academicos: cargar el checkpoint con `scripts/eval_lnsdl_agentic_viki_l2.py` para replicar la fila "Table I" del articulo y comparar con otras variantes del estudio.
- Investigacion en esquemas neuro-simbolicos: usar el modelo como componente de percepcion y propuesta de planes dentro de pipelines que combinen LLM con solvers simbolicos.
- Prototipado de asistentes para operadores de flotas roboticas: el modelo puede interpretar imagenes del estado de la flota y proponer secuencias de acciones en lenguaje natural.
- Evaluacion de VLM en tareas de razonamiento espacial y asignacion de recursos, aprovechando la torre de vision del modelo base.
- Base para ajustes finos adicionales en dominios roboticos concretos, partiendo de un checkpoint ya alineado con planificacion multi-robot y con licencia Apache-2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El articulo arXiv:2611.16671 contiene la tabla "Table I" con la fila correspondiente a este checkpoint, pero los valores numericos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 17,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para secuencias cortas y 40-80 GB para contextos largos o procesamiento de video.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 24 GB o RTX 5090 podrian funcionar en bfloat16 con secuencias moderadas.
- Cuantizacion: no se publican versiones GGUF ni cuantizadas en el repositorio; seria necesario generarlas a partir de los safetensors para reducir requisitos.
- Despliegue: transformers como via principal; vLLM o TGI podrian servir el modelo si soportan la arquitectura Qwen3-VL, aunque no esta confirmado en la informacion disponible. llama.cpp/Ollama requeririan conversion previa a GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NSDL 8B (SFT) | 8,77 B | no disponible | Planificacion multi-robot | Apache-2.0 | Hugging Face (30 descargas) |
| Qwen3-VL-8B-Instruct | ~8 B | no disponible | VLM generalista | Apache-2.0 | Hugging Face (modelo base) |
| Otros VLM de ~8 B (p. ej. familia Llama Vision, Gemma) | ~8-11 B | no disponible | VLM generalista | variable | Hugging Face |

La comparacion directa con el modelo base es la mas relevante: NSDL 8B parte de Qwen3-VL-8B-Instruct y anade especializacion en planificacion multi-robot a costa de perder generalidad fuera de ese dominio. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: solo tiene sentido cargado con el codigo de NSDL; fuera de ese pipeline su comportamiento no esta documentado.
- Documentacion minima: la model card no describe el dataset de SFT, los hiperparametros ni los idiomas soportados.
- Riesgo de alucinacion en planes de accion: como todo LLM/VLM, puede generar secuencias plausibles pero invalidas; el componente simbolico de NSDL existe precisamente para mitigarlo.
- Sesgos: no documentados en la informacion disponible; hereda los del modelo base Qwen3-VL-8B-Instruct.
- Contexto e idiomas: no confirmados; se asume la ventana del modelo base, pero no se verifica en la informacion proporcionada.
- Uso comercial: la licencia Apache-2.0 lo permite, pero la idoneidad para produccion fuera del dominio robotico no esta validada.
- Escasa traccion: 30 descargas y 0 likes en el momento de la consulta, lo que limita la evidencia externa sobre su robustez.
- Requisitos de hardware elevados en bfloat16 sin versiones cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XinchengTan/nsdl-8b-qwen3vl-sft-viki
- Articulo: https://arxiv.org/abs/2611.16671
- Repositorio de codigo: https://github.com/Xincheng-Tan/NSDL
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct

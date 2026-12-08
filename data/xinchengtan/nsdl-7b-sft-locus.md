# XinchengTan/nsdl-7b-sft-locus

## Resumen

NSDL 7B (SFT) es un checkpoint de investigacion publicado por Xincheng Tan, Ke Wang, Yining Di y Minfeng Zhu, asociado al articulo "NSDL: Neuro-Symbolic Division of Labor for Multi-Robot Task Planning" (arXiv:2611.16671). Se trata de un ajuste fino supervisado (SFT) del modelo vision-lenguaje Qwen2.5-VL-7B-Instruct, orientado a la planificacion de tareas en entornos multi-robot, concretamente a la fila principal del conjunto de datos LOCUS.

El modelo parte de la arquitectura transformer multimodal de Qwen2.5-VL-7B-Instruct y conserva su tokenizador, su plantilla de chat y su configuracion de generacion. El ajuste se realizo sobre el split de entrenamiento de LOCUS con la entrada visual limitada a 524.288 pixeles, y los pesos se almacenan en bfloat16, que es el tipo de dato que emplea el cargador de evaluacion del repositorio oficial.

Su relevancia es acotada pero clara: no es un modelo de proposito general, sino un artefacto reproducible para evaluar la propuesta neuro-simbolica de division del trabajo entre robots del articulo. Con 40 descargas y 0 likes en el momento de la consulta, es un checkpoint de investigacion con una comunidad practicamente inexistente fuera del equipo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-lenguaje (Qwen2.5-VL) |
| Parametros totales | 8.292.166.656 (8,29 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No se publican cuantizaciones oficiales; los pesos se distribuyen en bfloat16 (cuantizacion posible via herramientas externas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-VL-7B-Instruct: un transformer denso de aproximadamente 8,29 mil millones de parametros con un codificador visual integrado y capacidad de procesar entradas de imagen y texto de forma conjunta. No se trata de un modelo de mezcla de expertos ni de una arquitectura hibrida SSM; la model card no documenta modificaciones estructurales sobre el modelo base.

El entrenamiento consistio en un ajuste fino supervisado (SFT) sobre el split de entrenamiento del conjunto LOCUS, con la entrada del VLM limitada a 524.288 pixeles. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo etapas adicionales de RLHF o DPO. Tampoco se documentan innovaciones tecnicas propias mas alla de la propuesta neuro-simbolica descrita en el articulo, que combina el modelo con un componente simbolico de planificacion y evaluacion (el repositorio incluye scripts como `scripts/eval_lnsdl_agentic_viki_l2.py`).

## Capacidades

- Generacion de texto e imagen-a-texto (pipeline `image-text-to-text`), heredada de Qwen2.5-VL-7B-Instruct.
- Planificacion de tareas multi-robot, el dominio para el que fue ajustado.
- Razonamiento agentico de multiples pasos, segun el script de evaluacion `eval_lnsdl_agentic_viki_l2.py` del repositorio.
- Soporte de tool calling / function calling: no documentado explicitamente en la informacion disponible, aunque el modelo base Qwen2.5-VL-7B-Instruct lo soporta.
- Capacidades multilingues: no documentadas en la model card; se heredan las del modelo base, sin confirmacion oficial.
- Capacidad de vision con entrada limitada a 524.288 pixeles durante el entrenamiento.
- No se documentan modos especiales como thinking mode, audio o decodificacion especulativa.

## Casos de uso

- Investigacion en planificacion multi-robot: el modelo sirve como componente de percepcion y propuesta de planes dentro de la arquitectura NSDL descrita en el articulo, combinado con el modulo simbolico del repositorio oficial.
- Reproduccion de resultados del articulo: permite regenerar las tablas II y III y la figura 3 del paper ejecutando el script de evaluacion incluido en el repositorio, con las mismas flags documentadas.
- Benchmarking de planificacion de tareas: util como linea base SFT frente a variantes neuro-simbolicas o a otros modelos vision-lenguaje en el conjunto LOCUS.
- Prototipado de interfaz vision-lenguaje para robots: dado que acepta imagen y texto, puede emplearse para interpretar escenas capturadas por camaras y traducirlas a instrucciones de tarea, siempre dentro del dominio de entrenamiento.
- Analisis de division del trabajo: permite estudiar como reparte tareas entre agentes cuando se le presentan multiples robots y un objetivo comun, en un entorno controlado de laboratorio.
- Docencia y experimentacion academica: al ser Apache-2.0 y de tamano medio (8,29 mil millones de parametros), es viable para ejercicios de ajuste fino y evaluacion en cursos de robótica o IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a las tablas II y III y a la figura 3 del articulo arXiv:2611.16671, pero no reproduce las cifras en la ficha de Hugging Face.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16-17 GB solo para pesos, mas memoria para activaciones y cache KV; se recomienda un minimo de 24 GB para uso comodo.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16 con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bfloat16; en GPUs de 16 GB requeriria cuantizacion a 8 bits o inferior mediante herramientas externas, no publicadas por el autor.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible` en Hugging Face); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI mas alla del tag mencionado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NSDL 7B (SFT) | 8,29 mil millones | No disponible | Planificacion multi-robot (SFT sobre LOCUS) | Apache-2.0 | Hugging Face, 40 descargas |
| Qwen2.5-VL-7B-Instruct | ~8,3 mil millones | No disponible en esta ficha | Vision-lenguaje de proposito general | Apache-2.0 | Ampliamente disponible |
| Modelos de planificacion multi-robot comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparacion mas directa es con el modelo base Qwen2.5-VL-7B-Instruct, del que NSDL 7B (SFT) es un ajuste fino especializado. No se dispone de datos de rendimiento comparativo entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: no esta pensado como producto; su uso en produccion requiere validacion propia.
- Dominio estrecho: ajustado sobre LOCUS para planificacion multi-robot; su rendimiento fuera de ese dominio no esta documentado y probablemente degrade.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion.
- Sesgos conocidos: no documentados; se heredan los del modelo base Qwen2.5-VL-7B-Instruct, no evaluados en esta ficha.
- Idiomas: no se especifican en la model card; no se garantiza un comportamiento multilingue equivalente al del modelo base.
- Contexto: la longitud de contexto no se documenta; la entrada visual esta limitada a 524.288 pixeles, lo que restringe la resolucion efectiva de imagenes.
- Dependencia del codigo del autor: la evaluacion correcta requiere el repositorio https://github.com/Xincheng-Tan/NSDL y sus flags especificas.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Fecha de publicacion adelantada (noviembre de 2026) y referencia arXiv:2611.16671: conviene verificar la vigencia del articulo y del repositorio antes de basar trabajo en ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XinchengTan/nsdl-7b-sft-locus
- Articulo: https://arxiv.org/abs/2611.16671
- Codigo: https://github.com/Xincheng-Tan/NSDL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct

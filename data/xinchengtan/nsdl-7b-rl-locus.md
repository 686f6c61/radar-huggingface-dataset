# XinchengTan/nsdl-7b-rl-locus

## Resumen

NSDL 7B (LOCUS) es un checkpoint de investigacion publicado por Xincheng Tan, Ke Wang, Yining Di y Minfeng Zhu como parte del articulo "NSDL: Neuro-Symbolic Division of Labor for Multi-Robot Task Planning" (arXiv:2611.16671). Se trata de un ajuste fino del modelo multimodal Qwen2.5-VL-7B-Instruct orientado a la planificacion de tareas en entornos multi-robot, es decir, a descomponer objetivos de alto nivel en secuencias de acciones ejecutables por un equipo de robots heterogeneos.

El modelo combina un ajuste supervisado (SFT) con un posterior entrenamiento por refuerzo (RL); el checkpoint publicado corresponde al paso 30 de la fase de RL, inicializado desde el checkpoint SFT de LOCUS. Mantiene la arquitectura transformer multimodal del modelo base, con capacidad de procesar imagen y texto y generar respuestas conversacionales, pero especializada en razonamiento de planificacion simbolica-neural.

Su relevancia es acotada: es un artefacto de investigacion con 35 descargas y sin senales de adopcion, pensado para reproducir la fila "NSDL 7B (SFT + RL)" de la Tabla II y la Figura 3 del articulo. No es un modelo de proposito general ni esta documentado como producto listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (hereda Qwen2.5-VL; vision + lenguaje) |
| Parametros totales | 8.292.166.656 (~8,29 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos publicados en bfloat16; no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (la del modelo base Qwen2.5-VL-7B-Instruct) |
| Formato de pesos | safetensors (4 shards, bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que acepta entradas de imagen y texto y produce salida de texto. Sobre esa base se aplica un pipeline en dos etapas: primero un ajuste supervisado (SFT) sobre el conjunto LOCUS, y despues un entrenamiento por refuerzo que produce el checkpoint publicado (paso 30). La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni los hiperparametros de RL.

La innovacion declarada no esta en la arquitectura del modelo sino en el marco NSDL (Neuro-Symbolic Division of Labor), que combina razonamiento neuronal con componentes simbolicos para repartir tareas entre multiples robots. El checkpoint esta pensado para ejecutarse con el codigo del repositorio del autor (`nsdl/` y `scripts/eval_lnsdl_agentic_viki_l2.py`), y los pesos se almacenan en bfloat16, el mismo dtype que usa el cargador de evaluacion.

## Capacidades

- Generacion de texto conversacional multimodal (entrada imagen + texto).
- Planificacion de tareas multi-robot: descomposicion de objetivos en subtareas y asignacion entre robots.
- Razonamiento neuro-simbolico segun el marco NSDL del articulo.
- Procesamiento de observaciones visuales del entorno (hereda la torre de vision de Qwen2.5-VL).
- Soporte de tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: orientado implicitamente a planificacion agentica, aunque sin documentacion especifica de API.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio especial: no documentado (solo vision heredada del base).

## Casos de uso

- Reproduccion de resultados de investigacion: cargar el checkpoint con el codigo del repositorio NSDL y ejecutar el script de evaluacion para replicar la Tabla II y la Figura 3 del articulo.
- Planificacion de flotas de robots en laboratorio: usar el modelo para generar planes de tareas a partir de descripciones e imagenes del entorno, asignando subtareas a robots con capacidades distintas.
- Investigacion en neuro-simbolico: emplear el modelo como componente neuronal dentro de un pipeline que combine un planificador simbolico con el modelo de lenguaje para validar o refinar planes.
- Benchmarking de planificacion multi-robot: comparar el rendimiento del checkpoint frente a otros modelos de la misma categoria en tareas de division del trabajo.
- Prototipado academico de agentes embodied: integrar el modelo en simuladores de robots para experimentar con percepcion visual y generacion de planes.
- Estudio de tecnicas de RL sobre modelos multimodales: analizar el efecto del paso 30 de RL frente al checkpoint SFT de LOCUS en tareas de planificacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Tabla II y la Figura 3 del articulo arXiv:2611.16671 para los resultados del checkpoint, pero no reproduce las cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 16,6 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda una GPU con 24 GB o mas.
- GPU recomendadas: A100 (40/80 GB), H100, L40S; en consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 con margen limitado.
- Cabe en GPU consumer de gama alta (RTX 4090, RTX 3090 de 24 GB) en bf16; en GPUs de 16 GB requeriria cuantizacion, que no esta documentada por el autor.
- Opciones de despliegue: transformers (libreria declarada); el modelo esta etiquetado como compatible con text-generation-inference y endpoints. No se documentan recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NSDL 7B (LOCUS) | ~8,29 B | No disponible | Planificacion multi-robot (neuro-simbolico) | Apache-2.0 | Hugging Face (35 descargas) |
| Qwen2.5-VL-7B-Instruct | ~8,29 B | No disponible en esta ficha | Vision-lenguaje generalista | Apache-2.0 | Hugging Face (ampliamente adoptado) |
| Checkpoint SFT de LOCUS (NSDL 7B SFT) | ~8,29 B | No disponible | Planificacion multi-robot (fase SFT) | Apache-2.0 | Referenciado en el repo del autor |

La comparacion con otros modelos de planificacion multi-robot no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: sin senales de adopcion (35 descargas, 0 likes) ni validacion externa.
- Requiere el codigo y los flags de evaluacion del repositorio del autor; no se documenta un uso autonomo con transformers estandar.
- No se documentan sesgos conocidos, riesgo de alucinacion especifico ni limitaciones de contexto o idioma.
- La licencia Apache-2.0 permite uso comercial, pero el modelo esta entrenado para un dominio muy especifico (planificacion multi-robot) y no se ha validado fuera de el.
- Pesos en bfloat16 sin cuantizaciones oficiales: el despliegue en hardware limitado requiere conversion manual no soportada por el autor.
- No hay garantias de calidad fuera del pipeline NSDL; el checkpoint corresponde a un paso intermedio (paso 30) de RL, no necesariamente al mejor punto de la curva.

## Enlaces

- Hugging Face: https://huggingface.co/XinchengTan/nsdl-7b-rl-locus
- Articulo: https://arxiv.org/abs/2611.16671
- Repositorio de codigo: https://github.com/Xincheng-Tan/NSDL
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct

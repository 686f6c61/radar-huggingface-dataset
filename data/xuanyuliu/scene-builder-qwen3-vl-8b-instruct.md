# XuanyuLiu/Scene-Builder-Qwen3-VL-8B-Instruct

## Resumen

Scene-Builder-Qwen3-VL-8B-Instruct es un ajuste fino supervisado (SFT) del modelo vision-language Qwen3-VL-8B-Instruct, desarrollado por el OmniAI Group del ZJU ACES Lab y publicado por el usuario XuanyuLiu. Forma parte del proyecto Scene-Designer, cuyo objetivo es dotar a un modelo de "inteligencia de diseno": la capacidad de construir escenas 3D fisicamente validas y funcionalmente correctas, y de evaluar criticamente su calidad. El checkpoint liberado corresponde a la etapa SFT, antes del entrenamiento posterior con Scene-GRPO.

El modelo parte de la arquitectura Qwen3VLForConditionalGeneration (transformer multimodal con vision y texto) y cuenta con 8.767.123.696 parametros totales en BF16, distribuidos en cuatro shards de safetensors. Se entrena conjuntamente con dos fuentes de supervision complementarias: Scene-OTA-35K (experiencia de construccion de escenas con interacciones Observacion-Pensamiento-Accion) y Scene-OTC-15K (experiencia de critica con supervision Observacion-Pensamiento-Critico).

Su relevancia actual reside en que aborda la generacion agente de escenas 3D, un nicho donde los modelos generalistas suelen fallar por falta de coherencia fisica y funcional. El modelo esta pensado como base para pipelines de generacion de escenas asistida por agentes y como punto de partida para etapas de RL (Scene-GRPO). La model card no indica la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3VLForConditionalGeneration (transformer multimodal vision-lenguaje) |
| Parametros totales | 8.767.123.696 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (cuatro shards, BF16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-VL de su base, un transformer multimodal que procesa entradas de imagen y texto y genera texto. Sobre esa base se aplica un ajuste fino supervisado conjunto con dos tipos de datos. Scene-OTA-35K contiene trayectorias de construccion de escenas en formato Observacion-Pensamiento-Accion, procesadas mediante Causal Trajectory Consolidation, que conserva las decisiones de construccion y correccion relevantes y elimina correcciones ineficaces. Scene-OTC-15K contiene experiencia de critica en formato Observacion-Pensamiento-Critico, generada mediante perturbaciones de escenas que producen comparaciones con degradacion de calidad ordenada.

El entrenamiento conjunto de ambas fuentes desarrolla simultaneamente la capacidad de construir escenas y la de evaluarlas. La model card no detalla el numero de tokens de entrenamiento ni la composicion completa del dataset mas alla de los dos conjuntos citados. Tampoco se indica si hubo RLHF o DPO en esta etapa; el checkpoint es exclusivamente SFT y sirve como punto de partida para la etapa posterior Scene-GRPO, que emplea un Critic congelado para comparar disenos candidatos.

## Capacidades

- Generacion de escenas 3D: construye escenas fisicamente validas, funcionalmente correctas y con layout coherente a partir de instrucciones e imagenes.
- Correccion de errores en la construccion: aprende a corregir sin ensayo y error innecesario, segun el diseno del dataset Scene-OTA-35K.
- Critica de escenas: evalua la calidad de una escena a lo largo de las mismas dimensiones (validez fisica, correccion funcional, coherencia de layout) y distingue disenos mejores de peores.
- Razonamiento multi-paso en formato Observacion-Pensamiento-Accion y Observacion-Pensamiento-Critico.
- Procesamiento de imagen y texto (pipeline image-text-to-text), incluyendo configuraciones de preprocesamiento de imagen y video en el repositorio.
- Capacidades multilingues limitadas al ingles segun la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion automatica de escenas 3D para videojuegos: el modelo recibe una descripcion y produce una secuencia de acciones de construccion con validacion fisica, adecuado por su entrenamiento en trayectorias Observacion-Pensamiento-Accion.
- Diseno de interiores asistido: a partir de una imagen de una habitacion, propone layouts funcionalmente correctos y coherentes, aprovechando su capacidad vision-lenguaje y su especializacion en coherencia de layout.
- Control de calidad de escenas generadas: actua como critico que puntua escenas candidatas y ordena su calidad, util para filtrar salidas de otros generadores en un pipeline de produccion.
- Simulacion y robotica: genera configuraciones de escena fisicamente plausibles para entornos simulados, donde la validez fisica y la correccion funcional son requisitos.
- Herramienta de autoría para artistas tecnicos: sugiere correcciones sobre escenas existentes sin ensayo y error, reduciendo iteraciones manuales.
- Investigacion en agentes 3D: sirve como checkpoint base para experimentos de RL (Scene-GRPO) y para evaluar inteligencia de diseno con Scene-OTC-Bench.
- Evaluacion comparativa de disenos: responde preguntas de comparacion entre dos escenas y de ranking entre cuatro, segun el formato de Scene-OTC-Bench.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia el benchmark Scene-OTC-Bench (94 preguntas de comparacion de dos escenas y 55 de ranking de cuatro escenas) como herramienta de evaluacion de la critica de escenas, pero no incluye cifras de resultados del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 17,5 GB solo para pesos, mas memoria para el procesador de vision y el KV cache; en la practica se recomienda al menos 24 GB.
- Cuantizacion: la model card no publica versiones cuantizadas; seria necesario generarlas a partir de los pesos BF16.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para BF16 ajustado.
- GPU de consumo: cabe en RTX 4090 con BF16 si se gestiona el contexto con cuidado; en GPUs de 16 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: transformers con soporte de Qwen3-VL (metodo indicado en la model card); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Scene-Builder-Qwen3-VL-8B-Instruct | 8,77 B | no disponible | Generacion y critica de escenas 3D | no disponible | Hugging Face |
| Qwen/Qwen3-VL-8B-Instruct | no disponible | no disponible | Vision-lenguaje generalista | no disponible | Hugging Face |
| Modelos especializados en generacion de escenas 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas especificas de generacion de escenas 3D no esta disponible en la informacion proporcionada; el unico punto de referencia claro es su modelo base Qwen3-VL-8B-Instruct, del que hereda arquitectura y capacidades generales.

## Limitaciones y advertencias

- Dominio restringido: el ajuste fino esta orientado a generacion y critica de escenas 3D; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Idioma: solo se declara soporte de ingles; el uso en castellano no esta validado.
- Licencia no especificada: no se puede confirmar si se permite uso comercial; es imprescindible verificar la licencia del modelo base Qwen3-VL-8B-Instruct antes de desplegarlo en produccion.
- Etapa intermedia: es un checkpoint SFT previo a Scene-GRPO, no la version final del proyecto Scene-Designer; puede presentar menor calidad que la version entrenada con RL.
- Riesgo de alucinacion: como modelo de lenguaje, puede generar acciones o criticas no fundamentadas en la escena real; no hay datos publicados sobre tasas de error.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Longitud de contexto no documentada: limita la planificacion de conversaciones o escenas de gran extension.
- Sin cuantizaciones oficiales ni benchmarks publicados: dificulta la evaluacion previa y el despliegue en hardware modesto.
- Requiere un entorno de transformers con soporte especifico de Qwen3-VL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XuanyuLiu/Scene-Builder-Qwen3-VL-8B-Instruct
- Paper (arXiv): https://arxiv.org/abs/2610.23121
- Pagina del proyecto: https://zju-omniai.github.io/Scene-Designer/
- Repositorio GitHub: https://github.com/ZJU-OmniAI/Scene-Designer
- Benchmark Scene-OTC-Bench: https://huggingface.co/datasets/XuanyuLiu/Scene-OTC-Bench
- Modelo base Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct

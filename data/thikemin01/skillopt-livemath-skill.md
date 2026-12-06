# thikemin01/skillopt-livemath-skill

## Resumen

SkillOpt skill: LiveMathematicianBench es un artefacto de tipo "skill" publicado en Hugging Face por el usuario thikemin01, no un modelo de lenguaje con pesos entrenados. Se trata de la reproduccion minima del metodo SkillOpt (arXiv 2605.23904), un procedimiento de optimizacion de instrucciones o "skills" para modelos de lenguaje, aplicado al benchmark LiveMathematicianBench. El artefacto contiene ficheros Markdown (`best_skill.md`, `initial_skill_s0.md`, `best_skill_lr_unbounded.md`) que representan el resultado del proceso de optimizacion, no pesos de red neuronal.

El modelo objetivo y optimizador empleado en la reproduccion es Qwen/Qwen2.5-7B-Instruct, servido mediante un servidor local de vLLM. La evaluacion se realizo sobre un split de test reservado de 125 items con decodificacion greedy. Los resultados publicados son de 0,0 % de precision en las tres configuraciones evaluadas (skill inicial, skill optimizado y ablacion sin presupuesto de learning rate), lo que sugiere una reproduccion fallida o un benchmark no resuelto por el modelo base.

La relevancia de esta ficha es limitada desde el punto de vista de despliegue: no hay pesos, no hay licencia declarada y no hay informacion de idiomas ni pipeline. Se documenta como artefacto de investigacion reproducible asociado a SkillOpt y a LiveMathematicianBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (artefacto de skills; el modelo subyacente es Qwen2.5-7B-Instruct, transformer decoder-only) |
| Parametros totales | no disponible para el artefacto; 7 000 millones para el modelo subyacente Qwen2.5-7B-Instruct |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el artefacto; el modelo subyacente Qwen2.5-7B-Instruct soporta hasta 32 768 tokens segun su model card original |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | Markdown (`.md`); no contiene pesos (safetensors, GGUF ni similares) |

## Arquitectura y entrenamiento

El artefacto no contiene un modelo entrenado. Segun la model card, se genero con SkillOpt (arXiv 2605.23904), un metodo de optimizacion de "skills" (instrucciones o prompts estructurados) que utiliza un modelo optimizador para refinar iterativamente un skill inicial `s_0` frente a un modelo objetivo. En esta reproduccion, ambos roles (objetivo y optimizador) los desempena Qwen/Qwen2.5-7B-Instruct servido en un unico servidor local de vLLM.

La evaluacion se realizo sobre un split de test reservado de 125 items de LiveMathematicianBench con decodificacion greedy. Se compararon tres configuraciones: el skill inicial (`initial_skill_s0.md`), el skill aceptado por SkillOpt (`best_skill.md`) y una ablacion sin presupuesto de learning rate (`best_skill_lr_unbounded.md`). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO, ya que el proceso no entrena pesos sino que optimiza texto.

## Capacidades

- El artefacto en si no genera texto ni razona: es un conjunto de ficheros Markdown con skills optimizados.
- El modelo subyacente Qwen2.5-7B-Instruct soporta generacion de texto, razonamiento, codigo y matematicas, pero estas capacidades pertenecen al modelo base, no al artefacto publicado.
- No se documenta soporte de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni razonamiento multi-paso en la informacion disponible.
- No se documentan capacidades multilingues en la informacion disponible.
- No se documenta modo thinking, vision ni audio en la informacion disponible.

## Casos de uso

- Reproduccion de investigacion: el artefacto sirve para replicar el experimento de SkillOpt sobre LiveMathematicianBench con Qwen2.5-7B-Instruct y comparar los resultados publicados (0,0 % en las tres configuraciones).
- Estudio de metodos de optimizacion de prompts: los ficheros `best_skill.md` y `initial_skill_s0.md` permiten analizar como evoluciona un skill a lo largo del proceso de optimizacion.
- Analisis de ablaciones: `best_skill_lr_unbounded.md` documenta el efecto de eliminar el presupuesto de learning rate, util para estudiar la sensibilidad del metodo.
- Docencia sobre evaluacion de LLM: el caso de 0,0 % de precision en un benchmark de matematicas con un modelo de 7B es un ejemplo didactico de limitaciones de modelos pequenos en tareas de razonamiento matematico avanzado.
- Base para experimentos propios: un investigador puede partir de estos skills y sustituir el modelo objetivo por uno mas capaz para comprobar si el skill optimizado transfiere.
- Auditoria de reproducibilidad: permite verificar la trazabilidad entre el paper arXiv 2605.23904, el repositorio de Microsoft SkillOpt y los artefactos publicados.

## Benchmarks y rendimiento

Los unicos datos publicados en la model card son los siguientes (split de test de 125 items, decodificacion greedy, Qwen2.5-7B-Instruct como modelo objetivo y optimizador):

| Configuracion | Precision en test (125 items) |
|---|---|
| Skill inicial (s_0 baseline) | 0,0 % |
| Skill optimizado con SkillOpt | 0,0 % |
| SkillOpt sin presupuesto de learning rate (ablacion) | 0,0 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- El artefacto en si no requiere GPU: son ficheros Markdown de pocos kilobytes.
- Para reproducir el experimento se necesita servir Qwen2.5-7B-Instruct, lo que requiere aproximadamente 14-16 GB de VRAM en precision bf16/fp16.
- GPU recomendadas para la reproduccion: una RTX 4090 (24 GB) es suficiente para el modelo en bf16; tambien A100 o H100 para mayor throughput.
- Cabe en GPU de consumo como RTX 4090, RTX 3090 (24 GB) o RTX 4080 (16 GB) con cuantizacion.
- Opciones de despliegue: la model card menciona explicitamente vLLM como servidor local; tambien serian viables llama.cpp, Ollama o TGI para el modelo base.
- No se documentan latencia ni throughput estimados en la informacion disponible.

## Comparativa con modelos similares

No disponible. El artefacto no es un modelo de lenguaje, por lo que no procede compararlo con modelos de parametros comparables. Como referencia del modelo subyacente:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-7B-Instruct (subyacente) | 7 000 M | 32 768 tokens | Apache 2.0 (segun su model card original) | Hugging Face |
| Artefacto skillopt-livemath-skill | no aplica | no aplica | no disponible | Hugging Face |
| Alternativas de optimizacion de prompts (p. ej. DSPy, OPRO) | no aplica | no aplica | variable | Repositorios publicos |

## Limitaciones y advertencias

- El artefacto no contiene pesos de modelo: no es desplegable como LLM.
- Los resultados publicados son de 0,0 % de precision en las tres configuraciones, lo que indica que la reproduccion no logra resolver LiveMathematicianBench con Qwen2.5-7B-Instruct; conviene tratar el artefacto como un experimento fallido o no concluyente.
- No se declara licencia, lo que impide determinar si su uso comercial esta permitido.
- No se declaran idiomas soportados.
- No hay informacion sobre sesgos, alucinacion o restricciones de contexto del artefacto.
- El benchmark LiveMathematicianBench y el metodo SkillOpt son referenciados mediante arXiv 2605.23904; la validez del artefacto depende de la integridad de esa publicacion.
- Cualquier uso en produccion requeriria sustituir el artefacto por un modelo con pesos y licencia verificables.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/thikemin01/skillopt-livemath-skill
- Informe completo de la reproduccion: https://huggingface.co/buckets/thikemin01/skillopt-repro
- Repositorio SkillOpt (Microsoft): https://github.com/microsoft/SkillOpt
- Paper SkillOpt: https://arxiv.org/abs/2605.23904
- Modelo subyacente Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct

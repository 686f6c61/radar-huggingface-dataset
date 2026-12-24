# reasonwang/Qwen3.5-27B-SkillsUse-SFT-kimi-v3-pert

## Resumen

Qwen3.5-27B-SkillsUse-SFT-kimi-v3-pert es un ajuste fino completo (full fine-tuning) del modelo base Qwen/Qwen3.5-27B, publicado por el usuario reasonwang en Hugging Face. Su objetivo es especializar el modelo en el uso agentico de habilidades o skills (skill use) dentro de entornos de terminal, un escenario en el que el modelo debe decidir que habilidad invocar, encadenar pasos y operar herramientas en linea de comandos.

El ajuste se ha realizado con trayectorias exitosas generadas por Kimi-K3 sobre tareas de terminal fundamentadas en skills (el conjunto denominado kimi_v3), incluyendo listados de skills perturbados, y utilizando los arneses mini-swe-agent y OpenCode. El entrenamiento consistio en fine-tuning completo durante 2 epocas, con conversaciones de 65,536 tokens, tasa de aprendizaje 1e-5 y tamano de lote de 128.

El modelo es relevante porque aborda un nicho muy especifico (agentes que operan skills en terminal) con una receta reproducible y detalles explicitos de entrenamiento, aunque la publicacion es muy reciente (24 de diciembre de 2026) y no cuenta aun con descargas ni valoraciones, ni con informacion publicada sobre licencia, benchmarks o cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada del modelo base Qwen/Qwen3.5-27B; ajuste fino completo) |
| Parametros totales | 27B (segun el nombre del modelo y el modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha (el entrenamiento uso conversaciones de 65,536 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo del checkpoint Qwen/Qwen3.5-27B. No se publica en la informacion disponible la arquitectura interna del modelo base (tipo de transformer, atencion, etc.), por lo que cualquier descripcion de la misma queda fuera del alcance de esta ficha.

El entrenamiento consistio en full fine-tuning durante 2 epocas sobre conversaciones de 65,536 tokens, con una tasa de aprendizaje de 1e-5 y un tamano de lote de 128. Los datos de entrenamiento son trayectorias exitosas generadas por Kimi-K3 en tareas de terminal fundamentadas en skills, con listados de skills perturbados (el conjunto kimi_v3), ejecutadas con los arneses mini-swe-agent y OpenCode. No se informa sobre el numero total de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que debe usarse la plantilla de chat (chat template) incluida en el repositorio.

## Capacidades

- Uso agentico de skills: el ajuste esta orientado a que el modelo seleccione e invoque habilidades en tareas de terminal, incluso cuando el listado de skills esta perturbado.
- Operacion en entornos de terminal: el modelo se entrena con trayectorias de mini-swe-agent y OpenCode, dos arneses de agente para entornos de linea de comandos.
- Razonamiento multi-paso orientado a agentes: las trayectorias de Kimi-K3 suponen cadenas de acciones sobre multiples turnos.
- Generacion de texto y conversacion multi-turno: al ser un ajuste de Qwen3.5-27B, conserva las capacidades conversacionales del modelo base, aunque no se documentan en la ficha.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento (thinking), vision, audio o tool calling generico: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas administrativas en terminal: el modelo puede planificar y ejecutar comandos sobre un sistema Linux para, por ejemplo, gestionar ficheros o consultar registros, aprovechando su entrenamiento con arneses tipo mini-swe-agent.
- Agentes de desarrollo con skills personalizadas: un equipo puede definir un catalogo de skills (scripts, herramientas CLI) y el modelo decide cual invocar segun la tarea, gracias al entrenamiento con listados de skills perturbados que le obliga a razonar sobre la utilidad de cada una.
- Integraciones en pipelines de CI/CD: el modelo puede operar como paso de un flujo de agente que ejecuta comandos de compilacion, pruebas o despliegue a traves de herramientas de linea de comandos.
- Orquestacion de entornos de desarrollo asistido: uso con OpenCode o arneses similares para asistentes que editan codigo y ejecutan comandos sobre el repositorio.
- Investigacion sobre robustez agentica: el conjunto perturbado permite evaluar cuan sensible es el modelo a listados de skills incompletos o alterados, util para estudiar fiabilidad en agentes.
- Evaluacion de recetas de fine-tuning: al documentar hiperparametros (2 epocas, lr 1e-5, batch 128, 65,536 tokens), sirve como referencia para replicar experimentos de SFT sobre Qwen3.5-27B con datos sinteticos de otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha. Como referencia general para un modelo de 27B de parametros, la inferencia en precision 16 bits requiere aproximadamente 54 GB de memoria para los pesos (sin contar el cache KV); en cuantizaciones de 8 bits rondaria 27 GB y en 4 bits unos 14-16 GB, aunque el autor no publica cuantizaciones y estos valores son estimaciones orientativas.
- GPU recomendadas: no disponible en la informacion proporcionada. Para un modelo de 27B en precision completa o media, son habituales A100/H100 de 80 GB; no se indican requisitos oficiales.
- Cabida en GPU de consumo: no confirmada. Con cuantizacion de 4 bits podria intentarse en tarjetas de 24 GB como RTX 3090 o RTX 4090, pero no hay soporte publicado de GGUF ni cuantizaciones equivalentes.
- Opciones de despliegue: no disponible. El autor solo indica que debe usarse la plantilla de chat del repositorio; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| reasonwang/Qwen3.5-27B-SkillsUse-SFT-kimi-v3-pert | 27B | No disponible | No disponible | SFT agentico con datos de Kimi-K3 y listados de skills perturbados |
| Qwen/Qwen3.5-27B | 27B | No disponible | No disponible | Modelo base sin ajuste agentico; referencia directa de esta ficha |
| Otros modelos de skill use / agentes | No disponible | No disponible | No disponible | No se identifican alternativas concretas en la informacion proporcionada |

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del repositorio, por lo que no puede confirmarse el uso comercial ni las condiciones de redistribucion.
- La model card no documenta sesgos conocidos ni riesgos de alucinacion especificos; al ser un fine-tune de Qwen3.5-27B, heredara los del modelo base, pero no se detallan.
- Idiomas soportados no disponibles: no se puede confirmar si el ajuste degrada capacidades multilingues del modelo base.
- Datos de entrenamiento: no se indica el numero total de trayectorias o tokens; solo el origen (trayectorias exitosas de Kimi-K3 con listados de skills perturbados).
- Cero descargas y cero likes: el modelo es muy reciente y no cuenta con validacion comunitaria publicada.
- Recomendacion operativa del autor: usar la plantilla de chat incluida en el repositorio; ignorarla puede degradar el comportamiento en tareas de agente.
- No hay cuantizaciones ni benchmarks publicados, lo que dificulta estimar el rendimiento real frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/reasonwang/Qwen3.5-27B-SkillsUse-SFT-kimi-v3-pert
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B

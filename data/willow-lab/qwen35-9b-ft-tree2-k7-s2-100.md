# willow-lab/qwen35-9b-ft-tree2-k7-s2-100

## Resumen

`willow-lab/qwen35-9b-ft-tree2-k7-s2-100` es un ajuste fino (fine-tuning) de `Qwen/Qwen3.5-9B` publicado por willow-lab, orientado a razonamiento matematico de competicion. El modelo se ha entrenado mediante RL (CISPO) sobre un dataset de problemas de matematicas de concurso (`contest_math_hard_v2`) utilizando una topologia de "arboles de agentes": cada problema se resuelve por equipos jerarquicos que se comunican mediante un protocolo de correo, con 16.000 tokens de escritura propia por agente.

El checkpoint publicado corresponde al paso 100 de la segunda etapa de entrenamiento (250 pasos totales), donde los equipos pasan de 3 a 7 agentes (1 raiz, 2 managers y 4 reportes). Segun la model card, este checkpoint es el "de registro" porque el entrenamiento degradó en los ultimos diez pasos (recompensa -0.4 en el paso 150, respuestas mas largas y `ppo_kl` duplicado). El modelo tiene 9.409.813.744 parametros en bf16 safetensors y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que documenta una receta concreta de RL multi-agente aplicada a un modelo denso de ~9B para matematicas de concurso, con resultados medidos en AIME 24/25 y HMMT 25 (81,1% con equipos de 3 y 7 agentes en el paso 100, frente a 74,4-77,8% al inicio de la etapa 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el entrenamiento usa 16.000 tokens de escritura propia por agente) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16); tokenizer y chat template heredados del modelo base |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B` y se ajusta con CISPO (un algoritmo de optimizacion por politica) sobre el dataset `contest_math_hard_v2`. El entrenamiento se organiza en dos etapas: la etapa 1 (`willow-lab/qwen35-9b-ft-tree2-k3-150`) consta de 150 pasos con arboles de 3 agentes (1 raiz + 2 reportes); la etapa 2, de la que este checkpoint es el paso 100, continua con arboles de 7 agentes (raiz, 2 managers y 4 reportes). Cada agente dispone de 16.000 tokens de escritura propia y se comunica con el resto mediante un protocolo de correo. Cada paso de entrenamiento procesa 16 problemas x 8 equipos, con una actualizacion por paso.

La innovacion tecnica destacable es la topologia de "arboles de agentes" recursiva (rama recursiva, commit `8327b85f`, configuracion `teacher_extrap_upstream`), que permite que varios agentes colaboren jerarquicamente en un mismo problema antes de producir una respuesta final. El checkpoint publicado contiene unicamente los pesos; el tokenizer y la plantilla de chat deben tomarse del modelo base. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion detallada del dataset.

## Capacidades

- Generacion de texto y razonamiento matematico de competicion (AIME, HMMT), con mejora medida al operar en equipos de 3, 7 y 15 agentes.
- Resolucion de problemas matematicos en modo multi-agente con comunicacion por protocolo de correo y presupuesto de 16.000 tokens por agente.
- Razonamiento multi-paso dentro de la topologia de arbol (raiz, managers y reportes).
- Capacidades generales heredadas de Qwen3.5-9B (generacion de texto, codigo, etc.), aunque no se documentan explicitamente en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo "thinking" o vision/audio: no disponible.

## Casos de uso

- Evaluacion de tecnicas de RL multi-agente en matematicas: el checkpoint sirve como referencia reproducible para comparar topologias de arbol (3 vs 7 vs 15 agentes) sobre AIME 24/25 y HMMT 25, con metricas publicadas en la model card.
- Generacion de soluciones a problemas de olimpiadas y concursos: el modelo puede resolver problemas de matematica de concurso en modo equipo, aprovechando la jerarquia raiz-managers-reportes para descomponer el problema.
- Investigacion en protocolos de comunicacion entre agentes: el uso de un protocolo de correo con 16.000 tokens por agente permite estudiar como se coordinan sub-agentes en tareas de razonamiento largo.
- Fine-tuning posterior sobre dominios matematicos especificos: al estar bajo Apache 2.0 y con pesos bf16 safetensors, se puede continuar el ajuste con datasets propios de matematicas, fisica o ingenieria.
- Destilacion de trazas multi-agente: las trayectorias generadas por el modelo en modo arbol pueden usarse como datos de entrenamiento para modelos mas pequenos.
- Benchmark interno de robustez en razonamiento: comparar el paso 100 frente al paso 150 (que degradó) permite estudiar el fenomeno de colapso de recompensa y `ppo_kl` en RL.
- Despliegue en entornos con GPU de 24 GB: al ser un modelo denso de ~9,4B en bf16, es viable en una RTX 4090 o A10G con cuantizacion adecuada (aunque no se publican cuantizaciones oficiales).

## Benchmarks y rendimiento

Resultados publicados en la model card sobre AIME 24/25 + HMMT 25 (90 problemas, un equipo por problema), con equipos de 3 / 7 / 15 agentes:

| Checkpoint | Equipos de 3 | Equipos de 7 | Equipos de 15 |
|---|---|---|---|
| Inicio de etapa 2 | 74,4 | 77,8 | 77,8 |
| Etapa 2, paso 50 | 73,3 | 73,3 | 73,3 |
| Etapa 2, paso 100 (este checkpoint) | 81,1 | 81,1 | 82,2 |
| Etapa 2, paso 150 | 66,7 | 68,9 | 72,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 19 GB solo para pesos (9,41B x 2 bytes), mas overhead de activaciones y KV cache; en la practica se recomienda al menos 24 GB para contexto moderado.
- VRAM estimada con cuantizacion a 8 bits: ~10-11 GB; a 4 bits: ~6-7 GB (no se publican cuantizaciones oficiales, habria que generarlas).
- GPU recomendadas: A100 40/80 GB, H100, L40S, A10G 24 GB o RTX 4090 24 GB para bf16; RTX 3090/4080 16 GB o GPUs de 12 GB solo con cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 / RTX 3090 en bf16 con contexto limitado, y en GPUs de 12-16 GB con cuantizacion 4/8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras convertir a GGUF), Ollama (tras conversion). No se documentan integraciones oficiales.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| willow-lab/qwen35-9b-ft-tree2-k7-s2-100 | 9,41B | No disponible | RL multi-agente para matematicas de concurso | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9,4B | No disponible | Modelo generalista | Apache 2.0 (segun el fine-tune) | Hugging Face |
| willow-lab/qwen35-9b-ft-tree2-k3-150 (etapa 1) | ~9,4B | No disponible | RL con arboles de 3 agentes | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, enfoque y licencia.

## Limitaciones y advertencias

- El entrenamiento degradó en los ultimos diez pasos (recompensa -0.4 en el paso 150, respuestas mas largas, `ppo_kl` duplicado); el paso 100 es el checkpoint recomendado, no el final.
- El checkpoint contiene solo pesos: es obligatorio cargar tokenizer y chat template desde `Qwen/Qwen3.5-9B` para un uso correcto.
- No se documentan idiomas soportados ni capacidades multilingues; el entrenamiento se centra en matematicas de concurso en ingles (AIME, HMMT).
- No se documentan capacidades de tool calling, agentes genericos ni vision; el modo multi-agente depende de la topologia de arbol y del protocolo de correo, no de una API de agentes estandar.
- Riesgo de alucinacion en problemas fuera del dominio de matematicas de concurso: el ajuste es estrecho y puede degradar el rendimiento general respecto al modelo base.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-9B y del dataset `contest_math_hard_v2` antes de produccion.
- No se publican cuantizaciones oficiales; cualquier cuantizacion a 4/8 bits es responsabilidad del usuario y puede afectar al rendimiento en tareas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/willow-lab/qwen35-9b-ft-tree2-k7-s2-100
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Etapa 1 del entrenamiento: https://huggingface.co/willow-lab/qwen35-9b-ft-tree2-k3-150
- Paper, blog, repositorio o demo adicionales: no disponible en la informacion proporcionada.

# sameerkharel/WorldProxy-Relational-3B-GSPO

## Resumen
WorldProxy-Relational-3B-GSPO es un modelo de lenguaje ajustado con técnicas de aprendizaje por refuerzo verificable (RLVR) que actúa como un "compilador de física relacional" para Blender 5.2 LTS. Lo desarrolla el usuario sameerkharel y parte de `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, un modelo base de 3.000 millones de parámetros en cuantización de 4 bits. Su objetivo es resolver un problema concreto de los pipelines de creación 3D procedural: cuando se cambia una propiedad física de un objeto (por ejemplo, la altura de una mesa o el diámetro de una lata), hay que recalcular en cadena posturas, apoyos, miradas, IK y holguras de agarre de forma coherente.

El modelo sigue un enfoque de "Appearance-Physics Disentanglement": separa los atributos visuales de los físicos y genera actualizaciones acopladas de forma estructurada en JSON. La model card reporta mejoras sustanciales frente al modelo base en tareas específicas: del 68,8 % al 100 % en JSON válido estricto y del 13,6 % al 90,7 % en precisión matemática de física acoplada en 240 escenas no vistas.

Es relevante ahora porque demuestra un caso de uso aplicado de RLVR y GRPO/GSPO en dominios de herramientas (Blender, MCP) con un modelo pequeño que puede ejecutarse en CPU mediante GGUF cuantizado, con un coste cero de API de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen2.5-3B-Instruct), ajuste PEFT/LoRA con RLVR (GSPO/GRPO) |
| Parametros totales | ~3.000 millones (modelo base Qwen2.5-3B-Instruct); adaptador PEFT en repo de 0,3 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); GGUFs publicados en repo aparte (Q4_K_M recomendado en los ejemplos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT) y GGUF en repo independiente |

## Arquitectura y entrenamiento
El modelo parte de `unsloth/Qwen2.5-3B-Instruct-bnb-4bit`, un transformer decoder-only de 3.000 millones de parámetros cuantizado a 4 bits y ajustado mediante PEFT/LoRA. Sobre esa base se aplica un entrenamiento de refuerzo con recompensa verificable (RLVR), usando específicamente los algoritmos GSPO (Group Relative Policy Optimization) y GRPO, combinados con el framework Unsloth. El dato de entrenamiento es el dataset propio `sameerkharel/WorldProxy-Coupled-Dataset`, con 2.640 pares de escenas acopladas.

La innovación técnica que destaca la model card es la producción de actualizaciones "RIPPLE DELTA": ante un cambio de skin o tamaño en un actor o utensilio, el modelo genera en torno a 133,2 tokens la actualización acoplada que afecta a postura, inclinación de columna, dirección de mirada, IK analítico de 2 huesos, apertura de agarre (fórmula `2r + clearance`), holgura de puerta y flexión de rodilla en `SeatSwap`. También produce auditorías de conflicto pre-render (PRE-FLIGHT) en unos 109,1 tokens.

## Capacidades
- Generación de JSON estricto para describir escenas 3D y cambios de propiedades físicas.
- Compilación de escenas "COMPOSE" con cuatro proxies universales.
- Cálculo de física acoplada: apertura de agarre, inclinación, altura de ojo, holgura de giro de puerta y flexión de rodilla.
- Actualizaciones incrementales (RIPPLE DELTA) ante cambios de skin o tamaño.
- Auditoría pre-render (PRE-FLIGHT) de conflictos antes de renderizar.
- Integración con servidor MCP de Blender (`world_proxy_mcp/`).
- Soporte de tool calling y function calling implícito en la arquitectura Qwen2.5-Instruct.
- Solo inglés como idioma de entrada y salida.
- NO tiene visión, audio ni capacidades multimodales; la entrada es únicamente texto.

## Casos de uso
- Cambio de tamaño de personaje en escenas de Blender: al modificar la estatura de un actor (por ejemplo de 1,86 m a 1,60 m), el modelo emite un delta JSON de ~133 tokens que recalcula su postura, mirada y alcance de forma coherente, evitando un re-rigging manual.
- Actualización de props físicos: cambiar la altura de una mesa o el diámetro de una lata hace que el modelo recalcule la apertura de agarre (`2r + clearance`) y la flexión de rodilla, útil para pipelines de animación procedural.
- Auditoría pre-render: el modelo detecta conflictos físicos antes de renderizar (por ejemplo, un objeto que se atraviesa o un agarre imposible), con una tasa reportada del 100 % de detección exacta sobre el conjunto de 240 escenas.
- Integración con Blender MCP: el servidor `world_proxy_mcp/` permite conectar el modelo a Blender 5.2 LTS para aplicar los cambios JSON de forma automática sin escribir a mano scripts de Blender.
- Generación de escenas desde cero: la tarea COMPOSE genera descripciones JSON de cuatro proxies universales (personaje, apoyo, objeto agarrado y resultado) para prototipar composiciones en segundos.
- Evaluación de física en decenas de escenas: por su velocidad en GGUF Q4_K_M y la ausencia de coste de API, puede ejecutarse en batch sobre conjuntos pequeños de escenas para comprobar coherencia física antes de pasar a un pipeline de renderizado.
- Despliegue local en CPU: gracias a la cuantización GGUF y al servidor `llama-server`, se puede integrar en flujos locales de artista sin GPU dedicada.

## Benchmarks y rendimiento

Resultados reportados por la model card sobre 240 escenas acopladas no vistas:

| Benchmark (`n = 240`) | Antes (base sin ajustar) | Despues (WorldProxy-Relational-GSPO) |
|---|---|---|
| JSON válido estricto | 68,8 % | 100,0 % |
| Precisión matemática de física acoplada (apertura, inclinación, ojo-Z, giro, rodilla) | 13,6 % | 90,7 % |
| COMPOSE exacto (4 proxies universales) | 0,0 % | 78,2 % (~236,2 tokens) |
| RIPPLE DELTA Swap exacto (skin + size + co-adaptación de resultado) | 0,0 % | 78,9 % (~133,2 tokens) |
| PRE-FLIGHT Conflict Audit exacto | 0,0 % | 100,0 % (~109,1 tokens) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware
- VRAM estimada en bf16: ~6-7 GB para un modelo de 3.000 millones de parámetros; el adaptador PEFT en el repo pesa 0,3 GB.
- Con la base cuantizada a 4 bits o usando el GGUF Q4_K_M, el uso de memoria ronda los 2-3 GB.
- Cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090 (con margen sobrado); en GPUs profesionales A100, H100 o L40S sin problema.
- Puede ejecutarse en CPU mediante `llama-server` con el GGUF Q4_K_M, que es el flujo recomendado por el autor (comando `llama-server -hf sameerkharel/WorldProxy-Relational-3B-GSPO-GGUF:Q4_K_M --port 8082`).
- Opciones de despliegue: llama.cpp/llama-server (CPU), y en GPU cualquier stack estándar compatible con Qwen2.5: vLLM, TGI, Ollama, Transformers+PEFT.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fortaleza principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WorldProxy-Relational-3B-GSPO | ~3 B (base Qwen2.5-3B) | No disponible | Física relacional y deltas acoplados para Blender | Apache 2.0 | HF (adaptador + GGUF aparte) |
| Qwen2.5-3B-Instruct (base) | 3 B | 32.768 tokens (según ficha oficial) | Instruction following general | Apache 2.0 | HF, ampliamente soportado |
| Qwen2.5-7B-Instruct | 7 B | 128.000 tokens | Razonamiento y código más potente | Apache 2.0 | HF |
| Llama-3.2-3B-Instruct | 3 B | 128.000 tokens | Instruction following general en inglés | Llama 3.2 Community License | HF |

El modelo no tiene comparables directos publicados en la información disponible para la tarea específica de compilación física para Blender; la comparación con la familia Qwen2.5 es la más razonable dada la base.

## Limitaciones y advertencias
- El modelo está ajustado exclusivamente para la tarea de "WorldProxy" en Blender; fuera de ese dominio su comportamiento puede degradarse respecto al Qwen2.5-3B original.
- Idiomas: solo inglés; no se garantiza buen comportamiento en castellano ni en otros idiomas.
- La model card no documenta sesgos; al derivar de Qwen2.5-3B, los sesgos del modelo base probablemente se heredan.
- Riesgo de alucinación: como cualquier LLM, puede inventar valores JSON aparentemente válidos pero incorrectos físicamente; los benchmarks de la model card (78-90 %) indican que no es perfecto en tareas complejas de COMPOSE y RIPPLE DELTA.
- Requiere verificación en producción: la tasa de exactitud del 78,2 % en COMPOSE y del 78,9 % en RIPPLE DELTA implica que aproximadamente 1 de cada 5 salidas necesita supervisión o reintento.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las técnicas de entrenamiento (GSPO/GRPO, Unsloth) tienen sus propias condiciones que conviene revisar.
- No se ha publicado información sobre longitudes máximas de contexto seguras para el modelo ajustado; conviene probar con ventanas cortas y las propias de Qwen2.5-3B.
- El repositorio tiene pocas descargas y likes (0 descargas, 1 like en la fecha de la ficha); es un proyecto reciente de autor individual y no ha pasado auditoría de la comunidad.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/sameerkharel/WorldProxy-Relational-3B-GSPO
- GGUF: https://huggingface.co/sameerkharel/WorldProxy-Relational-3B-GSPO-GGUF
- Dataset: https://huggingface.co/datasets/sameerkharel/WorldProxy-Coupled-Dataset
- MCP server del proyecto: https://huggingface.co/sameerkharel/WorldProxy-Relational-3B-GSPO/tree/main/world_proxy_mcp
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit

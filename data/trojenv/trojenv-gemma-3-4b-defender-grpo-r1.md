# TrojEnv/trojenv-gemma-3-4b-defender-grpo-r1

## Resumen

TrojEnv/trojenv-gemma-3-4b-defender-grpo-r1 es un ajuste fino del modelo multimodal google/gemma-3-4b-it, desarrollado por el equipo TrojEnv en el marco de la competicion White Circle Halo Competition (pista ft-gemma). El modelo asume el rol de "defender" dentro de un entorno de evaluacion denominado TrojEnv, un escenario que reproduce dinamicas de ataque y defensa sobre modelos de lenguaje, presumiblemente orientado a robustez frente a comportamientos adversarios o inyecciones maliciosas. El entrenamiento combina un ajuste supervisado completo (Full SFT) con una etapa de GRPO offline (R1), una variante de optimizacion por politica con recompensas que se emplea habitualmente para mejorar el razonamiento.

El modelo hereda la arquitectura y el tamano de su base: 4.300.079.472 parametros, lo que lo situa en la categoria de modelos pequenos y desplegables en hardware de consumo. Su interes actual es acotado pero especifico: sirve como referencia reproducible para experimentos de robustez y alineacion en entornos controlados de competicion, y como ejemplo de aplicacion de GRPO offline sobre un modelo Gemma 3 de 4B. No obstante, la documentacion publicada es minima, no hay resultados de benchmarks ni metricas de evaluacion en la informacion disponible, y el repositorio no registra descargas ni interacciones, lo que limita su validacion externa.

La ficha se basa exclusivamente en los metadatos del Hub y en la model card del autor; cualquier dato no presente en esas fuentes se indica como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal (familia Gemma 3), segun el modelo base google/gemma-3-4b-it |
| Parametros totales | 4.300.079.472 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base; no confirmada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base Gemma 3 es multilingue, pero no se especifica el alcance tras el ajuste) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 8,6 GB |
| Modelo base | google/gemma-3-4b-it |
| Rol declarado | defender (Full SFT + Offline GRPO R1) |
| Dataset de entrenamiento | hyungjoochae/trojenv-halo-datasets (verificado con 0 solapamiento) |
| Suite de evaluacion | hyungjoochae/trojenv-halo-eval |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-3-4b-it, un transformer decoder-only multimodal de la familia Gemma 3, con aproximadamente 4.300 millones de parametros. El ajuste se realiza en dos fases segun la model card: primero un Full SFT (ajuste supervisado completo sobre todos los parametros) y despues una etapa de GRPO offline R1, una variante de optimizacion por politica con recompensas que se aplica sobre trayectorias pregeneradas y que se asocia a la mejora de comportamientos de razonamiento. El autor declara que el dataset de entrenamiento ha sido verificado con cero solapamiento respecto a la suite de evaluacion, una practica destinada a evitar contaminacion y a que las metricas de la competicion sean fiables.

No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni los hiperparametros de las fases SFT y GRPO. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal u otras). La etiqueta "R1" en el nombre sugiere una inspiracion en el esquema de razonamiento de DeepSeek-R1, pero la model card no detalla si se emplean etiquetas think durante la inferencia ni como se gestionan. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno, heredadas del modelo instruct base google/gemma-3-4b-it.
- Capacidades multimodales de entrada (vision) heredadas del modelo base; no se confirma si el ajuste las preserva o las degrada.
- Comportamiento orientado a "defensa" en el entorno TrojEnv: el modelo esta entrenado para responder ante escenarios de ataque simulados dentro de la competicion White Circle Halo.
- Razonamiento mejorado mediante la etapa GRPO offline R1, segun la declaracion del autor; sin metricas publicadas que lo cuantifiquen.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (el modelo base lo soporta, pero no se confirma tras el ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el rol "defender" sugiere interaccion multi-paso, pero no se documenta.
- Capacidades multilingues: no disponibles (no se especifica el alcance linguistico del ajuste).
- Modo thinking: no disponible; la model card no menciona etiquetas think ni su gestion.

## Casos de uso

- Evaluacion de robustez en entornos controlados: el modelo sirve como defensor de referencia en la suite hyungjoochae/trojenv-halo-eval, permitiendo reproducir experimentos de ataque-defensa con un checkpoint publico y un dataset verificado sin solapamiento.
- Investigacion en alineacion y seguridad: util para estudiar como un ajuste SFT + GRPO offline modifica la resistencia a instrucciones adversarias en un modelo de 4B, comparando su comportamiento con el base sin ajustar.
- Baseline en competiciones de seguridad de IA: al estar asociado a una pista concreta (ft-gemma), puede emplearse como punto de partida o referencia para equipos que participen en ediciones futuras de la White Circle Halo Competition.
- Prototipado de asistentes con moderacion integrada: en un pipeline de atencion al cliente, el modelo podria actuar como capa de defensa que filtra o reformula respuestas ante entradas sospechosas, aunque requeriria validacion propia al no haber benchmarks publicados.
- Experimentos de razonamiento con GRPO: investigadores interesados en recetas de GRPO offline sobre modelos pequenos pueden usar este checkpoint como ejemplo de aplicacion de la tecnica sobre Gemma 3 4B.
- Despliegue en hardware de consumo para pruebas: con 4,3B parametros y pesos safetensors de 8,6 GB, es viable ejecutarlo en una GPU consumer para pruebas internas de comportamiento defensivo, siempre que se cuantice o se disponga de VRAM suficiente.
- Generacion de codigo o tareas generales: no recomendado como caso de uso principal, ya que el ajuste esta especializado en el rol defender y no se documentan sus capacidades generales tras el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente referencia la suite de evaluacion hyungjoochae/trojenv-halo-eval, pero no incluye puntuaciones, comparaciones ni metricas de ningun tipo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 8,6 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 12-16 GB para contexto moderado.
- VRAM estimada con cuantizacion de 8 bits: en torno a 4,5-5 GB de pesos; con 4 bits, aproximadamente 2,5-3 GB, mas overhead.
- GPU recomendadas: A100 o H100 para despliegue en produccion con contexto largo y concurrencia; RTX 4090 (24 GB) para inferencia en bf16 sin problemas; RTX 3090 (24 GB) igualmente viable.
- GPU consumer: si cabe en tarjetas de 16 GB (RTX 4080, RTX 4060 Ti 16 GB) con cuantizacion; en 8 GB (RTX 3070, RTX 4060) solo con cuantizacion agresiva de 4 bits y contexto reducido.
- Opciones de despliegue: vLLM y TGI para servidores con GPU; llama.cpp y Ollama si se generan pesos GGUF (no publicados en el repo); transformers con accelerate para pruebas locales.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TrojEnv/trojenv-gemma-3-4b-defender-grpo-r1 | 4,3B | no disponible | Defensa en entorno TrojEnv (SFT + GRPO offline) | no disponible | Hugging Face, 0 descargas |
| google/gemma-3-4b-it | 4,3B | no disponible en esta ficha | Modelo instruct multimodal generalista | Gemma Terms of Use (segun el base) | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (segun documentacion del modelo) | Instruct generalista multilingue | Apache 2.0 | Hugging Face, ampliamente usado |
| Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens (segun documentacion del modelo) | Instruct generalista multilingue | Llama 3.2 Community License | Hugging Face, ampliamente usado |

La comparativa es orientativa: el modelo de TrojEnv esta especializado en un rol concreto y no se han publicado metricas que permitan comparar su rendimiento con los modelos generalistas de la tabla.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada del rendimiento del modelo en tareas de defensa ni en capacidades generales.
- Documentacion minima: la model card no detalla hiperparametros, composicion del dataset, numero de tokens ni proceso de evaluacion.
- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; debe verificarse antes de cualquier despliegue en produccion, especialmente por la licencia del modelo base Gemma.
- Riesgo de alucinacion: inherente a los modelos de 4B; no se ha evaluado su tasa de error tras el ajuste.
- Posible degradacion de capacidades generales: el Full SFT sobre un dataset especifico de defensa puede reducir el rendimiento en tareas generales, codigo o matematicas respecto al base.
- Sesgos: no documentados; el dataset de entrenamiento no se describe en detalle, por lo que no se pueden evaluar sesgos introducidos.
- Idiomas: no se especifica el alcance multilingue tras el ajuste; el modelo podria comportarse de forma distinta al base en idiomas no representados en el dataset.
- Contexto: no se confirma la longitud de contexto efectiva tras el ajuste.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa por parte de la comunidad.
- Uso previsto acotado: disenado para la competicion White Circle Halo; su aplicacion fuera de ese entorno requiere validacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TrojEnv/trojenv-gemma-3-4b-defender-grpo-r1
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset de entrenamiento: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-datasets
- Suite de evaluacion: https://huggingface.co/datasets/hyungjoochae/trojenv-halo-eval
- Paper, blog o repositorio del proyecto TrojEnv: no disponible en la informacion proporcionada
- Demo o espacio interactivo: no disponible en la informacion proporcionada

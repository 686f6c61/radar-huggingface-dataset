# rl-rollouts/Qwen3-4B-Base-Polaris-MaxRL

## Resumen

Qwen3-4B-Base-Polaris-MaxRL es el checkpoint final (paso 1000) de un entrenamiento de aprendizaje por refuerzo online con el algoritmo MaxRL sobre el modelo base Qwen/Qwen3-4B-Base, en el marco del experimento Polaris-53K descrito en el articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*. Lo publica el usuario rl-rollouts en Hugging Face como exportacion directa del checkpoint de entrenamiento de los autores, sin modificaciones.

El modelo hereda la arquitectura transformer de Qwen3-4B-Base con 4.022.468.096 parametros y un repositorio de 8,1 GB en formato safetensors. Su relevancia es principalmente metodologica: sirve como referencia reproducible para estudiar si el RL online puede recuperarse a partir de sus propios rollouts, y permite replicar el paso 1000 del articulo sobre un modelo de 4B parametros ejecutable en hardware de consumo.

No es un modelo instruct ni un modelo afinado para tareas concretas: es una politica base tras RL, por lo que su comportamiento esperado es el de un modelo de continuacion de texto con las capacidades latentes del Qwen3-4B-Base original. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen/Qwen3-4B-Base) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; pesos en safetensors aptos para cuantizacion posterior con herramientas estandar (bitsandbytes, llama.cpp, etc.) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer decoder-only de 4.022 millones de parametros. Sobre esa base se ha aplicado un entrenamiento de refuerzo online con el algoritmo MaxRL, ejecutado hasta el paso 1000, que es el ultimo paso reportado en el articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*. El checkpoint publicado corresponde a la exportacion de Hugging Face del paso 1000 de los autores, copiada sin cambios.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens, la composicion de las recompensas ni si hubo fases previas de ajuste supervisado o preferencias (RLHF/DPO). El articulo asociado se cita con autores y arXiv ID pendientes («TBD», «arXiv ID to be added»), por lo que no es posible documentar aqui innovaciones tecnicas especificas del algoritmo MaxRL mas alla de su naturaleza de RL online con rollouts propios. Los rollouts generados durante esta ejecucion se publican por separado en el dataset rl-rollouts/Qwen3-4B-Base-Polaris-MaxRL-rollouts.

## Capacidades

- Generacion de texto autoregresiva propia de un modelo base Qwen3-4B.
- Razonamiento y conocimiento general heredados del modelo base Qwen3-4B-Base, no verificados tras el RL en la informacion disponible.
- Generacion de codigo y matematicas como capacidades latentes del modelo base (sin datos de evaluacion publicados en la ficha).
- No es un modelo instruct: no incluye plantilla de chat ni alineacion conversacional garantizada.
- Soporte de tool calling / function calling: no disponible (no declarado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: no declaradas en la ficha; los idiomas soportados aparecen como «no disponibles» en el Hub.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Reproduccion de investigacion en RL: el checkpoint permite verificar el paso 1000 del articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts* emparejandolo con el dataset de rollouts publicado, lo que facilita audits y replicaciones independientes del algoritmo MaxRL.
- Estudio del impacto del RL sobre un modelo base: comparar la distribucion de continuaciones de este checkpoint frente a Qwen3-4B-Base sin RL permite medir derivas de comportamiento con un coste de computo bajo (4B parametros).
- Generacion de datos sinteticos de continuacion de texto: al ser un modelo base, puede usarse para completar prefijos tecnicos o articulos largos en pipelines de aumento de datos, siempre con verificacion posterior.
- Aprendizaje por refuerzo con verificadores (RLVR) en entornos de investigacion: su tamano permite iterar rapidamente sobre recompensas y curriculums en una unica GPU de gama alta (A100 40GB y similares).
- Benchmarking de tecnicas de cuantizacion sobre politicas post-RL: al tener pesos safetensors publicos de un checkpoint RL concreto, sirve como caso de prueba para medir la degradacion de cuantizaciones GGUF/AWQ en modelos refinados con RL.
- Analisis de sesgos y de formatos de salida post-RL: util para estudiar si el entrenamiento con MaxRL introduce artefactos de formato o sesgos de estilo respecto al modelo base, comparando rollouts propios con los publicados por los autores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: en torno a 8-9 GB (4.022 millones de parametros a 2 bytes por peso, mas activaciones y cache KV); el repositorio en safetensors ocupa 8,1 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4,5-5 GB; en 4 bits: aproximadamente 2,5-3 GB, sujeta al overhead de activaciones.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para inferencia en BF16 sin restricciones; RTX 4090 (24GB) y RTX A6000 sobran para BF16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en BF16 (por ejemplo RTX 3070/4060 Ti 8GB con margen ajustado) y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (el autor incluye un snippet de AutoModelForCausalLM/AutoTokenizer), vLLM, TGI o llama.cpp/Ollama tras convertir los pesos safetensors a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Naturaleza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-Base-Polaris-MaxRL | 4.022 millones | no disponible | Politica base tras RL online (MaxRL) | Apache 2.0 | Hugging Face (rl-rollouts) |
| Qwen/Qwen3-4B-Base | 4.022 millones | no disponible en la informacion | Modelo base preentrenado | Apache 2.0 | Hugging Face (Qwen) |
| Qwen3-4B (instruct) | no disponible en la informacion | no disponible en la informacion | Modelo alineado para chat | no disponible en la informacion | Hugging Face (Qwen) |
| Otros modelos de ~4B para RL de investigacion | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita al modelo base del que deriva, dado que la ficha no aporta benchmarks ni modelos equivalentes de la misma metodologia. La diferencia clave respecto a Qwen3-4B-Base es que este checkpoint ha pasado por el paso 1000 de RL con MaxRL en el setting Polaris-53K.

## Limitaciones y advertencias

- No es un modelo instruct: no debe usarse directamente como asistente conversacional sin ajuste o plantilla de chat adecuada; las salidas pueden no seguir el formato de usuario/asistente.
- Riesgo de alucinacion: al ser un modelo base de 4B refinado con RL, puede generar contenido verosimil pero falso; los casos de uso productivos requieren verificacion externa.
- Sesgos conocidos: no se documentan sesgos especificos en la ficha; se heredan los del modelo base y los del dataset de RL no publicado, por lo que deben evaluarse antes de uso en produccion.
- Limitaciones de idioma: los idiomas soportados figuran como «no disponibles» en el Hub; no hay evaluacion multilingue del checkpoint tras el RL.
- Licencia: Apache 2.0, que permite uso comercial; aun asi, conviene revisar las condiciones del modelo base Qwen3-4B-Base y cualquier atribucion requerida en la publicacion asociada.
- Estado experimental: es una exportacion directa de un checkpoint de investigacion (paso 1000) con origen academico y sin evaluacion de produccion publicada; el articulo tiene autores y arXiv ID pendientes, lo que dificulta citar y auditar la metodologia.
- Cero descargas y un unico «like» en el momento de la ficha: el repositorio no ha sido validado por la comunidad, por lo que la verificacion de integridad y comportamiento debe hacerse localmente.
- No se documentan requisitos de contexto ni compatibilidad con la ventana del modelo base; las longitudes largas deben probarse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rl-rollouts/Qwen3-4B-Base-Polaris-MaxRL
- Dataset de rollouts del run: https://huggingface.co/datasets/rl-rollouts/Qwen3-4B-Base-Polaris-MaxRL-rollouts
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Articulo citado: *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (autores TBD, 2027, arXiv ID por anadir)

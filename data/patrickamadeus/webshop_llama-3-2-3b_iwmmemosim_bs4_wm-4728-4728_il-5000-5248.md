# patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.5000.5248

## Resumen

`webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.5000.5248` es un ajuste fino completo (*full fine-tune*) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `patrickamadeus`, orientado a la tarea WebShop (compra online simulada) del conjunto de datos Early Experience de osunlp. El modelo se entrena en dos etapas secuenciales: primero con 18.911 filas de *world model* (transiciones `(estado, accion) -> siguiente observacion`) y despues con 15.678 filas expertas de `expert_sft.jsonl`. El checkpoint publicado corresponde al paso 5.000 de una planificacion total de 5.248 pasos en la segunda etapa.

Se trata de un artefacto de investigacion con un proposito muy acotado: evaluar si el preentrenamiento con transiciones simuladas (generadas con MemoSim r2 sobre Qwen3.8-27B-FP8) mejora el comportamiento de un agente en WebShop frente al ajuste supervisado clasico. Con 3.606.752.256 parametros y un contexto de entrenamiento de 4.096 tokens, encaja en el segmento de modelos pequenos desplegables en GPU de consumo.

Su relevancia es limitada fuera del contexto del experimento: 28 descargas, 0 likes, sin datos de benchmarks publicos mas alla de la evaluacion interna en WebShop (46,1 de exito y 67,3 de puntuacion sobre 256 episodios). Es util como referencia reproducible de una metodologia concreta de entrenamiento de agentes, no como modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible en la model card; hereda el soporte multilingue de Llama 3.2 (ingles, aleman, frances, italiano, portugues, hindi, espanol, tailandes) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con atencion causal estandar, y se somete a un ajuste fino completo con LlamaFactory SFT. No hay cambios arquitectonicos documentados: no se introduce atencion lineal, decodificacion especulativa ni cabezales adicionales. La configuracion de entrenamiento es: learning rate 1e-5, planificador coseno con un 3 % de warmup por etapa, precision bf16, AdamW 8-bit con paginacion, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas con inicializacion secuencial. La etapa 1 (`WM.4728.4728`) usa 18.911 filas de *world model* que mapean `(estado, accion)` a la siguiente observacion; combina transiciones expertas reales con alternativas generadas por Llama-3.2-3B-Instruct mediante MemoSim r2 (Qwen3.8-27B-FP8 con memoria completa). Cubre exactamente 1,00 epoca (4.728 pasos con batch efectivo de 4). La etapa 2 (`IL.5000.5248`) usa 15.678 filas expertas del split `webshop/expert_sft.jsonl` de osunlp/early-experience, equivalente a 1,28 epocas sobre 5.248 pasos; el checkpoint publicado es una instantanea en el paso 5.000, es decir, a mitad de la planificacion. No se menciona RLHF, DPO ni ninguna otra fase de alineacion posterior.

## Capacidades

- Generacion de texto autoregresiva y razonamiento de proposito general, heredados de Llama-3.2-3B-Instruct.
- Actuacion como agente en entornos WebShop: seleccion de acciones y generacion de observaciones siguientes en el bucle de compra simulada.
- Modelado de transiciones de entorno: la etapa 1 le ensena a predecir la observacion siguiente dada una accion, lo que permite usarlo como *world model* de juguete.
- Seguimiento de instrucciones y formato conversacional (chat template de Llama 3.2).
- Capacidades multilingues heredadas del modelo base, aunque no evaluadas en la model card.
- Soporte de tool calling y function calling: no documentado para este ajuste concreto.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Vision y audio: no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes para entornos de compra online: el modelo sirve como punto de comparacion reproducible frente a un SFT puro sobre las mismas 15.678 filas expertas, permitiendo medir el efecto de la etapa de *world model*.
- Simulacion de transiciones en WebShop: dada una observacion y una accion, el modelo puede generar la observacion siguiente aproximada, util para generar datos sinteticos de entrenamiento o para *rollouts* internos sin consultar el simulador real.
- Evaluacion de metodologias de curriculo en dos fases: el artefacto documenta hashes de dataset, commit de git y configuracion exacta, lo que facilita replicar el experimento y comparar variantes (por ejemplo, la ablacion IWM).
- Analisis de politicas de agente en entornos con objetivos sinteticos: con 4.096 tokens de contexto puede mantener el historial de una interaccion de hasta 15 pasos, el horizonte usado en la evaluacion del autor.
- Prototipado de pipelines de evaluacion de agentes (por ejemplo, con verl-agent) sobre checkpoints intermedios: el nombre del modelo codifica el paso exacto, lo que permite trazar la curva de aprendizaje.
- Docencia y reproduccion de experimentos de ajuste fino completo con LlamaFactory en un modelo de 3B, donde el coste computacional es asumible en una unica GPU.

## Benchmarks y rendimiento

Unica evaluacion publicada por el autor en la model card:

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| WebShop (validacion tipo verl-agent) | Tasa de exito | 46,1 | 256 episodios, semillas 1000+, 1.000 productos, objetivos sinteticos, 15 pasos, temperatura 0,4 |
| WebShop (validacion tipo verl-agent) | Puntuacion | 67,3 | Mismas condiciones; checkpoint en el paso 5.000 de 5.248 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Tampoco se proporciona la linea base del modelo sin la etapa de *world model*, por lo que no es posible cuantificar la mejora atribuible a IWMmemosim.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo de pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para secuencias de 4.096 tokens.
- En cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits: alrededor de 2 GB.
- GPU recomendadas para bf16: A100 40 GB, H100, L40S, RTX 4090 (24 GB) o RTX 3090 (24 GB) con holgura.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantizacion 4 bits, en GPUs de 8 GB como RTX 3070 o RTX 4060.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y Transformers con safetensors; el autor no documenta ninguna configuracion concreta.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_IWMmemosim (este) | 3,6B | 4.096 | WebShop: 46,1 exito / 67,3 score | llama3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 (declarado) | No evaluado en WebShop en la informacion disponible | llama3.2 | Hugging Face, ampliamente usado |
| Llama-3.2-3B ajustado solo con SFT experto (linea base implicita del experimento) | 3,6B | 4.096 | No disponible | llama3.2 | No publicado como artefacto separado en la informacion disponible |

La comparativa directa con otras alternativas de la misma categoria (agentes para WebShop) no esta disponible en la informacion proporcionada. El modelo base Llama-3.2-3B-Instruct es el unico punto de referencia claro; la diferencia principal es el dominio especializado y la reduccion del contexto efectivo de entrenamiento a 4.096 tokens.

## Limitaciones y advertencias

- Modelo de investigacion con proposito muy especifico (WebShop); su rendimiento fuera de ese dominio no esta evaluado y probablemente degrade respecto al modelo base.
- Riesgo de alucinacion: la etapa de *world model* le ensena a predecir observaciones plausibles, no necesariamente fieles al entorno real, lo que puede producir transiciones inventadas en uso fuera de simulacion.
- El checkpoint es una instantanea en el paso 5.000 de 5.248, no el final del entrenamiento; el autor no publica el checkpoint final.
- Contexto efectivo limitado a 4.096 tokens durante el ajuste, muy por debajo de los 128.000 tokens declarados por Llama 3.2; el comportamiento en contextos largos no esta garantizado.
- Idiomas: no se documenta evaluacion multilingue; el ajuste se realiza sobre datos en ingles (WebShop).
- Licencia llama3.2: permite uso comercial con condiciones (incluida la clausula de usuarios con mas de 700 millones de usuarios mensuales), pero incluye obligaciones de atribucion y de nombrado; conviene revisar el texto completo antes de produccion.
- Sin datos de sesgos, seguridad ni evaluaciones de robustez; no se ha aplicado RLHF ni DPO en este ajuste.
- El repositorio no incluye el estado del optimizador ni scripts de inferencia; solo pesos, configuracion y hashes en `resume/`.
- Numero de descargas y likes muy bajo (28 y 0): no hay evidencia de uso en produccion ni validacion independiente de los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_IWMmemosim_bs4_WM.4728.4728_IL.5000.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience (documentos citados: `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`)
- Dataset de referencia: osunlp/early-experience (split `webshop/expert_sft.jsonl`)
- Framework de evaluacion citado: verl-agent (validacion WebShop)

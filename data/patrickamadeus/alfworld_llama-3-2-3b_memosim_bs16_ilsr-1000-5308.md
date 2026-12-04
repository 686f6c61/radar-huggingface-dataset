# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1000.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus, orientado a la resolucion de tareas de agente en entornos de hogar simulados del benchmark ALFWorld (TextWorld). No es un modelo de proposito general nuevo, sino un checkpoint intermedio de un entrenamiento supervisado (SFT) que combina filas expertas del dataset early-experience con filas de reflexion generadas por un modelo mayor (Qwen3.8-27B-FP8) y filtradas mediante simulación MemoSim.

El checkpoint corresponde al paso 1.000 de un calendario de 5.308 pasos, es decir, aproximadamente 0,38 epocas sobre 42.461 filas de entrenamiento. Se publica como snapshot intermedio: los pesos estan disponibles, pero el estado del optimizador permanece en la maquina de entrenamiento. La relevancia actual reside en su caracter experimental: documenta una receta concreta (MemoSim + ILSR) para inducir comportamiento de agente en un modelo de 3.600 millones de parametros, con un resultado declarado de 79,7 de exito en 128 episodios del split seen de ALFWorld.

Al tratarse de un fine-tune de Llama-3.2-3B-Instruct, hereda la arquitectura transformer decoder-only del modelo base, su ventana de contexto de 128.000 tokens y su licencia Llama 3.2. El modelo no incluye pipeline declarado ni idiomas explicitos en la model card; su uso previsto es la investigacion en agentes y no el despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; el modelo base soporta hasta 128.000 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (heredados del modelo base; la model card no los declara) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Paso de entrenamiento | 1.000 de 5.308 (snapshot intermedio) |
| Benchmark objetivo | ALFWorld (TextWorld) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer decoder-only con atencion por grupos (GQA) y RoPE, sin modificaciones estructurales respecto al base. El entrenamiento se realizo con LlamaFactory en modo SFT, learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0.

La receta combina dos fuentes de datos mezcladas y barajadas: 21.335 filas expertas liberadas de osunlp/early-experience (alfworld/expert_sft.jsonl) y 21.126 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (variante r2), filtradas posteriormente con el modelo base segun las decisiones D-108 y D-128 del proyecto. El batch efectivo es de 16 filas por paso, y el checkpoint publicado corresponde al paso 1.000 de 5.308, lo que equivale a 0,38 epocas sobre las 42.461 filas totales. La innovacion metodologica es el uso de resultados simulados (MemoSim) para generar datos de reflexion de agente sin interaccion real con el entorno.

## Capacidades

- Generacion de texto y razonamiento de agente en tareas de hogar simuladas (ALFWorld): localizar, tomar, calentar, limpiar, examinar objetos mediante comandos de texto.
- Planificacion multi-paso con reflexion: el entrenamiento incluye filas de reflexion sobre alternativas y resultados simulados, lo que induce comportamiento de correccion de trayectoria.
- Seguimiento de instrucciones en formato TextWorld (comandos de accion y observaciones).
- Razonamiento de sentido comun aplicado a entornos domesticos simulados.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct (generacion, codigo basico, matematicas simples), aunque no son el objetivo del ajuste y pueden haberse degradado.
- Soporte de tool calling y function calling: no disponible de forma especifica en la model card; solo lo que herede del base.
- Capacidades multilingues: no declaradas; dependen del modelo base.
- Modo thinking: no disponible.

## Casos de uso

- Investigacion en agentes basados en texto: usar el modelo como policy para resolver episodios de ALFWorld y comparar recetas de SFT (expertas frente a expertas + reflexion simulada). Es su proposito declarado y el escenario donde se midio el 79,7 de exito.
- Reproduccion de experimentos: el repo incluye `resume/` con la configuracion exacta, hashes del dataset y commit de git, lo que permite reproducir el entrenamiento y auditar la receta MemoSim.
- Generacion de datos de reflexion: el modelo puede emplearse para producir trayectorias y auto-reflexiones en entornos TextWorld que alimenten posteriores ciclos de SFT.
- Evaluacion de tecnicas de simulacion de experiencia (MemoSim): sirve como punto de comparacion frente a checkpoints de otras ramas del mismo proyecto.
- Estudio de degradacion por fine-tune: al ser un snapshot intermedio de un modelo generalista, permite medir cuanto se especializa y cuanto pierde en tareas generales a lo largo del calendario.
- Base para ajustes posteriores en dominios de agentes: partir de este checkpoint para tareas de planificacion en entornos de texto distintos de ALFWorld, con la cautela de que el sesgo hacia comandos de hogar es fuerte.
- Docencia y experimentacion con modelos de 3B en hardware modesto: el tamano permite iterar en una sola GPU consumer con cuantizacion, aunque el autor no publica versiones GGUF.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 79,7 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en el update 1.000 de 5.308 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 7,2 GB solo para pesos, mas activaciones y cache KV; con contexto de 4.096 tokens y batch pequeno, aproximadamente 10-14 GB.
- VRAM estimada en cuantizacion de 8 bits: unos 4 GB para pesos; en 4 bits, unos 2,5 GB.
- GPU recomendadas: A100 o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o L40S para inferencia en bf16.
- Cabe en GPU consumer: si, en tarjetas con 12 GB o mas en bf16 con contexto moderado; en 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son viables tras convertir los pesos a los formatos correspondientes; el autor solo publica safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1000.5308 | 3,6 B | 4.096 en entrenamiento | 79,7 | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 | no disponible | llama3.2 | Hugging Face |
| Otros checkpoints del proyecto imagined-experience | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.000 de 5.308, no al modelo final; el rendimiento puede diferir del estado al terminar el calendario.
- Especializacion estrecha: entrenado exclusivamente para ALFWorld/TextWorld; su comportamiento fuera de ese dominio puede degradarse respecto al modelo base.
- Datos de reflexion generados por un modelo distinto (Qwen3.8-27B-FP8) y filtrados con el propio base: riesgo de sesgos y errores heredados de ese proceso.
- Riesgo de alucinacion en comandos de accion: el modelo puede emitir acciones no validas en el entorno si se usa fuera de la distribucion de entrenamiento.
- Idiomas no declarados: aunque el base es multilingue, el ajuste se realizo sobre datos en ingles de ALFWorld, lo que probablemente reduce el rendimiento en castellano.
- Contexto de entrenamiento limitado a 4.096 tokens: aunque el base soporta 128.000, el ajuste no se realizo con ventanas largas y el comportamiento en contextos mayores no esta validado.
- Licencia llama3.2: uso comercial sujeto a los terminos de la licencia Llama 3.2, incluida la politica de uso aceptable y los requisitos de atribucion.
- Sin pipeline declarado ni cuantizaciones publicadas: requiere conversion manual para llama.cpp, Ollama o vLLM.
- Repositorio sin descargas ni likes: no hay evidencia de validacion externa ni de uso en produccion.
- El estado del optimizador no se publica, lo que impide reanudar el entrenamiento exactamente desde este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.1000.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Benchmark ALFWorld: no disponible en la informacion proporcionada
- Paper de ALFWorld: no disponible en la informacion proporcionada

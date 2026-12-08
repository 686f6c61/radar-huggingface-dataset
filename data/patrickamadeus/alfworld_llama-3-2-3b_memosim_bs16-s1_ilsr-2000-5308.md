# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.2000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.2000.5308 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo esta especializado en la resolucion de tareas de hogar del benchmark ALFWorld (TextWorld), un entorno de agentes textuales donde el modelo debe navegar entre habitaciones, manipular objetos y completar instrucciones de alto nivel en multiples pasos. No es un modelo de proposito general, sino un checkpoint de investigacion orientado a evaluar estrategias de entrenamiento con simulacion de memoria (MemoSim) sobre un modelo pequeno.

El nombre codifica el linaje experimental: se parte del Instruct de Llama 3.2 3B y se aplica un SFT con LlamaFactory sobre una mezcla de filas expertas y filas de reflexion generadas por un modelo mayor (Qwen3.8-27B-FP8) y filtradas con el propio modelo base. El checkpoint publicado corresponde al paso 2.000 de un schedule de 5.308 pasos, es decir, aproximadamente 0,75 epocas sobre 42.461 filas, con un tamano de lote efectivo de 16 filas por actualizacion.

Su relevancia es acotada: sirve como referencia reproducible para quien investigue agentes LLM en entornos textuales, comparacion de recetas de datos sinteticos y el efecto de la simulacion de resultados en el entrenamiento. No esta pensado para uso en produccion ni para tareas fuera de ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion causal estandar, sin mecanismos MoE ni estado recurrente. El ajuste es completo (no LoRA), con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, AdamW 8-bit paginado, longitud maxima de 4.096 tokens y semilla 0.

El entrenamiento consta de una unica etapa de SFT con LlamaFactory sobre 42.461 filas: 21.335 filas expertas liberadas del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) mas 21.126 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas despues con el modelo base. El checkpoint publicado es una instantanea en el paso 2.000 de un schedule de 5.308 pasos, por lo que los pesos no corresponden a un entrenamiento finalizado. La innovacion metodologica es el uso de MemoSim para simular las consecuencias de acciones alternativas y generar datos de reflexion que se mezclan con las trayectorias expertas.

## Capacidades

- Generacion de texto y razonamiento secuencial en entornos textuales de multiples pasos.
- Planificacion y ejecucion de acciones de agente en ALFWorld: navegacion entre habitaciones, localizacion y manipulacion de objetos, cumplimiento de instrucciones compuestas.
- Formato de interaccion de agente con observaciones, acciones y reflexiones, heredado de la receta de datos de entrenamiento.
- Capacidades residuales del modelo base Llama 3.2 3B Instruct (generacion general, codigo basico, matematicas simples), aunque degradadas por el ajuste especializado.
- Soporte de tool calling: no documentado en la informacion disponible.
- Capacidades multimodales o de audio: no disponibles.
- Modo thinking explicito: no documentado; el entrenamiento usa filas de reflexion, pero no se especifica un formato de etiquetas think.

## Casos de uso

- Investigacion en agentes LLM textuales: reproducir el checkpoint para comparar recetas de SFT con datos expertos frente a datos expertos mas reflexiones simuladas en ALFWorld.
- Evaluacion de simulacion de memoria: usar el modelo como sujeto de prueba para medir como MemoSim afecta la tasa de exito en tareas de hogar con horizonte largo.
- Generacion de datos sinteticos de agente: emplear el modelo para producir trayectorias y reflexiones que alimenten pipelines de destilacion o filtrado en dominios TextWorld.
- Baseline en articulos academicos: servir de referencia de 3B parametros frente a modelos mayores en benchmarks de agentes textuales, con la ventaja de caber en una sola GPU.
- Estudio de checkpoints intermedios: analizar el rendimiento en el paso 2.000 frente al schedule completo para entender la dinamica de convergencia del SFT.
- Pruebas de robustez y alineacion: examinar el comportamiento del modelo en episodios con acciones invalidas o instrucciones ambiguas dentro de ALFWorld.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en update 2000 de 5308 | exito 78,9 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general para este checkpoint.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para inferencia con contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluacion por lotes; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en bf16 y en tarjetas con 8 GB usando cuantizacion.
- Opciones de despliegue: vLLM y TGI para servido; llama.cpp y Ollama requieren conversion previa a GGUF, no incluida en el repo; transformers con LlamaFactory para evaluacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B + MemoSim) | 3,6 B | 4.096 | 78,9 (128 episodios) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K | no disponible | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de mayor tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con el modelo base no es posible porque la informacion proporcionada no incluye su resultado en ALFWorld con la misma configuracion de evaluacion. No se dispone de datos de otros checkpoints de la misma familia MemoSim para contrastar.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 5.308): los pesos no representan el modelo final del schedule y su rendimiento puede mejorar con el entrenamiento completo.
- Especializacion estrecha: el ajuste esta orientado a ALFWorld y el rendimiento en tareas generales de lenguaje, codigo o matematicas puede ser inferior al del Llama 3.2 3B Instruct original.
- Riesgo de alucinacion en la generacion de acciones y reflexiones, especialmente fuera de la distribucion de TextWorld.
- El resultado de 78,9 se obtiene con una configuracion concreta (128 episodios, 50 pasos, temperatura 0,4); no debe extrapolarse a otras condiciones de evaluacion.
- Idiomas soportados no documentados; el entrenamiento se realiza sobre datos en ingles de ALFWorld.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Llama 3.2, que imponen restricciones y obligaciones de atribucion.
- Ausencia de datos de sesgo, evaluaciones de seguridad y quantizaciones publicadas; el repo solo contiene safetensors.
- El nombre del modelo incluye referencias a un modelo generador (Qwen3.8-27B-FP8) cuyas condiciones de uso deben verificarse si se reutilizan los datos derivados.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.2000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio de evaluacion mencionado (verl-agent): no disponible como enlace en la informacion proporcionada
- Paper de ALFWorld: no disponible como enlace en la informacion proporcionada

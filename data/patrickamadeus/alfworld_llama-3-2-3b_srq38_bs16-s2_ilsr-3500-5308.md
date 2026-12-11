# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.3500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.3500.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario patrickamadeus, orientado especificamente a la resolucion de tareas del benchmark ALFWorld (entornos domesicos de TextWorld). No es un modelo de proposito general, sino un artefacto de investigacion producido dentro del repositorio `patrickamadeus/imagined-experience`, cuyo objetivo es evaluar tecnicas de aprendizaje por experiencia imaginada (reflexiones generadas por un modelo profesor y filtradas por resultados reales).

El checkpoint publicado corresponde al paso 3.500 de un schedule de 5.308 pasos, lo que equivale a 1,32 epocas sobre un conjunto de 42.457 filas (21.335 filas expertas del dataset `osunlp/early-experience` mas 21.122 filas de reflexion generadas por Qwen3.8-27B-FP8). Los pesos se publican unicamente como snapshot intermedio; el estado del optimizador permanece en la maquina de entrenamiento. El modelo obtiene un 84,4 % de exito en 128 episodios del split visto de ALFWorld, un resultado notable para un modelo de 3.600 millones de parametros.

Su relevancia es acotada: sirve como referencia reproducible para investigacion en agentes LLM sobre entornos textuales y para comparar estrategias de SFT con datos de reflexion. No esta pensado para uso en produccion general ni para tareas fuera de ALFWorld.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo del modelo base no especificado en la informacion disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (el modelo base Llama 3.2 soporta oficialmente 8 idiomas, pero no se documenta en esta ficha) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Checkpoint | paso 3.500 de 5.308 |
| Fecha de creacion | 2026-12-08 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.2 de 3.600 millones de parametros en configuracion decoder-only con atencion causal estandar. El ajuste es un full fine-tune (no LoRA ni adaptadores), realizado con LlamaFactory en SFT, con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precision bf16, optimizador paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 2. El batch efectivo es de 16 filas por paso (una actualizacion del optimizador por paso).

El dataset de entrenamiento combina dos fuentes: 21.335 filas expertas liberadas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) y 21.122 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas posteriormente con el modelo base (decisiones D-108 y D-122 del repositorio de origen). Ambas fuentes se mezclan y barajan en una unica etapa denominada ILSR. La innovacion metodologica principal es el uso de reflexiones sinteticas verificadas contra resultados reales del entorno, en lugar de solo trayectorias expertas.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas domesicas de ALFWorld (TextWorld).
- Planificacion multi-paso y razonamiento secuencial dentro de episodios de agente textual.
- Aprendizaje de politicas de accion a partir de trayectorias expertas y reflexiones sinteticas.
- Ejecucion de acciones en entornos textuales con observaciones y recompensas.
- No se documenta soporte de tool calling ni function calling generico.
- No se documenta soporte multimodal (vision, audio).
- Capacidades multilingues: no disponibles en la informacion proporcionada (heredadas del modelo base, no verificadas).
- No se documenta modo de pensamiento explicito ni etiquetas think.

## Casos de uso

- Investigacion en agentes LLM sobre entornos textuales: el modelo sirve como baseline reproducible para comparar tecnicas de SFT con datos de reflexion frente a SFT solo con expertos, usando ALFWorld como banco de pruebas estandar.
- Evaluacion de estrategias de aprendizaje por experiencia imaginada: permite reproducir el resultado del 84,4 % de exito en el split visto y analizar el efecto del filtrado de reflexiones con el modelo base.
- Estudio de eficiencia de modelos pequenos en tareas de agente: con 3,6 B de parametros y un contexto de 4.096 tokens, es adecuado para experimentos con presupuesto de computo limitado en una sola GPU.
- Ablaciones sobre datos de entrenamiento: al estar disponible el checkpoint intermedio (paso 3.500 de 5.308), se puede analizar la curva de aprendizaje y la contribucion de cada fuente de datos.
- Generacion de trayectorias sinteticas para destilacion: el modelo puede producir acciones y reflexiones en ALFWorld que sirvan como datos para entrenar modelos mas pequenos o para aumentar el dataset.
- Reproduccion de experimentos academicos: el repositorio incluye hashes de dataset y commit de git, lo que facilita la replicacion exacta del entrenamiento en un entorno controlado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld (split visto, 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4) | Tasa de exito | 84,4 % |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. No se ofrecen comparaciones numericas con modelos alternativos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 12 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (aunque no se publican pesos cuantizados oficialmente).
- GPU recomendadas: A100 (40/80 GB) o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversion a GGUF), Ollama (previa conversion), transformers con PyTorch.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este modelo) | 3,6 B | 4.096 (entrenamiento) | 84,4 % (split visto) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,6 B | 128 K (nativo) | no disponible | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de referencia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos ajustados a ALFWorld en la informacion proporcionada para establecer una comparacion cuantitativa rigurosa. La comparacion con el modelo base es cualitativa: este checkpoint esta especializado en ALFWorld y previsiblemente degrada su rendimiento en tareas generales de instruccion.

## Limitaciones y advertencias

- Modelo de proposito muy especifico: entrenado exclusivamente para ALFWorld; su rendimiento en tareas generales de conversacion, codigo o matematicas sera inferior al del modelo base.
- Checkpoint intermedio: los pesos corresponden al paso 3.500 de 5.308, por lo que no representan el modelo final del schedule de entrenamiento.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin el estado guardado en la maquina original.
- Riesgo de alucinacion: como todo LLM, puede generar acciones o reflexiones no validas en el entorno; el filtrado por resultados reales solo se aplico durante la construccion del dataset, no en inferencia.
- Sesgos: no documentados en la model card; se heredan los del modelo base Llama 3.2 y los del dataset `osunlp/early-experience`.
- Limitaciones de idioma: no se documenta el comportamiento multilingue; el entrenamiento se realizo sobre datos en ingles de ALFWorld.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere aceptar los terminos de Meta; no es una licencia open source permisiva.
- Contexto limitado a 4.096 tokens durante el entrenamiento: aunque el modelo base soporta contextos mayores, el ajuste puede degradar el rendimiento mas alla de esa longitud.
- Sin garantias de produccion: es un artefacto de investigacion con 22 descargas y 0 likes; no hay validacion externa ni mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.3500.5308
- Repositorio de origen: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Documentacion de la convencion de nombres: `HF_UPLOAD.md` en el repositorio de origen
- Diseno del experimento: `report/DESIGN.md` (Amendment 2026-11-30) en el repositorio de origen
- Decisiones tecnicas: `report/DECISIONS.md` (D-107, D-108, D-122) en el repositorio de origen

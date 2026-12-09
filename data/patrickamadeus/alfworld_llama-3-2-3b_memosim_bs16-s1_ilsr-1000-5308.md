# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.1000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.1000.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, desarrollado por el usuario patrickamadeus, orientado a la resolucion de tareas de hogar en el entorno ALFWorld (TextWorld). No se trata de un modelo de proposito general, sino de un checkpoint experimental de investigacion dentro de una linea de trabajo sobre agentes que razonan con memoria simulada (MemoSim) y aprendizaje por imitacion con reflexion (ILSR, imitation learning with self-reflection).

El modelo parte de la arquitectura Llama 3.2 de 3.600 millones de parametros (3.606.752.256 segun los pesos en safetensors) y se entrena mediante SFT con LlamaFactory sobre una mezcla de trayectorias expertas y filas de reflexion generadas por un modelo profesor (Qwen3.8-27B-FP8). El checkpoint publicado corresponde al paso 1.000 de un schedule de 5.308 pasos, es decir, aproximadamente 0,38 epocas sobre 42.461 filas, por lo que los pesos son una instantanea intermedia y no el resultado final del entrenamiento.

Su relevancia es acotada pero clara para quien investiga agentes embodied y planificacion multi-paso: reporta un 83,6% de exito en 128 episodios del split seen de ALFWorld, un dato competitivo para un modelo de 3B en una tarea de manipulacion textual con acciones discretas. La licencia Llama 3.2 y el formato safetensors facilitan su reutilizacion, aunque su naturaleza de snapshot intermedio y la ausencia de documentacion adicional limitan su uso directo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo del base Llama 3.2 3B: 128.000 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16) |
| Idiomas soportados | no disponibles (el base soporta 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes; el fine-tune no documenta idiomas) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct sin modificaciones estructurales: transformer decoder-only denso con atencion por grupos (GQA) y RoPE, entrenado originalmente por Meta con un contexto nativo de 128.000 tokens. El fine-tune es completo (no LoRA ni adaptadores), con learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0, ejecutado con LlamaFactory.

El dataset de la etapa 1 (ILSR) combina 21.335 filas expertas liberadas de ALFWorld (osunlp/early-experience, alfworld/expert_sft.jsonl) con 21.126 filas de reflexion escritas por Qwen3.8-27B-FP8 a partir de alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas con el modelo base. El entrenamiento usa 16 filas efectivas por paso, lo que da 42.461 filas en total y 5.308 pasos planificados; el checkpoint publicado es el paso 1.000, equivalente a 0,38 epocas. La innovacion metodologica esta en el pipeline de datos (reflexion sintetica filtrada y simulacion de consecuencias), no en la arquitectura.

## Capacidades

- Generacion de texto y razonamiento multi-paso en el dominio de tareas de hogar de ALFWorld (TextWorld): navegacion, busqueda de objetos, manipulacion y transformacion (calentar, enfriar, limpiar, examinar).
- Planificacion de secuencias de acciones discretas condicionadas por observaciones textuales del entorno.
- Aprendizaje por imitacion de trayectorias expertas y de reflexiones sinteticas sobre alternativas de accion.
- Soporte de tool calling / function calling: heredado del modelo base Llama 3.2 Instruct, no validado especificamente en este fine-tune.
- Capacidades de agente: si, el modelo esta entrenado para actuar como policy en un bucle de agente con observaciones y acciones.
- Capacidades multilingues: no documentadas para el fine-tune; el base soporta varios idiomas, pero el ajuste se ha hecho sobre datos en ingles de ALFWorld.
- Capacidades especiales: no se documenta modo thinking explicito; las etiquetas think del base pueden no estar calibradas tras el fine-tune.

## Casos de uso

- Investigacion en agentes embodied textuales: usar el modelo como policy de referencia en ALFWorld para comparar metodos de memoria simulada (MemoSim) frente a baselines, gracias a su 83,6% de exito en el split seen.
- Generacion de datos de reflexion: emplear el modelo para producir alternativas de accion y trayectorias sinteticas que alimenten pipelines de imitation learning con filtrado posterior por un modelo mayor.
- Evaluacion de tecnicas de SFT con LlamaFactory: el checkpoint sirve como ejemplo reproducible de full fine-tune con bf16, AdamW 8-bit y scheduler coseno sobre un dataset mixto experto/reflexion.
- Baseline de modelos pequenos para tareas de planificacion: con 3,6B parametros y contexto de 4.096 tokens, es adecuado para experimentos con recursos limitados en una sola GPU.
- Estudio de snapshots intermedios: al ser el paso 1.000 de 5.308, permite analizar la evolucion del rendimiento a lo largo del entrenamiento y comparar con checkpoints posteriores.
- Prototipado de asistentes de instrucciones de hogar en entornos simulados: integrable en entornos tipo TextWorld para validar bucles observacion-accion antes de pasar a robots reales.
- Fine-tuning posterior en dominios especificos: al estar en safetensors y con licencia Llama 3.2, puede servir de punto de partida para ajustes en tareas de planificacion similares.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 83,6 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos del update 1000 de 5308 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contexto corto (4.096 tokens).
- VRAM estimada en cuantizacion 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no publicadas por el autor, estimaciones a partir del tamano).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090 o L40S para inferencia en bf16; RTX 4070 Ti / 4080 para cuantizaciones 8 o 4 bits.
- Cabe en GPU consumer: si, en RTX 3090/4090 en bf16 y en GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), Transformers con accelerate.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6B | 4.096 (entrenamiento) | 83,6% | llama3.2 | Hugging Face, safetensors |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | no disponible (no entrenado para ALFWorld) | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de referencia (p. ej. variantes de osunlp/early-experience) | variable | variable | no disponible en la informacion proporcionada | variable | Hugging Face |

No se dispone de datos comparativos adicionales de benchmarks en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.308), no el modelo final del schedule; el rendimiento puede mejorar o degradarse en pasos posteriores.
- Entrenado exclusivamente sobre datos de ALFWorld en ingles; el rendimiento fuera de ese dominio o en otros idiomas no esta documentado y probablemente sea deficiente.
- Contexto de entrenamiento limitado a 4.096 tokens, muy por debajo del contexto nativo de 128.000 del base; el modelo puede no generalizar bien a entradas mas largas.
- Riesgo de alucinacion en la generacion de acciones no validas para el entorno; el bucle del agente debe validar las acciones contra el simulador.
- Sesgos: no documentados por el autor; hereda los sesgos del modelo base y de los datos sinteticos generados por Qwen3.8-27B-FP8.
- Licencia Llama 3.2: permite uso comercial con condiciones (atribucion "Built with Llama", politica de uso aceptable y restricciones para entidades con mas de 700 millones de usuarios mensuales); revisar el texto completo antes de desplegar.
- Sin model card detallada, sin pipeline declarado y con solo 37 descargas y 1 like: madurez y soporte comunitario muy limitados.
- No se documentan cuantizaciones oficiales; cualquier GGUF o AWQ seria una conversion de terceros no validada.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.1000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto de referencia: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (entorno y benchmark): https://github.com/alfworld/alfworld
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/

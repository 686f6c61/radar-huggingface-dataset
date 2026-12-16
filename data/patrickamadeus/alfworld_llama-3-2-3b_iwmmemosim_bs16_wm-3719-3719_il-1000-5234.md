# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.1000.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` sobre tareas de ALFWorld (TextWorld), publicado por el usuario de Hugging Face `patrickamadeus` dentro del proyecto `imagined-experience`. El modelo forma parte de un experimento de ablacion sobre "imagined experience" (IWM, *imagined world model*) en el que se entrena primero con transiciones sinteticas de mundo (pares estado-accion a observacion siguiente) y despues con trayectorias expertas de ALFWorld.

Concretamente, este repositorio contiene los pesos en el paso 1.000 de una segunda etapa de 5.234 pasos de SFT sobre 21.335 filas expertas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), inicializados desde una primera etapa de 3.719 pasos sobre 59.495 filas de modelado de mundo. El modelo tiene 3.606.752.256 parametros (3,6 B) en formato safetensors, con una longitud maxima de entrenamiento de 4.096 tokens y una tasa de exito reportada de 69,5 en 128 episodios del split *seen* de ALFWorld.

Su relevancia es acotada: no es un modelo de proposito general, sino un artefacto de investigacion reproducible para estudiar si el preentrenamiento con transiciones imaginadas mejora el rendimiento de agentes en entornos de texto. La model card documenta configuracion, hashes de dataset y commit de git, lo que facilita la replicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B no disponible en la informacion |
| Tipos de cuantizacion | No disponible (repo en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponible en la model card; hereda los del modelo base Llama 3.2 |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only con 3,6 B de parametros. El entrenamiento se realizo con LlamaFactory en modalidad SFT, con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precision bf16, AdamW 8-bit paginado, longitud maxima de 4.096 tokens y semilla 0.

El proceso consta de dos etapas encadenadas. La primera (etiquetada `WM.3719.3719`) entrena un modelo de mundo sobre 59.495 filas que mapean (estado, accion) a la siguiente observacion, combinando transiciones expertas reales con alternativas generadas por Llama-3.2-3B-Instruct mediante MemoSim r2 (descrito en la model card como Qwen3.8-27B-FP8 con memoria completa). Se ejecutaron 3.719 pasos, equivalentes a 1,00 epoca con batch efectivo de 16. La segunda etapa (`IL.1000.5234`) parte de esos pesos y entrena sobre 21.335 filas expertas de ALFWorld; el checkpoint publicado corresponde al paso 1.000 de una agenda de 5.234 pasos (0,75 epocas). El estado del optimizador no se publica en el Hub.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas domesticas de ALFWorld (TextWorld): el modelo ha sido entrenado especificamente para emitir acciones y observaciones en ese entorno.
- Capacidad de modelado de mundo: la primera etapa le ensena a predecir la siguiente observacion dado un estado y una accion, lo que puede aprovecharse para planificacion con rollouts internos.
- Ejecucion de tareas de agente en un entorno de texto con horizonte de 50 pasos (segun la evaluacion reportada).
- Hereda las capacidades conversacionales basicas de Llama-3.2-3B-Instruct, aunque el ajuste fino puede haber degradado parcialmente su comportamiento fuera de dominio (no hay evaluacion que lo cuantifique).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en agentes de texto: el modelo sirve como punto de comparacion en ablaciones sobre "imagined experience", ejecutando episodios de ALFWorld con 50 pasos y temperatura 0,4 para medir tasa de exito frente a un baseline sin etapa de modelado de mundo.
- Planificacion con modelo de mundo interno: al haber sido entrenado con pares (estado, accion) a observacion siguiente, puede usarse para simular el resultado de acciones candidatas antes de ejecutarlas en el entorno real, reduciendo interacciones costosas.
- Replicacion de experimentos: la model card incluye configuracion exacta, hashes de dataset y commit de git (`repro/srreal` de `github.com/patrickamadeus/imagined-experience`), lo que permite reproducir el entrenamiento y verificar la tasa de exito reportada.
- Generacion de datos sinteticos de transiciones: el checkpoint intermedio puede emplearse para producir observaciones alternativas en tareas domesticas, alimentando pipelines de aumento de datos para otros agentes.
- Evaluacion de degradacion por ajuste fino: al ser un snapshot en el paso 1.000 de 5.234, permite estudiar curvas de aprendizaje y comparar el equilibrio entre rendimiento en ALFWorld y capacidades generales heredadas de Llama-3.2-3B-Instruct.
- Prototipado de agentes en entornos TextWorld: con 3,6 B de parametros y licencia llama3.2, es viable desplegarlo en una unica GPU consumer para iterar rapidamente sobre politicas de actuacion en tareas de cocina, limpieza o manipulacion de objetos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de exito | 69,5 | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, pesos en el paso 1.000 de 5.234 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB en bf16/fp16 (pesos de 3,6 B a 2 bytes por parametro) mas overhead de activaciones y cache KV; en cuantizacion 8-bit rondaria 3,6-4 GB y en 4-bit unos 2-2,5 GB, aunque no se publican variantes cuantizadas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para inferencia en bf16 con lotes grandes; RTX 4090 24 GB y RTX 3090 24 GB son suficientes para bf16 con contexto de 4.096 tokens.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 (RTX 3070/4060 Ti 8 GB en el limite) y en 6-8 GB si se cuantiza a 8-bit o 4-bit.
- Opciones de despliegue: vLLM y TGI para servir en bf16; llama.cpp u Ollama requieren convertir los safetensors a GGUF, paso no documentado en la model card. El formato nativo es safetensors, compatible con Transformers y LlamaFactory.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMmemosim) | 3,6 B | 4.096 (entrenamiento) | 69,5 (seen, 128 episodios) | llama3.2 | Hugging Face, 24 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128.000 tokens (nativo) | No disponible | llama3.2 | Hugging Face, ampliamente usado |
| Alternativas de agentes para ALFWorld (p. ej. variantes de 7 B ajustadas) | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, ya que la informacion proporcionada no incluye resultados de modelos competidores en ALFWorld. Cualquier comparacion numerica con otros agentes requeriria ejecutar la misma evaluacion (128 episodios, semillas 1000+, 50 pasos, temperatura 0,4).

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.234), no el modelo final de la agenda de entrenamiento; el rendimiento puede mejorar o degradarse en pasos posteriores.
- El ajuste fino es especifico de ALFWorld; fuera de ese dominio el comportamiento puede degradarse respecto a Llama-3.2-3B-Instruct, y no hay evaluacion que lo mida.
- Riesgo de alucinacion en observaciones simuladas: el modelado de mundo se entreno parcialmente con transiciones generadas por otro modelo (MemoSim r2), lo que puede introducir sesgos y errores sistematicos en las predicciones de siguiente observacion.
- La tasa de exito de 69,5 se midio sobre solo 128 episodios del split seen; la varianza es alta y no hay datos del split unseen.
- Licencia llama3.2: permite uso comercial bajo condiciones (incluida la politica de uso aceptable de Meta y obligaciones de atribucion); es necesario revisar el texto completo antes de desplegar en produccion.
- No se publican el estado del optimizador ni variantes cuantizadas; el tamano del repo (7,2 GB) es mayor que el de los pesos en bf16, por lo que conviene inspeccionar el contenido antes de descargar.
- Idiomas soportados no documentados en la model card; se asume la herencia del modelo base, sin verificacion.
- 24 descargas y 0 likes indican un artefacto de investigacion sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.1000.5234
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience (archivo `alfworld/expert_sft.jsonl`)
- Referencia de evaluacion: verl-agent (validacion de ALFWorld, semillas 1000+)

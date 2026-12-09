# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4000.5308

## Resumen
Este modelo es un fine-tune completo de meta-llama/Llama-3.2-3B-Instruct desarrollado por el usuario patrickamadeus, orientado especificamente a tareas de agentes embodied en entornos de texto. El objetivo es resolver ALFWorld, un benchmark de tareas domesticas de tipo TextWorld en el que un agente debe navegar por habitaciones, manipular objetos y completar instrucciones de alto nivel mediante comandos textuales. El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 y conserva sus 3.606.752.256 parametros, pero ha sido reentrenado con un pipeline de SFT que combina trayectorias expertas con filas de reflexion generadas sinteticamente.

La relevancia de esta ficha es doble. Por un lado, documenta un caso practico de adaptacion de un modelo pequeno (3B) a un dominio de agente con ventana de contexto de 4.096 tokens, alcanzando un 84,4% de exito en el split seen de ALFWorld. Por otro, ilustra una metodologia concreta (MemoSim) para generar datos de entrenamiento a partir de simulaciones de resultados alternativos, lo que puede interesar a quienes trabajan en RLHF ligero o en sintesis de datos para agentes. El checkpoint publicado corresponde al paso 4.000 de un schedule de 5.308, es decir, un snapshot intermedio y no el modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2-3B no especificado en la informacion |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un fine-tune completo (no LoRA) de Llama-3.2-3B-Instruct, un transformer decoder-only con atencion causal estandar. El entrenamiento se realizo con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, bf16, AdamW 8-bit paginado, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo fue de 16 filas por paso, y cada paso corresponde a una actualizacion del optimizador.

La innovacion metodologica es MemoSim, el brazo de entrenamiento que da nombre al checkpoint. La etapa 1 (ILSR.4000.5308) mezcla y baraja 21.335 filas expertas liberadas del dataset osunlp/early-experience (alfworld/expert_sft.jsonl) con 21.126 filas de reflexion escritas por Qwen3.8-27B-FP8 a partir de las alternativas generadas por el propio modelo base y sus resultados simulados con MemoSim (r2), filtradas posteriormente con el modelo base. En total, 42.461 filas, lo que equivale a 1,51 epocas sobre el paso 4.000 de 5.308. El checkpoint publicado es un snapshot intermedio: los pesos corresponden al paso 4.000 de un schedule que no ha terminado.

## Capacidades
- Generacion de texto y razonamiento en el dominio de tareas domesticas de ALFWorld (navegacion, manipulacion de objetos, secuencias de acciones).
- Planificacion multi-paso en entornos textuales con observaciones parciales.
- Seguimiento de instrucciones de alto nivel y descomposicion en comandos atomicos.
- Razonamiento reflexivo: el entrenamiento incluye filas de reflexion, por lo que el modelo tiende a verbalizar alternativas y evaluar consecuencias antes de actuar.
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion; el modelo base Llama-3.2-3B-Instruct lo soporta, pero no se documenta si el fine-tune lo conserva.
- Capacidades multilingues: no disponibles; el entrenamiento se realizo unicamente con datos en ingles de ALFWorld.
- Modo thinking: no disponible como capacidad separada; las filas de reflexion son parte de los datos de SFT, no un modo de inferencia.

## Casos de uso
- Investigacion en agentes embodied textuales: el modelo sirve como baseline reproducible para experimentos en ALFWorld, con un pipeline de evaluacion documentado (128 episodios, seeds 1000+, 50 pasos, temperatura 0.4) que facilita la comparacion con otros metodos.
- Generacion de datos sinteticos de agente: las filas de reflexion producidas por Qwen3.8-27B-FP8 a partir de alternativas del modelo base pueden reutilizarse para entrenar otros modelos mas pequenos o para aumentar datasets de ALFWorld.
- Estudio de metodologias de sintesis de datos: MemoSim como tecnica de simulacion de resultados permite analizar como afecta la calidad de las reflexiones sinteticas al rendimiento final del agente.
- Prototipado de asistentes de tareas domesticas en texto: el modelo puede integrarse en un simulador de hogar para validar flujos de instrucciones antes de pasar a entornos fisicos o a simuladores 3D.
- Evaluacion de tecnicas de filtrado de datos: el uso del modelo base como filtro de las reflexiones sinteticas es un caso practico para estudiar el impacto del filtrado en la calidad del SFT.
- Educacion y divulgacion: por su tamano (3B) y su licencia Llama 3.2, es adecuado para demostraciones en cursos sobre agentes, RL y sintesis de datos, con requisitos de hardware modestos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| ALFWorld (seen) | Tasa de exito | 84,4 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0.4, pesos en el update 4000 de 5308 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de rendimiento es la tasa de exito en ALFWorld, que no es directamente comparable con benchmarks de conocimiento general.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 7,2 GB en bf16 (pesos), mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contexto de 4.096 tokens.
- GPU recomendadas: A100 40GB, H100 80GB para evaluacion por lotes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia individual sin problemas.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) y, con cuantizacion a 8 bits, en GPUs de 12 GB como la RTX 3060.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF, no incluida en el repo), Ollama (previa conversion), transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4000.5308 | 3,6B | 4.096 (entrenamiento) | 84,4 | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K (nativo) | no disponible | llama3.2 | Hugging Face |
| Otros fine-tunes de ALFWorld sobre Llama-3.2-3B | no disponible | no disponible | no disponible | variable | no disponible |

La comparativa con alternativas especificas de ALFWorld no esta disponible en la informacion proporcionada. El unico punto de referencia solido es el modelo base, del que no se reporta tasa de exito en ALFWorld en esta ficha. Cualquier comparacion cuantitativa con otros fine-tunes requeriria datos externos no incluidos.

## Limitaciones y advertencias
- Checkpoint intermedio: los pesos corresponden al paso 4.000 de 5.308, por lo que el modelo no ha completado su schedule de entrenamiento y su rendimiento final podria diferir.
- Dominio muy restringido: entrenado exclusivamente con datos de ALFWorld en ingles; el rendimiento fuera de tareas domesticas textuales sera probablemente pobre.
- Idiomas: no se documenta soporte multilingue; el entrenamiento fue en ingles, por lo que el uso en castellano no esta validado.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar objetos, ubicaciones o comandos no validos en el entorno; en un agente real esto puede provocar bucles o acciones invalidas.
- Sesgos: no se documentan evaluaciones de sesgo; al derivar de Llama 3.2, hereda los sesgos del modelo base, agravados por el dominio estrecho de entrenamiento.
- Licencia llama3.2: permite uso comercial con condiciones (atribucion, restricciones de uso aceptable, limite de 700 millones de usuarios mensuales para el titular de la licencia); es necesario revisar los terminos completos antes de desplegar en produccion.
- Sin datos de cuantizacion ni formatos GGUF en el repo: el despliegue en llama.cpp u Ollama requiere conversion manual y validacion de calidad.
- El pipeline de evaluacion (128 episodios, temperatura 0.4) es limitado; la varianza de la tasa de exito no se reporta, por lo que la comparacion con otros metodos debe hacerse con cautela.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience (archivo alfworld/expert_sft.jsonl)
- Repositorio de evaluacion mencionado (verl-agent): https://github.com/volcengine/verl
- Framework de entrenamiento (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Benchmark ALFWorld: https://alfworld.github.io/

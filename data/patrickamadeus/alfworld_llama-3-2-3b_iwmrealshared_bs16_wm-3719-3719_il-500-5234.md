# patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.500.5234

## Resumen

Checkpoint intermedio de un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` sobre el entorno ALFWorld (tareas domésticas de TextWorld), publicado por el usuario patrickamadeus en el marco de su proyecto `imagined-experience`. El modelo corresponde al paso 500 de un plan de 5.234 actualizaciones de una segunda etapa de entrenamiento supervisado (SFT) sobre 21.335 filas expertas, tras una primera etapa de 3.719 pasos sobre 59.495 filas de "world model" que modelan transiciones (estado, acción) -> siguiente observación.

Es relevante porque documenta un experimento reproducible de entrenamiento de agentes sobre ALFWorld con un modelo de 3,6 mil millones de parámetros, incluyendo la receta exacta (LlamaFactory SFT, lr 1e-5, bf16, contexto de 4.096 tokens) y un resultado medido de 67,2% de éxito en 128 episodios del split visto. No es un modelo generalista: es una instantánea de investigación pensada para evaluar el efecto de las etapas de world model e imitación en el rendimiento como agente en ALFWorld.

El repositorio ocupa 7,2 GB y contiene únicamente los pesos en formato safetensors; el estado del optimizador no se publica. La licencia heredada es `llama3.2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 (3,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (contexto nativo de Llama 3.2 3B: 128K, no verificado en este ajuste) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponibles (heredados de Llama-3.2-3B-Instruct; no se documenta evaluacion multilingue) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Paso del checkpoint | 500 de 5.234 (etapa 2, IL) |
| Descargas / likes | 32 / 0 |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un ajuste fino completo con LlamaFactory SFT, sin congelar pesos. La receta declarada es: learning rate 1e-5, scheduler coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento se organiza en dos etapas secuenciales:

| Etapa | Etiqueta | Filas | Epochs | Pasos | Inicializacion |
|---|---|---|---|---|---|
| 1 | WM.3719.3719 | 59.495 | 1,00 | 3.719 de 3.719 (completa) | Llama-3.2-3B-Instruct |
| 2 | IL.500.5234 | 21.335 | 0,37 | 500 de 5.234 (snapshot intermedio) | Pesos de la etapa 1 |

Las filas de la etapa 1 son transiciones de world model (estado + acción -> siguiente observación), mezclando transiciones expertas con la observación real y alternativas propuestas por Llama-3.2-3B-Instruct junto con el resultado que devolvió el entorno real. Las filas de la etapa 2 provienen del conjunto experto publicado `osunlp/early-experience` (`alfworld/expert_sft.jsonl`). El batch efectivo es de 16 filas por paso (una actualización de optimizador por paso). El checkpoint publicado es una instantánea a mitad de la etapa 2, no el modelo final del plan.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados de Llama-3.2-3B-Instruct.
- Actuacion como agente en ALFWorld: interpretacion de observaciones textuales del entorno y emision de acciones validas para completar tareas domesticas.
- Razonamiento de tipo world model: prediccion de la siguiente observacion a partir de un estado y una accion, aprendida en la etapa 1 del entrenamiento.
- Soporte de tool calling / function calling: no documentado en la model card (no verificable en este checkpoint).
- Razonamiento multi-paso: si, orientado a episodios de hasta 50 pasos en ALFWorld.
- Capacidades multilingues: no documentadas.
- Capacidades especiales: ninguna adicional (sin vision, audio ni modo de razonamiento explicito).

## Casos de uso

- Evaluacion de investigacion en agentes textuales: el checkpoint sirve para reproducir el resultado declarado (67,2% de exito en 128 episodios del split visto de ALFWorld, semillas 1000+, 50 pasos, temperatura 0,4) y comparar el efecto de la etapa de world model frente a SFT puro sobre filas expertas.
- Ablacion de etapas de entrenamiento: al publicarse paso 500 de 5.234, permite medir la curva de aprendizaje de la etapa de imitacion y decidir si el plan completo de 5.234 pasos aporta mejoras frente a esta instantanea intermedia.
- Generacion de datos sinteticos de transiciones: la etapa 1 sugiere que el modelo puede proponer acciones alternativas y predecir su resultado, util para ampliar conjuntos de entrenamiento de agentes con transiciones contrafactuales.
- Prototipado de planificacion en entornos tipo TextWorld: con 4.096 tokens de contexto cabe el historial completo de un episodio de 50 pasos, lo que permite experimentar con politicas de contexto creciente sin truncar.
- Referencia de receta reproducible: la configuracion de LlamaFactory (lr 1e-5, bf16, paged AdamW 8-bit, batch efectivo 16) se puede reutilizar como linea base para ajustar modelos de 3B en tareas de agentes con recursos modestos.
- Analisis de coste-eficiencia en modelos pequenos: permite comparar el rendimiento de un 3B ajustado frente a modelos mayores en ALFWorld para decidir el tamano minimo viable en produccion de agentes domesticos simulados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| ALFWorld (split visto) | Tasa de exito | 67,2% | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4; pesos en la actualizacion 500 de 5.234 |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras tareas generales.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: en torno a 7,2 GB solo de pesos, mas cache KV y activaciones; con 4.096 tokens de contexto se recomienda al menos 10-12 GB.
- Cuantizacion a 8 bits: aproximadamente 3,6 GB de pesos; a 4 bits, aproximadamente 1,8-2 GB, aunque no se publican cuantizaciones oficiales y habria que generarlas.
- GPU recomendadas: A100 40GB, H100, L40S o similares para bf16 sin cuantizar; en consumer, RTX 4090 (24 GB) funciona con holgura en bf16 y RTX 3090/4080 (16 GB) tambien en bf16 con contexto de 4K.
- Cabe en GPU consumer: si, en tarjetas de 12 GB o mas en bf16 con contexto de 4K; en 8 GB seria necesario cuantizar.
- Opciones de despliegue: vLLM, TGI y llama.cpp/Ollama tras convertir a GGUF (no hay GGUF publicado); el formato nativo es safetensors compatible con transformers.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (alfworld_Llama-3.2-3B_IWMrealshared) | 3,6 B | 4.096 en entrenamiento | 67,2% (128 episodios, split visto) | llama3.2 | Hugging Face, publico |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | 128K | no disponible | llama3.2 | Hugging Face, publico |
| Modelos de agente ALFWorld de la literatura (p. ej. variantes de 7B ajustadas) | 7 B aprox. | no disponible | no disponible en la informacion proporcionada | variable | variable |

La comparativa con alternativas especificas de la misma tarea no esta disponible en la informacion proporcionada; el unico punto de referencia directo es el modelo base sin ajustar, cuyo rendimiento en ALFWorld no se documenta aqui.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 500 de 5.234): no representa el modelo final del plan de entrenamiento y su rendimiento puede mejorar o degradarse en pasos posteriores.
- El resultado de 67,2% se mide solo en el split visto de ALFWorld con 128 episodios; no hay evaluacion en split no visto ni en otras tareas, por lo que la generalizacion es desconocida.
- Riesgo de alucinacion: como todo modelo de 3B, puede emitir acciones no validas o predicciones de observacion incoherentes; en ALFWorld esto se traduce en episodios fallidos.
- Sesgos conocidos: no documentados en la model card; hereda los del modelo base Llama 3.2.
- Limitaciones de idioma: no se documenta soporte multilingue ni evaluacion fuera de ingles.
- Restricciones de licencia: la licencia `llama3.2` impone condiciones de uso (incluida la politica de uso aceptable de Llama) y requiere cumplir sus terminos para uso comercial; conviene revisarla antes de desplegar.
- No se publican cuantizaciones ni estado del optimizador; el repositorio de 7,2 GB contiene solo pesos.
- La model card no documenta pipeline de inferencia ni formato de prompt para ALFWorld, por lo que la replicacion requiere consultar el repositorio `github.com/patrickamadeus/imagined-experience` (archivos `report/DESIGN.md`, `report/DECISIONS.md`, `HF_UPLOAD.md`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMrealshared_bs16_WM.3719.3719_IL.500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Conjunto de datos experto citado: `osunlp/early-experience` (`alfworld/expert_sft.jsonl`)
- Referencia de evaluacion citada: verl-agent (validacion de ALFWorld, semillas 1000+)

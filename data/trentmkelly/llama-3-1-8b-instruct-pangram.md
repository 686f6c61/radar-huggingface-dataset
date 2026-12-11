# trentmkelly/Llama-3.1-8b-Instruct-Pangram

## Resumen

`trentmkelly/Llama-3.1-8b-Instruct-Pangram` es un adaptador LoRA entrenado sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct` mediante GRPO (Group Relative Policy Optimization) con la librería TRL. Lo publica el usuario trentmkelly en Hugging Face y su nombre sugiere un ajuste orientado a la deteccion o el tratamiento de texto generado por IA (Pangram es el nombre de un conocido detector de contenido sintetico), aunque la model card no documenta explicitamente el objetivo del entrenamiento.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.1 8B, con 8.000 millones de parametros y una ventana de contexto de 128.000 tokens en el modelo base. El adaptador en si ocupa solo 0,2 GB, lo que indica que se distribuye como pesos PEFT (LoRA) en formato safetensors y no como un modelo completo fusionado.

La relevancia de esta ficha es limitada pero concreta: se trata de un experimento de ajuste con RL sobre un modelo instruct ampliamente desplegado, util para quien quiera reproducir la receta GRPO o evaluar si el adaptador modifica el comportamiento del base en la direccion esperada. El repositorio esta restringido (gated) y no incluye informacion sobre licencia, idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1) con adaptador LoRA/PEFT |
| Parametros totales | 8.000 millones (modelo base); el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada del modelo base Llama 3.1 8B Instruct) |
| Tipos de cuantizacion | no disponible en el repositorio; el base admite cuantizacion estandar (int8, int4, GGUF) si se fusiona o se carga con herramientas compatibles |
| Idiomas soportados | no disponible (el base soporta oficialmente 8 idiomas: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes) |
| Licencia | no disponible (el acceso esta restringido y la licencia del adaptador no se declara; el base usa la Llama 3.1 Community License) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `meta-llama/Llama-3.1-8B-Instruct`, un transformer decoder-only con atencion por grupos (GQA), RoPE y normalizacion RMSNorm, preentrenado con aproximadamente 15 billones de tokens y posteriormente ajustado con SFT y RLHF por Meta. El adaptador LoRA congela los pesos del base e inserta matrices de bajo rango en las capas de atencion y feed-forward, lo que reduce drasticamente el coste de entrenamiento y el tamano del artefacto publicado (0,2 GB).

El entrenamiento del adaptador se realizo con GRPO, una variante de optimizacion por politica proximal que estima la ventaja relativa dentro de grupos de respuestas muestreadas, evitando la necesidad de un modelo critico separado. La libreria empleada es TRL. La informacion disponible no detalla el dataset, el numero de pasos, la tasa de aprendizaje, el rango del LoRA ni la funcion de recompensa utilizada, por lo que no es posible reproducir el entrenamiento a partir de los datos publicados.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo instruct base.
- Razonamiento y respuesta a instrucciones en el estilo de Llama 3.1 Instruct.
- Generacion de codigo y matematicas basicas, segun las capacidades del base.
- Soporte de tool calling y function calling segun el formato de Llama 3.1 Instruct.
- Capacidad multilingue limitada a los idiomas del base (no verificada en el adaptador).
- El ajuste GRPO puede haber modificado el estilo o la distribucion de respuestas, pero no se documenta que capacidades nuevas anade.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre RL con GRPO: el adaptador sirve como referencia para estudiar como un ajuste de refuerzo de bajo rango altera el comportamiento de un modelo instruct sin reentrenar el base.
- Experimentos de deteccion de texto sintetico: dado el nombre "Pangram", puede emplearse para evaluar si el ajuste modifica la probabilidad de generar texto marcadamente artificial o, inversamente, mas natural.
- Evaluacion comparativa de adaptadores: util para medir degradacion o mejora frente al base en tareas estandar (MMLU, GSM8K) con un coste de almacenamiento minimo.
- Prototipado rapido de asistentes conversacionales: se puede cargar junto al base con PEFT y servir con vLLM o TGI para pruebas internas.
- Fine-tuning en cascada: partir de este adaptador como inicializacion para nuevos ajustes LoRA sobre Llama 3.1 8B.
- Docencia y formacion: ejemplo practico de pipeline TRL + GRPO + PEFT con un artefacto pequeno y facil de inspeccionar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador solo ocupa 0,2 GB, pero requiere cargar el modelo base Llama 3.1 8B Instruct para inferencia.
- VRAM estimada en FP16/BF16: aproximadamente 16 GB para pesos, mas overhead de KV cache (crece con la longitud de contexto).
- VRAM estimada en cuantizacion int8: aproximadamente 8-9 GB; en int4 (GGUF Q4_K_M): aproximadamente 5-6 GB.
- GPU recomendadas: A100 40/80 GB o H100 para contexto largo y batch alto; RTX 4090 (24 GB) o RTX 3090 para FP16 con contexto moderado; RTX 4060 Ti 16 GB o superiores para cuantizacion int4.
- Cabe en GPU de consumo: si, con cuantizacion (RTX 3060 12 GB en Q4, RTX 4090 en FP16).
- Opciones de despliegue: vLLM, TGI y transformers + PEFT para el adaptador; llama.cpp u Ollama solo si se fusiona el adaptador con el base y se convierte a GGUF.
- Latencia y throughput: no disponibles para este adaptador; dependen del backend y del hardware, y seran practicamente identicos a los del base Llama 3.1 8B Instruct.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Acceso |
|---|---|---|---|---|---|
| trentmkelly/Llama-3.1-8b-Instruct-Pangram | 8B (base) + LoRA | 128k | safetensors (PEFT) | no disponible | gated |
| meta-llama/Llama-3.1-8B-Instruct | 8B | 128k | safetensors, GGUF | Llama 3.1 Community License | gated |
| Mistral-7B-Instruct-v0.3 | 7B | 32k | safetensors, GGUF | Apache 2.0 | abierto |
| Qwen2.5-7B-Instruct | 7B | 128k | safetensors, GGUF | Apache 2.0 | abierto |

El adaptador no aporta ventajas medibles frente al base en parametros ni contexto; su interes es exclusivamente el ajuste GRPO. Frente a Mistral y Qwen, la diferencia practica es la licencia: ambos alternativos son Apache 2.0 y de acceso abierto, mientras que este adaptador esta restringido y sin licencia declarada.

## Limitaciones y advertencias

- No se documenta la licencia del adaptador; el uso comercial queda sujeto a la Llama 3.1 Community License del base y a la ausencia de terminos propios del autor.
- El repositorio esta gated: requiere aceptar condiciones en Hugging Face y disponer de acceso al modelo base de Meta.
- No hay informacion sobre el dataset de entrenamiento, la funcion de recompensa ni hiperparametros, lo que impide reproducir o auditar el ajuste.
- Riesgo de alucinacion y sesgos heredados del base Llama 3.1 8B Instruct, sin evaluacion especifica del adaptador.
- El ajuste GRPO puede haber estrechado la distribucion de respuestas o introducido sesgos hacia el objetivo de recompensa; no hay evaluaciones publicadas que lo descarten.
- Sin benchmarks ni evaluaciones de seguridad publicadas: no recomendable para produccion sin validacion previa.
- Solo utilizable junto al modelo base; no es un modelo autonomo.
- Idiomas soportados no verificados en el adaptador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/trentmkelly/Llama-3.1-8b-Instruct-Pangram
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Libreria TRL (GRPO): https://github.com/huggingface/trl
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Pangram (detector de texto IA, referencia nominal): https://pangram.com

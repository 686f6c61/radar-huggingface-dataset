# patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3000.5312

## Resumen

El modelo `alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3000.5312`, publicado por el usuario patrickamadeus en Hugging Face, es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` orientado a la resolucion de tareas de agente en el entorno ALFWorld (TextWorld). No se trata de un modelo de proposito general, sino de un checkpoint experimental de investigacion entrenado especificamente para ejecutar acciones dentro de tareas domesticas simuladas basadas en texto.

El checkpoint corresponde al paso 3.000 de un schedule de 5.312 pasos, es decir, una instantanea intermedia del entrenamiento (1,13 epocas sobre 42.482 filas de datos). Los pesos se distribuyen en formato safetensors, con 3.606.752.256 parametros totales y un tamano de repositorio de 7,2 GB. No se incluye el estado del optimizador.

Su relevancia es acotada y fundamentalmente academica: sirve como referencia reproducible de un pipeline de SFT con datos mixtos de experto y reflexion para ALFWorld, y como punto de partida para comparar estrategias de entrenamiento de agentes con modelos pequenos (3B). No esta pensado para uso en produccion ni para tareas fuera del benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Llama 3.2 3B: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2, y se somete a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. La configuracion de entrenamiento es: learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precision bf16, paged AdamW de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso y cada paso equivale a una actualizacion del optimizador.

La etapa documentada (`ILSR`) combina dos fuentes de datos mezcladas y barajadas: 21.335 filas de experto liberadas de `osunlp/early-experience` (`alfworld/expert_sft.jsonl`) y 21.147 filas de reflexion generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y resultados reales, filtradas con el modelo base. En total, 42.482 filas, lo que supone 1,13 epocas en 5.312 pasos. El checkpoint publicado es una instantanea en el paso 3.000, no el modelo final del schedule.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el dominio de tareas de ALFWorld (acciones sobre objetos y ubicaciones en un hogar simulado).
- Ejecucion de politicas de agente de un solo paso y multi-paso dentro del entorno TextWorld.
- Aprendizaje a partir de datos de reflexion: el modelo ha visto trayectorias con alternativas y resultados reales, lo que favorece la correccion de acciones erroneas.
- Capacidades heredadas de Llama-3.2-3B-Instruct (generacion general, instrucciones), aunque el ajuste fino intensivo sobre ALFWorld puede haber degradado el rendimiento fuera de dominio.
- Soporte de tool calling / function calling: no documentado en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el modelo base es solo texto.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Investigacion en agentes basados en lenguaje: el modelo sirve como baseline reproducible para comparar estrategias de SFT (datos de experto frente a datos de reflexion) en ALFWorld, gracias a que el nombre del checkpoint documenta la receta completa.
- Evaluacion de tecnicas de destilacion de reflexion: permite estudiar como afecta mezclar filas de reflexion generadas por un modelo mayor (Qwen3.8-27B-FP8) con filas de experto en el rendimiento del agente.
- Reproduccion de experimentos academicos: al publicarse los pesos y la receta de datos, otros grupos pueden reentrenar o continuar el schedule desde el paso 3.000.
- Analisis de checkpoints intermedios: al ser una instantanea a mitad de entrenamiento, es util para estudiar la evolucion del rendimiento a lo largo del schedule y el sobreajuste temprano.
- Desarrollo de entornos simulados de tareas domesticas: puede integrarse como politica de referencia en simuladores TextWorld para pruebas de planificacion.
- Generacion de trayectorias sinteticas para aumento de datos: el modelo puede producir rollouts en ALFWorld que sirvan como datos adicionales para otros entrenamientos.
- No se recomienda su uso en atencion al cliente, generacion de codigo en produccion ni tareas generales: el ajuste esta acotado al dominio ALFWorld.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld (split seen) | 80,5% de exito | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, checkpoint paso 3.000 de 5.312 |

No se han publicado resultados de otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. No se dispone de comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB. No se publican versiones GGUF oficiales, por lo que habria que generarlas.
- GPU recomendadas: A100, H100 o L40S para evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16; GPUs consumer con 8 GB o mas para cuantizacion.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion, y en 12-16 GB en bf16 con contexto limitado.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; transformers con `AutoModelForCausalLM` para evaluacion directa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3000.5312 | 3,6B | 4.096 (entrenamiento) | 80,5% | llama3.2 | Hugging Face, 26 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | no disponible | no disponible | llama3.2 | Hugging Face, ampliamente disponible |
| Alternativas de agente en ALFWorld | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa se limita al resultado propio del checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 3.000 de 5.312, no al modelo final; el rendimiento puede mejorar o degradar si se completa el schedule.
- Dominio muy restringido: entrenado exclusivamente sobre ALFWorld, por lo que su rendimiento fuera de tareas domesticas simuladas es incierto y probablemente degradado respecto al modelo base.
- Riesgo de alucinacion: en tareas abiertas o fuera de dominio, el modelo puede generar acciones o afirmaciones no validas.
- Sesgos: no documentados; hereda los del modelo base Llama 3.2 y los de los datos de experto y reflexion generados por Qwen3.8-27B-FP8.
- Restricciones de licencia: la licencia Llama 3.2 impone condiciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; el uso comercial no esta garantizado sin revision legal.
- Idiomas: no se documenta soporte multilingue; el entrenamiento se realizo presumiblemente en ingles (ALFWorld y datos de experto en ingles).
- Datos de reflexion generados por otro modelo: introduce dependencia de la calidad y posibles sesgos de Qwen3.8-27B-FP8.
- Repositorio con muy poca traccion (26 descargas, 0 likes): no hay validacion comunitaria ni issues documentados.
- No se incluye el estado del optimizador, lo que limita la reanudacion exacta del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_Shuffled_bs16_ILSR.3000.5312
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experto: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado en la informacion proporcionada enlaces a papers, blogs, repositorios de codigo ni demos adicionales.

# williamli0623/llf-metaworld-qwen-loras

## Resumen

`williamli0623/llf-metaworld-qwen-loras` es una coleccion de diez adaptadores LoRA (PEFT) entrenados sobre la familia Qwen3 para tareas de control y planificacion en el entorno Meta-World, en el marco del benchmark LLF-Bench. El repositorio lo publica el equipo CommE5069 Team 19 bajo el titulo "One Feedback Program, Three Uses: Action-Withholding Guidance, Distillation, and RL in Meta-World", y agrupa adaptadores obtenidos mediante destilacion supervisada (SFT) y aprendizaje por refuerzo online con GRPO.

El interes practico del repositorio es que demuestra un flujo completo de adaptacion de modelos de lenguaje a entornos de control robotico simulado: un programa de feedback calibrado con rollouts, destilacion desde profesores guionizados y modelos abiertos, y RL episodico con GRPO, todo empaquetado como adaptadores LoRA de rango 16 sobre modelos base de 9B, 14B y 27B parametros. Los adaptadores se extraen de salidas fusionadas en BF16 mediante SVD truncada con error estandar de 2,0e-5 a 2,1e-5, por debajo de una ULP de BF16.

No es un modelo generativo de proposito general, sino un conjunto de pesos diferenciales para investigacion en agentes y RL; su utilidad esta ligada a los entornos Meta-World y al benchmark LLF-Bench, no a tareas abiertas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (PEFT) sobre transformers Qwen3 (Qwen3.5-9B, Qwen3-14B, Qwen3.8-27B-FP8) |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base subyacente tiene 9B, 14B o 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (adaptadores en BF16; el base Qwen3.8-27B-FP8 se usa en FP8 con dequantizacion por bloques) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (`adapter_model.safetensors` + `adapter_config.json`) |

Datos adicionales de los adaptadores: rango 16, alpha 32; 176 modulos objetivo en los adaptadores sobre Qwen3.5-9B, 280 en el de Qwen3-14B y 352 en el de Qwen3.8-27B-FP8. Tamano del repositorio: 0,9 GB.

## Arquitectura y entrenamiento

Los adaptadores se aplican sobre modelos de la familia Qwen3 (arquitectura transformer decoder-only con soporte multimodal en el caso de Qwen3.5-9B, cargado con `AutoModelForImageTextToText`). El entrenamiento se divide en dos usos del programa de feedback:

- **SFT / destilacion sin texto (`sft/`, 6 adaptadores)**: destilacion de politicas desde un profesor guionizado de Meta-World, desde el profesor `Qwen3.8-27B-FP8` combinado con "Gen-1 facts", y desde un profesor "Original-8". Los conjuntos cubren 32 tareas con 640 episodios (o 395 episodios en el caso emparejado al subconjunto de 27B). Los adaptadores se extraen de salidas fusionadas en BF16 mediante SVD truncada exacta, con `err_std` de 2,0e-5 a 2,1e-5 y una relacion de salto en los valores singulares de 7,4x a 11,4x en r=16.
- **RL episodico online con GRPO (`rl/`, 4 adaptadores)**: cuatro adaptadores sobre Meta-World MT3, con brazos `facts` (con shaping), `hn` (recompensa `r, hp, hn`) y `none`. Extraidos directamente de `lora_state.pt`.

No se distribuyen checkpoints destilados desde APIs propietarias; solo modelos entrenados con el programa de feedback propio, expertos guionizados, profesores de pesos abiertos y GRPO online.

## Capacidades

- Generacion de acciones y politicas para tareas de manipulacion en Meta-World (suite MT3 y 32 tareas).
- Planificacion y razonamiento multi-paso en entornos simulados de control continuo.
- Aprendizaje por refuerzo con GRPO sobre modelos base de la familia Qwen3.
- Destilacion de politicas desde profesores guionizados o modelos mayores.
- Integracion mediante PEFT sobre transformers (`PeftModel.from_pretrained`).
- Soporte de tool calling, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Investigacion en RL para agentes: usar los adaptadores `rl/mt3-q9b-grpo-*` como punto de partida para reproducir experimentos de GRPO episodico en Meta-World MT3 y comparar brazos de recompensa (`facts`, `hn`, `none`).
- Destilacion de politicas de control: emplear `sft/qwen3.5-9b-expert32-lora` como politica destilada de un experto guionizado para inicializar o evaluar agentes en las 32 tareas de Meta-World.
- Estudio de tecnicas de extraccion de LoRA: los diagnosticos de SVD truncada (error estandar y relacion de salto de valores singulares) sirven como referencia metodologica para extraer adaptadores de modelos fusionados en BF16.
- Comparativa de escalado de modelos base: los adaptadores sobre 9B, 14B y 27B permiten medir el efecto del tamano del modelo base en el rendimiento de la politica en Meta-World.
- Benchmarking de LLF-Bench: evaluar como modelos de lenguaje de distintos tamanos resuelven tareas de feedback y control dentro del benchmark LLF-Bench.
- Base para adaptacion a nuevos entornos: reutilizar la receta (feedback program, destilacion, GRPO) y los hiperparametros de LoRA (r=16, alpha=32, 176-352 modulos) para entrenar adaptadores en otros entornos de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los diagnosticos de extraccion y los resumenes finales de evaluacion se almacenan en el `metadata.json` de cada subcarpeta, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el modelo base Qwen3.5-9B en BF16 requiere aproximadamente 18-20 GB de VRAM, Qwen3-14B en BF16 unos 28-30 GB y Qwen3.8-27B-FP8 en FP8 unos 27-30 GB; los adaptadores LoRA anaden una sobrecarga pequena.
- GPU recomendadas: A100 (la model card menciona ejecuciones en Colab A100 para los runs de Qwen3-14B MT3 `facts` y `hn`), H100 o GPUs con al menos 24 GB para el base de 9B en cuantizacion.
- GPU de consumo: el base de 9B puede caber en una RTX 4090 (24 GB) en BF16 con margen ajustado o en cuantizacion de 8 bits; los bases de 14B y 27B no caben en consumer GPU en BF16.
- Despliegue: PEFT + transformers (`PeftModel.from_pretrained`), con `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros base | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `williamli0623/llf-metaworld-qwen-loras` | 9B / 14B / 27B (LoRA) | No disponible | No disponible | Apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen3.5-9B | 9B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-14B | 14B | No disponible | No disponible | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B-FP8 | 27B | No disponible | No disponible | Apache-2.0 | Hugging Face |

La comparativa con otros adaptadores LoRA de RL para Meta-World no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: los adaptadores estan entrenados para Meta-World y LLF-Bench; fuera de esos entornos su comportamiento no esta caracterizado.
- Sin datos de evaluacion publicados en la informacion disponible: no hay cifras de rendimiento que permitan estimar la calidad de las politicas.
- Modelo base requerido: cada adaptador necesita su modelo base exacto y la revision indicada (`c20223623576` para Qwen3.5-9B, `40c069824f42` para Qwen3-14B, `c3a462cc3d38` para Qwen3.8-27B-FP8); usar otra revision puede degradar el resultado.
- Repositorio incompleto: los runs de Qwen3-14B MT3 `facts` y `hn` no estan incluidos en la subida.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser adaptadores de control, la generacion de texto libre no es su proposito.
- Sesgos conocidos: no disponibles.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los adaptadores derivan de modelos base Qwen3 con la misma licencia; se recomienda revisar los terminos de cada modelo base.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/williamli0623/llf-metaworld-qwen-loras
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Modelo base Qwen3.8-27B-FP8: https://huggingface.co/Qwen/Qwen3.8-27B-FP8

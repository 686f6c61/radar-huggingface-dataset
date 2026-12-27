# tingcc01/Qwen2.5-VL-7B-Inst-NR-SFT-1

## Resumen

Qwen2.5-VL-7B-Inst-NR-SFT-1 es un ajuste fino completo (full fine-tuning) del modelo multimodal Qwen/Qwen2.5-VL-7B-Instruct, publicado por el usuario tingcc01 en Hugging Face. El entrenamiento se ha realizado con LLaMA-Factory sobre un conjunto de datos denominado "neg_rationale", cuyo contenido y composicion no se detallan en la model card. El resultado es un modelo de 8.292.166.656 parametros orientado a tareas de image-text-to-text, es decir, generacion de texto condicionada por imagenes.

El modelo hereda la arquitectura Qwen2.5-VL del modelo base, con capacidad de procesar imagenes y texto de forma conjunta, y se distribuye en formato safetensors compatible con Transformers y con text-generation-inference. El repositorio ocupa 16,6 GB, coherente con pesos en precision completa (aproximadamente 16 bits por parametro) y sin cuantizaciones publicadas.

Su relevancia es limitada y muy especifica: se trata de un experimento de ajuste fino con semilla fija (seed 42) y licencia "other", sin descargas ni valoraciones en el momento de la consulta. Es util como referencia para quien quiera reproducir o continuar un SFT sobre Qwen2.5-VL-7B-Instruct con hiperparametros documentados, pero no como modelo listo para produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2.5-VL (transformer multimodal vision-language), segun el tag qwen2_5_vl |
| Parametros totales | 8.292.166.656 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en precision completa) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (compatible con Transformers y text-generation-inference) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-7B-Instruct, un modelo vision-language de la familia Qwen2.5-VL con 8.292.166.656 parametros. No se proporcionan detalles adicionales sobre la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion o modulo vision) mas alla del tag qwen2_5_vl y del pipeline image-text-to-text. El ajuste es completo ("full"), no LoRA ni QLoRA, y se ha generado con LLaMA-Factory.

El entrenamiento se realizo sobre el dataset "neg_rationale" durante 3,0 epocas, con learning rate 1e-05, scheduler coseno, warmup del 10 % de los pasos, optimizador AdamW fused (betas 0,9 y 0,999, epsilon 1e-08), batch size de entrenamiento 4 por dispositivo con 16 pasos de acumulacion de gradiente, dando un batch total de 64, y batch de evaluacion 8. La ejecucion fue multi-GPU con semilla 42. El entorno fue Transformers 5.24.1, PyTorch 2.14.1+cu126, Datasets 4.0.0 y Tokenizers 0.23.3. No se documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO; tampoco se reportan resultados de evaluacion.

## Capacidades

- Generacion de texto e image-text-to-text: acepta imagenes y texto como entrada y produce respuestas textuales, segun el pipeline declarado.
- Razonamiento multimodal: hereda las capacidades del modelo base Qwen2.5-VL-7B-Instruct, aunque no hay evaluacion publicada que las cuantifique tras el ajuste.
- Conversacion multi-turno: la model card indica que el entrenamiento es conversacional (etiqueta conversational).
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta relleno).
- Capacidades especiales (modo thinking, vision, audio): vision si, por el tipo de modelo; no se documenta modo thinking ni audio.
- Compatibilidad con text-generation-inference y endpoints: si, segun los tags endpoints_compatible y text-generation-inference.

## Casos de uso

- Experimentacion academica de SFT multimodal: el modelo sirve como punto de partida reproducible, con hiperparametros y semilla documentados, para estudiar como afecta un ajuste fino completo de 3 epocas con LR 1e-05 al comportamiento de Qwen2.5-VL-7B-Instruct sobre datos de racionalidad negativa.
- Analisis de imagenes con explicacion textual: en tareas de descripcion o interpretacion de imagenes donde se requiera una justificacion del resultado, el ajuste sobre "neg_rationale" puede orientar las respuestas hacia la explicacion del razonamiento, siempre que se valide con datos propios.
- Investigacion sobre sesgos y racionalizacion: al haberse entrenado sobre un dataset especifico de racionalidad negativa, es un objeto de estudio adecuado para medir como el ajuste altera la distribucion de respuestas del modelo base.
- Evaluacion comparativa de pipelines de ajuste: permite comparar el efecto de LLaMA-Factory con batch total 64 y scheduler coseno frente a otras configuraciones sobre el mismo modelo base.
- Prototipado de asistentes visuales en entornos de desarrollo: integrable mediante Transformers o text-generation-inference para pruebas internas de flujos image-text-to-text antes de pasar a un modelo validado en produccion.
- Reproduccion de resultados: la semilla 42 y el detalle de hiperparametros permiten replicar el entrenamiento si se dispone del dataset "neg_rationale", que no se publica en la informacion disponible.

## Benchmarks y rendimiento

La model card declara una entrada de model-index con nombre "Qwen2.5-VL-7B-Inst-NR-SFT-seed42" y una lista de resultados vacia. Por tanto:

"No se han publicado resultados de benchmarks en la informacion disponible."

## Requisitos de hardware

- VRAM estimada en inferencia: con 8.292.166.656 parametros en precision completa (bf16/fp16), se necesitan aproximadamente 16,6 GB solo para pesos, mas memoria para el procesador de vision, el cache KV y activaciones; en la practica, al menos 20-24 GB de VRAM para inferencia sin cuantizar.
- En cuantizacion de 8 bits, el peso se reduce a unos 8,3 GB; en 4 bits, a unos 4,2 GB, aunque no se publican versiones cuantizadas de este modelo concreto.
- GPU recomendadas en precision completa: A100 40/80 GB, H100, L40S o dos GPU consumer de 24 GB en paralelo si el framework lo permite.
- GPU consumer: cabe en RTX 3090/4090 (24 GB) en precision completa con margen ajustado y batch pequeno; en GPUs de 16 GB seria necesario cuantizar.
- Opciones de despliegue: Transformers (libreria declarada), text-generation-inference (tag text-generation-inference), endpoints compatibles; no se menciona vLLM, llama.cpp ni Ollama, y el formato safetensors sin versiones GGUF impide su uso directo en llama.cpp u Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Entrenamiento: se ejecuto en configuracion multi-GPU con batch total 64, lo que sugiere al menos dos aceleradores de gama alta, pero no se especifica el hardware exacto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tingcc01/Qwen2.5-VL-7B-Inst-NR-SFT-1 | 8.292.166.656 | no disponible | sin benchmarks publicados | other | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen2.5-VL-7B-Instruct | 8.292.166.656 (mismo modelo base) | no disponible en la informacion | no disponible en esta ficha | la del modelo base (no detallada aqui) | ampliamente disponible en Hugging Face |
| Otros modelos Qwen2.5-VL de 7B ajustados | no disponible | no disponible | no disponible | variable | no disponible |

La unica comparativa solida es frente al propio modelo base: este ajuste conserva la arquitectura y el numero de parametros de Qwen/Qwen2.5-VL-7B-Instruct y solo cambia los pesos tras el SFT; sin evaluacion publicada no es posible afirmar si mejora o empeora respecto al base.

## Limitaciones y advertencias

- No se publican resultados de evaluacion ni descripcion del dataset "neg_rationale", por lo que no hay evidencia de que el modelo supere al base en ninguna tarea.
- Riesgo de alucinacion presente, como en cualquier modelo generativo; se agrava al no existir evaluacion posterior al ajuste.
- Sesgos desconocidos: al no documentarse los datos de entrenamiento, no se puede descartar la introduccion de sesgos propios del dataset.
- Licencia "other": las condiciones de uso comercial no se detallan en la informacion disponible y hay que consultar el archivo de licencia del repositorio antes de usarlo en produccion.
- Idioma: no se declaran idiomas soportados; la model card esta en ingles y no hay garantia de calidad en castellano.
- Contexto: la longitud de contexto del modelo no aparece en la informacion proporcionada; heredara la del base, pero debe verificarse en la ficha de Qwen/Qwen2.5-VL-7B-Instruct.
- Madurez: 0 descargas y 0 likes, creado y actualizado el mismo dia, con model card generada automaticamente y secciones sin completar ("More information needed"). Es un modelo de uso experimental.
- El campo model-index declara el nombre "seed42" mientras que el ID del repositorio es "SFT-1"; conviene verificar a que ejecucion corresponde cada identificador.
- Procedencia del ajuste: sin descripcion del proceso de filtrado de datos ni de evaluacion de seguridad, no se recomienda su uso en aplicaciones sensibles.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tingcc01/Qwen2.5-VL-7B-Inst-NR-SFT-1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct

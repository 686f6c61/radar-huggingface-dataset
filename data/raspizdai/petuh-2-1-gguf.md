# RaspizdAI/petuh-2.1-gguf

## Resumen

petuh-2.1 es un modelo de lenguaje causal de tipo Llama, con aproximadamente 108,9 millones de parametros, desarrollado por RaspizdAI como un ajuste fino completo (full fine-tune) de su predecesor petuh-2.0. El objetivo declarado del modelo es corregir el colapso de razonamiento que afectaba al modelo base, en el que cualquier peticion desencadenaba bucles indefinidos de etiquetas think en ingles y alucinaciones burocraticas con plantillas. Para ello se reentreno sobre datos de dialogo e instrucciones en ruso, eliminando por completo el modo de razonamiento.

El modelo esta disenado exclusivamente para ruso y para inferencia local ultraligera, experimentacion en el borde y entornos educativos o de aficionados. Su arquitectura es un transformer decoder-only con 14 capas, atencion con 12 cabezas de consulta y 4 de clave/valor (GQA), activaciones SwiGLU y normalizacion RMSNorm. Emplea un tokenizador BPE propio de 16.384 tokens y una longitud de contexto maxima de 1.536 tokens.

La relevancia de esta ficha es doble: por un lado, documenta un modelo de bolsillo (~208 MB en FP16) que cabe en practicamente cualquier hardware; por otro, sirve como caso de estudio de recuperacion de un modelo pequeno tras un fallo grave de comportamiento, con un coste de entrenamiento declarado inferior a 0,10 dolares en una unica T4. La version publicada en este repositorio es la variante GGUF; existe una variante safetensors oficial enlazada desde la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (transformer decoder-only, 14 capas, 12 cabezas Q / 4 KV con GQA, SwiGLU, RMSNorm) |
| Parametros totales | 108.943.104 (~100M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.536 tokens (max_position_embeddings) |
| Tipos de cuantizacion | FP16 (safetensors y GGUF), Q8_0 (GGUF) |
| Idiomas soportados | Ruso (ru) unicamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP16), GGUF (F16 y Q8_0) |
| Vocabulario | 16.384 tokens (BPE propio) |
| Plantilla de chat | ChatML |
| Fecha de publicacion | 2026-12-13 |
| Modelo base | RaspizdAI/petuh-2.0 |

## Arquitectura y entrenamiento

El modelo es un transformer causal de tipo Llama con 14 capas y atencion por grupos (GQA) de 12 cabezas de consulta frente a 4 de clave/valor, lo que reduce el coste de memoria del cache KV. Usa SwiGLU en las capas feed-forward y RMSNorm, con un tokenizador BPE propio de 16.384 entradas. La ventana de contexto es de 1.536 tokens, coherente con su orientacion a dialogos cortos.

El entrenamiento consistio en un ajuste fino supervisado completo (SFT) con enmascaramiento de perdida solo en las respuestas del asistente (etiquetas -100 en los tokens del usuario), de modo que los gradientes se actualizan unicamente sobre las respuestas. Los datos proceden de OpenAssistant/oasst1 filtrado estrictamente a ruso (pares humano-asistente) y de d0rj/alpaca-cleaned-ru, filtrado para excluir bloques de codigo, listas Markdown y salidas largas. Los hiperparametros declarados son: tasa de aprendizaje 3e-5 con schedule coseno y 50 pasos de calentamiento, 3 epocas, tamano de lote efectivo 32 (16 x 2 de acumulacion), precision mixta FP16 con pesos maestros FP32, weight decay 0,01 y longitud maxima de secuencia de 350 tokens durante el SFT. Ademas, se normalizaron las claves de pesos del modelo base anadiendo el prefijo `model.` y se corrigio el `config.json` (`model_type: "llama"`, `architectures: ["LlamaForCausalLM"]`) para garantizar compatibilidad directa con transformers y llama.cpp. El entrenamiento se realizo en una unica NVIDIA Tesla T4 (16 GB) en Google Colab, con un tiempo declarado de unos 6 minutos.

## Capacidades

- Generacion de texto conversacional corto y directo en ruso.
- Seguimiento basico de instrucciones y preguntas y respuestas simples.
- Dialogo multi-turno limitado, con plantilla ChatML.
- Sin soporte de persona ni memoria persistente entre sesiones.
- Sin modo de razonamiento: las etiquetas think fueron eliminadas por completo respecto al modelo base.
- Sin tool calling ni function calling declarado.
- Sin soporte de agentes ni razonamiento multi-paso.
- Sin capacidades de vision, audio ni codigo.
- Multilingue: no, unicamente ruso.
- Inferencia ultrarrapida en CPU y en hardware de borde.

## Casos de uso

- Chat local de bolsillo en ruso: el modelo puede ejecutarse en un telefono, una Raspberry Pi o un portatil modesto gracias a sus ~208 MB en FP16 y su ventana de 1.536 tokens, adecuada para intercambios breves.
- Experimentacion educativa sobre colapso de razonamiento: sirve como caso reproducible para estudiar como un ajuste fino con enmascaramiento de perdida y datos limpios revierte bucles degenerados en modelos de ~100M.
- Banco de pruebas de pipelines de cuantizacion: al ofrecer variantes F16 y Q8_0 en GGUF, permite validar flujos de conversion y despliegue con llama.cpp, Ollama o LM Studio sin coste de GPU.
- Prototipado rapido de interfaces conversacionales en ruso: util para validar plantillas ChatML, tokens de parada (`<|im_end|>`) y parametros de muestreo antes de migrar a un modelo mayor.
- Fine-tuning de bajo coste: su tamano permite reentrenar el modelo completo en una unica GPU consumer o en Colab en minutos, como demuestra el propio entrenamiento declarado.
- Demos offline y entornos sin conectividad: al no requerir red ni GPU dedicada, puede integrarse en aplicaciones de escritorio o dispositivos empotrados para respuestas conversacionales basicas en ruso.
- Evaluacion de robustez de modelos pequenos: util como linea base en estudios comparativos sobre calidad de dialogo en modelos de menos de 200M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El campo `model-index` de la model card esta vacio y no se declaran resultados de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion estandar.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 350-500 MB en FP16 y cifras inferiores en Q8_0.
- Tamano en disco: ~208 MB para FP16 (safetensors o GGUF); el repositorio completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el modelo se entreno en una NVIDIA Tesla T4 (16 GB) por comodidad, no por necesidad.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 3050, RTX 4090, etc.), asi como en CPU.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), llama.cpp, Ollama, LM Studio y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles de forma oficial; por el tamano del modelo se espera inferencia en tiempo real incluso en CPU, aunque no se han publicado cifras.
- Parametros de muestreo recomendados por el autor: temperature 0,2-0,3, top_p 0,9, repetition_penalty 1,15, token de parada `<|im_end|>`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| petuh-2.1 | ~109M | 1.536 | Ruso | Apache 2.0 | Ajuste fino conversacional, sin benchmarks publicados |
| petuh-2.0 (base) | ~100M | no disponible | Ruso | Apache 2.0 | Predecesor con colapso de razonamiento en etiquetas think |
| Modelos de ~100M tipo SmolLM o Qwen pequeños | 100-500M | variable | Multilingue | variable | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan una comparacion cuantitativa con alternativas de la misma categoria. La comparacion con petuh-2.0 se limita a la correccion declarada del comportamiento degenerado.

## Limitaciones y advertencias

- Modelo exclusivamente en ruso: no soporta ingles ni otros idiomas de forma fiable.
- Capacidad fisicamente limitada por su tamano: sin conocimiento enciclopedico fiable, sin logica compleja, sin matematicas multi-paso y sin generacion de codigo.
- Riesgo elevado de alucinacion en preguntas factuales; el autor lo declara explicitamente fuera de alcance.
- Dialogo multi-turno, seguimiento de instrucciones y consciencia de contexto marcados como limitados en la propia model card.
- Sin soporte de persona ni memoria persistente.
- Ventana de contexto corta (1.536 tokens), insuficiente para documentos largos o conversaciones extensas.
- La tokenizacion usa un BPE propio de 16k; la conversion a llama.cpp emplea el pre-tokenizador BPE por defecto, lo que puede introducir diferencias sutiles respecto a transformers.
- No apto para cargas de produccion como asistente general; el autor lo restringe a experimentacion, educacion y despliegue de aficionado.
- Licencia Apache 2.0: permite uso comercial, pero la calidad del modelo hace inviable su uso en produccion sin validacion exhaustiva.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad mas alla de la descripcion cualitativa del autor.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/RaspizdAI/petuh-2.1-gguf
- Variante safetensors oficial: https://huggingface.co/RaspizdAI/petuh-2.1
- Modelo base: https://huggingface.co/RaspizdAI/petuh-2.0
- Dataset OpenAssistant/oasst1: https://huggingface.co/datasets/OpenAssistant/oasst1
- Dataset d0rj/alpaca-cleaned-ru: https://huggingface.co/datasets/d0rj/alpaca-cleaned-ru

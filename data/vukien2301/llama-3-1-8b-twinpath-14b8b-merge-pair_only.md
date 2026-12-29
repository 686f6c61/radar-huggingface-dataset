# vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-pair_only

## Resumen

Llama-3.1-8B-twinpath-14b8b-merge-pair_only es un checkpoint de fusión de pesos publicado por el usuario vukien2301 dentro de un experimento denominado TwinPath (ejecución `14b8b-merge`). El modelo parte del estudiante `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` (derivado de Llama 3.1 8B) y aplica una fusión con el camino "pair" de TwinPath, un procedimiento de destilación de conocimiento con tokenizadores cruzados en el que actúa como profesor `Qwen/Qwen2.5-14B-Instruct`.

La propuesta técnica es transferir preferencias desde un modelo profesor de 14B a un estudiante de 8B mediante optimización de preferencias sobre prompts de `HuggingFaceH4/ultrafeedback_binarized`, combinando los pesos resultantes con el SFT base (peso × 1 del camino `pair_teacher`, seleccionado según preguntas de desarrollo). Es relevante para investigadores que exploran destilación entre familias de modelos con vocabularios distintos y para quienes necesitan un modelo conversacional de 8B con contexto largo.

El repositorio contiene pesos completos en bfloat16, ocupando 16,1 GB, con 8.030.261.248 parámetros. La licencia y los idiomas declarados no están disponibles en los metadatos, aunque la model card remite a la licencia del modelo base y de Llama de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo Llama (según `model_type: llama`); detalles de capas no disponibles |
| Parametros totales | 8.030.261.248 (8,03 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; los pesos se publican en bfloat16 |
| Idiomas soportados | No disponibles |
| Licencia | No disponible en metadatos; sujeta a la licencia de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y de Meta Llama |
| Formato de pesos | safetensors (bfloat16), compatible con transformers |

## Arquitectura y entrenamiento

El modelo es un checkpoint de fusión de pesos, no un entrenamiento desde cero. Según la model card, se parte del SFT `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` (revisión `0deaf1b0b334`) y se le aplica el camino "pair" de TwinPath: destilación de conocimiento con tokenizadores cruzados desde el profesor `Qwen/Qwen2.5-14B-Instruct` (revisión `cf98f3b3bbb4`). Los prompts de preferencia provienen de `HuggingFaceH4/ultrafeedback_binarized`.

La receta de fusión aplicada es base `sft` más `pair_teacher` con peso × 1, con la selección de pesos realizada sobre preguntas de desarrollo. El repositorio incluye un archivo `training.json` con la receta de pesos fusionados. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset intermedio ni uso de RLHF/DPO explícito más allá de la naturaleza de optimización de preferencias del procedimiento.

## Capacidades

- Generación de texto conversacional en inglés (según el dataset de preferencias empleado; los idiomas oficiales no están declarados).
- Herencia de la familia Llama 3.1: se espera razonamiento, código y matemáticas básicas, aunque no hay evaluación publicada en el repositorio.
- Soporte de tool calling y function calling: no documentado en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento con etiquetas think, visión, audio): no disponibles.
- Integración estándar con la librería `transformers` y compatibilidad con Text Generation Inference según los tags del repositorio.

## Casos de uso

- Investigación en destilación con tokenizadores cruzados: el checkpoint sirve como punto de referencia para evaluar cómo transfiere un profesor de 14B con vocabulario distinto preferencias a un estudiante de 8B, replicando la receta `training.json`.
- Experimentos de fusión de pesos: útil para comparar la contribución del camino "pair" frente a otras configuraciones de TwinPath (solo pair, pair más otro camino, etc.) en el mismo SFT base.
- Asistente conversacional self-hosted de 8B: al derivar de Llama 3.1 Tulu 3 SFT, puede desplegarse en GPUs de consumo para diálogo general en inglés tras validar su calidad.
- Generación de texto en pipelines de I+D: integración mediante `transformers` o TGI en entornos de evaluación de modelos donde se necesita un baseline destilado con pesos bfloat16 completos.
- Evaluación de sesgos y alucinaciones: al ser un checkpoint experimental de un único autor, puede usarse como caso de estudio de cómo la optimización de preferencias con ultrafeedback afecta al comportamiento del estudiante.
- Fine-tuning posterior: los pesos completos en safetensors permiten continuar el SFT o aplicar DPO con otros datasets de preferencias sobre una base que ya incorpora señales del profesor Qwen2.5-14B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bfloat16: unos 16 GB solo para pesos, más caché KV; en la práctica se recomienda al menos 24 GB para secuencias medianas.
- VRAM estimada en cuantización 4 bits (si se convierte a GGUF o bitsandbytes): aproximadamente 5–6 GB para pesos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) funcionan con bfloat16 a secuencia moderada; GPUs de 16 GB pueden usar cuantización de 8 bits o 4 bits.
- Cabe en consumer GPU: sí, en RTX 4090 o RTX 3090 en bfloat16 con contexto limitado, y en RTX 4080/4070 Ti Super o inferiores solo con cuantización.
- Opciones de despliegue: `transformers` (declarado), Text Generation Inference (tag `text-generation-inference` y `endpoints_compatible`); llama.cpp, Ollama o vLLM requerirían conversión o verificación, no disponibles en los datos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-pair_only | 8,03 B | No disponible | No disponible | No disponible (sujeta a base y Llama) | Hugging Face, 0 descargas |
| xsample/Llama-3.1-MIG-Tulu-3-8B-SFT (modelo base) | 8 B aprox. | No disponible | No disponible en los datos | No disponible | Hugging Face |
| Qwen/Qwen2.5-14B-Instruct (profesor) | 14 B aprox. | No disponible en los datos | No disponible en los datos | No disponible en los datos | Hugging Face |
| Llama 3.1 8B Instruct (modelo original de la familia) | 8,03 B | Hasta 128 K según la documentación pública de Meta (no verificado en esta ficha) | No disponible en esta ficha | Licencia Llama 3.1 | Hugging Face y amplia distribución |

## Limitaciones y advertencias

- Checkpoint experimental de un único autor con 0 descargas y 0 likes: no hay evidencia pública de calidad ni revisiones independientes.
- No se publican benchmarks, por lo que no puede asumirse mejora sobre el SFT base ni sobre Llama 3.1 8B Instruct.
- Licencia no declarada en el repositorio: el uso comercial está restringido por la licencia de `xsample/Llama-3.1-MIG-Tulu-3-8B-SFT` y por la licencia de Llama de Meta, que deben verificarse antes de usar en producción.
- Idiomas no declarados; la destilación con ultrafeedback binarizado sugiere predominio del inglés, con posible degradación en castellano.
- Riesgo de alucinación propio de un modelo de 8B, potencialmente alterado por la fusión de pesos sin evaluaciones de seguridad.
- La etiqueta `preference-optimization` indica que los pesos incorporan señales de preferencias; puede haber sesgos de estilo derivados del dataset ultrafeedback.
- El contexto máximo no está confirmado en los metadatos; heredarlo de Llama 3.1 requiere validación práctica.
- El proceso de fusión (`pair_teacher` × 1) puede introducir degradaciones en tareas que el profesor Qwen2.5-14B domina de forma distinta al estudiante; conviene realizar evaluaciones propias.

## Enlaces

- Hugging Face: https://huggingface.co/vukien2301/Llama-3.1-8B-twinpath-14b8b-merge-pair_only
- Modelo base SFT: https://huggingface.co/xsample/Llama-3.1-MIG-Tulu-3-8B-SFT
- Profesor Qwen2.5-14B-Instruct: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Dataset de preferencias: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Paper o blog de TwinPath: no disponible
- Repositorio de código: no disponible

# PGRG/Ling-3.0-tiny-FinQA-Joint-step150

## Resumen

Ling-3.0-tiny-FinQA-Joint-step150 es un ajuste fino del modelo base inclusionAI/Ling-3.0-tiny, publicado por el usuario PGRG en Hugging Face. Se trata de un modelo de generacion de texto de arquitectura hibrida identificada en los metadatos como `bailing_hybrid`, con 7.893.392.800 parametros de pesos completos, orientado a tareas de respuesta sobre datos financieros (conjunto MMOPD Finance, evaluacion FinQA).

El ajuste se realizo durante 150 pasos con una tasa de aprendizaje de 1e-6 y semilla 42, compartiendo un unico optimizador Adam entre los gradientes de prompt y respuesta. El autor reporta una precision in-domain del 71,52% sobre tres semillas de evaluacion. El modelo se distribuye en safetensors en BF16, conservando 59 tensores en FP32, con un tamano de repositorio de 15,8 GB y licencia MIT.

Su relevancia es limitada pero concreta: es un checkpoint de investigacion para experimentos de ajuste conjunto de gradientes sobre un modelo hibrido reciente, con pocas descargas y sin resultados de benchmarks publicos mas alla de la cifra in-domain reportada por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (`bailing_hybrid` segun metadatos del Hub), con codigo personalizado (`custom_code`) |
| Parametros totales | 7.893.392.800 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en BF16 con 59 tensores en FP32) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Safetensors (indexado en cuatro shards en la raiz y archivos por rank en `rank_shards/`) |

## Arquitectura y entrenamiento

La arquitectura es hibrida, etiquetada como `bailing_hybrid` en los metadatos de Hugging Face y dependiente de implementacion personalizada (`trust_remote_code`) del modelo base inclusionAI/Ling-3.0-tiny, fijado en la revision `9a98e35fe1c9ee255f78dd64771c7ae15a799481`. No se dispone de detalles sobre el numero de capas, dimensiones ocultas, mecanismo de atencion ni composicion exacta de la parte hibrida.

El ajuste fino se realizo sobre el conjunto MMOPD Finance, evaluado con FinQA, durante 150 pasos, con tasa de aprendizaje 1e-6 y semilla 42. El autor indica que los gradientes de prompt y respuesta comparten un unico optimizador Adam, un esquema de ajuste conjunto (joint). La inferencia se documenta en precision BF16, preservando 59 tensores en FP32. No se informa de numero de tokens de entrenamiento, uso de RLHF/DPO ni de innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto y conversacion (`text-generation`, `conversational`), heredadas del modelo base.
- Respuesta a preguntas sobre datos financieros, tarea para la que fue ajustado (FinQA), con una precision in-domain del 71,52% reportada por el autor.
- Capacidad multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling, function calling o modo agente: no disponible.
- Capacidades de vision, audio o modo de razonamiento explicito: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de ajuste conjunto de gradientes: el checkpoint sirve como referencia reproducible (150 pasos, LR 1e-6, semilla 42) para comparar esquemas de entrenamiento sobre modelos hibridos.
- Investigacion en QA financiero: permite medir el efecto de un ajuste ligero sobre FinQA en un modelo base de ~7,9 mil millones de parametros.
- Reproduccion de experimentos: el repositorio publica `checksums.json` y los archivos por rank, lo que facilita verificar la integridad de los pesos en entornos de laboratorio.
- Punto de partida para ajustes adicionales: al estar en licencia MIT y en BF16, puede usarse como base para nuevos ajustes especificos de dominio financiero.
- Pruebas de integracion con el codigo oficial del modelo base: permite validar pipelines con `AutoModelForCausalLM` y `trust_remote_code` sobre la revision fijada.
- Prototipado de asistentes de consulta sobre informes financieros, siempre que se valide la calidad fuera del conjunto de evaluacion antes de un uso real.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| FinQA (in-domain accuracy) | 71,52% | Media de tres semillas de evaluacion, segun el autor |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otras tareas, ni comparativas con modelos similares.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 15,8 GB solo de pesos (7,89 mil millones de parametros), mas memoria para el contexto y el estado de decodificacion; el repo ocupa 15,8 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o cualquier GPU con al menos 24 GB de VRAM en BF16; con cuantizacion a 8 bits o 4 bits (no publicada, pero aplicable) el modelo podria ajustarse en GPUs consumer de 16-24 GB.
- GPU consumer: posible en RTX 4090 (24 GB) en BF16 con contexto moderado; en tarjetas de 12-16 GB requerira cuantizacion adicional.
- Opciones de despliegue: Transformers con `trust_remote_code` sobre la revision fijada del modelo base; vLLM, llama.cpp, TGI u Ollama no estan confirmados para esta arquitectura hibrida personalizada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-FinQA-Joint-step150 | 7,89 mil millones | No disponible | FinQA in-domain 71,52% | MIT | Hugging Face (0 descargas, 0 likes) |
| inclusionAI/Ling-3.0-tiny (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de ~7-8B para QA financiero | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de datos comparativos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- Checkpoint de ajuste muy corto (150 pasos) sobre un conjunto especifico; la unica metrica reportada es in-domain y procede del propio autor, sin validacion externa.
- Riesgo de sobreajuste al dominio financiero (FinQA) y de degradacion en tareas generales respecto al modelo base.
- Requiere ejecutar codigo remoto (`trust_remote_code`) para cargar la arquitectura `bailing_hybrid`; la model card advierte de revisar la implementacion oficial en la revision fijada antes de habilitarlo.
- Los idiomas soportados no estan documentados; no hay garantia de calidad multilingue.
- La carga no es directa con `AutoModelForCausalLM.from_pretrained` del repo: el autor instruye a cargar la configuracion desde el modelo base y los pesos desde `rank_shards/*.safetensors` con `load_state_dict(strict=True, assign=True)`.
- Licencia MIT permite uso comercial, pero el modelo derivado hereda las limitaciones del modelo base y del entrenamiento, no documentadas.
- Riesgo de alucinacion en respuestas financieras: no debe usarse en produccion sin validacion humana y verificacion de fuentes.
- El repositorio presenta 0 descargas y 0 likes; no hay evidencia de uso o pruebas independientes.

## Enlaces

- https://huggingface.co/PGRG/Ling-3.0-tiny-FinQA-Joint-step150
- https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Revision fijada del modelo base: `9a98e35fe1c9ee255f78dd64771c7ae15a799481`

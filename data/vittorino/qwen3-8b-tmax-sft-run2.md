# vittorino/qwen3-8b-tmax-sft-run2

## Resumen

qwen3-8b-tmax-sft-run2 es un ajuste fino supervisado (SFT) completo del modelo Qwen/Qwen3-8B, desarrollado por el usuario vittorino. El modelo parte de la arquitectura transformer densa de Qwen3 con 8.190.735.360 parámetros y se entrena sobre el dataset vittorino/tmax-sft-cleaned, un conjunto de datos conversacionales propietario del autor. El objetivo es especializar el modelo base en un dominio o estilo de respuesta concreto definido por ese dataset, manteniendo la licencia Apache 2.0 del original.

La relevancia técnica de esta ficha es limitada pero ilustrativa: se trata de un experimento de entrenamiento con FP8 (matmuls tensorwise vía torchao) sobre una única NVIDIA DGX Spark (GB10), combinando torch.compile y gradient checkpointing adaptativo. El autor compara explícitamente este run FP8 contra un run BF16 de la misma receta, lo que lo convierte en un caso de estudio sobre la viabilidad del entrenamiento en precisión reducida en hardware de consumo profesional.

En el momento de la consulta el modelo está en entrenamiento activo: se suben snapshots cada 6 horas etiquetados como h<hours>-step<optimizer step>, y solo la versión final se etiqueta como final-step<N>. Los snapshots intermedios son puntos intermedios del schedule y no han sido evaluados, por lo que no deben usarse en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el entrenamiento usa FP8 tensorwise, no se confirma cuantizacion de inferencia) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (full SFT, no LoRA) de Qwen/Qwen3-8B, un transformer denso de 8.190 millones de parámetros. No se introduce ninguna modificación arquitectónica respecto al base: se reutiliza la pila de atención y MLP de Qwen3 y se reentrenan todos los pesos sobre el dataset vittorino/tmax-sft-cleaned. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO posteriores al SFT.

La innovación destacable es de infraestructura, no de modelado: el entrenamiento se ejecuta en una sola NVIDIA DGX Spark (GB10) usando matmuls en FP8 con cuantización tensorwise de torchao, torch.compile y gradient checkpointing adaptativo. El autor señala que el FP8 es experimental en este contexto y que se comparará contra un run BF16 de la misma receta, lo que permitirá aislar el efecto de la precisión reducida en la calidad final. No se documentan técnicas de decodificación especulativa, atención lineal ni modos de razonamiento adicionales más allá de los que herede del base.

## Capacidades

- Generación de texto conversacional: el pipeline declarado es text-generation y el tag conversational indica un ajuste orientado a diálogo multi-turno.
- Herencia de capacidades del base Qwen3-8B: razonamiento, código y matemáticas, en la medida en que el SFT no las haya degradado (no evaluado).
- Soporte de tool calling / function calling: no confirmado en la información proporcionada; depende de si el dataset de SFT preserva estas capacidades del base.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponibles; el base Qwen3-8B es solo texto y la model card no menciona modos adicionales.

## Casos de uso

- Evaluación de recetas de SFT en FP8: el modelo sirve como referencia para medir si el entrenamiento con matmuls FP8 tensorwise degrada la calidad frente a BF16, comparando ambos runs sobre el mismo dataset.
- Experimentación con datasets conversacionales propios: al estar entrenado sobre tmax-sft-cleaned, permite estudiar cómo un corpus específico desplaza el estilo y las respuestas del Qwen3-8B original.
- Reproducción de infraestructura en hardware de una sola GPU: documenta un pipeline completo (torch.compile, gradient checkpointing adaptativo, torchao) ejecutable en una DGX Spark GB10, útil para equipos con presupuesto de cómputo limitado.
- Base para fine-tunes posteriores: una vez publicado el checkpoint final, puede servir como punto de partida para SFT adicional o DPO sobre dominios más específicos.
- Investigación sobre checkpointing durante entrenamiento: el esquema de snapshots cada 6 horas etiquetados por paso permite estudiar la evolución de las capacidades a lo largo del schedule.
- Prototipado de asistentes conversacionales de dominio: si el dataset tmax-sft-cleaned cubre un vertical concreto, el modelo final podría desplegarse como asistente especializado, previa evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que los snapshots intermedios son puntos intermedios del schedule y no han sido evaluados, y que la comparación FP8 frente a BF16 está pendiente.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16,4 GB en BF16 (8,19 mil millones de parámetros × 2 bytes) solo para pesos; en FP8 unos 8,2 GB; en cuantizaciones de 4 bits en torno a 4-5 GB. Cifras estimadas a partir del número de parámetros, no publicadas por el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para BF16 sin cuantizar con contexto largo; una RTX 4090 (24 GB) es suficiente para BF16 en contextos moderados.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización de 8 o 4 bits, y en BF16 si se limita el contexto y el batch.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente vLLM, llama.cpp u Ollama tras convertir los pesos a GGUF; estas últimas no están confirmadas por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| qwen3-8b-tmax-sft-run2 | 8,19 B | no disponible | Apache 2.0 | SFT en curso, sin evaluar |
| Qwen/Qwen3-8B | 8,19 B | no disponible en esta ficha | Apache 2.0 | Modelo base, evaluado por el autor original |
| Fine-tunes SFT de Qwen3-8B de la comunidad | ~8,19 B | variable | Apache 2.0 | Calidad dependiente del dataset; sin benchmarks públicos comparables |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas. La comparación relevante es cualitativa: frente al Qwen3-8B original, este modelo cambia el estilo y el dominio según tmax-sft-cleaned, pero no añade parámetros ni contexto.

## Limitaciones y advertencias

- Modelo en entrenamiento: los snapshots intermedios son puntos intermedios del schedule y no han sido evaluados; no deben usarse en producción.
- Sin benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones conversacionales, por lo que se desconoce si el SFT ha degradado capacidades del base.
- FP8 experimental: la propia model card advierte de que el entrenamiento en FP8 es experimental y está pendiente de comparación con BF16; podría haber pérdida de calidad no cuantificada.
- Sesgos: no documentados; al depender del dataset tmax-sft-cleaned, heredará los sesgos de su composición, que no se detalla.
- Riesgo de alucinación: no evaluado; los fine-tunes SFT sobre datasets pequeños o de dominio pueden incrementar la confianza en respuestas incorrectas.
- Idiomas: no declarados; se desconoce si el SFT ha reducido el multilingüismo del base.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ausencia de evaluación y el estado en curso desaconsejan cualquier despliegue productivo.
- Trazabilidad: el dataset de entrenamiento es del propio autor y no se documenta su procedencia ni su tamaño.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vittorino/qwen3-8b-tmax-sft-run2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de entrenamiento: https://huggingface.co/datasets/vittorino/tmax-sft-cleaned

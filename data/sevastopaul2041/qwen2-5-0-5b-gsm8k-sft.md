# sevastopaul2041/qwen2.5-0.5b-gsm8k-sft

## Resumen

`qwen2.5-0.5b-gsm8k-sft` es un ajuste fino (SFT) de parámetros completos de `Qwen/Qwen2.5-0.5B-Instruct`, publicado por el usuario sevastopaul2041 en Hugging Face. El entrenamiento se ha realizado sobre el conjunto de datos `openai/gsm8k` durante 225 pasos de optimizador, según indica la propia model card. El objetivo declarado es inducir al modelo a mostrar los cálculos intermedios y a terminar la respuesta con una línea concreta en formato `#### <respuesta>`.

Se trata de un punto de control experimental: la model card indica explícitamente "no accuracy claim" y remite a la carpeta `results/` para las evaluaciones disponibles. Con aproximadamente 494 millones de parámetros, es un modelo muy pequeño pensado para tareas de razonamiento matemático de primaria/secundaria y para verificación de pipelines de post-entrenamiento, no para producción generalista.

Su relevancia reside en la transparencia del proceso (identificador de commit del repositorio fuente, número de pasos y aviso de ausencia de afirmaciones de precisión), lo que lo convierte en un caso de estudio útil para quienes investigan el efecto del SFT en modelos sub-1B frente al problema GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), derivado de Qwen2.5-0.5B-Instruct |
| Parametros totales | 494.032.768 (metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-0.5B-Instruct; no se especifica en esta ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura estándar de la familia Qwen2.5, con un backbone transformer decoder-only de 0,5 mil millones de parámetros. No introduce modificaciones arquitectónicas propias: parte de `Qwen/Qwen2.5-0.5B-Instruct` y aplica un ajuste fino supervisado de parámetros completos (full-parameter update) durante 225 pasos de optimizador.

El corpus de entrenamiento declarado es únicamente `openai/gsm8k`, orientado a problemas de matemáticas de nivel escolar. La model card no detalla hiperparámetros como tasa de aprendizaje, tamaño de batch o estrategia de empaquetado de secuencias. Tampoco indica si se realizó RLHF, DPO u otra técnica posterior al SFT. El autor señala que no se trata de una ejecución parcial ("Partial run: False") y que las evaluaciones disponibles se pueden consultar en la carpeta `results/` del repositorio.

## Capacidades

- Generación de texto conversacional en formato chat, usando la plantilla de conversación del tokenizer de Qwen2.5.
- Resolución de problemas matemáticos aritméticos de complejidad moderada (corpus GSM8K), mostrando cálculos intermedios.
- Cumplimiento de formato: la model card instruye a que el modelo termine con una línea `#### <respuesta>` y devuelva un único número.
- No se documentan capacidades de tool calling, function calling, uso de agentes ni razonamiento multi-paso en la información disponible.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido ("thinking").
- El soporte multilingüe no se especifica en la ficha; derivaría del modelo base, pero no está verificado aquí.

## Casos de uso

- Validación de cadenas de post-entrenamiento: el checkpoint sirve como referencia para comprobar el efecto de 225 pasos de SFT sobre un modelo base Qwen2.5 de 0,5B y replicar el experimento con el repositorio fuente.
- Generación de soluciones paso a paso para problemas de matemáticas escolares: el modelo está instruido para producir los cálculos intermedios y un número final en una línea `#### <número>`, útil en demos de corrección automática de ejercicios.
- Estudio del sobreajuste en corpus pequeños: al entrenar únicamente sobre GSM8K, es un caso práctico para medir pérdida de capacidades fuera de dominio frente a la ganancia en tareas aritméticas.
- Evaluación comparativa de accuracy en la familia Qwen2.5: la carpeta `results/` permite contrastar resultados frente a Qwen2.5-0.5B-Instruct sin ajuste adicional.
- Prototipado en entornos de pocos recursos: con 494M de parámetros y pesos en safetensors, puede ejecutarse en CPU o en una GPU de consumo para experimentos rápidos en el pipeline de transformers.
- Referencia para docencia y tutoriales: el identificador de commit en el repositorio fuente permite reproducir exactamente la transición entre checkpoint base y ajustado, útil en materiales de formación sobre SFT.
- Componente base para un pipeline de extracción de respuestas numéricas: dado el formato `#### <número>`, se puede parsear la salida de forma determinista sin necesidad de un evaluador adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "No accuracy claim" y remite a la carpeta `results/` del repositorio de Hugging Face para las evaluaciones disponibles, sin incluir cifras en la ficha.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB en precisión completa (fp16/bf16) para 494M de parámetros, más memoria para estados de atención y KV cache. No hay cuantizaciones publicadas en el repo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; desde RTX 3050/4060 Laptop hasta A100/H100. El tamaño de pesos (2,0 GB en el repo, presumiblemente con archivos auxiliares) es compatible con GPUs de consumo.
- Cabe en GPU de consumo: sí, en todas las RTX, GTX modernas y placas integradas con más de 4 GB de VRAM compartida. En CPU es viable con un throughput bajo.
- Opciones de despliegue: transformers (declarado en la librería), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). El autor no menciona Ollama, llama.cpp, vLLM ni TGI en la ficha.
- Latencia y throughput: no disponibles. Al tratarse de un modelo de 0,5B, la latencia esperada es muy baja, pero no hay cifras publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Ajuste | Disponibilidad |
|---|---|---|---|---|---|
| sevastopaul2041/qwen2.5-0.5b-gsm8k-sft | 494M | No disponible en la ficha | Apache-2.0 | SFT sobre GSM8K (225 pasos) | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494M (aprox.) | No especificado en la información | Apache-2.0 | Base original | Hugging Face |
| Qwen/Qwen2.5-0.5B | 494M (aprox.) | No especificado en la información | Apache-2.0 | Preentrenado | Hugging Face |

No se dispone de cifras de rendimiento comparadas en la información proporcionada. Los dos modelos alternativos se incluyen por ser el modelo base declarado (`base_model`) y su variante sin instrucción en la misma familia.

## Limitaciones y advertencias

- El autor indica de forma explícita que se trata de un checkpoint experimental y sin afirmación de accuracy ("No accuracy claim"). No debe desplegarse asumiendo rendimiento validado.
- Entrenado solo sobre GSM8K: es previsible olvido catastrófico y degradación en tareas fuera de dominio (conversación general, código, matemáticas fuera de la distribución del corpus).
- No hay información sobre sesgos. Al derivar de Qwen2.5, hereda los sesgos del modelo base, pero no se han documentado aquí.
- Riesgo de alucinación alto en tareas que no sean GSM8K por el ajuste específico sobre un único dominio.
- El modelo requiere seguir un prompt concreto (instrucción de "Show your worked calculations" y terminación en `#### <número>`) para su uso previsto; fuera de ese patrón la calidad no está garantizada.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-0.5B-Instruct también es Apache-2.0, por lo que no hay restricciones adicionales conocidas. Aun así, conviene revisar las condiciones del dataset `openai/gsm8k`, cuyos términos no se detallan en la información proporcionada (más allá de la licencia Apache-2.0 del modelo).
- No se han documentado cuantizaciones listas para usar, tampoco ficheros GGUF, lo que obliga a cuantizar a mano si se desea menor huella de memoria.
- Sin datos de benchmarks publicados, cualquier uso en producción requiere evaluación propia antes de considerarlo apto.

## Enlaces

- Hugging Face: https://huggingface.co/sevastopaul2041/qwen2.5-0.5b-gsm8k-sft
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset: https://huggingface.co/datasets/openai/gsm8k
- Repositorio fuente (commit 38a7477...): https://github.com/sevastopaul2047/math-reasoning-post-training/tree/38a74770b18b6b87056e65a71c3eb0b913c55141

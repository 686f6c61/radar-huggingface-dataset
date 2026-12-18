# Yasaswi77/adaption_multilingual_text_to_sql

## Resumen

`adaption_multilingual_text_to_sql` es un adaptador LoRA (PEFT) entrenado sobre el modelo base `Qwen/Qwen3-4B-Base` mediante ajuste supervisado (SFT) con la plataforma AutoScientist de Adaption Labs. Su propósito declarado es la generación de consultas SQL a partir de texto en lenguaje natural, aunque el nombre sugiere un alcance multilingüe que la propia model card no respalda: el campo de idioma solo declara inglés y el conjunto de datos de entrenamiento se describe como adaptado con un 99 % de contenido de código.

El adaptador tiene rango LoRA 32 con alpha 64 y se entrenó durante 3 épocas sobre 3.586 filas en formato chat, con pesos maestros guardados en FP32 sin cuantización. El repositorio ocupa 0,3 GB y no registra descargas ni valoraciones en el momento de la consulta, por lo que debe considerarse un experimento de investigación más que un artefacto listo para producción.

Su relevancia radica en ser un ejemplo reproducible de adaptación ligera de un modelo Qwen3 de 4.000 millones de parámetros para una tarea estructurada concreta, con hiperparámetros y configuración de entrenamiento publicados de forma explícita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA PEFT |
| Parametros totales | 4B en el modelo base; adaptador LoRA de rango 32 (tamaño exacto del adaptador no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Adaptador guardado en FP32 sin cuantizar; cuantizaciones del base no documentadas |
| Idiomas soportados | Inglés (según metadatos del repositorio) |
| Licencia | other |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA aplicado sobre `Qwen/Qwen3-4B-Base`, un transformer decoder-only de 4.000 millones de parámetros. El adaptador se aplica a los módulos `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, a las proyecciones de atención y de la MLP de todas las capas. La configuración LoRA usa rango 32, alpha 64 y dropout 0.

El entrenamiento se realizó con SFT en formato chat, con `train_on_inputs` desactivado, 3 épocas, batch size máximo, learning rate 1e-5, scheduler coseno con 0,5 ciclos, warmup ratio 0,05, weight decay 0,01, max grad norm 1 y 5 evaluaciones intermedias. Se utilizó precisión mixta BF16 con pesos maestros FP32, y el adaptador se exporta directamente desde esos pesos maestros en FP32. El conjunto de datos consta de 3.586 filas adaptadas con distribución de dominios 99 % código y 1 % análisis y visualización de datos. No se documenta el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO; la configuración indica únicamente SFT.

## Capacidades

- Generación de consultas SQL a partir de instrucciones en lenguaje natural (tarea objetivo declarada en el nombre del modelo).
- Generación de texto en formato chat, ya que el entrenamiento usó `data_format: chat`.
- Razonamiento y generación de código heredados del modelo base Qwen3-4B, aunque el adaptador está especializado en la tarea de text-to-SQL.
- Capacidad multilingüe: no confirmada. A pesar del término "multilingual" en el nombre, los metadatos solo declaran inglés y el dataset se describe como adaptado sin desglose lingüístico.
- Tool calling y function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Modo de razonamiento con etiquetas think: no documentado para este adaptador.
- Capacidades de visión o audio: no disponibles (el modelo base es solo texto).

## Casos de uso

- Generación de consultas SQL en asistentes de análisis de datos: el adaptador se integra sobre Qwen3-4B-Base y permite convertir preguntas en lenguaje natural en sentencias SQL dentro de un pipeline de chat, aprovechando que el entrenamiento se hizo en formato conversacional.
- Prototipado de interfaces de consulta para bases de datos internas: útil para equipos que quieren evaluar si un adaptador LoRA de bajo coste (0,3 GB) mejora un base de 4B en una tarea vertical concreta antes de invertir en un modelo mayor.
- Investigación en adaptación eficiente: el repositorio publica la configuración completa de AutoScientist y los hiperparámetros, lo que lo convierte en una referencia reproducible para experimentos de SFT con LoRA sobre modelos Qwen3.
- Evaluación de generalización en tareas de código: el autor declara evaluación en un conjunto de test in-distribution y otro de dominio más amplio; el adaptador puede servir como punto de partida para estudiar la transferencia de un dataset mayoritariamente de código a tareas SQL.
- Integración en entornos con recursos limitados: al ser un adaptador de 0,3 GB, se puede cargar y fusionar con el base en una única GPU consumer, lo que facilita pruebas locales de text-to-SQL sin infraestructura dedicada.
- Generación de consultas en pipelines de CI/CD para validación de esquemas: el adaptador puede generar SQL candidato que luego se valida sintácticamente contra el esquema de la base de datos antes de ejecutarse.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluación en un conjunto de test in-distribution y en un conjunto de dominio específico, y muestra gráficas de métricas de entrenamiento y de win rates, pero no incluye cifras numéricas de MMLU, HumanEval, GSM8K, Spider, BIRD ni de ninguna otra métrica en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen3-4B en BF16 requiere aproximadamente 8-9 GB de VRAM; en cuantización de 8 bits, alrededor de 5 GB; en 4 bits, alrededor de 3-4 GB. El adaptador LoRA añade una cantidad marginal de memoria y puede fusionarse con el base mediante `merge_and_unload()`.
- GPU recomendadas: A100 40 GB, H100 o L40S para despliegues de producción con lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en BF16 con holgura.
- GPU consumer: sí cabe en RTX 4090, RTX 3090, RTX 4080 (16 GB) en BF16 con contexto moderado, y en GPUs de 8-12 GB si se cuantiza el base a 8 o 4 bits.
- Opciones de despliegue: transformers con PEFT (`PeftModel.from_pretrained` y `merge_and_unload`), vLLM tras fusionar el adaptador, TGI y llama.cpp/Ollama si se convierte el modelo fusionado a GGUF. La model card solo documenta el flujo con transformers y PEFT.
- Latencia y throughput estimados: no disponibles. No se han publicado mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| adaption_multilingual_text_to_sql | 4B (base) + LoRA r=32 | No disponible | Adaptador LoRA para text-to-SQL sobre Qwen3-4B-Base | other | Hugging Face, 0 descargas |
| Qwen/Qwen3-4B-Base | 4B | No disponible en esta ficha | Modelo base generalista | No disponible en esta ficha | Hugging Face, ampliamente usado |
| Adaptadores text-to-SQL sobre modelos 7B (familia genérica) | 7B | Variable | LoRA o fine-tuning completo para SQL | Variable | No disponible como referencia concreta |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de este adaptador con alternativas de la misma categoría. La comparación se limita a parámetros, enfoque y disponibilidad.

## Limitaciones y advertencias

- El nombre incluye "multilingual" pero los metadatos solo declaran inglés y el dataset de entrenamiento no documenta composición lingüística; no hay evidencia de capacidad multilingüe real.
- El conjunto de entrenamiento tiene solo 3.586 filas, con un 99 % de contenido de código y un 1 % de análisis y visualización de datos; el riesgo de sobreajuste y de escasa generalización a dominios SQL diversos es alto.
- No se publican cifras de benchmarks ni de evaluación numérica, solo gráficas; no es posible verificar el rendimiento declarado.
- La licencia es "other" sin texto de licencia específico en la información disponible; antes de uso comercial hay que consultar los términos exactos del repositorio y los del modelo base Qwen3-4B-Base.
- Riesgo de alucinación en la generación de SQL: el adaptador puede producir consultas sintácticamente válidas pero semánticamente incorrectas o referidas a tablas y columnas inexistentes; se recomienda validación contra el esquema antes de ejecutar.
- El repositorio tiene 0 descargas y 0 likes y fue creado y actualizado en el mismo intervalo de tiempo, lo que sugiere un artefacto experimental sin validación comunitaria.
- No se documenta la longitud de contexto efectiva del adaptador ni si el entrenamiento respetó la ventana nativa de Qwen3-4B-Base.
- El adaptador se guarda en FP32; si se fusiona con el base en BF16 hay que verificar que la fusión no introduzca pérdida de precisión relevante.
- No hay información sobre sesgos conocidos, comportamiento en dominios fuera de código ni robustez ante prompts adversarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yasaswi77/adaption_multilingual_text_to_sql
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Plataforma Adaption: https://adaptionlabs.ai

# tadiecool29/Llama-3.2-1B-Amharic-Stance-Sentiment-LoRA-FineT-UnNorm

## Resumen

El modelo `tadiecool29/Llama-3.2-1B-Amharic-Stance-Sentiment-LoRA-FineT-UnNorm` es un adaptador LoRA de clasificación de texto en amárico, desarrollado por el usuario tadiecool29 sobre el modelo base `rasyosef/Llama-3.2-1B-Amharic-Instruct`, una adaptación al amárico de Llama 3.2 de 1B parámetros. El adaptador está especializado en dos tareas simultáneas: detección de postura (stance detection) y análisis de sentimiento sobre texto político en amárico. Resuelve el problema de clasificar la actitud de un texto respecto a un tema o entidad, así como su polaridad emocional, en un idioma de bajos recursos como el amárico.

Se trata de un adaptador PEFT (Parameter-Efficient Fine-Tuning) de rango 16 que entrena únicamente los módulos de atención y las proyecciones MLP del transformer, dejando congelados los pesos del modelo base. El entrenamiento se realizó sobre el dataset `tadiecool29/AmPolSS_Unnormalized`, una variante sin normalización del corpus AmPolSS. El adaptador ocupa aproximadamente 0,1 GB en el repositorio y se distribuye en formato safetensors compatible con la librería `peft`.

Su relevancia radica en que aborda una tarea de clasificación política en un idioma con escasa cobertura en modelos comerciales, demostrando que un modelo de 1B parámetros con fine-tuning LoRA puede alcanzar un macro-F1 cercano a 0,75 en ambas tareas. No obstante, es un adaptador de nicho, con cero descargas y sin verificación externa de sus resultados, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) con adaptador LoRA (PEFT) |
| Parametros totales | ~1,24 mil millones (modelo base Llama 3.2 1B) + adaptador LoRA (r=16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia usada en entrenamiento; el modelo base soporta más, pero el adaptador se entrenó con 256) |
| Tipos de cuantizacion | no disponible (el adaptador se entrenó en bf16 sin QLoRA; el modelo base admite cuantización estándar de Llama) |
| Idiomas soportados | amárico (am) |
| Licencia | other (heredada del modelo base Llama 3.2, sujeta a la Llama 3.2 Community License) |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre un transformer decoder-only de la familia Llama 3.2 con 1B parámetros. La configuración LoRA emplea rango 16, alpha 32, dropout 0,05 y adapta los siete módulos lineales del bloque transformer: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. No se usó cuantización de 4 bits (QLoRA desactivado), por lo que el entrenamiento se realizó en bf16. El adaptador añade un número reducido de parámetros entrenables sobre el modelo base congelado.

El entrenamiento se ejecutó durante 4 épocas efectivas (de 5 configuradas, con early stopping de paciencia 1 época) con batch efectivo de 16 (batch 4 × acumulación de gradientes 4), learning rate 2e-4, longitud máxima de secuencia 256 y semilla 42. La selección del checkpoint no se basó en la pérdida sino en el macro-F1 de validación combinado de stance y sentimiento, alcanzando su mejor valor (0,7656) en la época 2, correspondiente al checkpoint `checkpoint-754`. El dataset de entrenamiento es `tadiecool29/AmPolSS_Unnormalized`, una variante sin normalización del corpus AmPolSS de postura y sentimiento político en amárico. No se documenta el número de tokens ni la composición detallada del dataset.

## Capacidades

- Clasificación de postura (stance detection): determina la actitud de un texto respecto a un tema o entidad política en amárico.
- Análisis de sentimiento: clasifica la polaridad emocional del texto (positiva, negativa, neutra u otras categorías del dataset).
- Clasificación multi-tarea: el adaptador produce simultáneamente predicciones de stance y sentimiento.
- Procesamiento de texto en amárico: entrenado específicamente en este idioma, incluyendo texto político sin normalización.
- No soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso; es un adaptador de clasificación, no un modelo generativo de propósito general.
- No soporta visión, audio ni otras modalidades.

## Casos de uso

- Análisis de opinión política en redes sociales: clasificar publicaciones en amárico según su postura ante partidos o figuras políticas, usando el adaptador sobre el modelo base para procesar lotes de texto y agregar tendencias.
- Monitorización de sentimiento en medios de comunicación etíopes: procesar titulares y artículos en amárico para detectar la polaridad emocional y la postura editorial respecto a temas de actualidad.
- Investigación en ciencias sociales: etiquetar automáticamente corpus de discurso político en amárico para estudios de framing y polarización, aprovechando el macro-F1 de ~0,75 como etiquetado asistido.
- Moderación de contenido en plataformas: detectar posturas hostiles o sentimiento negativo en comentarios en amárico para priorizar revisión humana.
- Análisis de encuestas y comentarios ciudadanos: clasificar respuestas abiertas en amárico sobre políticas públicas según sentimiento y postura.
- Enriquecimiento de datasets para entrenamiento: usar el adaptador como etiquetador débil para pre-anotar grandes volúmenes de texto en amárico antes de una revisión manual, dado su bajo coste computacional (modelo de 1B).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto de evaluación del dataset `AmPolSS_Unnormalized` (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Stance accuracy | 0,7558 |
| Stance macro-F1 | 0,7603 |
| Sentiment accuracy | 0,7384 |
| Sentiment macro-F1 | 0,7356 |
| Avg macro-F1 | 0,7479 |
| Loss de evaluación | 0,1225 |

Mejor macro-F1 de validación durante el entrenamiento: 0,7656 (época 2). No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B parámetros en bf16 requiere aproximadamente 2,5 GB; en cuantización de 8 bits, ~1,3 GB; en 4 bits, ~0,8 GB. El adaptador LoRA añade una cantidad despreciable de memoria.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para el modelo base en bf16; una RTX 3060, RTX 4060 o superior funcionan sin problema. Para lotes grandes, A100 o H100 no son necesarias pero aceleran el throughput.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` + `peft` para cargar el adaptador sobre el modelo base; `vLLM` y `TGI` para servir el modelo fusionado; `llama.cpp`/Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un modelo de 1B con contexto de 256 tokens, la latencia por lote debería ser baja en GPU consumer, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Macro-F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este adaptador (Llama-3.2-1B-Amharic + LoRA) | ~1,24B | 256 (entrenamiento) | Stance + sentimiento (amárico) | 0,7479 (avg) | other (Llama 3.2) | Hugging Face, 0 descargas |
| rasyosef/Llama-3.2-1B-Amharic-Instruct (base) | ~1,24B | no disponible | Generación instruct (amárico) | no disponible | other (Llama 3.2) | Hugging Face |
| Modelos multilingües de clasificación (p. ej. XLM-R base) | ~278M | 512 | Clasificación multilingüe | no disponible para amárico | MIT / varias | Hugging Face |

No se dispone de resultados comparativos directos con otros adaptadores de stance/sentimiento en amárico en la información proporcionada. La comparación con XLM-R es orientativa y no se basa en datos publicados para esta tarea concreta.

## Limitaciones y advertencias

- Ámbito restringido: entrenado únicamente sobre un dataset de stance/sentimiento político en amárico; no se ha evaluado su robustez fuera de ese dominio (texto no político, otros dialectos o registros del amárico, entradas adversariales).
- Longitud de contexto limitada: el adaptador se entrenó con secuencias de máximo 256 tokens; textos más largos pueden degradar el rendimiento o requerir truncamiento.
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false`; no han sido reproducidas de forma independiente.
- Riesgo de sesgo: el dataset AmPolSS puede reflejar sesgos políticos y de anotación propios de su recolección; el adaptador puede heredarlos en sus predicciones.
- Licencia: la licencia "other" remite a la Llama 3.2 Community License del modelo base, que impone restricciones de uso comercial y de redistribución; es necesario revisar sus términos antes de un uso en producción.
- Sin soporte generativo: no debe usarse como modelo de chat o generación; es un clasificador y requiere un pipeline de `text-classification`.
- Adopción nula: cero descargas y cero likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento activo.
- Riesgo de alucinación: al ser un clasificador, el riesgo se manifiesta como etiquetas incorrectas en entradas ambiguas o fuera de distribución, no como texto inventado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/Llama-3.2-1B-Amharic-Stance-Sentiment-LoRA-FineT-UnNorm
- Modelo base: https://huggingface.co/rasyosef/Llama-3.2-1B-Amharic-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/tadiecool29/AmPolSS_Unnormalized
- Librería PEFT: https://github.com/huggingface/peft
- Llama 3.2 (Meta): https://huggingface.co/meta-llama/Llama-3.2-1B

# Raghav-Singhal/1pp-2.81b-v2-raw-sft

## Resumen

1pp-2.81b-v2-raw-sft es un modelo de lenguaje de 2.807.699.328 parámetros desarrollado por Raghav-Singhal en el marco del proyecto One Persona Pretraining (1PP), vinculado a EPFL DLAB. Se trata del peldaño superior (2,81B) de la escalera de escalado "ladder v2", que entrena desde cero cuatro tamaños (0,58B, 0,98B, 1,66B y 2,81B) bajo tres condiciones de datos y tres semillas distintas, con el objetivo de estudiar experimentalmente cómo afecta la composición del corpus de preentrenamiento al comportamiento del modelo final.

La variante "raw" corresponde a la condición de documentos originales: el preentrenamiento se realizó sobre los documentos DCLM-edu sin transformar, con la función de pérdida aplicada a todos los tokens del documento y al token de fin de documento. Sobre esa base se aplicó un ajuste supervisado (SFT) de una época con 400.000 conversaciones, lo que convierte al modelo en un artefacto de investigación conversacional en inglés, no en un asistente de propósito general.

Arquitectónicamente es un decoder estilo Llama de 24 capas, hidden 2.688, FFN 10.752 con SwiGLU, 21 cabezas de atención y 7 cabezas KV (head dim 128), RMSNorm, RoPE con base 10.000, embeddings no atados y longitud de secuencia de 4.096 tokens. Su relevancia es metodológica: forma parte de un conjunto de modelos entrenados con flujo de datos alineado por paso, lo que permite comparaciones controladas entre condiciones y semillas, y su licencia Apache 2.0 facilita la reproducibilidad del estudio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 2.688, FFN 10.752 SwiGLU, 21 cabezas de atencion / 7 KV, head dim 128, RMSNorm, RoPE base 10.000, embeddings no atados, sin biases, sin QK-norm) |
| Parametros totales | 2.807.699.328 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | no disponible (el repositorio solo publica pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers); repositorio de 11,2 GB |
| Tokenizer | Vocabulario SmolLM2 (49.152) mas `<|pad|>`; `<|endoftext|>` como token de fin de documento |
| Tamano del repositorio | 11,2 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder denso de estilo Llama con 24 capas, dimensión oculta de 2.688 y FFN de 10.752 con activación SwiGLU. Usa 21 cabezas de atención con 7 cabezas KV (atención GQA con dimensión de cabeza 128), RMSNorm, RoPE con base 10.000, embeddings de entrada y salida no atados y ausencia de biases y de QK-norm. La longitud de secuencia es de 4.096 tokens y el tokenizer parte del vocabulario SmolLM2 (49.152 entradas) más un token `<|pad|>`.

El preentrenamiento se realizó sobre los documentos originales de DCLM-edu, con pérdida sobre todos los tokens del documento y sobre `<|endoftext|>`, usando los primeros 53.709 pasos del flujo alineado por paso de 1PP (112,64 mil millones de posiciones de token), que coinciden con los primeros pasos del pase principal de 31.777 pasos del estudio en el mismo orden. El batch global fue de 512 × 4.096 tokens con enmascaramiento de atención entre documentos. El optimizador combina Muon (shape scaling, LR matricial 0.005) para las matrices y Adam para el resto de parámetros (LR 1,29e-3 para embeddings y capa de salida, 3e-3 para las normas), con warmup de 3.378 pasos, fase constante y decaimiento lineal en los últimos 5.370 pasos hasta 1/100, weight decay 0.1, desviación de inicialización 0.0078 y precisión bf16.

El SFT consistió en una época sobre una mezcla de 400.000 conversaciones: `jkminder/model-raising-pb-100k-3c-mt-sft` (98,5k multiturno), `dlab-spp/sp-sft-normal-300k` sin los prompts duplicados del primer conjunto (271,6k) y una muestra de 30k de `dlab-spp/sp-sft-safety-180k`. Se usó la misma pila de entrenamiento (Megatron, Muon), formato ChatML sin turno de sistema y pérdida solo en los turnos del asistente, con LR matricial 0.001, semilla 28, batch global de 128 × 4.096 y decaimiento lineal a 1/10 tras un warmup del 3%. Una versión anterior con LR matricial 0.002 colapsaba fuera del formato de chat (bucles y respuestas sin sentido); el reentrenamiento del 21 de noviembre de 2026 con LR 0.001 superó la puerta de calidad, con PIQA, ARC-Easy y TriviaQA cercanos a sus modelos hermanos y como máximo un 40% de respuestas sin sentido a preguntas seguras formuladas fuera del formato de chat.

## Capacidades

- Generación de texto conversacional en inglés, con formato ChatML sin turno de sistema.
- Razonamiento básico de sentido común y respuesta a preguntas factuales, validado en la puerta de calidad con PIQA, ARC-Easy y TriviaQA.
- Capacidad de seguir instrucciones dentro de conversaciones multiturno, gracias al entrenamiento SFT sobre 400k conversaciones.
- Alineación de seguridad parcial, derivada de la muestra de 30k conversaciones del conjunto de seguridad.
- Sin soporte documentado de tool calling ni function calling.
- Sin soporte documentado de agentes ni razonamiento multi-paso explícito.
- Sin modo de pensamiento (thinking mode), sin capacidades de visión ni de audio.
- Multilingüismo limitado al inglés.
- Contexto de 4.096 tokens, adecuado para conversaciones de longitud moderada pero no para documentos largos.

## Casos de uso

- Investigación sobre escalado y composición de datos: el modelo sirve como peldaño de 2,81B en la escalera 1PP, permitiendo comparar pérdidas de validación entre condiciones (documentos originales frente a otras variantes) y semillas con el mismo flujo de datos alineado por paso.
- Reproducción de experimentos de preentrenamiento: al publicarse pesos, logs de wandb y referencias de pérdida de Megatron verificadas contra los pesos de Hugging Face, se puede auditar la reproducibilidad del pipeline completo.
- Estudio de los efectos del SFT: la comparación entre la versión con LR 0.002 (que colapsaba fuera del formato de chat) y la versión con LR 0.001 permite analizar cómo la tasa de aprendizaje del ajuste afecta a la degradación fuera de distribución.
- Evaluación de alineación y seguridad en modelos pequeños: el modelo puede usarse como sujeto de pruebas en benchmarks de seguridad y de respuestas a preguntas sensibles, dado que fue entrenado con una muestra explícita de conversaciones de seguridad.
- Generación de texto en inglés para tareas de chat de dominio general con contexto corto: con 4.096 tokens de ventana y formato ChatML, puede desplegarse en prototipos de asistentes conversacionales donde no se requiera tool calling ni contexto largo.
- Base para experimentos de ajuste fino posterior: al ser un checkpoint SFT con licencia Apache 2.0 y pesos en safetensors, es adecuado como punto de partida para estudios de fine-tuning, DPO o destilación en entornos de investigación.
- Comparación de eficiencia entre tamaños de la escalera: los cuatro tamaños de ladder v2 comparten flujo de datos y receta, lo que permite medir curvas de escalado y coste computacional por token de asistente (20,3 tokens de asistente por parámetro).

## Benchmarks y rendimiento

La model card no publica resultados numéricos de benchmarks estándar (MMLU, HumanEval, GSM8K). Solo se documentan pérdidas de validación y la verificación de los pesos:

| Metrica | Valor |
|---|---|
| Pérdida de validación (texto de asistente) | 2,886 |
| Pérdida de validación (texto de usuario) | 3,518 |
| Pérdida de validación (texto de documento) | 2,308 |
| Pérdida de validación (tokens de entrenamiento de la condición) | 2,309 (`raw_doc_eod(8+5)`) |
| Pérdida SFT en held-out (tokens de asistente, 1.998 conversaciones) | 1,835 |
| Verificación HF vs Megatron (sft_val segmentos [3, 4]) | 1,8352 vs 1,8352 (diferencia absoluta 0,0001) |

La model card indica que la versión reentrenada quedó "cercana a sus modelos hermanos" en PIQA, ARC-Easy y TriviaQA, pero no se proporcionan las cifras concretas. No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,6 GB solo para pesos (2,81B × 2 bytes), más overhead de activaciones y caché KV; en la práctica, unos 7-8 GB con contexto de 4.096 tokens.
- VRAM estimada en fp32: aproximadamente 11,2 GB solo para pesos.
- Cuantización: no se publican variantes GGUF, AWQ ni GPTQ; para cuantizar habría que convertir los safetensors a esos formatos con herramientas externas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para inferencia en bf16; también cabe en GPUs consumer de 12 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080) con contexto reducido.
- Cabe en GPU consumer: sí, en tarjetas con al menos 12 GB de VRAM para bf16 y contexto de 4.096; en 8 GB requeriría cuantización a 8 bits o menor.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (etiqueta `text-generation-inference` y `endpoints_compatible` en el repositorio), y previsiblemente vLLM y llama.cpp tras conversión a GGUF, aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| 1pp-2.81b-v2-raw-sft | 2,81B | 4.096 | Apache 2.0 | Hugging Face (transformers, safetensors) | Artefacto de investigación 1PP, solo inglés, sin benchmarks estándar publicados |
| 1pp-1.66B (peldaño 1,7B del estudio) | 1,66B | 4.096 | Apache 2.0 | Hugging Face (colección 1pp) | Mismo flujo de datos y receta; permite comparar curvas de escalado |
| SmolLM2 (familia, mismo tokenizer) | 135M / 360M / 1,7B | 8.192 en algunas variantes | Apache 2.0 | Hugging Face | Modelo de propósito general con benchmarks publicados; comparte vocabulario de 49.152 |
| Llama 3.2 1B / 3B | 1B / 3B | 128k | Llama 3.2 Community License | Hugging Face | Asistente generalista multilingüe con tool calling; licencia no Apache |

La comparación con modelos de propósito general debe tomarse con cautela: 1pp-2.81b-v2-raw-sft es un artefacto de investigación sin evaluación estándar publicada, por lo que no es directamente comparable en rendimiento con asistentes comerciales o de código abierto orientados a producción.

## Limitaciones y advertencias

- Es un artefacto de investigación del proyecto 1PP (EPFL DLAB), no un asistente de propósito general; el autor lo declara explícitamente.
- Solo soporta inglés; no se ha entrenado ni evaluado en otros idiomas.
- Ventana de contexto de 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- El formato de chat es ChatML sin turno de sistema; el modelo nunca vio un turno de sistema, por lo que introducirlo puede degradar la calidad de las respuestas.
- La versión anterior del SFT (LR matricial 0.002) colapsaba fuera del formato de chat, con bucles y respuestas sin sentido; la versión actual admite hasta un 40% de respuestas sin sentido a preguntas seguras formuladas fuera del formato de chat, según la puerta de calidad del autor.
- Riesgo de alucinación no cuantificado: no se han publicado evaluaciones de factualidad ni de tasas de alucinación.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse sobre DCLM-edu y mezclas de conversaciones, puede heredar sesgos de esos corpus.
- Sin soporte documentado de tool calling, agentes, visión, audio ni modo de pensamiento.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de investigación sin garantías de calidad, su uso en producción requiere evaluación propia.
- No se publican variantes cuantizadas ni mediciones de latencia o throughput, lo que dificulta planificar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-raw-sft
- Colección 1PP: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Logs de entrenamiento (preentrenamiento): https://wandb.ai/raghav_singhal/1pp-training
- Logs de entrenamiento (SFT): https://wandb.ai/raghav_singhal/1pp-sft
- Conjunto SFT multiturno: https://huggingface.co/jkminder/model-raising-pb-100k-3c-mt-sft
- Conjunto SFT normal: https://huggingface.co/dlab-spp/sp-sft-normal-300k
- Conjunto SFT de seguridad: https://huggingface.co/dlab-spp/sp-sft-safety-180k

# Raghav-Singhal/1pp-2.81b-v2-raw-seed42-sft

## Resumen

1pp-2.81b-v2-raw-seed42-sft es un modelo de lenguaje de 2.807.699.328 parámetros desarrollado por Raghav-Singhal en el marco del proyecto One Persona Pretraining (1PP) del laboratorio DLAB de la EPFL. Se trata del escalón superior (2.81B) de una escalera de escalado (ladder v2) que entrena modelos de cuatro tamaños (0.58B, 0.98B, 1.66B y 2.81B) bajo tres condiciones de datos y tres semillas distintas, todos desde cero sobre el mismo flujo de datos alineado por pasos. Su propósito no es ser un asistente de uso general, sino un artefacto de investigación para estudiar cómo afectan la composición de los datos de preentrenamiento y la inicialización de parámetros al comportamiento final del modelo.

La variante "raw" corresponde a la condición de documentos originales (DCLM-edu), frente a otras condiciones que introducen conversaciones adversariales o texto de usuario. La semilla 42 fija únicamente la inicialización de pesos, mientras que el orden de los lotes es idéntico entre semillas. Tras el preentrenamiento, el modelo recibió un ajuste supervisado (SFT) de una época sobre una mezcla de 400.000 conversaciones, y fue re-entrenado el 21 de noviembre de 2026 con una tasa de aprendizaje menor para corregir un colapso fuera del formato de chat detectado en la versión anterior.

Arquitectónicamente es un decoder estilo Llama de 24 capas, con 2.688 dimensiones ocultas, FFN de 10.752 con SwiGLU, 21 cabezas de atención y 7 cabezas KV (GQA), contexto de 4.096 tokens y tokenizador basado en el vocabulario de SmolLM2. La licencia es Apache 2.0 y los pesos están en safetensors, con un tamaño de repositorio de 11,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (24 capas, hidden 2.688, FFN 10.752 SwiGLU, 21 cabezas / 7 KV, RMSNorm, RoPE base 10.000, embeddings no atados, sin biases, sin QK-norm) |
| Parametros totales | 2.807.699.328 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens |
| Tipos de cuantizacion | No disponible (la model card no documenta cuantizaciones publicadas; al ser safetensors en bf16 es convertible a GGUF/AWQ/GPTQ con herramientas externas) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); repositorio de 11,2 GB |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso de 24 capas con atención de consultas agrupadas (21 cabezas de consulta y 7 de clave/valor, dimensión de cabeza 128), normalización RMSNorm, activación SwiGLU en la FFN y embeddings de entrada y salida no atados. El tokenizador usa el vocabulario de SmolLM2 (49.152 tokens) más un token `<|pad|>`; `<|endoftext|>` actúa como token de fin de documento. La longitud de secuencia de entrenamiento es de 4.096 tokens con enmascaramiento de atención entre documentos.

El preentrenamiento se realizó sobre los primeros 53.709 pasos del flujo alineado de 1PP (112,64 mil millones de posiciones de token), con batch global de 512 secuencias de 4.096 tokens, optimizador Muon para las matrices (escalado por forma, LR 0,005) y Adam para el resto de parámetros (LR 1,29e-3 para embeddings y capa de salida, 3e-3 para normas), warmup de 3.378 pasos, decaimiento lineal en los últimos 5.370 pasos hasta 1/100, weight decay 0,1 e inicialización con desviación estándar 0,0078 en bf16. La pérdida de validación final sobre 2.433 documentos retenidos fue de 2,308 por token en texto de documento y 2,374 en texto de asistente. El SFT consistió en una época sobre 400.000 conversaciones (98,5k multiturno del conjunto model-raising-pb-100k-3c-mt-sft, 271,6k de sp-sft-normal-300k sin duplicados y 30k de muestra de sp-sft-safety-180k), con ChatML sin turno de sistema, pérdida solo en turnos de asistente y LR de matriz 0,001; la pérdida de validación SFT retenida fue de 1,834.

## Capacidades

- Generación de texto conversacional en inglés con formato ChatML sin turno de sistema.
- Conversación multiturno, entrenada explícitamente sobre un conjunto con trazas multiturno.
- Respuestas alineadas con seguridad mediante la mezcla de SFT que incluye un subconjunto de datos de seguridad.
- Razonamiento básico y respuesta a preguntas de cultura general, verificado en las puertas de calidad del autor con PIQA, ARC-Easy y TriviaQA.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso estructurado.
- No dispone de modo de pensamiento (etiquetas think) ni de visión, audio u otras modalidades.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Investigación sobre composición de datos de preentrenamiento: el modelo sirve como punto de comparación controlado frente a sus hermanos de otras condiciones y semillas para aislar el efecto de los documentos originales frente a datos conversacionales.
- Estudios de escalado (scaling laws): al formar parte de una escalera de cuatro tamaños entrenados sobre el mismo flujo de datos, permite ajustar curvas de pérdida frente a parámetros y tokens con 20,3 tokens de asistente por parámetro.
- Reproducibilidad de experimentos: la semilla 42 con orden de lotes fijo facilita replicar resultados y comparar inicializaciones.
- Generación de texto en inglés de dominio general en entornos de investigación: respuestas conversacionales sencillas con contexto de hasta 4.096 tokens.
- Evaluación de alineación y seguridad: el subconjunto de seguridad del SFT permite analizar el comportamiento del modelo ante preguntas sensibles en un entorno controlado.
- Base para ajuste fino posterior: al ser un modelo pequeño (2,81B) con licencia Apache 2.0, es adecuado como punto de partida para experimentos de SFT o DPO en tareas específicas en inglés.
- Despliegue en hardware modesto para pruebas: su tamaño permite inferencia en una sola GPU de consumo con cuantización, útil para prototipos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta pérdidas de validación (2,308 en texto de documento, 2,374 en texto de asistente, 1,834 en tokens de asistente tras SFT) y menciona que el modelo superó una puerta de calidad con PIQA, ARC-Easy y TriviaQA cercanos a sus modelos hermanos, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 5,6 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 7-8 GB con contexto completo de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 3 GB de pesos.
- VRAM estimada en cuantización de 4 bits: alrededor de 1,5-2 GB de pesos.
- GPU recomendadas para producción: A100, H100 o L40S para mayor throughput; RTX 4090 o A6000 suficientes para bf16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y superiores, especialmente con cuantización.
- Opciones de despliegue: transformers con text-generation-inference (el modelo declara endpoints_compatible), vLLM, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| 1pp-2.81b-v2-raw-seed42-sft | 2,81B | 4.096 | Apache 2.0 | Artefacto de investigación; sin benchmarks publicados |
| SmolLM2-1.7B | 1,7B | 8.192 | Apache 2.0 | Usa el mismo tokenizador; asistente general con benchmarks publicados |
| Qwen2.5-3B | 3,09B | 32.768 | Apache 2.0 | Asistente general multilingüe con tool calling y benchmarks publicados |
| Llama 3.2-3B | 3,21B | 131.072 | Llama 3.2 Community License | Asistente general con visión y contexto muy superior |

La comparación con estos modelos es orientativa: el 1pp-2.81b es un artefacto de investigación sin evaluación estandarizada publicada, por lo que no es directamente equiparable en rendimiento a asistentes de propósito general.

## Limitaciones y advertencias

- El propio autor lo describe como artefacto de investigación del proyecto 1PP y no como asistente de propósito general.
- La versión SFT anterior (LR de matriz 0,002) colapsaba fuera del formato de chat, con bucles o respuestas sin sentido; aunque la versión actual superó la puerta de calidad, persiste hasta un 40% de respuestas sin sentido a preguntas seguras formuladas fuera de la plantilla de chat.
- El modelo nunca vio un turno de sistema durante el entrenamiento; introducirlo puede degradar el comportamiento.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Contexto limitado a 4.096 tokens, inferior al de asistentes contemporáneos.
- Riesgo de alucinación inherente a un modelo de 2,81B entrenado sobre 112,64 mil millones de posiciones de token, sin datos de evaluación que lo cuantifiquen.
- Sesgos no evaluados: la model card no documenta análisis de sesgo.
- No hay soporte documentado de tool calling, agentes ni modo de razonamiento.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de benchmarks y de garantías de calidad desaconseja su uso en producción sin evaluación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Raghav-Singhal/1pp-2.81b-v2-raw-seed42-sft
- Colección 1pp: https://huggingface.co/collections/Raghav-Singhal/1pp-6a999df54bfcf9335355a649
- Registros de entrenamiento (preentrenamiento): https://wandb.ai/raghav_singhal/1pp-training
- Registros de entrenamiento (SFT): https://wandb.ai/raghav_singhal/1pp-sft

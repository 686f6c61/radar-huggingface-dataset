# spadeMIA/pythia-2.8b-goodwiki-lora-r64

## Resumen

El modelo `spadeMIA/pythia-2.8b-goodwiki-lora-r64` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base `EleutherAI/pythia-2.8b`, un transformer decoder-only de 2.800 millones de parámetros desarrollado por EleutherAI. El adaptador ha sido producido por el SPADE Lab de la Universidad Koç en el marco de un proyecto de investigación sobre inferencia de pertenencia (membership inference), una técnica de auditoría de privacidad que busca determinar si un ejemplo concreto formó parte del conjunto de entrenamiento de un modelo.

El adaptador se entrena específicamente sobre el split `train` del corpus `spadeMIA/GoodWiki_Corpus_1024_2040`, compuesto por 10.000 filas de texto wiki con longitudes de entre 1.024 y 2.039 tokens (media de 1.840,7 y mediana de 1.926), todas ellas etiquetadas como membership-positive. El objetivo no es proporcionar un modelo de propósito general, sino servir como artefacto controlado para estudiar cómo el fine-tuning con LoRA afecta a la memorización y a la detectabilidad de pertenencia.

Por tanto, se trata de un checkpoint de investigación con un alcance muy delimitado: no está pensado para despliegue en producción, sino como pieza experimental reproducible (semilla fija 42, configuración documentada, sin checkpoints intermedios). Su relevancia actual reside en la creciente necesidad de metodologías de auditoría de datos de entrenamiento en modelos open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Pythia-2.8B) con adaptador LoRA (PEFT) |
| Parametros totales | 2.800 millones en el modelo base; el adaptador LoRA ocupa aproximadamente 0,3 GB en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima de entrenamiento del adaptador); el modelo base Pythia-2.8B soporta hasta 2.048 tokens |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors en precisión de entrenamiento bf16; el modelo base admite cuantizaciones de la comunidad, no documentadas en esta ficha) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `EleutherAI/pythia-2.8b`, un transformer decoder-only con atención multi-cabeza estándar y capas feed-forward densas. Los módulos objetivo de la adaptación LoRA son `query_key_value`, `dense`, `dense_h_to_4h` y `dense_4h_to_h`, es decir, las proyecciones de atención y las dos capas densas del bloque MLP. La configuración LoRA emplea rango 64, alpha 128, dropout 0,05 y se entrena en bf16 con TF32 activado y gradient checkpointing.

El entrenamiento usa 2 épocas sobre las 10.000 filas del split `train`, con learning rate constante de 2e-4 precedido de un warmup del 1 %, weight decay 0,0, clipping de norma de gradiente a 1,0 y optimizador AdamW. El batch efectivo es de 32 (batch por dispositivo 1 con acumulación de 32 pasos). La longitud máxima de secuencia es de 2.048 tokens y cada ejemplo incluye un token EOS añadido. No se guardaron checkpoints intermedios, solo el adaptador final. El split `test` no se cargó ni se usó en entrenamiento; el registro de eval-loss se hizo únicamente sobre `train[:50]` con fines de monitorización, sin selección de checkpoint.

## Capacidades

- Generación de texto condicionada al dominio del corpus GoodWiki, heredada del modelo base Pythia-2.8B.
- Modelado de lenguaje causal y cálculo de perplejidad sobre secuencias de hasta 2.048 tokens.
- Servir como artefacto experimental para auditoría de privacidad y estudios de membership inference.
- Fine-tuning adicional mediante PEFT sobre el adaptador existente.
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento extendido ni etiquetas think.
- No dispone de capacidades de visión ni audio.
- Capacidades multilingües: no documentadas para este adaptador; las del modelo base Pythia están limitadas principalmente al inglés.

## Casos de uso

- Investigación en membership inference: el adaptador permite comparar la confianza del modelo sobre ejemplos vistos (split `train`) frente a ejemplos no vistos (split `test`), midiendo la separabilidad de las distribuciones de loss para calibrar ataques de inferencia de pertenencia.
- Auditoría de privacidad de pipelines de fine-tuning: sirve como caso controlado para evaluar en qué medida un ajuste LoRA de rango 64 sobre 10.000 ejemplos incrementa la memorización medible respecto al modelo base sin adaptar.
- Estudio de la relación entre longitud de secuencia y memorización: el corpus tiene longitudes entre 1.024 y 2.039 tokens, lo que permite analizar si los ejemplos más largos son más o menos detectables como miembros.
- Reproducción de experimentos: la configuración completa (semilla 42, hiperparámetros, dataset y split) permite replicar el entrenamiento y validar resultados de investigación de terceros.
- Benchmark de técnicas de defensa: permite evaluar mitigaciones como regularización, early stopping o limitación de épocas frente a la fuga de información de pertenencia.
- Docencia y formación: ejemplo didáctico de entrenamiento PEFT con `run_lora.py` y de diseño de experimentos de privacidad en modelos open source.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador en sí ocupa aproximadamente 0,3 GB; el modelo base de 2.800 millones de parámetros requiere en torno a 5,6 GB en fp16/bf16 y alrededor de 2,8-3,5 GB en cuantización de 4 bits (estimación teórica, no verificada en la documentación).
- GPU recomendadas: A100 40 GB o H100 para entrenamiento con la configuración documentada (batch efectivo 32, secuencias de 2.048 tokens, gradient checkpointing); RTX 4090, RTX 3090 o A10G suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más de VRAM para inferencia en bf16, y en 6 GB con cuantización de 4 bits.
- Opciones de despliegue: carga mediante `peft` + `transformers`; el modelo base puede servirse con vLLM o TGI y el adaptador cargarse dinámicamente; para CPU, conversión a GGUF y uso con llama.cpp u Ollama (no documentado por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spadeMIA/pythia-2.8b-goodwiki-lora-r64 | 2,8 B (base) + adaptador LoRA r64 | 2.048 | Adaptador PEFT de investigación | no disponible | Hugging Face (7 descargas) |
| EleutherAI/pythia-2.8b | 2,8 B | 2.048 | Modelo base denso | Apache 2.0 (modelo base) | Hugging Face |
| Adaptadores LoRA genéricos sobre Pythia | 2,8 B (base) + adaptador | 2.048 | PEFT | variable | Hugging Face |

La comparación con alternativas orientadas a producción no resulta pertinente: este checkpoint no compite en capacidad general, sino que es un artefacto de investigación con un dataset y un propósito acotados. Frente al modelo base, la diferencia medible relevante es el sobreajuste deliberado al corpus GoodWiki, que es precisamente lo que se estudia.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del corpus wiki y del modelo base Pythia, no evaluados en esta ficha.
- Riesgo de alucinación: elevado si se usa como modelo de propósito general; no ha sido alineado con RLHF ni DPO.
- Limitaciones de contexto: ventana máxima de 2.048 tokens; las secuencias más largas se truncan.
- Limitaciones de idioma: no se documentan idiomas soportados; el modelo base está orientado principalmente al inglés.
- Restricciones de licencia: la licencia no está declarada en la model card, lo que impide confirmar el uso comercial; debe consultarse con los autores antes de cualquier uso fuera de investigación.
- Caveat de producción: es un checkpoint de investigación con sobreajuste intencionado a un corpus concreto; no debe desplegarse en aplicaciones de cara al usuario.
- Sin checkpoints intermedios ni evaluación sobre el split `test`: no hay métricas publicadas de generalización ni de calidad de generación.
- El adaptador solo es utilizable junto con `EleutherAI/pythia-2.8b`; no es un modelo autónomo.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/spadeMIA/pythia-2.8b-goodwiki-lora-r64
- Dataset de entrenamiento: https://huggingface.co/datasets/spadeMIA/GoodWiki_Corpus_1024_2040
- Modelo base: https://huggingface.co/EleutherAI/pythia-2.8b

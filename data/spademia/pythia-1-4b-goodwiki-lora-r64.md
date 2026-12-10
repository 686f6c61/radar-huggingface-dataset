# spadeMIA/pythia-1.4b-goodwiki-lora-r64

## Resumen

El modelo `spadeMIA/pythia-1.4b-goodwiki-lora-r64` es un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base EleutherAI/pythia-1.4b. Lo desarrolla el laboratorio SPADE de la Universidad Koç (Estambul) como parte de un proyecto de investigación sobre inferencia de pertenencia (*membership inference*), una técnica que busca determinar si un ejemplo concreto formó parte del conjunto de entrenamiento de un modelo. No se trata, por tanto, de un modelo de propósito general, sino de un artefacto de investigación diseñado para estudiar cómo el ajuste fino con LoRA modifica la huella que deja un dato en los pesos del modelo.

El adaptador se ha entrenado sobre el corpus `spadeMIA/GoodWiki_Corpus_1024_2040`, un conjunto de 10.000 filas de texto wiki de entre 1.024 y 2.039 tokens, todas ellas etiquetadas como positivas en cuanto a pertenencia. El resultado es un checkpoint que memoriza de forma deliberada ese subconjunto, lo que lo convierte en una pieza útil para calibrar ataques de inferencia de pertenencia, pero inadecuado para despliegues de generación de texto en producción.

Por su naturaleza (adaptador PEFT de rango 64 sobre un transformer de 1.400 millones de parámetros), el modelo hereda la arquitectura y el tokenizador de Pythia, incluida su ventana de contexto de 2.048 tokens. La relevancia actual del checkpoint es metodológica: permite a investigadores reproducir experimentos de privacidad y comparar la señal de pertenencia entre el modelo base y su versión ajustada, algo que resulta difícil con adaptadores genéricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-NeoX) sobre el que se aplica un adaptador LoRA |
| Parametros totales | 1.400 millones en el modelo base; el adaptador LoRA añade un número no especificado de parámetros (r=64, alfa=128) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens (heredada de Pythia-1.4b; longitud máxima de entrenamiento del adaptador: 2.048) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización dependería del modelo base) |
| Idiomas soportados | No disponible (el corpus de entrenamiento es de Wikipedia en inglés, pero no se declara oficialmente) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base EleutherAI/pythia-1.4b |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Pythia-1.4b, un transformer decoder-only de la familia GPT-NeoX con 1.400 millones de parámetros, 24 capas, dimensión oculta de 2.048 y atención multi-cabeza de 16 cabezas. La técnica PEFT empleada es LoRA con rango 64 y alfa 128, con dropout de 0,05, aplicada a los módulos `query_key_value`, `dense`, `dense_h_to_4h` y `dense_4h_to_h`. Esto significa que se adaptan tanto las proyecciones de atención como las dos capas feed-forward del bloque, lo que otorga al adaptador una capacidad de modificación considerable a pesar de su bajo número de parámetros.

El entrenamiento se realizó durante 2 épocas con tasa de aprendizaje constante de 2e-4, calentamiento del 1 % de los pasos, weight decay nulo, norma de gradiente máxima 1,0, batch efectivo de 32 (batch por dispositivo 1 con 32 pasos de acumulación), precisión bf16, TF32 activado, checkpointing de gradientes y optimizador AdamW. La semilla fue 42. El conjunto de datos contiene 10.000 filas del split `train`, todas ellas positivas en pertenencia, con longitudes entre 1.024 y 2.039 tokens (media 1.840,7; mediana 1.926) más un token EOS añadido. No se cargó ni entrenó sobre el split `test`, y el registro de pérdida de evaluación usó únicamente `train[:50]` con fines de monitorización, sin selección de checkpoint. No se aplicaron RLHF, DPO ni técnicas de alineación.

## Capacidades

- Generación de texto autoregresiva en inglés, heredada del modelo base Pythia-1.4b, aunque el ajuste LoRA está orientado a memorización y no a calidad generativa.
- Memorización deliberada de los 10.000 documentos del corpus `GoodWiki_Corpus_1024_2040`, lo que constituye su función principal como artefacto de investigación.
- Reproducción de la señal de pertenencia para experimentos de *membership inference*: el adaptador permite comparar la confianza del modelo sobre datos vistos frente a no vistos.
- Soporte de tool calling / function calling: no disponible; el modelo base Pythia no incluye plantilla de herramientas ni entrenamiento específico.
- Soporte de agentes y razonamiento multi-paso: no disponible; no hay entrenamiento orientado a agentes.
- Capacidades multilingües: no declaradas; el corpus es de Wikipedia en inglés y el modelo base está entrenado mayoritariamente en inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en privacidad de modelos: el adaptador sirve para medir la eficacia de ataques de inferencia de pertenencia (por ejemplo, comparando pérdida o *perplexity* entre miembros y no miembros) y para validar defensas como el *early stopping* o el *dropout* diferencial.
- Calibración de ataques de pérdida y de referencia: al conocer exactamente qué documentos fueron vistos (10.000 filas positivas), se puede construir una curva ROC fiable de detección de pertenencia sobre el modelo ajustado frente al base.
- Estudio del efecto del rango LoRA en la memorización: con r=64 y cuatro módulos objetivo, el checkpoint permite comparar con variantes de rango menor o mayor para determinar cómo la capacidad del adaptador modula la huella de los datos.
- Evaluación de mecanismos de *unlearning*: el adaptador sirve como caso de prueba para técnicas que intentan eliminar la influencia de un subconjunto de datos, midiendo la reducción de la señal de pertenencia sin degradar el rendimiento general.
- Auditoría de pipelines de ajuste fino: permite verificar si un pipeline de entrenamiento (con la configuración documentada) filtra información sobre sus datos de entrenamiento a través de los pesos del adaptador.
- Docencia y reproducción experimental: al estar generado automáticamente por `run_lora.py` y documentar todos los hiperparámetros, es un ejemplo reproducible para cursos sobre PEFT y privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Pythia-1.4b en bf16 requiere aproximadamente 2,8 GB de pesos; en fp32, unos 5,6 GB; en cuantización de 8 bits, alrededor de 1,5 GB; en 4 bits, cerca de 0,8 GB. El adaptador LoRA añade un tamaño despreciable (el repositorio completo ocupa 0,2 GB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para bf16 (RTX 3050, RTX 4060, T4); para fp32 se recomienda al menos 8 GB (RTX 3060, RTX 4060 Ti). Para entrenamiento o evaluación por lotes, A100 o H100 son adecuadas pero sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas con 6-8 GB o más, como RTX 3060, RTX 4060, RTX 4070 o superiores.
- Opciones de despliegue: al ser un adaptador PEFT, se carga con `peft` sobre el modelo base en PyTorch/Transformers. Para inferencia optimizada puede fusionarse el adaptador con el modelo base y exportarse a vLLM o TGI; también es posible convertirlo a GGUF para llama.cpp u Ollama, aunque no se proporcionan conversiones oficiales.
- Latencia y throughput estimados: no disponibles; dependerán del hardware y del backend. Como referencia orientativa, un modelo de 1.400 millones de parámetros en una RTX 4090 puede generar decenas de tokens por segundo en bf16, pero no se han publicado mediciones para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| spadeMIA/pythia-1.4b-goodwiki-lora-r64 | 1.400 M (base) + adaptador LoRA | 2.048 | Adaptador PEFT para investigación de privacidad | No disponible | Hugging Face (8 descargas) |
| EleutherAI/pythia-1.4b | 1.400 M | 2.048 | Modelo base decoder-only | Apache 2.0 | Hugging Face, ampliamente usado |
| EleutherAI/pythia-1.4b-deduped | 1.400 M | 2.048 | Modelo base entrenado sobre corpus deduplicado | Apache 2.0 | Hugging Face |
| Adaptadores LoRA genéricos sobre Pythia-1.4b | 1.400 M (base) + adaptador | 2.048 | Ajuste fino supervisado para tareas concretas | Variable según autor | Hugging Face |

La comparación directa con modelos de propósito general no es significativa, ya que este checkpoint no está diseñado para tareas de generación o razonamiento, sino como instrumento de medición de privacidad. Frente al modelo base, la diferencia clave es la memorización controlada del corpus; frente a otros adaptadores LoRA, la diferencia es la documentación exhaustiva de hiperparámetros y la ausencia de selección de checkpoint.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos del corpus de Wikipedia en inglés y del modelo base Pythia, que ha sido objeto de estudios por sesgos de género y religión; el ajuste LoRA no los corrige y puede reforzar los presentes en el subconjunto de 10.000 documentos.
- Riesgo de alucinación: alto en usos generativos, ya que el adaptador está entrenado para memorizar, no para responder con precisión; no debe emplearse como asistente factual.
- Limitaciones de contexto e idioma: ventana de 2.048 tokens, insuficiente para muchos casos de producción; el corpus es en inglés y no se declaran capacidades multilingües.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, lo que impide determinar si se permite el uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Naturaleza del artefacto: es un checkpoint de investigación con 8 descargas y sin pipeline declarado; no hay garantías de mantenimiento, soporte ni evaluación independiente.
- Riesgo de privacidad: al estar entrenado sobre datos potencialmente identificables, su uso debe limitarse a entornos de investigación controlados; la memorización deliberada podría facilitar la extracción de contenido del corpus.
- Ausencia de benchmarks: no hay métricas publicadas de calidad, lo que impide comparar su rendimiento generativo con alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spadeMIA/pythia-1.4b-goodwiki-lora-r64
- Dataset de entrenamiento: https://huggingface.co/datasets/spadeMIA/GoodWiki_Corpus_1024_2040
- Modelo base: https://huggingface.co/EleutherAI/pythia-1.4b
- Documentación de PEFT: https://huggingface.co/docs/peft
- Repositorio de Pythia (EleutherAI): https://github.com/EleutherAI/pythia

# tiantiaf/childvox-babblecor-whisper-large

## Resumen

ChildVox BabbleCor Whisper Large es un modelo de clasificación de audio derivado de openai/whisper-large-v3 y ajustado por Tiantian Feng (University of Southern California) sobre el corpus BabbleCor. Su tarea no es la transcripción de voz, sino la clasificación de la madurez vocal infantil en cinco categorías: Canonical (sílabas maduras con transición consonante-vocal), Non-Canonical (vocalizaciones inmaduras como vocales o consonantes aisladas), Crying, Laughing y Junk (ruido, habla adulta o audio ininteligible). El modelo forma parte del benchmark ChildVox, aceptado en EMNLP 2026 Main, que evalúa sistemas de audio y modelos audio-lenguaje en la caracterización del sonido durante la infancia.

El modelo reutiliza el encoder de Whisper Large v3 (aproximadamente 1.550 millones de parámetros en el modelo base completo) y añade una cabeza de clasificación sobre las representaciones del encoder. El repo ocupa 0,3 GB, lo que sugiere que los pesos publicados corresponden al encoder más la cabeza de clasificación, no al decoder de generación de texto. Se distribuye en formato safetensors con la librería transformers y una implementación propia (WhisperWrapper) incluida en el repositorio GitHub del proyecto.

Es relevante para investigadores en desarrollo infantil, adquisición del lenguaje y análisis de audio pediátrico, ya que automatiza una anotación que tradicionalmente requiere revisión experta. No obstante, el autor restringe explícitamente el uso clínico, diagnóstico, vigilancia y comercial, lo que limita su aplicabilidad fuera del ámbito de investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Whisper Large v3) con cabeza de clasificación lineal |
| Parámetros totales | no disponible (modelo base Whisper Large v3: ~1.550 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 1 segundo de audio a 16 kHz (16.000 muestras), mono |
| Tipos de cuantización | no disponible |
| Idiomas soportados | multilingüe (heredado del modelo base); idiomas concretos no disponibles |
| Licencia | openrail |
| Formato de pesos | safetensors |
| Pipeline | audio-classification |
| Clases de salida | Canonical, Non-Canonical, Crying, Laughing, Junk |
| Folds | 5 (fold_idx de 1 a 5) |
| Métricas declaradas | F1, accuracy |

## Arquitectura y entrenamiento

El modelo parte del encoder de Whisper Large v3, un transformer con atención completa entrenado originalmente para reconocimiento automático del habla multilingüe, y lo adapta a clasificación de segmentos cortos. Sobre las representaciones del encoder se aplica una cabeza de clasificación que produce logits para las cinco categorías de madurez vocal. La implementación se expone mediante la clase WhisperWrapper, que permite cargar el modelo por fold y devolver tanto los logits como las representaciones (embeddings) del encoder, lo que facilita su uso como extractor de características.

El ajuste se realiza sobre BabbleCor, un corpus a gran escala de vocalizaciones infantiles (Cychosz et al., 2021, Developmental Science), con segmentos cortos que el autor limita a 1 segundo de audio a 16 kHz y un solo canal. El entrenamiento emplea una validación cruzada de 5 folds, y el autor publica un checkpoint por fold. No se especifican en la información disponible el número de tokens de audio, la composición exacta del dataset, ni si se aplicaron técnicas de RLHF, DPO o aumento de datos. Tampoco se detalla si se congeló el encoder o se hizo fine-tuning completo.

## Capacidades

- Clasificación de vocalizaciones infantiles en cinco categorías mutuamente excluyentes: Canonical, Non-Canonical, Crying, Laughing y Junk.
- Distinción entre sílabas maduras con transición consonante-vocal y vocalizaciones inmaduras (vocales o consonantes aisladas).
- Detección de segmentos no válidos (ruido, habla adulta, audio ininteligible) mediante la clase Junk.
- Extracción de embeddings del encoder de Whisper (return_feature=True) para tareas posteriores de representación o clustering.
- Procesamiento de audio multilingüe en la medida en que el encoder base lo soporta; el corpus de ajuste no se detalla por idioma.
- No soporta tool calling, function calling, agentes, generación de texto ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión ni audio-lenguaje generativo.

## Casos de uso

- Investigación en adquisición del lenguaje: etiquetar automáticamente grabaciones diurnas (day-long recordings) de niños para cuantificar la proporción de vocalizaciones canónicas frente a no canónicas a lo largo del tiempo, reduciendo el coste de anotación manual.
- Estudios longitudinales de desarrollo vocal: procesar lotes de segmentos de 1 segundo extraídos de corpus como BabbleCor o CHILDES y obtener series temporales de madurez vocal por participante, siempre con revisión experta posterior.
- Filtrado y curación de corpus: usar la clase Junk para descartar automáticamente segmentos con ruido, habla adulta o audio ininteligible antes de entrenar otros modelos de habla infantil.
- Análisis de llanto y risa: separar episodios de Crying y Laughing del resto de vocalizaciones para estudiar correlaciones con estados afectivos o contextos de interacción en estudios observacionales.
- Extracción de representaciones para modelos downstream: emplear los embeddings del encoder como características de entrada para clasificadores de fenotipos del habla o para análisis de similitud entre segmentos.
- Validación de pipelines de anotación: comparar las etiquetas automáticas con anotaciones humanas de referencia para estimar el acuerdo entre anotadores y calibrar protocolos de etiquetado en nuevos corpus.
- Docencia y reproducibilidad: replicar los resultados del benchmark ChildVox en entornos académicos con los cinco folds publicados, verificando la variabilidad entre particiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card declara el uso de F1 y accuracy como métricas, pero no incluye valores numéricos ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 0,3 GB, por lo que la inferencia cabe holgadamente en GPUs consumer con 4-8 GB de VRAM, incluso sin cuantización.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB (RTX 3050, RTX 4060, RTX 4090); para procesamiento por lotes de corpus grandes se recomienda A100 o H100 por throughput.
- Cabe en GPU consumer: sí, en la práctica totalidad de tarjetas modernas con 4 GB o más.
- Despliegue: la carga se realiza mediante la clase WhisperWrapper del repositorio childvox-release, que depende de transformers y PyTorch; no se documenta soporte nativo para vLLM, llama.cpp, Ollama o TGI, dado que es un clasificador y no un modelo generativo.
- Latencia y throughput: no disponibles. Con entradas de 1 segundo y un encoder Large, se espera una latencia de decenas de milisegundos por segmento en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tarea | Parámetros | Contexto de audio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiantiaf/childvox-babblecor-whisper-large | Clasificación de madurez vocal infantil (5 clases) | no disponible (base ~1.550 M) | 1 s a 16 kHz | openrail, sin uso comercial | Hugging Face |
| openai/whisper-large-v3 | ASR y traducción de voz | ~1.550 M | 30 s | MIT (modelo base) | Hugging Face, ampliamente desplegado |
| Clasificadores de habla infantil basados en wav2vec2 | Clasificación de vocalizaciones | ~95 M a ~317 M | variable | variable según checkpoint | Hugging Face, disponibilidad dispersa |

La comparación directa con otros clasificadores de madurez vocal infantil no está disponible en la información proporcionada. Whisper Large v3 se incluye como referencia del modelo base, no como alternativa funcional, ya que realiza transcripción y no clasificación de madurez.

## Limitaciones y advertencias

- Uso clínico y diagnóstico explícitamente fuera de alcance: no debe emplearse para cribado de trastornos del desarrollo o del lenguaje ni para evaluación individual sin revisión de un experto humano.
- Prohibición de vigilancia y de aplicaciones invasivas de la privacidad, según la model card.
- Restricción de uso comercial: la model card indica "No commercial use", lo que debe verificarse frente a los términos de la licencia openrail antes de cualquier despliegue productivo.
- Los datos de habla infantil son altamente sensibles: se requiere consentimiento de las familias, aprobación de un comité de ética (IRB) y cumplimiento de la normativa aplicable (por ejemplo, RGPD en la Unión Europea).
- Ventana de entrada muy corta (1 segundo): segmentos más largos deben trocearse, lo que puede perder contexto prosódico relevante.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea en segmentos ambiguos o con solapamiento de habla adulta.
- Sesgos potenciales derivados de la composición del corpus BabbleCor (idiomas, edades y contextos de grabación), no documentados en detalle.
- Solo 9 descargas y 1 like en el momento de la consulta: ecosistema pequeño, poca validación independiente y riesgo de mantenimiento limitado.
- El rendimiento por fold puede variar; el autor publica cinco checkpoints, por lo que conviene evaluar el fold adecuado al dominio de aplicación.
- No se documentan cuantizaciones ni formatos alternativos, lo que limita el despliegue en entornos sin PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiantiaf/childvox-babblecor-whisper-large
- Repositorio GitHub del proyecto: https://github.com/tiantiaf0627/childvox-release
- Paper ChildVox (arXiv): https://arxiv.org/abs/2605.29257
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Dataset BabbleCor (referencia): Cychosz et al., 2021, Developmental Science, https://doi.org/10.1111/desc.13090
- Contacto del autor: tiantiaf@usc.edu

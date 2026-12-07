# zyh200727/PEARL-Retriever-Qwen3-VL-Embedding-2B-LoRA

## Resumen

PEARL-Retriever-Qwen3-VL-Embedding-2B-LoRA es un adaptador LoRA de consulta (query-side) que forma parte de PEARL, un sistema de comprensión de vídeo en streaming personalizado con conceptos definidos en tiempo de ejecución. Lo desarrolla el equipo de Yuanhong Zheng y colaboradores, y se publica junto al artículo arXiv 2603.20422. El adaptador no es un modelo autónomo: se monta sobre el modelo de embeddings Qwen3-VL-Embedding-2B y modifica únicamente cómo se codifican las consultas de texto de memoria, dejando intacto el codificador de vídeo.

El problema que resuelve es la recuperación de clips pasados en un flujo de vídeo continuo cuando el usuario define conceptos sobre la marcha (por ejemplo, una persona concreta o un objeto). PEARL mantiene una memoria de embeddings de clips; ante una pregunta sobre el pasado, reescribe la consulta y recupera los clips relevantes de esa memoria. El adaptador mejora esa recuperación sin invalidar memorias ya construidas, porque los clips siguen codificándose con el modelo base congelado.

Es relevante para quienes construyen sistemas de vídeo en streaming con memoria a largo plazo y conceptos abiertos, un escenario poco cubierto por los retrievers multimodales genéricos. El adaptador es pequeño (6,4 M de parámetros entrenables, 25,7 MB en FP32), se distribuye bajo licencia Apache-2.0 y está pensado para ejecutarse dentro del pipeline PEARL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre Qwen3-VL-Embedding-2B (transformer multimodal con codificador de visión y 28 capas de lenguaje) |
| Parametros totales | 6,4 M entrenables en el adaptador; el modelo base Qwen3-VL-Embedding-2B no se especifica en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada máxima durante el entrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache-2.0 (sujeta además a la licencia del modelo base) |
| Formato de pesos | safetensors (adapter_model.safetensors, FP32, 25,7 MB) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16, alpha 32 y dropout 0,05 aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj` de las 28 capas del modelo de lenguaje de Qwen3-VL-Embedding-2B. El codificador de visión permanece congelado y sin modificar. Solo se entrena la rama de codificación de consultas de texto; los clips de vídeo y las referencias a conceptos se codifican con el modelo base congelado, de modo que una memoria de clips construida con el encoder original sigue siendo válida.

El entrenamiento usa PSVU-10K, un conjunto de 10.000 grupos de preguntas construido a partir de vídeos de YouTube de 155 obras fuente, dividido por obra en 9.000 grupos de entrenamiento y 1.000 de validación. El retriever se entrena sobre las 5.384 preguntas de tipo Past-Time; cada consulta es la reescritura que produce el pipeline con Qwen3-VL-8B, con los clips de evidencia anotados como positivos y clips negativos verificados. La pérdida es contrastiva multi-positivo con softmax a temperatura τ = 0,07 sobre evidencias y negativos, promediada sobre todas las evidencias. Hiperparámetros: 2.244 pasos, learning rate 2e-5, AdamW con weight decay 0,01, gradient clipping 1,0, batch efectivo 8, BF16 y semilla 42.

## Capacidades

- Codificación de consultas de texto de memoria para recuperación de clips de vídeo en streaming.
- Recuperación de evidencia pasada (Past-Time) sobre conceptos definidos en tiempo de ejecución por el usuario.
- Integración con el pipeline PEARL para preguntas y respuestas sobre vídeo en streaming.
- Compatibilidad con memorias de clips ya construidas con el encoder base, sin necesidad de reindexar.
- Funciona como adaptador de recuperación para varios VLMs de respuesta entrenados (Qwen3-VL-8B, LLaVA-OV-7B, Qwen2-VL-7B).
- Soporte multilingüe: solo inglés.
- No incluye tool calling, function calling ni modo de razonamiento explícito; es un componente de recuperación, no un modelo generativo autónomo.

## Casos de uso

- Vigilancia y análisis de vídeo en directo: mantener una memoria de clips y recuperar momentos pasados cuando el operador pregunta por una persona u objeto definido sobre la marcha, usando el adaptador para codificar la consulta.
- Asistentes de reuniones y clases grabadas en streaming: responder preguntas del tipo "¿qué mostró el ponente cuando habló de X?" recuperando los clips de evidencia pasados de la memoria.
- Búsqueda personalizada en archivos de vídeo: definir conceptos en tiempo de ejecución (por ejemplo, un vehículo o una prenda) y recuperar los clips donde aparecen sin reentrenar el encoder de vídeo.
- Sistemas de accesibilidad: describir o localizar eventos pasados en un flujo de vídeo para usuarios con discapacidad visual, recuperando evidencia concreta antes de que el VLM de respuesta genere la descripción.
- Investigación en comprensión de vídeo en streaming: banco de pruebas reproducible para evaluar recuperación personalizada sobre PSVU-Bench con el pipeline PEARL.
- Moderación de contenido en directo: recuperar clips pasados que coincidan con conceptos definidos por el operador para revisión posterior, reutilizando la memoria de clips existente.
- Análisis deportivo o de eventos: localizar repeticiones o momentos concretos definidos en tiempo de ejecución dentro de una retransmisión, con recuperación de evidencia antes de la respuesta del VLM.

## Benchmarks y rendimiento

Resultados de recuperación sobre los conceptos de entidad de PSVU-Bench con Qwen3-VL-8B + PEARL. Recall@k cuenta las preguntas Past-Time cuya evidencia anotada está entre los top-k clips recuperados; Hit incluye también los clips adyacentes que PEARL pasa al VLM de respuesta.

| Retriever | R@1 | R@4 | Hit |
|---|---:|---:|---:|
| Qwen3-VL-Embedding-2B | 7,85 | 22,25 | 34,82 |
| + PEARL query LoRA (este adaptador) | 14,66 | 32,46 | 44,50 |

Con el VLM de respuesta entrenado `PEARL-Qwen3-VL-8B-LoRA`, el pipeline Qwen3-VL-8B + PEARL alcanza una precisión global (Overall) de 61,41 en PSVU-Bench (Real-Time 62,62; Past-Time 60,19), frente a 52,38 sin entrenamiento. El mismo adaptador de retriever sirve también para LLaVA-OV-7B (`PEARL-LLaVA-OV-7B-LoRA`, Overall 45,07) y Qwen2-VL-7B (`PEARL-Qwen2-VL-7B-LoRA`, Overall 47,01).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma específica; el adaptador añade 25,7 MB en FP32 sobre el modelo base Qwen3-VL-Embedding-2B, cuyo consumo no se detalla en la información proporcionada.
- GPU recomendadas: no disponible; depende del modelo base y del VLM de respuesta del pipeline (Qwen3-VL-8B, LLaVA-OV-7B o Qwen2-VL-7B).
- Cabe en GPU de consumo: no disponible para el pipeline completo; el adaptador por sí solo es de tamaño despreciable.
- Opciones de despliegue: carga con `peft.PeftModel` dentro del pipeline PEARL (repositorio `Yuanhong-Zheng/PEARL`), usando el embedder `Qwen3VLEmbedder` de `third_party/Qwen3-VL-Embedding`. No se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PEARL-Retriever-Qwen3-VL-Embedding-2B-LoRA (este) | LoRA de consulta sobre retriever multimodal | 6,4 M entrenables | 8.192 tokens | Apache-2.0 | Hugging Face y ModelScope |
| Qwen3-VL-Embedding-2B (base, sin adaptador) | Retriever multimodal | no disponible | 8.192 tokens (entrenamiento del adaptador) | sujeta a la licencia del modelo base | Hugging Face |
| PEARL-Qwen3-VL-8B-LoRA | LoRA de VLM de respuesta | no disponible | no disponible | no disponible | Hugging Face (referenciado) |
| PEARL-LLaVA-OV-7B-LoRA | LoRA de VLM de respuesta | no disponible | no disponible | no disponible | Hugging Face (referenciado) |

No se dispone de datos de otros retrievers de vídeo personalizado comparables en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el pipeline PEARL y un VLM de respuesta entrenado para responder preguntas; por sí solo solo codifica consultas.
- El adaptador debe activarse únicamente al codificar consultas de texto de memoria; los clips y las referencias a conceptos deben codificarse con el adaptador desactivado (`disable_adapter`), o las memorias dejarán de ser válidas.
- Solo soporta inglés.
- Entrenado sobre conceptos de tipo entidad en PSVU-10K (vídeos de YouTube de 155 obras fuente); puede generalizar peor a otros dominios, idiomas o tipos de concepto.
- Riesgo de alucinación y de recuperación incorrecta: la calidad final depende de la reescritura de consultas con Qwen3-VL-8B y del VLM de respuesta.
- Sesgos heredados del modelo base Qwen3-VL-Embedding-2B y del dataset de vídeos de YouTube, no documentados en la información disponible.
- Licencia Apache-2.0 para los pesos del adaptador, pero el uso del modelo base queda sujeto a su propia licencia.
- Repositorio con 56 descargas y 0 likes en el momento de la consulta; ecosistema de validación todavía reducido.

## Enlaces

- Hugging Face: https://huggingface.co/zyh200727/PEARL-Retriever-Qwen3-VL-Embedding-2B-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-Embedding-2B
- Paper: https://arxiv.org/abs/2603.20422
- Código: https://github.com/Yuanhong-Zheng/PEARL
- Mirror en ModelScope: https://www.modelscope.cn/models/YuanhongZheng/PEARL-Retriever-Qwen3-VL-Embedding-2B-LoRA
- Dataset PSVU-10K: https://huggingface.co/datasets/zyh200727/PSVU-10K

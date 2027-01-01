# TiwariRockstar/bagheera-mini

## Resumen

Bagheera Mini es un modelo de lenguaje de 17,4 millones de parámetros (17.366.784 según los metadatos del Hub) entrenado desde cero por el usuario TiwariRockstar y publicado bajo licencia Apache 2.0. Se trata de un proyecto de aprendizaje que el propio autor describe explícitamente como propenso a dar respuestas incorrectas, sin que la model card documente el corpus de entrenamiento, el número de tokens procesados ni el proceso de alineación.

El modelo emplea la arquitectura GPT-2 (familia de transformers decoder-only con atención causal completa) y se distribuye en formato safetensors con peso total de repositorio de 0,1 GB. Está orientado a generación de texto en inglés y es compatible con text-generation-inference y con los endpoints de Hugging Face, lo que permite desplegarlo con las herramientas estándar del ecosistema.

Su relevancia es fundamentalmente didáctica: sirve como ejemplo mínimo y reproducible de un pipeline completo de entrenamiento desde cero (tokenización, fine-tuning con `Trainer` y publicación en el Hub) para quienes quieren entender el ciclo de vida de un modelo sin depender de checkpoints preentrenados de gran escala. No está pensado para uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only, atención causal) |
| Parámetros totales | 17.366.784 |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 tokens (longitud usada en el ejemplo de entrenamiento de la model card); máximo nativo no disponible |
| Tipos de cuantización | No disponible (solo safetensors en FP32/FP16/BF16 según pesos publicados) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Bagheera Mini sigue la arquitectura GPT-2 estándar: un transformer decoder-only con atención causal completa y embeddings posicionales aprendidos. Con 17,4M de parámetros y una ventana de 128 tokens en los ejemplos de entrenamiento, el modelo se sitúa en la gama de los modelos de juguete tipo GPT-2 small reducido, apto para experimentación en CPU.

El entrenamiento se realizó desde cero ("trained from scratch", según la model card), pero no se especifican el número de tokens, la composición del dataset, la tokenización exacta ni si hubo fases de RLHF, DPO o SFT posterior. La model card documenta únicamente un flujo de fine-tuning sobre pares `Q:`/`A:` en formato de texto plano: se tokeniza cada bloque, se trunca a 128 tokens y se entrena con `Trainer` de Transformers durante 5 épocas, batch size 16 y learning rate 5e-5. No hay innovaciones técnicas destacables declaradas (ni decodificación especulativa, ni atención lineal, ni mezcla de expertos).

## Capacidades

- Generación de texto autoregresiva en inglés.
- Fine-tuning sencillo sobre pares pregunta-respuesta (`Q:` / `A:`) mediante el script incluido en la model card.
- Compatibilidad con la librería `transformers` y con el pipeline `text-generation`.
- Compatibilidad con text-generation-inference y endpoints de Hugging Face.
- No incluye soporte documentado de tool calling ni de function calling.
- No incluye modo de razonamiento ni etiquetas think.
- No soporta visión, audio ni modalidades adicionales.
- Capacidad multilingüe limitada al inglés; no hay evidencia de cobertura en castellano u otros idiomas.

## Casos de uso

- **Aprendizaje de un pipeline de entrenamiento completo**: usar el script de fine-tuning de la model card sobre un `qa.txt` propio sirve para practicar tokenización, gestión de `attention_mask`, enmascarado de etiquetas con `-100` y guardado de checkpoints con `save_pretrained`.
- **Prototipado rápido de interfaces de generación de texto**: al ser compatible con el pipeline `text-generation` de Transformers, se puede conectar en segundos a una demo local en Flask o Gradio para familiarizarse con la API del ecosistema antes de pasar a modelos mayores.
- **Experimentación con cuantización y exportación**: con 17,4M de parámetros, el modelo cabe en CPU y permite probar conversiones a GGUF y despliegue en `llama.cpp` u Ollama sin coste de GPU, validando el pipeline de bajo nivel.
- **Docencia y formación sobre modelos fundacionales**: su tamaño reducido (0,1 GB de repo) permite distribuirlo en entornos docentes, ejecutarlo en portátiles y mostrar empíricamente las limitaciones de los modelos pequeños (alucinación, corta ventana de contexto).
- **Pruebas de integración con text-generation-inference y endpoints**: al estar etiquetado `text-generation-inference` y `endpoints_compatible`, sirve como smoke test de despliegue para validar pipelines de inferencia con modelos ligeros antes de subir a modelos grandes.
- **Investigación sobre el fenómeno de memorización en modelos pequeños**: el fine-tuning documentado sobre pares `Q:`/`A:` permite estudiar hasta qué punto un transformer de 17M parámetros memoriza frente a generaliza, con un coste experimental muy bajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: aproximadamente 70 MB en FP16/BF16 (17,4M parámetros) y en torno a 140 MB en FP32. Cabe holgadamente en cualquier GPU consumer.
- **GPU recomendadas**: no requiere GPU; cualquier tarjeta RTX (incluso 3060) o incluso CPU sirve. GPU de datacenter (A100, H100) innecesarias.
- **Cabe en consumer GPU**: sí, en cualquier GPU consumer, y también en CPU.
- **Opciones de despliegue**: Transformers (`AutoModelForCausalLM`), text-generation-inference, endpoints de Hugging Face; `llama.cpp`/Ollama no están verificados en la información disponible pero serían exigibles vía conversión a GGUF.
- **Latencia y throughput estimados**: no disponibles; con 17M de parámetros la latencia en CPU es de milisegundos por token, aunque no se han publicado mediciones oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bagheera Mini | 17,4M | 128 (documentado en entrenamiento) | Inglés | Apache 2.0 | Hugging Face |
| GPT-2 small | 124M | 1024 | Inglés | MIT | Hugging Face (OpenAI) |
| DistilGPT-2 | 82M | 1024 | Inglés | MIT | Hugging Face |
| TinyStories GPT-Neo 1M–33M | 1M–33M | 256 | Inglés | Apache 2.0/CC | Hugging Face |

Bagheera Mini es entre 5 y 7 veces más pequeño que GPT-2 small y DistilGPT-2, con la menor ventana de contexto de la comparativa, pero con licencia Apache 2.0 igualmente permisiva. Los modelos TinyStories son el referente más cercano en escala didáctica y suelen documentar mejor el corpus.

## Limitaciones y advertencias

- El autor advierte explícitamente de que es un proyecto de aprendizaje que "a menudo da respuestas incorrectas"; no apto para producción.
- No se documentan el dataset, el número de tokens ni el proceso de alineación (RLHF/DPO), lo que impide evaluar sesgos o calidad de forma rigurosa.
- Ventana de contexto de 128 tokens en los ejemplos de entrenamiento: insuficiente para la mayoría de aplicaciones reales.
- Soporte limitado al inglés; no se ha validado su comportamiento en castellano.
- Riesgo elevado de alucinación y de generación de incoherencias esperable en un modelo de 17M parámetros.
- Aunque la licencia Apache 2.0 permite uso comercial, el tamaño y la falta de evaluación desaconsejan considerar el modelo para tareas de negocio sin validación previa.
- El repositorio no incluye tokenizer documentado aparte de la referencia a `AutoTokenizer`; conviene comprobar si se ha publicado `tokenizer.json` en el repo antes de integrar.
- Cero descargas y cero likes en el momento de la ficha, lo que implica ausencia de validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/TiwariRockstar/bagheera-mini
- No se han encontrado papers, blogs, demos ni repositorios adicionales en la información proporcionada.

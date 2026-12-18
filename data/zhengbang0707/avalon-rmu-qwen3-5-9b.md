# zhengbang0707/AVALON-RMU-Qwen3.5-9B

## Resumen

AVALON-RMU-Qwen3.5-9B es un checkpoint de investigación publicado por el usuario zhengbang0707 que aplica un ajuste de alineación de seguridad multimodal (RMU, siglas habituales de *Representation Misdirection for Unlearning*) sobre el modelo base Qwen/Qwen3.5-9B. El resultado es un modelo de 9.409.813.744 parámetros (9,4 mil millones) orientado a tareas image-text-to-text, es decir, entrada combinada de imagen y texto con salida de texto, disponible en formato Transformers con pesos safetensors y bajo licencia Apache 2.0.

El checkpoint corresponde al paso de optimizador 154 de un entrenamiento con el esquema de alineación VLGuard, y el autor lo describe explícitamente como un artefacto de investigación evaluado sobre VLGuard y HarmBench multimodal. Su relevancia radica en que documenta un caso concreto de desaprendizaje/alineación de seguridad aplicado a un modelo visión-lenguaje de tamaño medio (9B), un rango que cabe en GPU de consumo con cuantización y que resulta práctico para estudiar cómo se comportan las técnicas de seguridad multimodal en modelos abiertos.

La ficha se basa únicamente en los metadatos del Hub y en la model card del autor; no hay información publicada sobre composición del dataset de entrenamiento, hiperparámetros, idiomas soportados ni resultados numéricos de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-9B; familia Qwen3.5, pipeline image-text-to-text) |
| Parametros totales | 9.409.813.744 (aproximadamente 9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene pesos en safetensors; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Transformers); directorio de reanudacion DeepSpeed en `training_state/checkpoint-154/` |
| Tamano del repositorio | 39,6 GB |
| Modelo base | Qwen/Qwen3.5-9B (revision c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Paso de entrenamiento | 154 (optimizer step) |
| Libreria | transformers |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3.5-9B, un modelo de la familia Qwen3.5 con capacidad de procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`). El autor no detalla la arquitectura interna del modelo base (número de capas, tipo de atención, resolución de visión, tokenizador) ni si emplea mecanismos híbridos o de atención lineal; esos datos deben consultarse en la model card del modelo base.

El ajuste consiste en un entrenamiento de alineación de seguridad multimodal siguiendo el esquema VLGuard, del que se publica el estado en el paso de optimizador 154. El repositorio incluye, además de los pesos evaluados en la raíz, el directorio de reanudación de DeepSpeed en `training_state/checkpoint-154/`, lo que permite inspeccionar o continuar el entrenamiento. Los tags del Hub confirman el propósito: `safety-alignment` y `vlguard`. No se especifican el número de tokens de entrenamiento, la composición del dataset, la existencia de fases de RLHF o DPO, ni detalles de la técnica RMU aplicada (capas objetivo, coeficiente de penalización, etc.).

## Capacidades

- Generación de texto condicionada por imagen (image-text-to-text): el modelo recibe una o varias imágenes junto con un prompt textual y produce una respuesta en lenguaje natural.
- Alineación de seguridad multimodal: el entrenamiento con VLGuard está orientado a reducir respuestas inseguras ante entradas que combinan imagen y texto.
- Conversación multi-turno: el tag `conversational` indica soporte de diálogo; el número de turnos y la ventana de contexto efectiva no están documentados.
- Razonamiento y conocimiento general: heredados del modelo base Qwen3.5-9B, aunque no se publican evaluaciones específicas en esta ficha.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de desaprendizaje y alineación de seguridad: el checkpoint permite reproducir y comparar el comportamiento de RMU con el esquema VLGuard frente al modelo base Qwen/Qwen3.5-9B en conjuntos como VLGuard y HarmBench multimodal, midiendo la degradación de capacidades y la reducción de respuestas inseguras.
- Investigación académica sobre seguridad multimodal: sirve como punto de partida para estudiar cómo se transfieren las técnicas de unlearning de modelos solo-texto a modelos visión-lenguaje, dado que se publica el estado intermedio del optimizador (paso 154) y el directorio DeepSpeed para continuar el entrenamiento.
- Filtrado y moderación de contenido en pipelines de imagen y texto: un modelo ajustado con VLGuard puede integrarse como clasificador o generador de explicaciones sobre si una imagen acompañada de texto resulta problemática, aunque su rendimiento real en producción no está documentado.
- Prototipado de asistentes visuales en entornos controlados: con 9,4B de parámetros y licencia Apache 2.0, el modelo es desplegable en una GPU de consumo con cuantización para experimentar con descripción de imágenes, preguntas y respuestas sobre capturas o documentos escaneados.
- Base para fine-tuning posterior en dominios concretos: al estar en formato Transformers con safetensors y licencia permisiva, puede reentrenarse con LoRA o QLoRA para tareas específicas de visión-lenguaje sin restricciones de uso comercial derivadas de la licencia.
- Estudio de robustez y sesgos: el checkpoint facilita análisis comparativos de tasas de rechazo, falsos positivos de seguridad y alucinaciones entre el modelo alineado y el base, útiles para informes de auditoría de modelos abiertos.

## Benchmarks y rendimiento

La model card indica que el artefacto fue evaluado en VLGuard y HarmBench multimodal, pero no publica cifras, métricas ni comparaciones numéricas.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9,4B parámetros, en FP16/BF16 se requieren aproximadamente 19-20 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 10-11 GB; en 4 bits, alrededor de 6-7 GB. Estas cifras son estimaciones basadas en el tamaño del modelo, no datos publicados por el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia en precisión completa sin cuantizar; RTX 4090 (24 GB) para FP16 con margen ajustado o cuantización de 8 bits; RTX 3090 (24 GB) en condiciones similares.
- Cabe en GPU de consumo: sí, en GPUs de 24 GB (RTX 3090, 4090) con cuantización de 8 bits o inferior, y en GPUs de 12-16 GB con cuantización de 4 bits, siempre que el soporte multimodal del modelo base lo permita en el runtime elegido.
- Opciones de despliegue: Transformers (formato nativo del repo), vLLM y TGI para servidores con soporte de modelos visión-lenguaje, y llama.cpp/Ollama si se generan conversiones GGUF compatibles con el modelo base. No se publican recetas de despliegue específicas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AVALON-RMU-Qwen3.5-9B | 9,4B | no disponible | Alineación de seguridad multimodal (VLGuard/RMU) sobre Qwen3.5-9B | Apache 2.0 | Hugging Face (repo del autor) |
| Qwen/Qwen3.5-9B | 9B (aproximado, según nombre) | no disponible | Modelo base visión-lenguaje | Apache 2.0 (según el repo derivado) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa posible con la información disponible es frente al modelo base Qwen/Qwen3.5-9B, del que este checkpoint es un fine-tuning; no se han identificado en la información proporcionada otros checkpoints de alineación de seguridad multimodal comparables con datos verificables.

## Limitaciones y advertencias

- Artefacto de investigación: el autor lo describe como "research artifact" en el paso 154 de optimizador; no hay garantía de que el entrenamiento esté completado ni de que el checkpoint sea estable para producción.
- Resultados de seguridad condicionados al contexto: la propia model card advierte de que los resultados de seguridad dependen de la petición, la imagen y el contexto de decodificación, por lo que no debe asumirse un comportamiento uniforme.
- Sin datos de evaluación pública: no se publican métricas de VLGuard ni de HarmBench multimodal, ni evaluaciones de capacidades generales (razonamiento, código, matemáticas), lo que impide cuantificar el posible deterioro respecto al modelo base.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos visión-lenguaje de 9B suelen alucinar detalles en imágenes complejas o de baja resolución, pero no hay datos específicos para este checkpoint.
- Sesgos conocidos: no documentados; al derivar de Qwen3.5-9B hereda los sesgos del modelo base y del dataset de alineación, ninguno de los cuales se describe.
- Idiomas: no se especifican los idiomas soportados; no debe asumirse cobertura multilingüe más allá de la del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; aun así, el carácter experimental del checkpoint y la ausencia de evaluaciones desaconsejan su uso directo en producción sin validación propia.
- Tamaño del repositorio: 39,6 GB, lo que incluye pesos en precisión completa y el directorio de reanudación DeepSpeed; la descarga y el almacenamiento requieren planificación.
- Contexto y cuantizaciones: no se documentan la longitud de contexto efectiva ni variantes cuantizadas oficiales; cualquier cuantización corre por cuenta del usuario.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhengbang0707/AVALON-RMU-Qwen3.5-9B
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Revisión concreta del modelo base citada en la model card: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Directorio de reanudación DeepSpeed dentro del repo: https://huggingface.co/zhengbang0707/AVALON-RMU-Qwen3.5-9B/tree/main/training_state/checkpoint-154
- Enlaces a papers, blogs, repositorios de código o demos: no disponibles en la información proporcionada.

# xiaoyu123hhh/InterActR1

## Resumen

InterActR1 es un modelo multimodal de vision-lenguaje desarrollado por el usuario xiaoyu123hhh, orientado a la comprension de interacciones humanas en imagenes. Se publica como una familia de dos variantes, InterActR1-3B e InterActR1-7B, ambas derivadas de Qwen2.5-VL y con arquitectura transformer decoder-only con encoder visual. El modelo describe, explica y predice interacciones humanas presentes en una imagen, y esta ajustado con datos y recompensas especificos para esa tarea.

El pipeline de entrenamiento combina ajuste supervisado (SFT) sobre trazas de razonamiento visualmente ancladas y, a continuacion, aprendizaje por refuerzo con GRPO usando recompensas de exactitud de respuesta, formato de respuesta, anclaje de entidades y consistencia de la interaccion. El modelo se libera junto con el dataset InterActQA y codigo de entrenamiento y evaluacion en un repositorio de GitHub.

Es relevante para quien necesite modelos especializados en comprension de escenas sociales, analisis de comportamiento en imagenes o razonamiento visual con salidas estructuradas. El repositorio ocupa 24,1 GB e incluye los dos checkpoints con pesos, configuracion, tokenizador y procesador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal decoder-only (base Qwen2.5-VL) con encoder visual |
| Parametros totales | No disponible de forma exacta; dos variantes de 3B y 7B segun el nombre de checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (pesos safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible; la model card remite a la licencia del modelo base de cada checkpoint |
| Formato de pesos | safetensors, con configuracion, tokenizer y processor |

## Arquitectura y entrenamiento

InterActR1 parte de Qwen2.5-VL, un modelo multimodal de tipo vision-language con encoder visual acoplado a un LLM decoder-only. Las dos variantes publicadas, InterActR1-3B e InterActR1-7B, heredan esa arquitectura y se diferencian en el tamano del modelo de lenguaje subyacente. La tarea se formula como image-text-to-text: la entrada es una imagen mas una instruccion en texto y la salida es una respuesta en lenguaje natural que describe, explica o predice interacciones humanas.

El entrenamiento tiene dos fases. Primero, ajuste supervisado sobre trazas de razonamiento con anclaje visual (visualmente grounded reasoning traces). Despues, aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) con un sistema de recompensas compuesto por cuatro componentes: exactitud de la respuesta, formato de la respuesta, anclaje de entidades y consistencia de la interaccion. Segun la model card, el modelo usa etiquetas think para el razonamiento interno. El dataset asociado es InterActQA, publicado por el mismo autor, y el codigo de entrenamiento y evaluacion esta disponible en el repositorio de GitHub del proyecto.

## Capacidades

- Comprension de imagen y texto combinados (image-text-to-text) en ingles.
- Descripcion de interacciones humanas en imagenes.
- Explicacion de interacciones: por que las personas de la imagen actuan como lo hacen.
- Prediccion de interacciones o comportamientos a partir de la escena visual.
- Razonamiento visual paso a paso con etiquetas think.
- Anclaje de entidades: localizacion o identificacion de los sujetos y objetos mencionados en la respuesta.
- Consistencia de la interaccion: coherencia entre la descripcion de los sujetos y la interaccion afirmada.
- Salidas con formato controlado, reforzado durante el entrenamiento con GRPO.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, audio o vision de video.

## Casos de uso

- Analisis de comportamiento social en imagenes: dado un frame o fotografia de una escena con varias personas, el modelo describe la interaccion y explica las senales visuales que la sustentan, gracias al entrenamiento especifico en interacciones humanas.
- Investigacion en vision por computador: evaluacion de modelos sobre el dataset InterActQA usando el codigo de evaluacion del proyecto para comparar modelos base y modelos ajustados.
- Generacion de descripciones accesibles: producir texto alternativo que no solo enumere objetos, sino que explique que estan haciendo las personas de la imagen.
- Analisis de material de vigilancia o seguridad en entornos controlados: clasificacion y explicacion de interacciones entre personas en una escena, con salidas estructuradas y recompensas de consistencia que reducen contradicciones.
- Anotacion asistida de datasets: generar borradores de etiquetas de interaccion que un anotador humano revisa, aprovechando el formato de respuesta reforzado.
- Deteccion de contenido multimodal para moderacion: comprobar si la descripcion de la interaccion de una imagen es coherente con las entidades presentes, usando la recompensa de consistencia como criterio.
- Prototipado academico de RL para MLLM: reutilizar el pipeline GRPO del proyecto con las cuatro recompensas (exactitud, formato, anclaje, consistencia) para reproducir y extender el entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para la variante 3B en bf16 se puede estimar un orden de magnitud de 8 a 10 GB de VRAM solo para pesos; para la 7B en bf16, alrededor de 16 a 18 GB. Estas cifras son estimaciones a partir del tamano de checkpoint, no datos del autor.
- GPU recomendadas: no indicadas por el autor. Para la variante 7B en bf16, GPU de 24 GB o superiores (A10, L4, A100, H100, RTX 4090). Para la 3B, GPU de 12 a 16 GB.
- GPU consumer: la 3B puede caber en GPUs consumer de 12 GB o mas con precision reducida; la 7B en GPUs de 24 GB como la RTX 4090.
- Despliegue: la model card muestra carga con `transformers` (`AutoProcessor` y `Qwen2_5_VLForConditionalGeneration`) y `device_map="auto"`. No se mencionan vLLM, llama.cpp, Ollama ni TGI; al ser safetensors, habria que convertir a GGUF para llama.cpp u Ollama, sin garantia documentada de soporte.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| InterActR1 | Dos variantes, 3B y 7B | No disponible | Vision-lenguaje especializado en interacciones humanas, ajustado con SFT + GRPO | No disponible | Hugging Face, repo de 24,1 GB |
| Qwen2.5-VL (modelo base) | Varios tamanos; 3B y 7B entre ellos | No disponible en la informacion proporcionada | Vision-lenguaje generalista | Segun la licencia de Qwen2.5-VL | Hugging Face |
| Dataset InterActQA (companero) | No aplica | No aplica | Benchmark de comprension de interacciones humanas | No disponible | Hugging Face |

No se dispone de datos de rendimiento de InterActR1 frente a Qwen2.5-VL u otros modelos comparables, por lo que no se puede establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- La licencia no esta declarada en la model card; la propia card indica que se consulte la licencia del modelo base en cada directorio de checkpoint. No se puede asumir uso comercial sin verificar.
- El modelo solo declara soporte de ingles.
- Se trata de un checkpoint recien publicado, con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de uso en produccion.
- El razonamiento visual puede alucinar entidades o interacciones no presentes en la imagen; las recompensas de anclaje y consistencia mitigan el problema, pero no lo eliminan.
- La salida depende del formato reforzado durante GRPO; peticiones fuera de ese formato pueden degradar la calidad de la respuesta.
- No se documentan limites de contexto, tamanos de imagen maximos soportados ni comportamiento con imagenes de alta resolucion.
- Existen sesgos de comportamiento social en los datos de entrenamiento que se trasladaran al modelo; no se publica un analisis de sesgos.
- El repo ocupa 24,1 GB al contener dos checkpoints; el despliegue requiere planificar almacenamiento y memoria en consecuencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaoyu123hhh/InterActR1
- Variante 3B: https://huggingface.co/xiaoyu123hhh/InterActR1/tree/main/InterActR1-3B
- Variante 7B: https://huggingface.co/xiaoyu123hhh/InterActR1/tree/main/InterActR1-7B
- Dataset InterActQA: https://huggingface.co/datasets/xiaoyu123hhh/InterActQA
- Repositorio de proyecto y codigo: https://github.com/yuyanrui/InterActQA
- Codigo de entrenamiento: https://github.com/yuyanrui/InterActQA/tree/main/training
- Codigo de evaluacion: https://github.com/yuyanrui/InterActQA/tree/main/evaluation

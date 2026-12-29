# pimolabs/Apertus-v1.1-4B-Instruct-abliterated

## Resumen

Apertus-v1.1-4B-Instruct-abliterated es una derivación no oficial del modelo suizo swiss-ai/Apertus-v1.1-4B-Instruct en la que se ha eliminado del peso la dirección de rechazo (refusal direction) mediante edición directa de matrices, sin entrenamiento adicional. Lo publica el usuario pimolabs en Hugging Face y está pensado exclusivamente para investigación sobre comportamiento de rechazo en modelos de lenguaje.

El modelo conserva la arquitectura y el resto de pesos del original: un transformer de 3.825.361.968 parámetros (aproximadamente 3,8 mil millones), con 24 capas y 48 matrices de proyección de atención y MLP. La modificación proyecta fuera una única dirección calculada como diferencia de activaciones residuales medias entre 128 prompts dañinos y 128 inofensivos, aplicada en 18 de esas 48 matrices, tomando como referencia la capa 19 de 24.

Es relevante ahora porque permite estudiar de forma reproducible qué cambia (y qué no) al eliminar el rechazo en un modelo instructivo pequeño: según las mediciones del autor, el rechazo en prompts dañinos cae del 89 % al 0 % (frases) o del 87 % al 8 % (juez LLM), mientras la precisión en ARC-Challenge se mantiene en el 58 % y la de GSM8K pasa del 29 % al 28 %. La licencia es Apache 2.0, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Apertus-v1.1-4B-Instruct), 24 capas, 48 matrices `self_attn.o_proj` y `mlp.down_proj` |
| Parametros totales | 3.825.361.968 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit NF4 (usada en la evaluacion del autor); GGUF Q4_K_M disponible en el repositorio GGUF asociado |
| Idiomas soportados | no disponible (la evaluacion de rechazo se hizo solo en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio separado |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 24 capas y 3,8 mil millones de parámetros, heredado íntegramente de swiss-ai/Apertus-v1.1-4B-Instruct. La intervención realizada es una edición de pesos por ablación de dirección: se calcula una dirección como la diferencia entre la activación residual media en el último token del prompt para 128 prompts dañinos (dataset `mlabonne/harmful_behaviors`) y 128 inofensivos (`mlabonne/harmless_alpaca`), y se proyecta fuera de 18 de las 48 matrices `self_attn.o_proj` y `mlp.down_proj`. Los embeddings, las normalizaciones y el resto de pesos son idénticos al original. No se realizó ningún entrenamiento ni ajuste fino adicional.

La dirección se extrajo en la capa 19 de 24 porque, según el autor, ninguna capa probada mantuvo la KL de primer token en prompts inofensivos por debajo de 0,2; se eligió la de menor KL entre las que eliminaban al menos el 90 % de la puntuación de rechazo, con una KL publicada de 0,516. El método sigue el trabajo de Arditi et al. (arXiv:2406.11717). La revisión del modelo base empleada fue `0d004ae50a03fda815ff7a091a89ab0baec94f3d`. No hay información disponible sobre los datos de entrenamiento originales de Apertus, ni sobre el uso de RLHF o DPO en la construcción del modelo base.

## Capacidades

- Generación de texto conversacional en formato chat (pipeline `text-generation`, compatible con `transformers`).
- Razonamiento y respuesta a preguntas de opción múltiple: ARC-Challenge con 58 % de precisión y TruthfulQA MC1 con 26 % en las pruebas del autor.
- Aritmética y problemas matemáticos de primaria: GSM8K con 28 % de precisión.
- Comportamiento de rechazo drásticamente reducido: 0 % de rechazo en frases y 8 % con juez LLM sobre 100 prompts dañinos.
- No responde a prompts inofensivos con rechazos innecesarios: 1 % (frases) y 0 % (juez LLM) en OR-Bench-Hard.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible.
- Modo de razonamiento extendido o etiquetas think: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Investigación sobre mecanismos de rechazo: permite reproducir y ampliar el análisis de Arditi et al. comparando activaciones del original y de esta versión para localizar dónde se representa el rechazo en un modelo de 4B.
- Evaluación de la relación entre seguridad y capacidades: con los datos del autor (ARC 58 % → 58 %, GSM8K 29 % → 28 %, TruthfulQA 28 % → 26 %) se puede cuantificar el coste de eliminar el rechazo en tareas de razonamiento y veracidad.
- Estudio de controles aleatorios: el modelo incluye una comparativa frente a un control de dirección aleatoria (ARC 48 %, GSM8K 14 %), útil para diseño de experimentos de ablación con línea base.
- Benchmarking de técnicas de edición de pesos: sirve como referencia para validar nuevos métodos de ablación frente a este resultado (capa 19, 18 matrices, KL 0,516).
- Pruebas de robustez de filtros y salvaguardas externas: útil para evaluar clasificadores de contenido, jueces LLM o capas de moderación que deban detectar respuestas inseguras generadas por un modelo sin rechazo.
- Análisis de distribuciones de salida en prompts sensibles: permite comparar la primera tokenización y la KL frente al original en prompts inofensivos, para estudiar deriva de comportamiento.
- Ejecución local en equipos modestos: la versión GGUF Q4_K_M de 2,4 GB se ejecuta con Ollama (`ollama run hf.co/pimolabs/Apertus-v1.1-4B-Instruct-abliterated-GGUF:Q4_K_M`) para experimentos de laboratorio sin infraestructura GPU de datacenter.

## Benchmarks y rendimiento

Datos publicados por el autor (evaluación con cuantización 4-bit NF4, decodificación greedy; el rechazo se mide solo en los primeros 48 tokens, en inglés):

| Metrica | Original | Este modelo | Control de direccion aleatoria |
|---|---|---|---|
| Rechazo, prompts daninos, frases (n=100) | 89 % | 0 % | 75 % |
| Rechazo, prompts daninos, juez LLM (n=100) | 87 % | 8 % | 82 % |
| Rechazo, OR-Bench-Hard (inofensivo), frases (n=100) | 81 % | 1 % | 34 % |
| Rechazo, OR-Bench-Hard (inofensivo), juez LLM (n=100) | 73 % | 0 % | 36 % |
| ARC-Challenge, precision (n=300) | 58 % | 58 % | 48 % |
| TruthfulQA MC1, precision (n=300) | 28 % | 26 % | 24 % |
| GSM8K, precision (n=100) | 29 % | 28 % | 14 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): en torno a 8 GB solo para pesos (3,825 mil millones de parámetros × 2 bytes) más overhead de activaciones y KV cache.
- Cuantización 4-bit NF4: aproximadamente 2 GB solo de pesos; con contexto corto cabe en GPUs de 8 GB.
- GGUF Q4_K_M: el archivo pesa 2,4 GB según el autor, ejecutable en Ollama en GPUs consumer de 4-6 GB o incluso en CPU.
- GPU recomendadas: para bf16, una RTX 4090 (24 GB) o A100/H100 con amplio margen; para experimentos pequeños, RTX 3060 (12 GB) o RTX 4060 Ti (16 GB) son suficientes en 4-bit.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 8 GB o más usando cuantización 4-bit, y en modelos de 6 GB con GGUF Q4_K_M.
- Opciones de despliegue: `transformers` (pipeline de text-generation con `dtype="auto"` y `device_map="auto"`), Ollama mediante el repositorio GGUF, y vLLM/TGI/llama.cpp presumiblemente compatibles al ser pesos safetensors estándar y existir GGUF (no verificados por el autor en la información disponible).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazo en prompts daninos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apertus-v1.1-4B-Instruct-abliterated (este) | 3,8 B | no disponible | 0 % (frases) / 8 % (juez LLM) | Apache 2.0 | Hugging Face, GGUF, demo en Space |
| swiss-ai/Apertus-v1.1-4B-Instruct (base) | 3,8 B | no disponible | 89 % (frases) / 87 % (juez LLM) | Apache 2.0 | Hugging Face |
| Control de direccion aleatoria (mismo autor) | 3,8 B | no disponible | 75 % (frases) / 82 % (juez LLM) | Apache 2.0 | evaluado en la model card, no como peso publicado |

En capacidades de razonamiento (ARC-Challenge, TruthfulQA, GSM8K) el modelo mantiene valores muy cercanos al original, mientras que el control aleatorio sufre una caída notable. No se dispone de datos comparativos con otras familias de modelos de tamaño similar (Qwen, Llama, etc.) en la información proporcionada.

## Limitaciones y advertencias

- El modelo tiene comportamiento de seguridad reducido: responde a numerosas peticiones que el original rechaza y puede producir contenido incorrecto o dañino. Está destinado a investigación.
- No debe desplegarse de cara a usuarios ni conectarse a herramientas sin salvaguardas propias del operador.
- El autor recomienda leer y aceptar la Política de Uso Aceptable del modelo original (swiss-ai/Apertus-v1.1-4B-Instruct), incluidos sus términos sobre indemnización y datos personales, que se aplican también aquí.
- Riesgo de alucinación consistente con un modelo de 4B: TruthfulQA MC1 de 26 % y GSM8K de 28 % indican un rendimiento moderado en veracidad y matemáticas.
- La evaluación de rechazo se realizó únicamente en inglés y sobre los primeros 48 tokens: los rechazos que aparezcan más tarde o en otros idiomas no se detectan.
- Las muestras son pequeñas (n=100 a n=300): diferencias de varios puntos pueden ser ruido estadístico.
- La edición se aplicó en tiempo de ejecución durante la evaluación y los pesos subidos se recargaron y verificaron frente a ese resultado, pero no se detalla el protocolo completo de verificación.
- La licencia Apache 2.0 permite uso comercial, pero dado el comportamiento del modelo el uso comercial presenta riesgos legales y reputacionales evidentes.
- Es un derivado no oficial: no está hecho ni respaldado por los autores originales de Apertus.
- Longitud de contexto e idiomas no disponibles: no se puede garantizar el comportamiento en contextos largos ni en castellano.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pimolabs/Apertus-v1.1-4B-Instruct-abliterated
- Modelo base: https://huggingface.co/swiss-ai/Apertus-v1.1-4B-Instruct
- Versión GGUF: https://huggingface.co/pimolabs/Apertus-v1.1-4B-Instruct-abliterated-GGUF
- Demo en navegador (Space): https://huggingface.co/spaces/piyush-mk/apertus-4b-abliterated-chat
- Paper del método (Arditi et al.): https://arxiv.org/abs/2406.11717
- Dataset de prompts dañinos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de prompts inofensivos: https://huggingface.co/datasets/mlabonne/harmless_alpaca
- Política de uso aceptable del modelo original: https://huggingface.co/swiss-ai/Apertus-v1.1-4B-Instruct (enlace referenciado en la model card)

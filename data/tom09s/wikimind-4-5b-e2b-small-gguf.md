# Tom09S/wikimind-4-5B-E2B-small-GGUF

## Resumen

WikiMind 4 5B E2B small es un ajuste fino supervisado (SFT) del modelo `unsloth/gemma-4-E2B-it` de Google DeepMind, publicado por el usuario Tom09S. El modelo parte de la familia Gemma 4 en su variante E2B (aproximadamente 4.647 millones de parámetros totales, con unos 2B efectivos según la model card) y se especializa en francés e inglés mediante un LoRA de rango 16 fusionado en 16 bits. Su objetivo declarado es mejorar el rendimiento en código, matemáticas, lógica y seguimiento de instrucciones manteniendo un consumo de memoria reducido.

El modelo se distribuye principalmente en formato GGUF para su uso con llama.cpp, con un tamaño de repositorio de 90,4 GB que incluye múltiples cuantizaciones. La model card destaca un salto en HumanEval pass@1 de 0,585 a 0,677 y una puntuación del 94 % en un benchmark interno denominado WikiMind, aunque el propio autor advierte que las mediciones se basan en muestras pequeñas y una sola ejecución.

Su relevancia actual radica en la combinación de un modelo base pequeño (aproximadamente 3 GB de RAM en Q4_K_M) con mejoras medibles en tareas de código y razonamiento, además de incluir un drafter MTP para decodificación especulativa que acelera la generación sin alterar la salida. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 4 E2B, familia Gemma 4 de Google DeepMind) |
| Parametros totales | 4.647.450.147 |
| Parametros activos | No aplica (modelo denso; la model card indica ~2B efectivos) |
| Longitud de contexto | No disponible de forma explícita; los ejemplos de uso emplean `-c 8192` en llama.cpp |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M y Q8_0 para el drafter; el repositorio de 90,4 GB sugiere múltiples variantes) |
| Idiomas soportados | Francés (fr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); safetensors disponibles en el repo base `Tom09S/wikimind-4-5B-E2B-small` |

## Arquitectura y entrenamiento

El modelo es un transformer denso basado en Gemma 4 E2B de Google DeepMind. Sobre esta base se aplicó un ajuste fino supervisado mediante LoRA de rango 16 sobre las capas de atención y los MLP del bloque de texto, posteriormente fusionado en 16 bits. El entrenamiento consistió en 3 épocas y 147 pasos con una tasa de aprendizaje de 2e-4, ejecutado en una GPU T4 en Kaggle.

Los datos de entrenamiento combinan 515 ejemplos escritos a mano (en francés e inglés, con y sin prompt de sistema, multi-turno y preguntas trampa) y 265 ejemplos de replay generados por el propio modelo de partida, con el fin de mitigar el olvido catastrófico. El formato de prompt es el chat template de Gemma 4 en modo sin reflexión. Adicionalmente, se proporciona un drafter MTP (multi-token prediction) con pesos originales de Google DeepMind no reentrenados, que permite decodificación especulativa: según la model card, aproximadamente el 73 % de los tokens propuestos fueron aceptados en un prompt de código, manteniendo la salida idéntica a la del modelo solo.

## Capacidades

- Generación de texto conversacional en francés e inglés con plantilla de chat Gemma 4.
- Generación de código: mejora medida en HumanEval pass@1 de 0,585 a 0,677 sobre el modelo LoRA antes de fusionar.
- Razonamiento matemático y lógico: 100 % en las categorías de matemáticas y lógica del benchmark interno WikiMind.
- Manejo de contexto largo: 100 % en la categoría de contexto largo del benchmark interno (con ventana de ejemplo de 8192 tokens).
- Seguimiento de instrucciones: 92 % en la categoría de consignas del benchmark interno.
- Capacidades multilingües limitadas a francés e inglés.
- Soporte de decodificación especulativa mediante drafter MTP compañero (no es una capacidad del modelo en sí, sino una optimización de inferencia).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido (thinking mode) en la información disponible.

## Casos de uso

- Generación de código en entornos con recursos limitados: el modelo cabe en aproximadamente 3 GB de RAM en Q4_K_M y puede ejecutarse en portátiles o contenedores pequeños para autocompletar funciones, escribir tests o traducir fragmentos entre lenguajes, con la mejora de HumanEval como aval.
- Asistente de documentación técnica en francés e inglés: su ventana de contexto de 8192 tokens (configurada en los ejemplos) permite procesar fragmentos de documentación y generar resúmenes o respuestas contextualizadas en ambos idiomas.
- Chatbot de atención al cliente bilingüe (fr/en): el ajuste incluye ejemplos multi-turno y preguntas trampa, lo que lo hace adecuado para conversaciones con contexto moderado en despliegues de bajo coste.
- Prototipado rápido en local con llama.cpp u Ollama: al distribuirse en GGUF y requerir poca memoria, sirve para validar flujos de generación antes de escalar a modelos mayores.
- Generación de contenido editorial en francés: la categoría de redacción obtiene un 83 % en el benchmark interno, suficiente para borradores y variaciones de texto con revisión humana.
- Inferencia de baja latencia con decodificación especulativa: combinado con el drafter MTP, se puede desplegar en servidores modestos donde la velocidad de generación importa (20,2 tokens/s en solitario, con aceleración adicional mediante el drafter).
- Evaluación educativa o resolución de problemas matemáticos y lógicos: las categorías de matemáticas y lógica alcanzan el 100 % en el benchmark interno, útil para tutores automatizados en fr/en.

## Benchmarks y rendimiento

Datos publicados en la model card (benchmark interno WikiMind, GGUF en Q4_K_M, ejecución única en modo greedy):

| Categoria | Puntuacion |
|---|---|
| Matemáticas | 100 % |
| Lógica | 100 % |
| Contexto largo | 100 % |
| Cultura | 93 % |
| Código | 93 % |
| Consignas | 92 % |
| Francés | 92 % |
| Redacción | 83 % |
| Global WikiMind | 94 % |

| Metrica adicional | Valor |
|---|---|
| HumanEval pass@1 (modelo LoRA antes de fusionar) | 0,677 (frente a 0,585 del base) |
| Velocidad de generación | 20,2 tokens/s |
| Velocidad de lectura de prompt | 404 tokens/s |
| RAM en pico (Q4_K_M) | 3,0 GB |
| Aceptación del drafter MTP (prompt de código) | ~73 % |

El autor advierte que el benchmark es interno, con pocos tests por categoría y una sola ejecución, por lo que los resultados deben interpretarse como órdenes de magnitud. No se han publicado resultados de benchmarks estándar externos (MMLU, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 3,0 GB en pico con cuantización Q4_K_M; el repositorio incluye múltiples cuantizaciones GGUF (tamaño total del repo: 90,4 GB).
- GPU recomendadas: el entrenamiento se realizó en una T4; para inferencia, cualquier GPU consumer con al menos 4 GB de VRAM es suficiente en Q4_K_M. Para el drafter Q8_0 se requiere memoria adicional.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.) en cuantizaciones Q4.
- Opciones de despliegue: llama.cpp (`llama-server`), con soporte de decodificación especulativa mediante `--model-draft` y `--spec-type draft-mtp`; Transformers con `AutoModelForCausalLM` en bfloat16. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: 20,2 tokens/s de generación y 404 tokens/s de lectura de prompt según la model card; el drafter MTP puede incrementar la velocidad de generación manteniendo la salida idéntica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WikiMind 4 5B E2B small | 4.647 M (denso, ~2B efectivos) | 8192 en ejemplos | HumanEval 0,677; 94 % benchmark interno | Apache 2.0 | GGUF y safetensors en Hugging Face |
| Gemma 4 E2B-it (base) | ~5B (denso, ~2B efectivos) | No disponible | HumanEval 0,585 | Gemma license (no confirmada en la información) | Hugging Face |
| Otros modelos de la gama WikiMind (MoE) | No disponible | No disponible | 34-52 tokens/s de generación; puntuaciones inferiores (65 % el siguiente) | No disponible | Hugging Face (GGUF) |

No se dispone de datos de comparación con modelos externos de la misma categoría (p. ej., Qwen2.5-3B, Phi-3-mini) en la información proporcionada.

## Limitaciones y advertencias

- Las mediciones provienen de un benchmark interno con pocos ejemplos por categoría y una sola ejecución en modo greedy; no deben generalizarse.
- El incremento de HumanEval se midió sobre el modelo LoRA antes de fusionar, no sobre los pesos fusionados ni sobre los GGUF distribuidos.
- Como modelo pequeño, puede cometer errores, inventar hechos (alucinaciones) o no seguir instrucciones complejas con precisión.
- Idiomas soportados limitados a francés e inglés; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La longitud de contexto no se documenta de forma explícita; los ejemplos usan 8192 tokens, pero no se confirma el máximo real.
- El drafter MTP requiere una versión reciente de llama.cpp y memoria adicional; su uso no altera la salida pero añade complejidad operativa.
- Aunque la licencia es Apache 2.0, el modelo base Gemma 4 puede estar sujeto a términos adicionales de Google DeepMind que conviene verificar antes de un uso comercial.
- El repositorio tiene 90,4 GB, lo que puede dificultar la descarga completa en entornos con ancho de banda limitado; conviene descargar solo la cuantización necesaria.

## Enlaces

- Modelo en Hugging Face (GGUF): https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small-GGUF
- Modelo en safetensors: https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small
- Drafter MTP: https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small-assistant
- Drafter MTP en GGUF: https://huggingface.co/Tom09S/wikimind-4-5B-E2B-small-assistant-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it

# shafire/AgentZero

## Resumen
AgentZero es un fine-tune del modelo google/gemma-2-9b-it publicado por el usuario shafire en Hugging Face. El repositorio contiene dos artefactos diferenciados: un checkpoint completo con los cuatro shards de safetensors que replican, verificados por SHA-256, los ficheros originales del modelo base de Google, y un adaptador LoRA separado (`adapter_model.safetensors`, 0,22 GB) que es donde residen realmente los pesos entrenados. Para obtener el modelo ajustado es necesario cargar el Gemma 2 9B IT original y aplicar el adaptador PEFT encima.

El proyecto se presenta como una exploración de si el entrenamiento con notas de investigación y ejemplos matemáticos modifica las respuestas a preguntas de razonamiento, aunque la propia model card advierte de que las comprobaciones incluidas no miden ese efecto. El repositorio fue restaurado el 15 de diciembre de 2026 y redistribuye los pesos bajo los términos de Gemma, incluida la sección 3.2 sobre usos restringidos.

Con apenas 158 descargas y 3 likes, se trata de un experimento de comunidad de escasa tracción, relevante solo como caso de estudio de fine-tuning con AutoTrain y PEFT sobre la familia Gemma 2, o para quien quiera inspeccionar la mezcla de datos matemáticos y notas de investigación aplicada a un modelo de 9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) con fine-tuning LoRA/PEFT |
| Parametros totales | 18.483.411.968 bytes en los cuatro shards del checkpoint base; el adaptador LoRA pesa 0,22 GB |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el modelo base Gemma 2 9B IT soporta 8K tokens, dato no declarado en esta ficha) |
| Tipos de cuantizacion | Adaptadores GGUF F16 y Q8_0 con fallback F16 en repositorios separados; cuantizacion completa del modelo no disponible en este repo |
| Idiomas soportados | No disponible |
| Licencia | Gemma (incluye restricciones de uso de la seccion 3.2) |
| Formato de pesos | Safetensors (checkpoint completo en 4 shards) + adaptador LoRA en safetensors; GGUF para el adaptador |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura de google/gemma-2-9b-it, un transformer decoder-only denso con embeddings atados (*tied embeddings*). El repositorio no introduce cambios estructurales: los cuatro ficheros `model-*.safetensors` son byte a byte los shards originales de Google, y el índice añadido mapea los 464 tensores a sus ficheros, con verificación de claves y formas documentada en `shard-check.json`.

El ajuste se realizó mediante LoRA gestionado con AutoTrain y PEFT, según las etiquetas del repositorio. No se declaran en la información disponible ni el número de tokens de entrenamiento, ni la composición exacta del dataset, ni si hubo fases de RLHF o DPO. La única descripción del propósito del entrenamiento es la nota del proyecto original: explorar el efecto de entrenar con notas de investigación y ejemplos matemáticos sobre las respuestas a preguntas de razonamiento.

## Capacidades
- Generación de texto conversacional en formato de chat, con plantilla de mensajes tipo `user`/`assistant` (el widget de ejemplo usa ese formato).
- Razonamiento y matemáticas: el entrenamiento se orienta explícitamente a ejemplos matemáticos y razonamiento, aunque no se aportan métricas que cuantifiquen la mejora.
- Uso de notas de investigación como dominio de ajuste declarado por el autor.
- Compatibilidad con PEFT: el adaptador se carga sobre el modelo base con `PeftModel.from_pretrained`.
- Compatibilidad con text-generation-inference y endpoints compatibles, según las etiquetas del repositorio.
- Capacidades adicionales del Gemma 2 9B IT subyacente (multilingüismo, código, tool calling): no verificadas ni declaradas en esta ficha.

## Casos de uso
- Asistencia en problemas matemáticos de nivel académico: cargando el Gemma 2 9B IT base más el adaptador LoRA, se puede usar en un cuaderno de evaluación para comparar respuestas antes y después del ajuste, que es el caso de uso original del proyecto.
- Investigación reproducible sobre fine-tuning: el repositorio permite replicar el flujo AutoTrain + PEFT sobre un Gemma 2 9B IT con verificación de integridad de shards, útil como plantilla metodológica.
- Prototipado de asistentes de razonamiento con notas técnicas: el ajuste sobre notas de investigación sugiere experimentos de question-answering sobre documentación propia, siempre que se valide empíricamente la ganancia.
- Servicio de inferencia con TGI: las etiquetas indican compatibilidad con text-generation-inference, por lo que puede desplegarse en un endpoint de generación de texto estándar, aunque con la limitación de que primero hay que fusionar o cargar el adaptador.
- Distribución vía BitTorrent para entornos con conectividad limitada: el repositorio oferta torrent y magnet URI con web seed de Hugging Face, útil en réplicas académicas con ancho de banda restringido.
- Experimentación con adaptadores GGUF F16 y Q8_0: los repositorios AgentZero-F16-GGUF y AgentZero-Q8_0-GGUF permiten probar el adaptador en llama.cpp junto a un Gemma 2 9B IT GGUF sin modificar.
- Evaluación comparativa de licencias Gemma en producción: útil para estudiar cómo aplicar las restricciones de la sección 3.2 antes de integrar un modelo derivado.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia del modelo base con el adaptador en BF16: del orden de 18 a 20 GB (el checkpoint ocupa 18,48 GB en safetensors BF16, más overhead de activaciones y KV cache). Estimación orientativa; no declarada en el repositorio.
- En cuantización de 8 bits: aproximadamente 10 a 11 GB de VRAM; en 4 bits: aproximadamente 6 a 7 GB. Son estimaciones por tamaño de pesos, no medidas publicadas.
- GPU recomendadas para BF16: A100 40GB, H100 80GB, L40S 48GB o RTX 4090 24GB (esta última con margen ajustado para contexto largo).
- Consumer GPU: cabe en RTX 4090 24GB en BF16 y con holgura en 8 o 4 bits; en RTX 3090 24GB igual escenario. Una RTX 4080 16GB solo sería viable con cuantización de 8 o 4 bits.
- Opciones de despliegue: transformers con PEFT (carga base + adaptador), text-generation-inference según etiquetas, llama.cpp/Ollama mediante los adaptadores GGUF F16 o Q8_0 sumados a un Gemma 2 9B IT GGUF. vLLM no está declarado en el repositorio.
- Latencia y throughput: no disponibles. El autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| shafire/AgentZero (este) | ~9B en base + LoRA 0,22 GB | No disponible en esta ficha | Gemma (restricciones 3.2) | Fine-tune sobre notas de investigación y matemáticas | Hugging Face, torrent, adaptadores GGUF |
| google/gemma-2-9b-it | ~9B | 8K (según la ficha del modelo base de Google) | Gemma | Instrucción generalista de Google | Hugging Face |
| Mistral 7B Instruct (v0.3) | ~7B | 32K | Apache 2.0 | Instrucción generalista | Hugging Face |
| Llama 3.1 8B Instruct | ~8B | 128K | Llama 3.1 Community License | Instrucción generalista, uso comercial permitido con condiciones | Hugging Face |

La ventaja diferencial de AgentZero es el dominio de ajuste declarado; su desventaja es la ausencia total de evaluación, la licencia Gemma con restricciones y el requisito de cargar base + adaptador. Alternativas como Mistral 7B o Llama 3.1 8B ofrecen contextos mucho mayores y licencias más permisivas en el caso de Mistral.

## Limitaciones y advertencias
- El checkpoint completo del repositorio no contiene el fine-tune: los cuatro shards son idénticos a los de google/gemma-2-9b-it. Quien cargue solo esos ficheros obtiene el modelo base sin ajustar.
- No hay benchmarks, evaluaciones HumanEval/MMLU/GSM8K ni comparación antes/después del ajuste; no hay evidencia publicada de mejora en razonamiento.
- El propio autor advierte de que las comprobaciones del paquete "no miden ese efecto", lo que deja sin validar la hipótesis del proyecto.
- Licencia Gemma con restricciones de uso en la sección 3.2; cualquier uso comercial debe revisar dicha cláusula y conservar los términos y avisos incluidos con los pesos.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está verificado.
- Riesgo de alucinación sin cuantificar: no hay datos de evaluación que acoten la tasa de respuestas incorrectas.
- El adaptador LoRA es pequeño (0,22 GB) y el dataset de entrenamiento se desconoce; una ganancia de dominio limitada es esperable.
- Uso muy bajo (158 descargas, 3 likes) y restauraciones recientes del repositorio; la reproducibilidad depende de fijar revisiones concretas.
- El tamaño total del repo (18,7 GB) incluye el modelo base duplicado, lo que complica el almacenamiento y la descarga; se recomienda descargar solo `config.json`, `model-*.safetensors`, `model.safetensors.index.json`, `tokenizer*` y `special_tokens_map.json`, o directamente el adaptador junto al base de Google.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/shafire/AgentZero
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Árbol de ficheros del modelo base: https://huggingface.co/google/gemma-2-9b-it/tree/11c9b309abf73637e4b6f9a3fa1e92e615547819
- Adaptador LoRA: https://huggingface.co/shafire/AgentZero/resolve/0e833fb73b95d4bf8b7082df54fdd6168ebc3077/adapter_model.safetensors
- Torrent del adaptador: https://huggingface.co/shafire/AgentZero/resolve/main/adapter_model.safetensors.torrent?download=true
- Magnet URI: https://huggingface.co/shafire/AgentZero/raw/main/adapter_model.magnet.txt
- Academic Torrents: https://academictorrents.com/details/c227c8d2ccd425e0991c5e3ffb48fcf315c29919
- Adaptador GGUF F16: https://huggingface.co/shafire/AgentZero-F16-GGUF
- Adaptador GGUF Q8_0 con fallback F16: https://huggingface.co/shafire/AgentZero-Q8_0-GGUF
- Model card anterior con descripción de entrenamiento e imágenes: https://huggingface.co/shafire/AgentZero/blob/1fb34817e57ebd763a13ba56d7fe4358fff43237/README.md
- Verificación de shards: https://huggingface.co/shafire/AgentZero/blob/main/shard-check.json
- Términos de Gemma: https://huggingface.co/shafire/AgentZero/blob/main/GEMMA-TERMS.md

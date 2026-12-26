# roman220220/Aion-1.0-Instruct-2.3B-gptq-mlx-jang

## Resumen

Aion-1.0-Instruct-2.3B-gptq-mlx-jang es una cuantización de 6 bits en formato MLX del modelo Aion 1.0 Instruct 2.3B de Microsoft, publicada por el usuario roman220220 (IPSupport LLC). El modelo base es un modelo de texto de 2,3B de parámetros con 32.768 tokens de contexto, orientado a tareas en dispositivo (resúmenes, reescritura, chat, tool calling) y con soporte para ocho idiomas. Esta build aplica cuantización GPTQ en MLX con 8 bits en atención y 6 bits en el MLP, reduciendo el tamaño a 2,1 GB frente a los 4,6 GB del BF16.

El interés de esta ficha radica en que permite ejecutar un modelo instructivo con soporte de tool calling en hardware macOS/Apple Silicon mediante MLX, con una pérdida de perplejidad prácticamente nula (0,0 % en wikitext) según las mediciones del autor. No obstante, requiere un fork específico de mlx-lm (ipsupport-llc/mlx-lm) porque la versión oficial de mlx-lm no carga Aion. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el build respondió correctamente a siete prompts en temperatura 0 como smoke test, no como benchmark formal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no es MoE; datos de arquitectura detallados no disponibles) |
| Parametros totales | 2,3B (según nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | GPTQ en MLX: 8 bits atención, 6 bits MLP, group size 64; embedding 8 bits con redondeo simple; scales/biases en BF16; 6-bit declarado en tags; existe build alternativa 1,5 GB (-small) y GGUF |
| Idiomas soportados | en, de, es, pt, it, fr, zh, ja (ocho idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX, librería mlx) |

## Arquitectura y entrenamiento

El modelo base Microsoft Aion 1.0 Instruct 2.3B es un transformer de texto de 2,3B de parámetros con ventana de contexto de 32K tokens y capacidades de tool calling. La model card del port no detalla la arquitectura interna del base (número de capas, dimensiones, ventana deslizante exacta, método de entrenamiento del base). El port menciona que la arquitectura MLX fue verificada contra el código Transformers de Microsoft sobre los pesos BF16 con 4.096 tokens en fp32, obteniendo KL de 3e-7, incluyendo la ventana deslizante y la caché, lo que confirma que la implementación MLX reproduce la atención con ventana deslizante y el mecanismo de caché del modelo original.

El proceso de cuantización aplicó GPTQ con 8 bits para atención y 6 bits para el MLP, group size 64. El embedding (que también actúa como matriz de salida) se cuantizó a 8 bits con redondeo simple. Los scales y biases se redondearon a BF16 antes de elegir los códigos, de modo que GPTQ corrige también ese redondeo. La calibración usó 384 secuencias de 512 tokens: un cuarto de wikitext-2, un cuarto de código Python y la mitad de prompts/respuestas humanas en los ocho idiomas del modelo (dataset Aya de CohereLabs). El pipeline de cuantización está disponible en el repositorio quant-ternary (carpeta aion-quant).

## Capacidades

- Generación de texto conversacional, resúmenes y reescritura.
- Tool calling / function calling, accesible a través de la API compatible con OpenAI del servidor mlx_lm.
- Soporte multilingüe en ocho idiomas: inglés, alemán, español, portugués, italiano, francés, chino y japonés.
- Operaciones aritméticas básicas (verificado en smoke test con temperatura 0).
- Generación de fragmentos de código (verificado en smoke test).
- Chat multi-turno dentro de la ventana de 32K tokens.
- No dispone de visión, audio ni modo thinking declarados.

## Casos de uso

- Asistente de chat local en macOS: usando mlx_lm.server con la API compatible con OpenAI, se puede integrar en aplicaciones de escritorio sin salida a la nube, aprovechando los 32K tokens de contexto para conversaciones multi-turno.
- Automatización de resúmenes y reescritura de documentos en español: el modelo está entrenado en español y el build mantiene la perplejidad (15,019 frente a 15,025 del BF16 en los siete idiomas no ingleses), por lo que sirve para summarización y reformulación en producción ligera.
- Agentes que invocan herramientas locales: el soporte de tool calling a través de la API del servidor permite conectar el modelo a funciones de sistema, como lectura de archivos o llamadas a endpoints, sin clave de API.
- Generación de código asistida en repositorios: el build mantiene PPL de código prácticamente idéntica (5,518 frente a 5,528), por lo que puede usarse en tareas de autocompletado y generación de funciones pequeñas en entornos de desarrollo local.
- Prototipado de aplicaciones de IA en Apple Silicon: al ser una build MLX de 2,1 GB, permite pruebas rápidas en portátiles Mac sin GPU dedicada.
- Traducción y atención multilingüe: con ocho idiomas y contexto de 32K, puede gestionar chats de soporte o traducciones entre inglés, español, alemán, francés, italiano, portugués, chino y japonés.
- Evaluación de despliegue en dispositivos con memoria limitada: el build de 1,5 GB (-small) o la versión GGUF permiten probar el modelo en dispositivos con menos RAM, con un coste declarado de ~+1 % de perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor publica mediciones de perplejidad y divergencia KL contra el modelo BF16 en el mismo código MLX:

| Texto | PPL BF16 | PPL esta build | KL | Mismo token top-1 |
|---|---|---|---|---|
| wikitext | 8,310 | 8,308 (0,0 %) | 0,0024 | 97,4 % |
| código | 5,528 | 5,518 (-0,2 %) | 0,0018 | 98,1 % |
| siete idiomas | 15,025 | 15,019 (0,0 %) | 0,0021 | 97,3 % |

El smoke test respondió correctamente a siete prompts en temperatura 0 (aritmética, alemán, español, japonés, función pequeña, resumen y una llamada de herramienta). El autor indica explícitamente que es un smoke test, no un benchmark, y que las puntuaciones de Microsoft corresponden al BF16.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 2,1 GB en disco; la inferencia en MLX requiere al menos ~2,5 GB de memoria unificada más la caché KV para 32K de contexto (no cuantificada, no disponible).
- GPU recomendadas: Apple Silicon con al menos 8 GB de memoria unificada (M1/M2/M3/M4). No aplica a CUDA/A100/H100/RTX 4090 porque la build es MLX y requiere mlx-lm.
- Consumer GPU: solo Apple Silicon; no está pensada para GPUs NVIDIA. Para GPUs no Apple existe la build GGUF del autor.
- Opciones de despliegue: mlx_lm.server del fork ipsupport-llc/mlx-lm@main; la versión oficial de mlx-lm no carga Aion. La build GGUF permite llama.cpp/Ollama.
- Latencia y throughput: no medidos por el autor; indica que la velocidad en Mac aún no está medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aion-1.0-Instruct-2.3B-gptq-mlx-jang (este) | 2,3B (4-bit/6-bit) | 32K | PPL 8,308 wikitext, 97,4 % top-1 vs BF16 | MIT | Hugging Face, 0 descargas |
| Aion-1.0-Instruct-2.3B (Microsoft, BF16) | 2,3B | 32K | Base; PPL 8,310 wikitext | MIT | Hugging Face oficial |
| Aion-1.0-Instruct-2.3B-gptq-mlx-jang-small | 2,3B (~1,5 GB) | 32K | ~+1 % PPL frente a BF16 | MIT | Hugging Face |
| Aion-1.0-Instruct-2.3B-GGUF-jang-imatrix | 2,3B (GGUF) | 32K | No disponible | MIT | Hugging Face |

No se dispone de comparativas con modelos de otros fabricantes en la información consultada.

## Limitaciones y advertencias

- La build requiere el fork ipsupport-llc/mlx-lm@main; la versión oficial de mlx-lm no puede cargar Aion. Esto limita la portabilidad y añade dependencia de un fork de terceros.
- Solo funciona en Apple Silicon; no es directamente desplegable en GPUs NVIDIA. Para CUDA hay que usar la build GGUF.
- El recuento de parámetros (2,3B) está sin verificar y no debe usarse para inferir tamaño de pesos ni VRAM.
- Modelo de texto únicamente: sin visión ni audio ni modo thinking.
- El autor advierte que es una conversión cuantizada de un modelo de terceros, proporcionada "as is", sin garantía, y que IPSupport LLC no entrenó el modelo ni se hace responsable de su contenido, salidas o daños.
- La licencia MIT corresponde al modelo base y a este derivado; hay que cumplir además las condiciones del modelo base de Microsoft.
- Riesgo de alucinación habitual en modelos de 2,3B; los resultados de benchmark de Microsoft son para BF16 y el autor no ha publicado benchmarks formales de esta build.
- El smoke test de siete prompts no es válido como evaluación de calidad en producción; la velocidad en Mac no está medida.

## Enlaces

- Hugging Face: https://huggingface.co/roman220220/Aion-1.0-Instruct-2.3B-gptq-mlx-jang
- Modelo base: https://huggingface.co/microsoft/Aion-1.0-Instruct-2.3B
- Build alternativa 1,5 GB: https://huggingface.co/roman220220/Aion-1.0-Instruct-2.3B-gptq-mlx-jang-small
- Build GGUF: https://huggingface.co/roman220220/Aion-1.0-Instruct-2.3B-GGUF-jang-imatrix
- Fork mlx-lm: https://github.com/ipsupport-llc/mlx-lm
- Pipeline de cuantización: https://github.com/rromenskyi/quant-ternary/tree/main/aion-quant
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
- Dataset Aya (calibración): https://huggingface.co/datasets/CohereLabs/aya_dataset

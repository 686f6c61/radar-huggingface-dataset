# Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit

## Resumen

Qwen3-VL-8B-Instruct-MLX-8bit es una cuantización a 8 bits en formato MLX del modelo multimodal Qwen/Qwen3-VL-8B-Instruct, publicada por Xylolabs. Qwen3-VL-8B-Instruct es el modelo de visión-lenguaje de 8.000 millones de parámetros de la familia Qwen3-VL, orientado a tareas de imagen-texto a texto en modalidad conversacional. Esta versión concreta traduce los pesos originales en BF16 a un formato optimizado para Apple Silicon mediante la librería MLX, lo que permite ejecutar el modelo en Macs con memoria unificada sin necesidad de GPUs dedicadas.

La propuesta de valor de esta ficha es doble. Por un lado, ofrece una cuantización de 8 bits con pérdida mínima respecto a la referencia BF16: la model card reporta una divergencia KL media de 0,001815 en WikiText-2 con un 98,00 % de acuerdo top-1, y valores similares en dominios de chat y prosa reservada. Por otro, viene acompañada de una matriz de compatibilidad de hardware que indica qué configuraciones de memoria unificada (desde 16 GB hasta 256 GB) pueden ejecutar el modelo y con qué longitud de contexto (8K o 32K).

El modelo es relevante ahora porque demuestra que un modelo de visión-lenguaje de 8B puede desplegarse localmente en portátiles y equipos de sobremesa de Apple con una fidelidad numérica alta frente al original, lo que facilita prototipado, privacidad de datos y evaluación sin depender de infraestructura en la nube. La licencia Apache 2.0 del modelo base se mantiene en esta cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (visión-lenguaje), cuantizada en MLX; arquitectura interna detallada no disponible en la información proporcionada |
| Parámetros totales | 8B (según el nombre del modelo base); recuento no verificado en la información proporcionada |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32K según la matriz de hardware de la model card; 8K en configuraciones de 16 GB |
| Tipos de cuantización | 8 bits (esta versión); la familia Xylolabs ofrece también 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors en formato MLX (librería mlx) |
| Modalidad | Imagen-texto a texto (image-text-to-text) |
| Tamaño del repositorio | 8,7 GB |
| Modelo base | Qwen/Qwen3-VL-8B-Instruct (commit 0c351dd0) |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen3-VL-8B-Instruct corresponde a un transformer multimodal de 8.000 millones de parámetros que procesa entradas de imagen y texto para generar respuestas conversacionales. La información proporcionada no detalla la composición exacta del codificador visual, el esquema de atención ni los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO). Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

La aportación de esta variante es el proceso de cuantización. Xylolabs convierte los pesos BF16 del modelo base a MLX de 8 bits, un formato nativo de Apple Silicon que aprovecha la memoria unificada del sistema. La model card incluye una tabla de fidelidad numérica que compara la cuantización de 8 bits con la referencia BF16 en tres dominios (WikiText-2, chat y prosa reservada), midiendo la divergencia KL media y el acuerdo top-1. Esta metodología de evaluación es el principal dato técnico disponible sobre el proceso de cuantización.

## Capacidades

- Generación de texto conversacional a partir de entradas que combinan imagen y texto (pipeline image-text-to-text).
- Procesamiento de imágenes con preguntas en lenguaje natural y respuestas en texto.
- Conversación multi-turno en formato chat.
- Razonamiento y respuesta en dominios de chat evaluados con métricas de fidelidad frente al modelo BF16.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): no disponible en la información proporcionada.
- Otras modalidades (audio, vídeo): no disponibles en la información proporcionada.

## Casos de uso

- Asistente local de análisis de imágenes en Mac: el modelo puede ejecutarse en un MacBook Pro o Mac mini con 24 GB o más de memoria unificada y responder preguntas sobre imágenes capturadas u obtenidas localmente, sin enviar datos a la nube, gracias a su formato MLX optimizado para Apple Silicon.
- Prototipado de aplicaciones de visión-lenguaje antes de escalar a producción: los desarrolladores pueden validar prompts, flujos de conversación y calidad de respuestas en un equipo Mac antes de decidir el despliegue en servidor, usando la versión de 8 bits como aproximación fiel al modelo BF16 (98 % de acuerdo top-1 en WikiText-2).
- Evaluación de cuantizaciones en pipelines de investigación: la tabla de fidelidad KL/top-1 de la model card permite a investigadores reproducir o comparar el impacto de la cuantización de 8 bits frente a 3, 4 y 6 bits en sus propios conjuntos de datos.
- Generación de descripciones y etiquetado de imágenes en flujos de trabajo offline: el modelo puede integrarse en scripts locales que procesen lotes de imágenes (por ejemplo, catálogos, archivos fotográficos) y generen texto asociado, aprovechando la ventana de contexto de hasta 32K para mantener contexto conversacional por lote.
- Chat multimodal con contexto largo en entornos privados: con configuraciones de 24 GB o más, el modelo admite hasta 32K tokens de contexto, lo que permite mantener conversaciones extensas sobre varias imágenes o documentos en un solo hilo sin exponer datos externamente.
- Despliegue integrado en aplicaciones de escritorio para macOS: al usar la librería mlx y el comando `mlx_lm.generate`, puede incrustarse en herramientas nativas de Apple Silicon con requisitos de memoria moderados (8,7 GB de pesos en la versión de 8 bits), facilitando asistentes de escritorio con capacidades visuales.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad de la cuantización frente a la referencia BF16 en tres dominios, no benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K). Se presentan tal como aparecen en la información disponible:

| Cuantización | Tamaño (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Prosa reservada KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,703 | 0,001815 | 98,00 % | 0,001494 | 98,39 % | 0,001720 | 98,16 % | - |
| Xylolabs MLX 6-bit | 7,086 | 0,002354 | 97,72 % | 0,002118 | 97,98 % | 0,001506 | 98,06 % | 7/7 |
| Xylolabs MLX 4-bit | 4,717 | 0,024397 | 93,12 % | 0,023631 | 93,02 % | 0,019273 | 93,75 % | - |
| Xylolabs MLX 3-bit | 4,315 | 0,085923 | 88,31 % | 0,075547 | 88,67 % | 0,065867 | 88,39 % | 6/7 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño de pesos de la versión 8 bits: 8,703 GB (según la model card).
- Matriz de compatibilidad publicada por el autor (memoria unificada de Apple Silicon):
  - 16 GB (MacBook Air / Mac mini): funciona, contexto 8K.
  - 24 GB (MacBook Pro / Mac mini): funciona, contexto 32K.
  - 36 GB (MacBook Pro): funciona, contexto 32K.
  - 48 GB (MacBook Pro / Mac mini): funciona, contexto 32K.
  - 64 GB (MacBook Pro / Mac Studio): funciona, contexto 32K.
  - 128 GB (Mac Studio): funciona, contexto 32K.
  - 256 GB (Mac Studio Ultra): funciona, contexto 32K.
- GPU recomendadas: el formato es MLX, diseñado para Apple Silicon; no se indican GPUs NVIDIA (A100, H100, RTX 4090) en la información proporcionada.
- Cabe en consumer hardware: sí, en equipos Apple Silicon desde 16 GB de memoria unificada, con contexto limitado a 8K en ese nivel.
- Opciones de despliegue: librería mlx (comando `mlx_lm.generate`), con guía adicional en modelzoo.xylolabs.com y el repositorio ml-explore/mlx-lm. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información proporcionada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño de pesos | Contexto | Fidelidad / rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs MLX 8-bit (este) | 8,703 GB | 8K–32K según memoria | KL 0,001815; top-1 98,00 % en WikiText-2 frente a BF16 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs MLX 6-bit | 7,086 GB | No disponible en la información | KL 0,002354; top-1 97,72 % (WikiText-2); answer check 7/7 | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs MLX 4-bit | 4,717 GB | No disponible en la información | KL 0,024397; top-1 93,12 % (WikiText-2) | Apache 2.0 | Hugging Face, formato MLX |
| Xylolabs MLX 3-bit | 4,315 GB | No disponible en la información | KL 0,085923; top-1 88,31 % (WikiText-2); answer check 6/7 | Apache 2.0 | Hugging Face, formato MLX |
| Qwen/Qwen3-VL-8B-Instruct (BF16) | No disponible en la información | No disponible en la información | Referencia BF16 de las métricas anteriores | Apache 2.0 | Hugging Face |

La comparación relevante dentro de la información disponible es la propia familia de cuantizaciones de Xylolabs: la versión de 8 bits reduce la divergencia KL en un orden de magnitud respecto a 4 bits (0,001815 frente a 0,024397) y multiplica por dos el tamaño de pesos, mientras que la de 6 bits ofrece un tamaño intermedio (7,086 GB) con un 97,72 % de top-1 en WikiText-2. No se dispone de datos comparativos frente a modelos de otros autores o de otros formatos en la información proporcionada.

## Limitaciones y advertencias

- La información sobre idiomas, sesgos, riesgos de alucinación y capacidades específicas (tool calling, agentes, thinking) no está disponible en la información proporcionada; deben validarse en el modelo base Qwen/Qwen3-VL-8B-Instruct.
- El modelo es una cuantización de 8 bits: introduce una pérdida numérica respecto a BF16 (KL 0,001815 en WikiText-2, acuerdo top-1 del 98,00 %); en tareas sensibles a precisión se recomienda comparar con el modelo original.
- El formato MLX es específico de Apple Silicon; no es directamente ejecutable en GPUs NVIDIA ni en entornos CUDA sin conversión previa.
- La matriz de hardware indica contexto 8K con 16 GB de memoria unificada; para explotar los 32K se necesitan al menos 24 GB.
- No se publican resultados de benchmarks estándar de capacidad (MMLU, HumanEval, GSM8K); las métricas disponibles son de fidelidad de cuantización, no de rendimiento absoluto.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia del modelo base Qwen3-VL-8B-Instruct.
- El recuento de parámetros de 8B proviene del nombre del modelo base; la información no verifica el número exacto de parámetros ni la VRAM necesaria.
- El repositorio tiene pocas descargas (321) y ninguna valoración (0 likes) en el momento de la consulta; conviene evaluar la reproducibilidad antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Versión MLX 6-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-6bit
- Versión MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3-VL-8B-Instruct-MLX-4bit
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-vl-8b-instruct-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documento de benchmarks completo: BENCHMARKS.md (en el repositorio de Hugging Face)

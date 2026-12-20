# OSMIA/OSM-IA-Qwen3-8b-192k-Context-6X-Josiefied-Uncensored-MLX-AWQ-4bit

## Resumen
OSM-IA-Qwen3-8b-192k-Context-6X-Josiefied-Uncensored-MLX-AWQ-4bit es una cuantización de 4 bits en formato AWQ, empaquetada para la librería MLX, de un fine-tuning de Qwen3-8B denominado "192k-Context-6X-Josiefied-Uncensored" y publicado por DavidAU. El autor de este repositorio, OSMIA, indica que se trata de un re-upload del repositorio de Goraint. El objetivo declarado es ofrecer inferencia eficiente en Apple Silicon (macOS) manteniendo una ventana de contexto nominal de 192.000 tokens.

La relevancia practica es acotada: el modelo hereda la base Qwen3-8B (licencia Apache 2.0) pero incorpora un ajuste "uncensored" y una extension de contexto nominal de 6x respecto al contexto estandar de Qwen3-8B (32.768 tokens nativos, ampliable a 131.072 con YaRN). El repositorio ocupa 4,7 GB y registra 12 descargas y 0 likes en el momento de la consulta.

No hay model card tecnica detallada del proceso de entrenamiento, ni datos de evaluacion, ni confirmacion independiente de que la ventana de 192k funcione con calidad util. La ficha refleja exclusivamente lo publicado por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B); no se detalla configuracion interna en la model card |
| Parametros totales | No disponible de forma verificada. El recuento de parametros del repo no esta verificado y no debe inferirse del tamano de los pesos |
| Parametros activos | No aplica (no se declara arquitectura MoE) |
| Longitud de contexto | 192.000 tokens (nominal, segun el autor) |
| Tipos de cuantizacion | AWQ 4 bits (Q4) empaquetado para MLX; el autor menciona tambien una variante GGUF Q4_K_S en sus metricas |
| Idiomas soportados | No disponibles (campo vacio en el repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX / safetensors; el autor referencia ademas GGUF Q4_K_S |

## Arquitectura y entrenamiento
El modelo es una cuantizacion AWQ de 4 bits de un fine-tuning de Qwen3-8B. Qwen3-8B es un transformer decoder-only de la familia Qwen3, con modo de razonamiento opcional mediante etiquetas think y soporte de tool calling en su plantilla de chat. La cuantizacion AWQ (Activation-aware Weight Quantization) reduce los pesos a 4 bits preservando los canales mas sensibles a la activacion, lo que permite ejecutar el modelo en memoria reducida con perdida de calidad moderada.

El fine-tuning de origen, DavidAU/Qwen3-8B-192k-Context-6X-Josiefied-Uncensored, no documenta en este repositorio el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF, DPO o alguna tecnica de extension de contexto (por ejemplo, RoPE scaling o YaRN). La etiqueta "192k-Context-6X" sugiere una extension de 6x sobre el contexto nativo, pero no hay evidencia publicada en la informacion disponible sobre la metodologia ni sobre la degradacion de calidad a longitudes cercanas a 192k. Tampoco se documenta el procedimiento de cuantizacion AWQ (calibracion, grupo de cuantizacion, etc.).

## Capacidades
- Generacion de texto conversacional multi-turno, heredada de Qwen3-8B.
- Razonamiento con modo think opcional (la plantilla de chat incluye manejo de etiquetas think y de `enable_thinking`).
- Soporte de tool calling / function calling mediante etiquetas XML `<tool_call>` y `<tools>`, segun la plantilla Jinja publicada por el autor.
- Soporte de conversaciones con multiples llamadas a herramientas encadenadas (la plantilla gestiona `multi_step_tool`).
- Capacidad multilingue: no documentada en este repositorio; Qwen3-8B base soporta varios idiomas, pero no se especifica el alcance tras el fine-tuning.
- Ajuste "uncensored": el autor etiqueta el modelo como `not-for-all-audiences`, lo que implica una reduccion deliberada de rechazos, no una capacidad tecnica adicional.
- No se declaran capacidades de vision, audio ni agentes autonomos mas alla del tool calling.

## Casos de uso
- Asistente conversacional local en macOS: el modelo esta empaquetado para MLX y puede ejecutarse en Apple Silicon con la libreria MLX o mediante LM Studio aplicando la plantilla Jinja proporcionada, lo que permite un asistente privado sin conexion a la nube.
- Procesamiento de documentos largos en local: la ventana nominal de 192.000 tokens permitiria, en teoria, resumir o consultar contratos, informes o libros completos en un solo prompt; conviene validar la calidad efectiva a esas longitudes antes de usarlo en produccion.
- Generacion de codigo asistida con tool calling: la plantilla soporta `<tool_call>` y multiples llamadas encadenadas, lo que permite integrar el modelo en flujos donde debe invocar funciones (ejecutar tests, consultar APIs) desde un entorno local.
- Prototipado de agentes multi-paso en estaciones de trabajo Apple: el soporte de `multi_step_tool` en la plantilla facilita construir bucles de razonamiento con herramientas sin infraestructura GPU dedicada.
- Experimentacion con modelos "uncensored" para investigacion sobre seguridad y alineamiento: el ajuste reduce rechazos, lo que puede ser util para estudiar comportamientos en dominios sensibles, siempre con las cautelas legales y eticas correspondientes.
- Despliegue en edge devices con memoria limitada: los ~4,38 GB de pesos en 4 bits permiten cargar el modelo en equipos con 8-16 GB de memoria unificada, algo inviable con la version en 16 bits.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas de velocidad frente a GGUF Q4_K_S, por lo que el modelo sirve como referencia para medir el rendimiento de AWQ-MLX frente a GGUF en el mismo hardware.

## Benchmarks y rendimiento
El autor publica unicamente metricas de tamano y velocidad, no resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.):

| Metrica | Valor |
|---|---|
| Tamano del modelo | ~4,38 GB (4 bits) |
| Velocidad de inferencia (MLX) | 30,58 tokens/s en M1 Max |
| Velocidad de inferencia (MLX) | 112,80 tokens/s en M3 Ultra |
| Velocidad de inferencia (GGUF Q4_K_S) | 8,14 tokens/s en M1 Max |
| Contexto soportado | 192.000 tokens |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria estimada: ~4,38 GB de pesos en 4 bits, mas overhead de KV cache. Con 192.000 tokens de contexto, la KV cache puede crecer de forma significativa; no se proporciona una estimacion concreta.
- GPU recomendadas: Apple Silicon (M1 Max, M3 Ultra segun las metricas del autor). El formato MLX esta orientado a chips Apple; no se documenta soporte en GPU NVIDIA.
- Cabe en GPU consumer: si, en equipos Apple con memoria unificada de 8 GB o superior (estimacion basada en el tamano de pesos; no confirmada por el autor). En GPU NVIDIA consumer requeriria conversion a otro formato, no documentada aqui.
- Opciones de despliegue: MLX (libreria declarada), LM Studio (con la plantilla Jinja modificada que indica el autor), y GGUF Q4_K_S segun las metricas comparativas publicadas.
- Latencia y throughput: 30,58 tokens/s en M1 Max y 112,80 tokens/s en M3 Ultra con MLX; 8,14 tokens/s en M1 Max con GGUF Q4_K_S.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OSM-IA-Qwen3-8b-192k-6X-Uncensored-MLX-AWQ-4bit | No verificado (base Qwen3-8B) | 192.000 (nominal) | Apache 2.0 | MLX / safetensors | Fine-tuning uncensored, cuantizado AWQ 4 bits |
| Qwen/Qwen3-8B | ~8.000 millones | 32.768 nativos (131.072 con YaRN) | Apache 2.0 | safetensors | Modelo base oficial, con benchmarks publicados |
| DavidAU/Qwen3-8B-192k-Context-6X-Josiefied-Uncensored | No disponible | 192.000 (nominal) | No disponible | safetensors | Fine-tuning de origen, sin cuantizar |
| Goraint/Qwen3-8b-192k-Context-6X-Josiefied-Uncensored-MLX-AWQ-4bit | No disponible | 192.000 (nominal) | No disponible | MLX | Repositorio original del que este es re-upload |

## Limitaciones y advertencias
- El modelo esta etiquetado como `not-for-all-audiences` y "uncensored": reduce deliberadamente los rechazos, lo que incrementa el riesgo de generar contenido danino, ilegal o sesgado. No es apto para aplicaciones orientadas al publico sin filtros adicionales.
- Riesgo de alucinacion: no hay evaluaciones publicadas de fidelidad; los fine-tunings "uncensored" suelen degradar la calibracion.
- La ventana de 192.000 tokens es nominal y no esta verificada; la calidad a longitudes extremas puede degradarse de forma sustancial respecto al contexto nativo de Qwen3-8B.
- No se documentan los idiomas soportados tras el fine-tuning; el campo de idiomas del repositorio esta vacio.
- La licencia Apache 2.0 se hereda de Qwen3-8B, pero el fine-tuning de origen no documenta su licencia en este repositorio; conviene verificar los terminos del modelo base DavidAU antes de uso comercial.
- El repositorio tiene 12 descargas y 0 likes: no hay evidencia de uso comunitario ni de validacion independiente.
- Requiere modificar la plantilla de prompt en LM Studio para funcionar correctamente; sin ella, el tool calling y el modo think pueden fallar.
- El formato MLX limita el despliegue a ecosistema Apple; para GPU NVIDIA o servidores x86 habria que convertir los pesos.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar VRAM.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/OSMIA/OSM-IA-Qwen3-8b-192k-Context-6X-Josiefied-Uncensored-MLX-AWQ-4bit
- Repositorio original (re-upload): https://huggingface.co/Goraint/Qwen3-8b-192k-Context-6X-Josiefied-Uncensored-MLX-AWQ-4bit
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3-8B
- Fine-tuning de origen: https://huggingface.co/DavidAU/Qwen3-8B-192k-Context-6X-Josiefied-Uncensored
- Discord del autor: https://discord.gg/hKrYsatX9X
- Licencia Apache 2.0: https://github.com/huggingface/datasets/blob/main/ (referencia incompleta en la model card original)

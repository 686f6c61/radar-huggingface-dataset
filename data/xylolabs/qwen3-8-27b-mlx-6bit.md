# Xylolabs/Qwen3.8-27B-MLX-6bit

## Resumen

Xylolabs/Qwen3.8-27B-MLX-6bit es una conversion cuantizada a 6 bits del modelo Qwen/Qwen3.8-27B, empaquetada en formato MLX para su uso con `mlx-lm` en hardware Apple Silicon. La conversion la realiza el usuario Xylolabs y mantiene la licencia Apache 2.0 del modelo base. El repositorio ocupa 21,9 GB e incluye pesos en safetensors con cuantizacion de 6 bits.

El modelo base Qwen3.8-27B es un modelo denso de 27.000 millones de parametros con arquitectura hibrida que combina capas Gated DeltaNet (atencion lineal) y Gated Attention, con una ventana de contexto nativa de 262.144 tokens extensible hasta 1.000.000. Es un modelo nativo de vision-lenguaje que entiende imagenes y videos, con control flexible del modo de razonamiento mediante etiquetas think y parametros como `reasoning_effort` y `preserve_thinking`.

Esta variante MLX omite el vision tower y la capa MTP del modelo original, por lo que es exclusivamente de texto. Su interes practico reside en ofrecer una version de 6 bits con una fidelidad alta respecto al BF16 original (97,3 % de coincidencia top-1 en WikiText-2 y 97,8 % en chat, segun las mediciones del autor) en un tamano de 21,856 GB, apto para equipos Apple Silicon con memoria unificada suficiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 16 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)); 64 capas |
| Parametros totales | 27B (modelo base); 21,856 GB de pesos en 6 bits |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 262.144 nativos, extensible hasta 1.000.000 |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien 8, 4 y 3 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, libreria `mlx-lm`) |

Otros datos del modelo base relevantes: dimension oculta 5120, embedding de tokens 248.320 (con padding), dimension intermedia de la FFN 17.408, 48 cabezas de atencion lineal para V y 16 para QK (dimension 128), 24 cabezas de atencion para Q y 4 para KV en Gated Attention (dimension 256, RoPE de 64).

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer causal denso con un diseno hibrido poco habitual: el layout de capas alterna bloques de Gated DeltaNet (atencion lineal, mas eficiente en contexto largo) con bloques de Gated Attention clasica, en una proporcion de 3 a 1 dentro de cada grupo de 4 capas, repetida 16 veces. Este diseno busca combinar la eficiencia de la atencion lineal con la capacidad expresiva de la atencion completa. El modelo base se entrena con pre-entrenamiento y post-entrenamiento, e incluye una capa MTP (Multi-Token Prediction) entrenada en varios pasos, que esta variante MLX omite junto con el vision tower.

Xylolabs convierte los pesos originales a MLX y los cuantiza a 6 bits usando OBS (Optimal Brain Surgeon) con reconstruccion por bloques, segun indica la model card. No se detallan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas concretas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento en modo think, activado por defecto y desactivable por peticion mediante `enable_thinking: false` en la configuracion de plantilla de chat.
- Control de profundidad de razonamiento mediante `reasoning_effort` y retencion de contexto de razonamiento historico con `preserve_thinking`.
- Codigo, trabajo profesional, investigacion y tareas agenticas de horizonte largo, segun las mejoras declaradas para la familia Qwen3.8.
- Planificacion autonoma y gestion de retroalimentacion del entorno para ejecucion de tareas de extremo a extremo.
- Compatibilidad con arneses y herramientas de desarrollo populares.
- En esta variante MLX: solo texto; no incluye vision ni video (el vision tower se omite en la conversion).
- Soporte de tool calling / function calling: no se detalla en la informacion disponible para esta variante.

## Casos de uso

- Asistente de programacion local en Mac: con 21,856 GB de pesos en 6 bits, puede ejecutarse en Apple Silicon con memoria unificada de 32 GB o mas mediante `mlx-lm`, ofreciendo generacion de codigo y razonamiento sin depender de la nube.
- Analisis de documentos largos: la ventana nativa de 262.144 tokens permite procesar informes, contratos o bases de codigo extensas en una sola pasada, con la atencion lineal de Gated DeltaNet reduciendo el coste frente a atencion completa.
- Agentes multi-paso en local: el modelo base enfatiza planificacion autonoma y gestion de feedback del entorno, adecuado para pipelines agenticos que requieran privacidad de datos al no salir del equipo.
- Chat conversacional con razonamiento controlable: se puede desactivar el modo think para respuestas directas de baja latencia o mantenerlo con `reasoning_effort` ajustado para tareas complejas.
- Prototipado e investigacion en MLX: util para desarrolladores que quieran evaluar Qwen3.8-27B en el ecosistema MLX sin necesidad de GPU NVIDIA, comparando fidelidad frente a BF16 con los datos de KL y top-1 publicados.
- Generacion de codigo en entornos con restricciones de conectividad: al ser un modelo local con licencia Apache 2.0, puede integrarse en flujos de trabajo aislados sin coste de API.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad frente al modelo BF16 en NVIDIA H200 con `mlx-lm`, sobre WikiText-2, chat y texto reservado:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 28,580 GB | 0,000384 | 99,186 % | 0,001776 | 99,294 % | 0,000244 | 99,078 % | 7/7 |
| **MLX 6-bit** | 21,856 GB | 0,001938 | 97,304 % | 0,005080 | 97,804 % | 0,003460 | 97,755 % | 7/7 |
| MLX 4-bit | 15,133 GB | 0,024419 | 92,245 % | 0,033275 | 93,908 % | 0,044713 | 92,137 % | 7/7 |
| MLX 3-bit | 13,401 GB | 0,071032 | 88,755 % | 0,134871 | 88,892 % | 0,124342 | 88,147 % | 6/7 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) para esta variante; la model card del modelo base menciona una tabla de rendimiento de texto que aparece truncada en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 21,856 GB de pesos en 6 bits; con overhead de ejecucion y KV cache, se recomienda al menos 32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 en configuraciones Pro, Max o Ultra con 32 GB o mas). El autor midio la fidelidad en NVIDIA H200, aunque el formato MLX esta orientado a hardware Apple.
- Cabe en GPU consumer: si, en equipos Apple Silicon con memoria unificada suficiente; no esta pensado para GPU NVIDIA consumer en formato MLX.
- Opciones de despliegue: `mlx-lm` (version 0.32.2 o superior), con comandos `mlx_lm.generate` y `mlx_lm.chat`. El modelo base original es compatible con Hugging Face Transformers, vLLM, SGLang y TokenSpeed.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.8-27B-MLX-6bit | 27B (21,856 GB en 6 bits) | 262.144 (ext. 1M) | 6 bits | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.8-27B-MLX-8bit | 27B (28,580 GB) | 262.144 (ext. 1M) | 8 bits | Apache 2.0 | MLX safetensors |
| Xylolabs/Qwen3.8-27B-MLX-4bit | 27B (15,133 GB) | 262.144 (ext. 1M) | 4 bits | Apache 2.0 | MLX safetensors |
| Qwen/Qwen3.8-27B (base) | 27B | 262.144 (ext. 1M) | BF16 | Apache 2.0 | Transformers safetensors |

La variante de 6 bits ocupa un punto intermedio entre la de 8 bits (mayor fidelidad, 28,58 GB) y la de 4 bits (15,13 GB, con caida notable de top-1 hasta el 92,2 %). Frente al modelo base BF16, pierde el vision tower y la capa MTP, pero reduce el tamano en aproximadamente un 25 % respecto a los 28,58 GB de la version de 8 bits.

## Limitaciones y advertencias

- Esta variante es solo texto: no incluye el vision tower ni la capa MTP del modelo base, por lo que no puede procesar imagenes ni videos.
- La cuantizacion a 6 bits introduce una perdida medible de fidelidad frente a BF16 (top-1 del 97,3 % en WikiText-2 y del 97,8 % en chat), mayor que la de 8 bits pero mucho menor que la de 4 bits.
- Formato exclusivo MLX: no es directamente utilizable en vLLM, SGLang o llama.cpp; requiere `mlx-lm` y hardware Apple Silicon.
- No se dispone de informacion sobre idiomas soportados ni sobre sesgos conocidos en la informacion proporcionada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el modo think activado por defecto puede aumentar la latencia si no se desactiva.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo NOTICE del repositorio por las notas de conversion y cuantizacion.
- El recuento de parametros del repositorio figura como no verificado; el tamano de 21,9 GB corresponde al repo completo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.8-27B-MLX-3bit
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com/models/qwen3.8-27b

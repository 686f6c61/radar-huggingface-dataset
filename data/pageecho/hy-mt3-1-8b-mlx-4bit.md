# PageEcho/Hy-MT3-1.8B-MLX-4bit

## Resumen

Hy-MT3-1.8B-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo de traducción multilingüe tencent/Hy-MT3-1.8B, desarrollado originalmente por Tencent. La conversión la firma PageEcho, el equipo detrás de una aplicación de lectura para iOS, con el objetivo de ejecutar traducción neuronal directamente en el dispositivo (iPhone y Mac con Apple Silicon) sin depender de la nube. El modelo cubre 102 idiomas y emplea la arquitectura `hunyuan_v1_dense` con 1.791.080.448 parámetros totales.

El problema que resuelve es la traducción multilingüe de alta calidad en entornos con recursos muy limitados: el repositorio pesa 1,0 GB y el modelo consume aproximadamente 1,4 GB de memoria en un iPhone 15 Pro, lo que lo hace viable dentro de las restricciones de memoria de un móvil. Frente a alternativas como los servicios de traducción del sistema o modelos mayores, ofrece cobertura de idiomas muy amplia (incluyendo lenguas de bajos recursos como cebuano, waray, yidis o gaélico escocés) manteniendo un rendimiento de decodificación de unas decenas de tokens por segundo.

Es relevante ahora porque demuestra que un modelo de traducción de 1,8B puede cuantizarse agresivamente a 4 bits, portarse a MLX y ejecutarse de forma interactiva en hardware de consumo, un patrón cada vez más común para aplicaciones de privacidad por diseño donde el texto del usuario nunca sale del dispositivo. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `hunyuan_v1_dense` (transformer denso) |
| Parametros totales | 1.791.080.448 (~1,8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 8.192 tokens (prompt + respuesta) |
| Tipos de cuantizacion | 4-bit affine, group size 64 (via `mlx_lm convert -q --q-bits 4`, mlx-lm 0.32.2) |
| Idiomas soportados | 102 idiomas (zh, en, es, fr, de, ja, ko, ar, hi, ru, pt, it, entre otros, incluyendo lenguas de bajos recursos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), `model.safetensors` de 1.007.776.125 bytes |

## Arquitectura y entrenamiento

La arquitectura es `hunyuan_v1_dense`, un transformer denso de la familia Hunyuan de Tencent, con un vocabulario de 120.818 tokens. El modelo base tencent/Hy-MT3-1.8B está especializado en traducción multilingüe y fue entrenado por Tencent; esta versión es únicamente una cuantización a 4 bits de esos pesos, sin cambios en la arquitectura ni en el entrenamiento. No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada.

La innovación técnica de esta versión reside en el proceso de conversión y portabilidad: cuantización affine de 4 bits con group size 64 mediante mlx-lm 0.32.2, y un ajuste del `tokenizer.json` en el tercer patrón `Split` del pre-tokenizador, donde los caracteres de retorno de carro y salto de línea se escriben como secuencias de escape `\r` y `\n` para que swift-transformers 1.1.9 tokenice correctamente `":\n\n"` como un solo token. Los ficheros `chat_template.jinja`, `generation_config.json` y `tokenizer_config.json` se mantienen sin cambios respecto al original. El modelo requiere plantillas de prompt específicas (idioma destino como nombre completo en inglés, p. ej. `Korean`, `Traditional Chinese`) y ajustes de muestreo concretos (temperatura 0,7, top_p 0,6, top_k 20, repetition_penalty 1,05), sin system prompt por defecto.

## Capacidades

- Traducción multilingüe entre 102 idiomas, incluyendo pares con lenguas de bajos recursos.
- Traducción bidireccional (p. ej. EN→KO y KO→EN) con calidad consistente en textos literarios, diálogo, técnicos, modismos y ensayo.
- Generación de texto condicionada por instrucciones de traducción en lenguaje natural.
- Manejo de contexto de hasta 8.192 tokens (prompt más respuesta), suficiente para párrafos largos o capítulos cortos.
- Ejecución en dispositivo (on-device) mediante MLX en Apple Silicon y en iOS a través de mlx-swift.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Traducción de libros y artículos dentro de una app de lectura: el modelo procesa párrafo a párrafo y devuelve la traducción sin explicaciones adicionales, integrándose en el flujo de lectura de PageEcho con un consumo de ~1,4 GB de memoria en iPhone 15 Pro.
- Traducción privada en el dispositivo: al ejecutarse localmente, el texto del usuario no se envía a servidores externos, lo que resulta adecuado para documentos confidenciales, diarios o correspondencia personal.
- Traducción de documentos técnicos y de ingeniería: el conjunto de prueba incluye pasajes técnicos EN→KO, y el modelo mantiene terminología especializada cuando se le indica el idioma destino de forma explícita.
- Localización de contenidos literarios: los conjuntos de evaluación con *A Scandal in Bohemia* y *운수 좋은 날* muestran su uso para traducir ficción y prosa manteniendo el registro.
- Traducción de diálogo y modismos: el conjunto "Short" incluye pasajes de diálogo y expresiones idiomáticas, lo que lo hace apto para subtítulos o mensajería.
- Traducción multilingüe de bajo recurso: con 102 idiomas cubiertos, sirve para lenguas que los servicios comerciales suelen ignorar (cebuano, waray, yidis, gaélico escocés, etc.).
- Traducción por lotes en Mac con Apple Silicon: a ~107 tokens/s en un Apple M5, permite procesar capítulos completos de forma local en un portátil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, BLEU, COMET) en la información disponible. La model card incluye únicamente mediciones de velocidad y memoria en dispositivo, ejecuciones únicas sobre un iPhone 15 Pro (A17 Pro, 8 GB, iOS 27.2.1) y un Apple M5, del 24 y 25 de noviembre de 2026:

| Metrica | Hy-MT3 4-bit (este repo) | Hy-MT3 8-bit | Gemma 4 E2B (LiteRT-LM) | Apple Translation |
|---|---|---|---|---|
| Descarga | 1,0 GB | 1,8 GB | 2,6 GB | paquete de idioma del sistema |
| Carga | 1,9 s | 0,8 s | 7,5 s | 0,8 s |
| Memoria pico (iPhone 15 Pro) | ~1,4 GB | no disponible | no disponible | no disponible |
| Memoria pico (Apple M5) | ~1,3–1,7 GB | no disponible | no disponible | no disponible |
| Velocidad (iPhone 15 Pro) | ~36 tok/s | no disponible | no disponible | no disponible |
| Velocidad (Apple M5) | ~107 tok/s | no disponible | no disponible | no disponible |

El autor advierte que estas cifras muestran el orden de magnitud para un lector en dispositivo, no un benchmark. En la prueba de párrafos largos, con cuatro párrafos (3.764 caracteres) en una sola petición, el modelo devolvió tres y omitió parte del tercero tanto en 4 bits como en iPhone y Mac; las peticiones párrafo a párrafo no perdieron contenido.

## Requisitos de hardware

- VRAM/memoria: ~1,4 GB de huella en iPhone 15 Pro; ~1,3–1,7 GB en Apple M5. El repositorio ocupa 1,0 GB en disco.
- GPU recomendadas: Apple Silicon (M1 en adelante) mediante MLX; iPhone con A17 Pro o superior para el rendimiento medido (~36 tok/s).
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para GPUs NVIDIA (formato MLX, no GGUF ni safetensors estándar de PyTorch).
- Opciones de despliegue: mlx-lm en Python (`load` + `generate` con `make_sampler` y `make_logits_processors`), mlx-swift 0.30.6 en iOS con port propio de la arquitectura, y mlx-swift-lm 3.33.0 (incluye `Hunyuan.swift`) que carga el repositorio directamente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~36 tok/s en iPhone 15 Pro (A17 Pro) y ~107 tok/s en Apple M5; carga de 1,9 s en iPhone 15 Pro.
- Aviso técnico: en mlx-swift 0.30.6, un matmul cuantizado cuya anchura de salida no es múltiplo de 32 (este vocabulario tiene 120.818 tokens) devuelve valores erróneos cuando la entrada tiene más de 9 filas no múltiplas de 32 (desviaciones de hasta 20 nats en log-probabilidades con prompts de 12, 16, 24 y 40 tokens). Se recomienda aplicar la cabeza de salida solo a la última posición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| Hy-MT3-1.8B-MLX-4bit (este) | 1,8B | 8.192 | 102 | Apache 2.0 | MLX 4-bit, on-device |
| Hy-MT3-1.8B (original) | 1,8B | 8.192 | 102 | Apache 2.0 | safetensors completo, servidor/GPU |
| Gemma 4 E2B (LiteRT-LM) | no disponible | no disponible | no disponible | no disponible | LiteRT-LM en GPU, lotes JSON de 12 párrafos |
| Apple Translation | no disponible | no disponible | paquete de idioma del sistema | propietaria | framework del sistema, lotes de 32 párrafos |

La comparativa se limita a las alternativas mencionadas en la model card; no se dispone de datos de benchmarks de calidad de traducción (BLEU, COMET) para ninguno de ellos, por lo que la comparación se reduce a tamaño de descarga, tiempo de carga y disponibilidad. Gemma 4 E2B requiere 2,6 GB y 7,5 s de carga frente a 1,0 GB y 1,9 s de este modelo en iPhone 15 Pro.

## Limitaciones y advertencias

- El modelo omite contenido en peticiones largas: con cuatro párrafos (3.764 caracteres) en una sola petición devolvió tres y saltó parte del tercero. Se recomienda enviar un párrafo por petición.
- Riesgo de respuestas desbocadas: si una respuesta alcanza el límite de tokens sin token de fin de secuencia o vuelve vacía, conviene reintentar una vez con decodificación greedy (temperatura 0).
- Problemas de tokenización con swift-transformers 1.1.9: un retorno de carro provoca un fallo del tokenizador y un byte-order mark (U+FEFF) se descarta; hay que eliminar ambos del texto de entrada.
- Bug de mlx-swift 0.30.6 en matmul cuantizado con anchura de salida no múltipla de 32, que afecta a prompts con más de 9 filas no múltiplas de 32; requiere aplicar la cabeza de salida solo a la última posición o usar mlx-swift-lm 3.33.0.
- No se dispone de información sobre sesgos conocidos, tasas de alucinación ni evaluación de calidad por idioma en la información proporcionada.
- El contexto máximo es de 8.192 tokens (prompt más respuesta), insuficiente para documentos completos en una sola petición.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad de traducción en producción; las mediciones son ejecuciones únicas en un dispositivo y no constituyen un benchmark.
- El formato MLX restringe el despliegue a Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en servidores x86 convencionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PageEcho/Hy-MT3-1.8B-MLX-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- MLX (repositorio): https://github.com/ml-explore/mlx
- swift-transformers: https://github.com/huggingface/swift-transformers
- Aplicación PageEcho: https://page-echo.com
- PageEcho en App Store: https://apps.apple.com/app/id6755965837
- Paper de referencia (arXiv): 2611.27673

# TiGa-RCE/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ4e

## Resumen

LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ4e es una cuantizacion mixta de precision realizada por el usuario TiGa-RCE sobre un modelo de la familia LFM2.5 de Liquid AI, en su variante Instruct con modo de razonamiento (thinking). El checkpoint original de 1.170 millones de parametros se ha recomprimido con la herramienta oQ (oMLX v0.8.6rc1) para su uso en el framework MLX de Apple, que permite ejecutar modelos de forma nativa sobre los chips de silicio de Apple (M1/M2/M3/M4) aprovechando la memoria unificada.

El resultado es un artefacto de 0,7 GB con un promedio efectivo de 4,801 bits por peso, lo que lo hace muy ligero para inferencia local en equipos de sobremesa y portatiles de Apple. La distribucion de bits es no uniforme: el 74,9 % de los pesos se almacena a 4 bits, un 20,6 % a 5 bits, un 4,3 % a 6 bits y un 0,18 % a 8 bits, reservando mayor precision para las capas mas sensibles al error de cuantizacion.

Es relevante ahora porque demuestra el ecosistema de cuantizacion mixta que esta surgiendo alrededor de MLX: un modelo pequeno con capacidad de razonamiento, empaquetado en menos de 1 GB, ejecutable en un Mac sin GPU dedicada. No obstante, se trata de un artefacto derivado de un modelo base sobre el que no se proporcionan datos de entrenamiento, evaluacion ni procedencia verificable en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (familia LFM2.5 de Liquid AI; el autor no especifica el detalle arquitectonico) |
| Parametros totales | 1.170.340.608 (1,170 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta affine group 64: 4, 5, 6 y 8 bits; media efectiva 4,801 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (cuantizacion MLX, libreria mlx) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base LFM2.5-1.2B-Instruct-Thinking. Por el nombre y la familia (LFM2.5 de Liquid AI) se infiere que se trata de un transformer de aproximadamente 1,2 mil millones de parametros, en su variante Instruct con capacidad de razonamiento extendido (thinking). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF, DPO o RL para el razonamiento.

Lo que si esta documentado es el proceso de cuantizacion: se ha aplicado oQ (oMLX v0.8.6rc1), una tecnica de cuantizacion mixta de precision que asigna distintos anchos de bit por tensor segun su sensibilidad. El reparto concreto es 0,877 B de pesos a 4 bits, 0,241 B a 5 bits, 0,050 B a 6 bits y 0,002 B a 8 bits, con un residuo minimo en BF16. El checkpoint ocupa 0,654 GiB en almacenamiento y 0,702 GB en el repo, lo que supone una compresion notable respecto a un BF16 equivalente (que rondaria los 2,3 GB solo en pesos).

## Capacidades

- Generacion de texto en espanol e ingles (y presumiblemente otros idiomas, aunque no se especifican).
- Modo de razonamiento (thinking) heredado del modelo base, con etiquetas think para separar el razonamiento de la respuesta final.
- Razonamiento multi-paso y resolucion de problemas, segun la denominacion "High-Reasoning" del checkpoint.
- Instrucciones conversacionales (variante Instruct).
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes en la informacion disponible.
- Ejecucion nativa en Apple Silicon mediante MLX.

## Casos de uso

- Prototipado local en Mac: gracias a sus 0,7 GB y al soporte nativo de MLX, permite iterar sobre prompts y flujos de razonamiento en un MacBook sin GPU dedicada ni conexion a la nube.
- Asistente personal offline: un modelo de 1,2 B con modo thinking puede gestionar tareas de redaccion, resumen y Q&A en local, con privacidad total de los datos.
- Evaluacion de tecnicas de cuantizacion: util para investigadores que quieran comparar la calidad de la cuantizacion mixta oQ frente a cuantizaciones uniformes de 4 bits en un modelo pequeno con capacidad de razonamiento.
- Educacion y experimentacion: sirve como modelo de referencia para ensenar como funciona el razonamiento en cadena y las etiquetas think en un tamano manejable.
- Generacion de codigo ligera: para autocompletado o explicacion de fragmentos en entornos con recursos limitados, siempre que se valide la calidad (no hay benchmarks publicados).
- Base para fine-tuning: al ser un checkpoint pequeno y cuantizado, puede servir como punto de partida para adaptaciones de bajo rango (LoRA) en tareas especificas, aunque la cuantizacion complica el entrenamiento directo.
- Despliegue en edge computing: en dispositivos Apple con memoria unificada, el modelo cabe holgadamente y permite inferencia de baja latencia sin servidor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0,7 GB para los pesos en el formato cuantizado, mas overhead de activaciones y cache KV (dependiente de la longitud de contexto, no especificada). En la practica, entre 1 y 2 GB de memoria unificada para contextos moderados.
- GPU recomendadas: cualquier chip Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con al menos 8 GB de memoria unificada. No esta pensado para GPUs NVIDIA/AMD, ya que usa el framework MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; tambien podria ejecutarse en GPU consumer via conversion a otro formato (GGUF), pero el artefacto publicado es especifico de MLX.
- Opciones de despliegue: MLX (libreria mlx y mlx-lm), oMLX para la gestion de cuantizaciones. No se proporcionan instrucciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ4e (este) | 1,17 B | no disponible | Mixta 4-8 bits (4,801 bits/peso) | no disponible | safetensors MLX |
| LFM2.5-1.2B-Instruct (base, sin cuantizar) | 1,17 B | no disponible | BF16 | no disponible | safetensors |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens | BF16 / GPTQ / AWQ | Apache 2.0 | safetensors, GGUF |
| Llama-3.2-1B-Instruct | 1,24 B | 128.000 tokens | BF16 / GGUF | Llama 3.2 Community License | safetensors, GGUF |

La comparativa es orientativa: no se dispone de datos de rendimiento del modelo base ni de esta cuantizacion, por lo que la eleccion frente a alternativas como Qwen2.5-1.5B o Llama-3.2-1B debe basarse en pruebas propias. La ventaja principal de este checkpoint es su tamano reducido y su integracion nativa con MLX; la desventaja, la ausencia de licencia y evaluacion publicadas.

## Limitaciones y advertencias

- Licencia no especificada: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor o consultar la licencia del modelo base LFM2.5 de Liquid AI antes de usarlo en produccion.
- Artefacto derivado de un tercero: TiGa-RCE no es el autor original del modelo, sino quien ha realizado la cuantizacion; la trazabilidad y el soporte son limitados.
- Sin benchmarks: no hay datos que permitan estimar la perdida de calidad respecto al modelo en BF16.
- Riesgo de alucinacion: inherente a los modelos de 1,2 B, especialmente en tareas de razonamiento complejo o conocimiento factual.
- Contexto desconocido: se desconoce la ventana de contexto maxima, lo que limita el diseno de aplicaciones que dependan de conversaciones largas.
- Idiomas no documentados: no se garantiza un rendimiento adecuado en espanol; el modelo podria estar optimizado para ingles.
- Cuantizacion mixta: aunque preserva mejor la calidad que una cuantizacion uniforme de 4 bits, sigue siendo una compresion con perdida; las capas a 4 bits pueden degradar tareas sensibles.
- Dependencia de MLX: no es portable directamente a otros runtimes sin conversion; el ecosistema MLX esta limitado a hardware Apple.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/TiGa-RCE/LFM2.5-1.2B-Instruct-Thinking-Claude-High-Reasoning-mlx-oQ4e
- Repositorio de oQ / oMLX (herramienta de cuantizacion): https://github.com/jundot/omlx
- Modelo base LFM2.5 de Liquid AI: no disponible en la informacion proporcionada.

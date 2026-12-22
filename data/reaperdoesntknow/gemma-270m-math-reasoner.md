# reaperdoesntknow/gemma-270m-math-reasoner

## Resumen

`reaperdoesntknow/gemma-270m-math-reasoner` es un ajuste fino experimental de `google/gemma-3-270m`, un modelo de lenguaje de 268 millones de parametros, especializado en generar razonamiento matematico paso a paso. Lo publica el usuario `reaperdoesntknow` (Convergent Intelligence LLC) bajo licencia Apache 2.0 y esta pensado como artefacto de investigacion, no como modelo de produccion.

El modelo hereda la arquitectura `gemma3_text` del base y se distribuye en formato safetensors para la libreria `transformers`, con 1,1 GB de tamano de repositorio. Su interes actual es acotado pero claro: sirve para estudiar hasta que punto el entrenamiento en formato de razonamiento (cadenas de pasos y respuesta final) transfiere a escalas muy pequenas, y como linea base frente a destilaciones de mayor tamano.

El propio autor advierte de que, con 270M de parametros, el modelo aprende la *forma* del razonamiento pero a menudo no sostiene la aritmetica en problemas de varios pasos. Esta anunciada una variante de 1B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`gemma3_text`), segun el campo `architectures` del modelo base |
| Parametros totales | 268.098.176 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo publica safetensors; no se listan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint `google/gemma-3-270m`, que emplea la arquitectura `gemma3_text` (transformer decoder-only con atencion causal). No se introduce ninguna modificacion arquitectonica: el cambio respecto al base es exclusivamente de ajuste de pesos sobre datos orientados a razonamiento matematico.

La model card no documenta el proceso de entrenamiento: los campos de dataset, metodo (SFT o destilacion), epocas, tasa de aprendizaje y hardware aparecen como marcadores sin rellenar. Tampoco se especifica si hubo RLHF, DPO u otra fase de alineamiento. La unica informacion disponible es que el autor lo describe como "una prueba rapida de capacidad" publicada como checkpoint y que una variante de 1B esta planificada.

## Capacidades

- Generacion de texto conversacional mediante plantilla de chat (`apply_chat_template`), con rol de usuario y prompt de generacion.
- Razonamiento matematico en formato de pasos: produce cadenas de razonamiento explicitas que culminan en una respuesta final.
- Resolucion de problemas aritmeticos sencillos y problemas de palabras de uno o pocos pasos, con fiabilidad limitada.
- Capacidad de seguir instrucciones basicas de formato derivada del base Gemma 3.
- Soporte de tool calling / function calling: no disponible segun la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso fiable: no disponible; el autor advierte explicitamente de fallos a mitad de cadena.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el checkpoint es solo de texto.

## Casos de uso

- Investigacion sobre transferencia de formato de razonamiento a escala minima: el modelo permite medir cuanto del comportamiento "paso a paso" se adquiere con 270M de parametros y cuanto depende de la capacidad de calculo aritmetico, comparando con destilaciones de mayor tamano.
- Linea base en experimentos de destilacion: sirve como referencia de baja capacidad frente a la variante de 1B anunciada y frente a otros modelos matematicos pequenos, para cuantificar la ganancia por parametro.
- Experimentos en dispositivo (edge / on-device): con 268M de parametros y pesos safetensors de ~1,1 GB en el repo, es candidato a ejecucion en portatiles, moviles o placas con poca memoria, siempre que se cuantice fuera del repo.
- Generacion de datos sinteticos de formato: puede usarse para producir borradores de cadenas de razonamiento que luego se filtran y verifican con un modelo mayor, aprovechando su bajo coste de inferencia.
- Educacion y demostraciones: util como ejemplo didactico de como un modelo pequeno escribe pasos matematicos y donde falla, en talleres o material de formacion sobre evaluacion de modelos.
- Pruebas de tuberias de `transformers` y TGI: al estar marcado como `endpoints_compatible` y `text-generation-inference`, sirve para validar despliegues y plantillas de chat en entornos de prueba con requisitos minimos de recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Not yet formally evaluated" y deja pendiente una ejecucion sobre un subconjunto de GSM8K. No se deben asumir cifras de MMLU, GSM8K ni HumanEval para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,1 GB solo de pesos, mas activaciones y cache KV; en la practica, alrededor de 2 GB.
- VRAM estimada en bf16/fp16: aproximadamente 0,55 GB de pesos; en torno a 1-1,5 GB con overhead.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 0,3 GB de pesos; menos de 1 GB en total.
- VRAM estimada en cuantizacion de 4 bits: aproximadamente 0,15-0,2 GB de pesos; cabe en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (GTX 1650, RTX 3050, RTX 4060, RTX 4090) es suficiente; tambien cabe en CPU. No requiere A100 ni H100.
- Opciones de despliegue: `transformers` (metodo documentado en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`). Para llama.cpp, Ollama o vLLM no hay artefactos publicados en el repo; requeririan conversion propia a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano, se espera inferencia muy rapida en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| reaperdoesntknow/gemma-270m-math-reasoner | 268M | no disponible | Razonamiento matematico (experimental) | Apache 2.0 | Hugging Face, safetensors |
| google/gemma-3-270m | 270M | no disponible en esta ficha | Modelo base generalista | Gemma Terms of Use (segun el modelo base) | Hugging Face |
| reaperdoesntknow/Gemma-3-270m-Opus-Distil | no disponible | no disponible | Destilacion del mismo autor sobre Gemma 3 270M | no disponible | Hugging Face |
| Variante 1B anunciada | ~1B (planificada) | no disponible | Razonamiento matematico | no disponible | No publicada |

La comparativa con modelos de la misma categoria (matematicos pequenos de terceros) no esta disponible en la informacion proporcionada; no se dispone de cifras de rendimiento de ninguno de los modelos listados para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Fiabilidad aritmetica baja: con 270M de parametros el modelo produce cadenas de razonamiento con apariencia correcta que se desvian a mitad de calculo, especialmente en problemas de palabras de varios pasos. El autor lo advierte de forma explicita.
- Artefacto experimental: no debe usarse en produccion ni como modelo matematico de referencia; la model card lo califica como "research artifact".
- Sin evaluacion formal: no hay resultados publicados de GSM8K ni de otros benchmarks, por lo que no existe evidencia cuantitativa de su calidad.
- Sesgos conocidos: no disponibles. Al derivar de Gemma 3, hereda los sesgos del modelo base, no documentados en esta ficha.
- Riesgo de alucinacion: alto en el dominio matematico, dado que el modelo puede presentar respuestas erroneas con formato convincente.
- Limitaciones de contexto e idioma: no disponibles; no se declaran idiomas soportados ni longitud de contexto.
- Restricciones de licencia: el checkpoint se publica como Apache 2.0, pero el modelo base `google/gemma-3-270m` esta sujeto a los terminos de Gemma; conviene revisar la compatibilidad antes de uso comercial.
- Documentacion incompleta: faltan datos de dataset, metodo de entrenamiento, hardware y evaluacion; la reproducibilidad del ajuste no esta garantizada.
- Sin variantes cuantizadas publicadas: para despliegue en edge habria que generar conversiones GGUF o cuantizaciones propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/gemma-270m-math-reasoner
- Modelo base: https://huggingface.co/google/gemma-3-270m
- Gemma-3-270m-Opus-Distil (mismo autor): https://huggingface.co/reaperdoesntknow/Gemma-3-270m-Opus-Distil
- Qwen3.5-0.8-Cyber-GGUF (mismo autor): https://huggingface.co/reaperdoesntknow/Qwen3.5-0.8-Cyber-GGUF
- Qwen3.5-2B-CyberSec-GGUF (mismo autor): https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Symiotic-14B (mismo autor): https://huggingface.co/reaperdoesntknow/Symiotic-14B

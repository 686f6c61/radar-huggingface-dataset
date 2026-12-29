# viperdevAI/Viperfish-Twilight-4B-GGUF

## Resumen
Viperfish Twilight 4B (GGUF) es un ajuste fino de Qwen/Qwen3.5-4B especializado en codigo Swift y SwiftUI, desarrollado por viperdevAI, pensado para ejecutarse en local y construir interfaces de una pantalla cada vez. El modelo hereda los 4.205.751.296 parametros del base y se distribuye en formato GGUF cuantizado (Q4_K_M, Q8_0 y BF16) con integracion directa en Ollama. La informacion disponible no detalla la arquitectura interna ni la longitud de contexto del modelo base.

Su relevancia practica radica en el ajuste sobre datos verificados: segun el autor, se entreno con 5.663 lecciones generadas en parte por "Qwen 4 35B" y validadas ejecutando la aplicacion y usandola, mediante QLoRA sobre un Mac mini. En una prueba propia de 40 pantallas, el modelo acierta 23 frente a 6 del Qwen3.5-4B sin entrenar y 34 del modelo profesor, con un rendimiento que decae de 12/14 en dificultad baja a 2/10 en dificultad alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivada de Qwen/Qwen3.5-4B; la model card no detalla la arquitectura interna) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0 y BF16 (GGUF); y versiones MLX en 4, 8 y 16 bits |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors/MLX en repositorios hermanos) |

Tamano del repositorio: 15,6 GB. Ficheros GGUF disponibles:

| Fichero | Tamano | Uso recomendado |
|---|---|---|
| Viperfish-Twilight-4B-Q4_K_M.gguf | 2,7 GB | Equipos con 8 GB de memoria |
| Viperfish-Twilight-4B-Q8_0.gguf | 4,5 GB | Recomendado |
| Viperfish-Twilight-4B-BF16.gguf | 8,4 GB | Experimentacion |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen3.5-4B, cuantizado a GGUF, y se ajusta con QLoRA en una sola maquina (Mac mini). El conjunto de entrenamiento consta de 5.663 lecciones de SwiftUI escritas en parte por el modelo denominado por el autor "Qwen 4 35B"; cada respuesta se valido ejecutando la aplicacion generada y usandola, de modo que las muestras de entrenamiento corresponden a codigo que compila y funciona. La model card no indica numero de tokens de entrenamiento, composicion del dataset ni si hubo tecnicas de RLHF o DPO.

La innovacion destacable es el metodo de curacion: la verificacion ejecutando y usando la aplicacion en lugar de filtrar solo por puntuacion de un juez. Segun el autor, el ajuste eleva la tasa de acierto de 40 pantallas de prueba de 6/40 (Qwen3.5-4B sin entrenar) a 23/40, desglosada en 12 de 14 pantallas faciles, 9 de 16 medias y 2 de 10 dificiles. El propio autor advierte que la prueba es pequena y que unos pocos aciertos mas o menos pueden ser azar.

## Capacidades
- Generacion de codigo Swift y SwiftUI orientada a una interfaz completa por peticion, con layouts, vistas y componentes basicos.
- Especializacion en目不 construccion de pantallas verificada mediante ejecucion, con la meta de que el resultado compile y funcione a la primera.
- Conversacion en ingles (tag "conversational"), con pipeline text-generation.
- Compatible con endpoints de Hugging Face (tag endpoints_compatible).
- Distribucion para ejecucion local via Ollama (comando `ollama run hf.co/viperdevAI/Viperfish-Twilight-4B-GGUF:Q8_0`) y versiones MLX para Apple Silicon.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso
- Prototipado rapido de pantallas SwiftUI: pedir una vista concreta (por ejemplo, una pantalla de ajustes o una lista con busqueda) y obtener codigo que el autor ha optimizado para que compile y funcione, reduciendo iteraciones manuales.
- Generacion de componentes UI para apps iOS y macOS: el modelo esta ajustado sobre pantallas verificadas por ejecucion, lo que lo hace adecuado para crear formularios, listas, tarjetas y navegaciones individuales dentro de un proyecto existente.
- Desarrollo asistido en local sin enviar codigo a la nube: al ejecutarse con Ollama en 8 GB de memoria (Q4_K_M) o con MLX en Macs de 8 GB, permite generar codigo de interfaces en equipos modestos sin dependencias externas.
- Reescritura de pantallas a partir de especificaciones cortas: dado un enunciado en ingles de una unica pantalla, el modelo devuelve una implementacion candidata que el desarrollador compila y prueba, con una tasa de exito medida de 23/40 en la prueba del autor.
- Apoyo a disenadores o desarrolladores front-end en tareas de un solo paso: util para iterar variantes de una misma pantalla (por ejemplo, distintas disposiciones de una fila de controles) evaluando el resultado en Xcode.
- Experimentacion e investigacion en adaptacion de modelos pequenos: el ajuste QLoRA y las versiones BF16/MLX 16-bit permiten reproducir o extender el entrenamiento en hardware de consumo y comparar el efecto de la verificacion por ejecucion frente a entrenamiento convencional.

## Benchmarks y rendimiento
Prueba propia del autor: 40 pantallas que generan, compilan, abren y usan mediante un programa automatico. Los resultados son del modelo original antes del empaquetado en cuantizaciones:

| Modelo | Pantallas que funcionan |
|---|---|
| Qwen3.5-4B (sin entrenar) | 6 de 40 |
| Viperfish Sunlight 1.5B | 5 de 40 |
| Viperfish Twilight 4B | 23 de 40 |
| Qwen 4 35B (el profesor) | 34 de 40 |

Desglose por dificultad de Viperfish Twilight 4B: 12 de 14 faciles, 9 de 16 medias y 2 de 10 dificiles. El autor matiza que se trata de una prueba pequena de elaboracion propia y que diferencias de pocos aciertos pueden deberse al azar. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM/memoria para inferencia GGUF: 2,7 GB en Q4_K_M (recomendado en equipos de 8 GB), 4,5 GB en Q8_0 (recomendado en general) y 8,4 GB en BF16 para experimentacion.
- GPU recomendadas: no se indican modelos concretos; el autor menciona ejecucion en un Mac mini y tamano de memoria como unico criterio.
- Cabe en GPU de consumo: si, siempre que dispongan de al menos 8 GB para Q4_K_M; no se especifican modelos (RTX 4090, A100, H100, etc.) en la informacion disponible.
- Opciones de despliegue: Ollama (`ollama run hf.co/viperdevAI/Viperfish-Twilight-4B-GGUF:Q8_0`); en Mac, variantes MLX (4, 8 y 16 bits) y endpoint compatible con la API de Hugging Face. La model card no confirma soporte de vLLM, llama.cpp, TGI u otros motores, aunque el formato GGUF es compatible con los motores habituales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Rendimiento en la prueba de 40 pantallas | Licencia | Notas |
|---|---|---|---|---|---|
| Viperfish Twilight 4B | 4,2 B | GGUF/MLX | 23 de 40 | Apache-2.0 | Especializado en Swift/SwiftUI, ingles |
| Qwen3.5-4B (base) | alrededor de 4 B | safetensors (no confirmado) | 6 de 40 | Apache-2.0 (heredada) | Generico, sin entrenamiento SwiftUI |
| Viperfish Sunlight 1.5B | 1,5 B | GGUF | 5 de 40 | Apache-2.0 | Version pequena especializada, no disponible en detalle |
| Qwen 4 35B (profesor) | 35 B (segun el autor) | no disponible | 34 de 40 | no disponible | Modelo de referencia para el ajuste |

Contexto y benchmarks estandar de los modelos base: no disponibles.

## Limitaciones y advertencias
- El modelo comete errores: el autor recomienda compilar y probar siempre el codigo generado. Las cuantizaciones de 4 bits fallan algo mas a menudo.
- No esta pensado para apps completas a partir de un unico prompt ni para otros lenguajes de programacion distintos de Swift/SwiftUI.
- Las pantallas dificiles a menudo no funcionan a la primera (2 de 10 en la prueba del autor).
- Solo soporta ingles; el uso en otros idiomas no esta documentado.
- La evaluacion se basa en un conjunto de 40 pantallas creado por el autor, con una muestra por modelo; no hay benchmarks publicados externos.
- La model card no documenta sesgos, riesgo de alucinacion ni restricciones adicionales; al ser un ajuste de Qwen3.5-4B, hereda las limitaciones de su base, no detalladas aqui.
- Licencia Apache-2.0 heredada: permite uso comercial sin restricciones adicionales documentadas en la ficha, aunque el autor no aporta mas detalle.
- Modelo recien publicado (creado el 2026-12-28) con 0 descargas y 0 likes en el Hub; no hay validacion independiente de terceros.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Version MLX 4 bits: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B
- Version MLX 8 bits: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-8bit
- Version MLX 16 bits: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-16bit
- Modelo hermano de 1,5B: https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B-GGUF

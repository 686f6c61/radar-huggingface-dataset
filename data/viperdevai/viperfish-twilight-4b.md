# viperdevAI/Viperfish-Twilight-4B

## Resumen

Viperfish Twilight 4B es un modelo de generacion de texto especializado en Swift y SwiftUI, publicado por viperdevAI como cuantizacion de 4 bits del modelo base Qwen/Qwen3.5-4B en formato MLX. Su proposito es generar codigo de interfaz para macOS e iOS de pantalla individual, un nicho en el que el modelo base rinde mal antes de afinarlo: segun la model card, Qwen3.5-4B sin entrenar produce 6 pantallas funcionales de 40, mientras que Twilight alcanza 23 de 40. Con un repositorio de 2,4 GB, esta pensado para Macs con 8 GB de memoria unificada.

El modelo deriva de una destilacion parcial: se entreno con 5.663 lecciones de respuestas SwiftUI generadas por Qwen 4 35B, cada una verificada ejecutando la aplicacion y usandola. El autor publica variantes en 8 bits, 16 bits y GGUF para Ollama, llama.cpp y LM Studio, y un modelo hermano de 1,5B (Viperfish Sunlight). La licencia Apache-2.0 permite uso comercial con las obligaciones habituales de atribucion.

Los datos disponibles son escasos: la model card no detalla arquitectura interna, contexto ni regimen de entrenamiento mas alla de "QLoRA en un Mac mini", y el recuento de parametros de la ficha no esta verificado por Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen/Qwen3.5-4B (detalle de capas y atencion no disponible) |
| Parametros totales | 4B nominales por nombre e ID del modelo base; recuento no verificado por Hugging Face |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esta version); el autor publica variantes de 8 bits y 16 bits, y GGUF |
| Idiomas soportados | Ingles (declarado en la metadata y en la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX con safetensors (tamano de repo: 2,4 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B, del que esta version es una cuantizacion a 4 bits; la model card no aporta detalles sobre numero de capas, cabezas de atencion, mecanismo de atencion ni funcion de activacion. Tampoco se indica el contexto de entrenamiento ni si el base empleo RLHF o DPO.

El ajuste se realizo con QLoRA sobre 5.663 lecciones de SwiftUI escritas por Qwen 4 35B (el "profesor"), cada una validada ejecutando la aplicacion resultante y usandola. El entrenamiento se llevo a cabo en un solo Mac mini. El autor advierte que las puntuaciones publicadas corresponden al modelo antes del empaquetado, es decir, no miden el efecto de la cuantizacion a 4 bits.

## Capacidades

- Generacion de codigo Swift y SwiftUI para pantallas individuales de aplicaciones macOS/iOS.
- Generacion de texto conversacional y seguimiento de instrucciones en ingles.
- Aplicaciones Swift completas de una sola pantalla, verificadas como compilables y usables en 23 de 40 casos del test propio del autor.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento ni etiquetas think.
- No se documenta capacidad de vision, audio ni multimodalidad.
- Capacidad multilingue limitada al ingles segun la metadata.

## Casos de uso

- Prototipado rapido de pantallas SwiftUI en Mac: el modelo genera vistas de una sola pantalla que el desarrollador compila y ajusta, aprovechando su especializacion en el framework y su tamano reducido para ejecucion local.
- Asistente de autocompletado en Xcode para vistas: integrado via `mlx_lm` en un flujo local, sugiere bloques de `View` y modificadores sin enviar codigo a la nube, lo que resulta util en entornos con requisitos de confidencialidad.
- Aprendizaje de SwiftUI: el modelo puede explicar y producir ejemplos de layouts, stacks, modificadores y enlaces de estado siguiendo las convenciones del framework.
- Generacion de mockups funcionales para validacion de producto: permite obtener una pantalla ejecutable en minutos para revisar la disposicion antes de invertir en implementacion definitiva.
- Automatizacion de tareas repetitivas de interfaz: formularios, listas y pantallas de detalle que siguen patrones estandar pueden generarse y revisarse manualmente.
- Despliegue en dispositivos Apple con recursos limitados: al ocupar 2,4 GB en 4 bits, cabe en Macs de 8 GB y permite inferencia local sin GPU dedicada.
- Base para experimentos de destilacion: la variante de 16 bits del autor esta pensada explicitamente para entrenamiento adicional, util para quien quiera especializar mas el modelo.

## Benchmarks y rendimiento

| Modelo | Pantallas funcionales (de 40) |
|---|---|
| Qwen3.5-4B (sin entrenar) | 6 |
| Viperfish Sunlight 1.5B | 5 |
| Viperfish Twilight 4B | 23 |
| Qwen 4 35B (profesor) | 34 |

Desglose de Twilight por dificultad: 12 de 14 faciles, 9 de 16 medias, 2 de 10 dificiles. El propio autor advierte que es un test pequeno y propio, por lo que diferencias de pocas pantallas pueden deberse al azar. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: 2,4 GB de pesos en 4 bits; el autor indica que es apto para Macs con 8 GB.
- Variante de 8 bits recomendada por el autor para Macs con 16 GB o mas; variante de 16 bits para entrenamiento e investigacion.
- GPU: no se recomienda ninguna GPU NVIDIA concreta; el formato MLX esta orientado a Apple Silicon. La variante GGUF permite ejecucion en CPU y GPU con llama.cpp y LM Studio.
- Si cabe en consumer GPU: si, en Macs Apple Silicon de 8 GB o mas; en PC con GPU consumer, a traves de la variante GGUF, cuyo tamano no se detalla en la informacion disponible.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.chat --model viperdevAI/Viperfish-Twilight-4B`), Ollama, llama.cpp y LM Studio mediante la variante GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el test del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Viperfish Twilight 4B | 4B nominales (4 bits) | no disponible | 23 de 40 pantallas | Apache-2.0 | MLX, 8-bit, 16-bit, GGUF |
| Qwen3.5-4B (base) | 4B | no disponible | 6 de 40 pantallas | Apache-2.0 | Hugging Face |
| Viperfish Sunlight 1.5B | 1,5B | no disponible | 5 de 40 pantallas | Apache-2.0 | Hugging Face |
| Qwen 4 35B (profesor) | 35B | no disponible | 34 de 40 pantallas | no disponible | no disponible |

La comparativa con modelos de proposito general de 4B no puede establecerse con los datos disponibles: solo existe el test propio del autor sobre generacion de pantallas SwiftUI.

## Limitaciones y advertencias

- El modelo comete errores: el autor recomienda compilar y probar siempre el codigo generado. Las versiones de 4 bits "pueden fallar algo mas a menudo".
- No esta disenado para generar aplicaciones completas a partir de un unico prompt ni para lenguajes de programacion distintos de Swift/SwiftUI.
- Las pantallas de dificultad alta suelen fallar en el primer intento (2 de 10 en el test del autor).
- Los resultados publicados corresponden al modelo antes del empaquetado y no reflejan el impacto de la cuantizacion a 4 bits.
- La metadata declara solo ingles como idioma soportado, lo que limita su uso en interfaces con contenido localizado en castellano u otros idiomas.
- El contexto maximo no esta documentado, por lo que no se puede garantizar el manejo de ficheros Swift largos.
- Licencia Apache-2.0: permite uso comercial con atribucion y avisos de licencia; el autor indica que el credito del modelo base corresponde al equipo de Qwen.
- Modelo con 0 descargas y 0 likes en el momento de la consulta y creado el 2026-12-28: no existe evidencia externa de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B
- Variante 8 bits: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-8bit
- Variante 16 bits: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-16bit
- Variante GGUF: https://huggingface.co/viperdevAI/Viperfish-Twilight-4B-GGUF
- Modelo hermano 1.5B: https://huggingface.co/viperdevAI/Viperfish-Sunlight-1.5B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

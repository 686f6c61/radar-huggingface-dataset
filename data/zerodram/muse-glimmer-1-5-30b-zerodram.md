# zerodram/Muse-Glimmer-1.5-30B-ZeroDRAM

## Resumen

Muse-Glimmer-1.5-30B-ZeroDRAM es una cuantización extrema del modelo denso Muse-Glimmer-1.5-30B de Meta (publicado en diciembre de 2026), realizada por zerodram mediante su propio compresor y empaquetada en un formato propietario de 8,7 GB (2,6 bits por peso) frente a los 59,6 GB del original. El objetivo es ejecutar un modelo de 28.000 millones de pesos en ordenadores sin GPU dedicada, con unos 11 GB de memoria libre y a velocidades de decodificación asistida por un fichero auxiliar "scout" de 1,5 GB que predice los siguientes tokens.

El modelo es de solo texto: el componente de visión del original se ha eliminado. Solo funciona con el runtime ZeroDRAM 4.1 o superior, no con llama.cpp, Transformers ni otros motores, y su ventana de contexto se ha recortado de 1.000.000 de tokens en el original a 131.072. La licencia es Apache-2.0, heredada del modelo base, con un USAGE_POLICY.md adicional.

Es relevante porque demuestra una vía práctica de inferencia de modelos de ~30B en hardware de consumo (MacBook Air M4 de 16 GB, PCs con 24 GB de RAM) a cambio de una pérdida medible de fidelidad respecto al original y de una dependencia total de un runtime específico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (todos los pesos activos por token; sin MoE) |
| Parametros totales | 28B (aproximadamente; el original se denomina 30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (el original: 1.000.000) |
| Tipos de cuantizacion | 2,6 bits por peso, formato propietario `.zdram` (8,7 GB) + fichero auxiliar `.scout` (1,5 GB) para decodificacion especulativa |
| Idiomas soportados | No disponible (la model card no enumera idiomas; hay evaluacion de divergencia en italiano) |
| Licencia | Apache-2.0 (con USAGE_POLICY.md heredado del original) |
| Formato de pesos | `.zdram` y `.scout` (solo runtime ZeroDRAM; no compatible con safetensors, GGUF ni Transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de Meta de aproximadamente 28.000 millones de pesos. Al ser denso, cada token requiere recorrer todos los pesos, lo que lo hace más lento que alternativas MoE de tamaño similar y obliga a mantener el modelo completo en memoria. Esta versión no ha sido reentrenada: los pesos originales se han redondeado y reajustado mediante el compresor de ZeroDRAM, y se ha eliminado la parte del modelo que procesa imágenes.

El fichero `.scout` proviene de `meta-models/Muse-Glimmer-1.5-30B-assistant` y actúa como modelo borrador para decodificación especulativa: propone varios tokens que el modelo principal verifica en una sola pasada, acelerando la generación sin alterar las respuestas. Los datos usados para el ajuste del compresor son respuestas publicadas del modelo original en `DaoCloud/Muse-Glimmer-OPB-100K` y `Satgoy152/Muse-Glimmer-SWE-Gym-2k`, ambos bajo Apache-2.0. No se dispone de información sobre el entrenamiento original de Meta (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y conversación multi-turno en modo chat.
- Razonamiento y resolución de problemas, con etiquetas think en el modelo base (no confirmado en esta cuantización).
- Generación de código en Python, JavaScript y SQL: 114 de 120 tareas superadas en la evaluación del autor.
- Cálculo aritmético: 37 de 40 operaciones correctas en la misma evaluación.
- Trabajo con herramientas (tool calling): la divergencia medida frente al original en esta tarea es de 0,053, la segunda más baja.
- Decodificación especulativa mediante el fichero `.scout`, que acelera la inferencia sin cambiar las respuestas.
- Solo texto: no hay capacidad de visión.
- Capacidades multilingües: no documentadas; la model card solo reporta divergencia en italiano (0,32).

## Casos de uso

- Asistente de código en local sin GPU: el modelo genera funciones pequeñas en Python, JavaScript y SQL con una tasa de acierto del 95 % (114/120) en la evaluación del autor, adecuado para autocompletado y scripts en equipos de desarrollo sin tarjeta gráfica.
- Chat privado en portátil: con 11 GB de memoria libre, un MacBook Air M4 de 16 GB ejecuta el modelo a 6,8-7,7 tokens/s, suficiente para conversación interactiva sin enviar datos a la nube.
- Automatización con herramientas: la baja divergencia en tool calling (0,053) lo hace apto para agentes que invocan APIs y funciones en flujos de un solo paso, siempre que se acepte la pérdida de fidelidad frente al original.
- Cálculo y scripting de apoyo: la tasa de 37/40 en operaciones aritméticas permite usarlo para cálculos sencillos y transformaciones de datos en pipelines locales.
- Servidor compatible con OpenAI en red local: el comando `serve muse-glimmer-30b` expone una interfaz tipo OpenAI para integrar el modelo en aplicaciones internas sin infraestructura GPU.
- Prototipado de razonamiento en entornos con RAM limitada: útil para evaluar comportamiento de un modelo de 28B antes de desplegar el original en hardware mayor, dado que la divergencia global es de 0,21.
- Sustitución de modelos MoE en equipos de 8 GB: no recomendado; el autor indica que Qwen3 30B-A3B y MiniCPM5 15B-A2.5B son "mucho más rápidos" en ese escenario.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Tareas de programación (3 rondas de 40, temperatura 0,6, sin razonamiento) | Python 84/90, JavaScript 15/15, SQL 15/15 (total 114/120) |
| Cálculos aritméticos | 37/40 |
| Divergencia global frente al original | 0,21 |
| Divergencia en código | 0,040 |
| Divergencia en trabajo con herramientas | 0,053 |
| Divergencia en respuestas del propio modelo | 0,22 |
| Divergencia en italiano | 0,32 |
| Divergencia en hechos del mundo | 0,42 |
| Divergencia en páginas web | 0,43 |
| Coincidencia del token más probable con el original | 84 % |
| Velocidad en MacBook Air M4 (16 GB), ambos ficheros en memoria | 6,8-7,7 tokens/s; primer token en 2,2-2,4 s |
| Velocidad con solo parte del modelo en memoria (6 GB ocupados por otras apps) | 0,2-1,6 tokens/s |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. La divergencia se define como la distancia entre las probabilidades predichas y las del original (0 = idéntico).

## Requisitos de hardware

- VRAM/RAM: unos 11 GB libres para mantener los 10,2 GB de ambos ficheros en memoria; recomendable un equipo con 24 GB, o con 16 GB y poco más abierto.
- GPU: no requiere GPU; está diseñado para CPU y Apple Silicon. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- GPU de consumo: cabe en memoria de sistemas con 16-24 GB de RAM; no se documenta ejecución en VRAM de tarjetas gráficas.
- Despliegue: exclusivamente mediante ZeroDRAM 4.1 o superior (app para macOS, programa para Windows 10/11, binarios para Linux x86-64 y arm64, o compilación desde fuente). Incluye comandos `get`, `chat` y `serve` (interfaz compatible con OpenAI). No compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: 6,8-7,7 tokens/s en MacBook Air M4 con 16 GB; cae a 0,2-1,6 tokens/s cuando el modelo no cabe completo en memoria y debe leer desde SSD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-ZeroDRAM | ~28B densos | 131.072 | `.zdram` + `.scout` (8,7 + 1,5 GB) | Apache-2.0 | Solo runtime ZeroDRAM; sin visión |
| Muse-Glimmer-1.5-30B (original) | ~28B densos | 1.000.000 | Pesos originales (59,6 GB) | Apache-2.0 | Con visión; requiere mucho más espacio |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30B MoE (3B activos) | No disponible | `.zdram` | Apache-2.0 | Más rápido en equipos de 8 GB según el autor |
| MiniCPM5-15B-A2.5B-ZeroDRAM | 15B MoE (2,5B activos) | No disponible | `.zdram` | Apache-2.0 | Más rápido en equipos de 8 GB según el autor |

## Limitaciones y advertencias

- No son los pesos originales: el redondeo y reajuste introduce divergencia (0,21 global, hasta 0,43 en conocimiento general), por lo que las respuestas pueden diferir del modelo de Meta.
- El autor declara explícitamente que el modelo "no está hecho ni comprobado por Meta".
- Dependencia total del runtime ZeroDRAM: no funciona con llama.cpp, Transformers, vLLM ni otros motores, lo que limita la portabilidad.
- Contexto reducido de 1.000.000 a 131.072 tokens respecto al original.
- Sin capacidad de visión: la parte de imágenes del original se ha eliminado.
- Riesgo de alucinación elevado en conocimiento factual: la divergencia en hechos del mundo (0,42) y páginas web (0,43) es la más alta de la evaluación.
- Rendimiento degradado drásticamente si el modelo no cabe completo en memoria (0,2-1,6 tokens/s).
- Modelo denso: más lento que alternativas MoE de tamaño similar; el autor recomienda Qwen3 30B-A3B o MiniCPM5 15B-A2.5B para equipos de 8 GB.
- Idiomas soportados no documentados; la divergencia en italiano (0,32) sugiere degradación en lenguas distintas del inglés.
- Licencia Apache-2.0 con USAGE_POLICY.md heredado del original: conviene revisar sus restricciones antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerodram/Muse-Glimmer-1.5-30B-ZeroDRAM
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo asistente (origen del fichero scout): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Repositorio ZeroDRAM: https://github.com/zerodram/zerodram
- Compresor ZeroDRAM: https://github.com/zerodram/zerodram/tree/main/large
- Descarga macOS: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip
- Descarga Windows: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip
- Descarga Linux x86-64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz
- Descarga Linux arm64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz
- Dataset de ajuste: https://huggingface.co/datasets/DaoCloud/Muse-Glimmer-OPB-100K
- Dataset de ajuste: https://huggingface.co/datasets/Satgoy152/Muse-Glimmer-SWE-Gym-2k
- Cuantización comparable Qwen3 30B-A3B: https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
- Cuantización comparable MiniCPM5 15B: https://huggingface.co/zerodram/MiniCPM5-15B-A2.5B-ZeroDRAM

# zerodram/Nemotron-Cascade-8B-ZeroDRAM

## Resumen
Nemotron Cascade 8B para ZeroDRAM es una cuantización del modelo nvidia/Nemotron-Cascade-8B (8.000 millones de parámetros) realizada por el autor zerodram y empaquetada en el formato propio `.zdram` del runtime ZeroDRAM. El objetivo es ejecutar el modelo completo en unos 5 GB de memoria en un ordenador convencional sin GPU, reduciendo el fichero de 16,4 GB en precisión original a 4,3 GB. El modelo es de razonamiento y chat: puede responder directamente o activar un modo de pensamiento previo mediante `--think`.

La relevancia ahora radica en la combinación de tamaño, licencia abierta (NVIDIA Open Model License) y foco en memoria baja: permite inferencia local de un modelo de 8B en máquinas sin tarjeta gráfica dedicada, aunque con la restricción de depender exclusivamente del runtime ZeroDRAM (versión 2.1 o superior) y no de llama.cpp, Transformers u otros motores estándar. La información disponible es limitada (model card breve y página de Hello World), por lo que muchos datos técnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base NVIDIA Nemotron-Cascade 8B; arquitectura interna no detallada en la informacion suministrada) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | no aplica / no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | formato propietario ZeroDRAM (`.zdram`); pesos redondeados y reajustados por el compresor de ZeroDRAM; fichero de 4,3 GB |
| Idiomas soportados | ingles (en) |
| Licencia | NVIDIA Open Model License (licencia "other" en Hugging Face) |
| Formato de pesos | `.zdram` (ZDRAM), compatible solo con ZeroDRAM 2.1+; no uso con llama.cpp, Transformers ni otros |

Nota: el repo ocupa 4,3 GB y el fichero original del modelo base pesa 16,4 GB. La SHA-256 del fichero `.zdram` es `bfaa733a052b7d1c0dc0dda1e8e8eaca5093fb9a849f369a478c37e29374548b`.

## Arquitectura y entrenamiento
La model card no detalla la arquitectura del modelo base (tipo de transformer, composición del dataset, número de tokens de entrenamiento ni si hubo RLHF/DPO). Se conoce únicamente que el modelo original es `nvidia/Nemotron-Cascade-8B`, con 8B de pesos, orientado a razonamiento, matemáticas, código y ciencias, y que puede operar en dos modos: responder de inmediato o "pensar" antes de contestar.

La transformación aplicada por zerodram no es un cuantizado estándar: los pesos originales se redondean y se reajustan mediante el compresor de ZeroDRAM (`zeroDRAM/large` en el repositorio), y se almacenan en formato `.zdram`. Como consecuencia, las respuestas difieren de las del modelo original: la divergencia de probabilidades medida es 0,169 (0 = idéntico) sobre textos no usados en la construcción del fichero. El modelo no ha sido creado ni verificado por NVIDIA.

## Capacidades
- Generación de texto y chat, con modo de razonamiento previo activable (`--think` o botón en la interfaz de chat) y modo de respuesta directa por defecto.
- Resolución de problemas de matemáticas, ciencias y programación (según la descripción del modelo base).
- Conversación multi-turno en inglés.
- Interfaz compatible con API de estilo OpenAI cuando se lanza con `serve nemotron-cascade-8b --open`, lo que permite integrar el modelo en programas externos.
- Ejecución en CPU y, opcionalmente, con GPU (`--gpu`), controlada por un límite de memoria configurable (`--memory` en MB), que afecta a la velocidad pero no a la respuesta.
- Capacidades de tool calling, agentes, visión o audio: no disponibles en la información proporcionada.

## Casos de uso
- Inferencia local en portátiles y equipos sin GPU: el fichero de 4,3 GB se ejecuta con un límite de memoria de unos 5 GB, por lo que puede usarse en máquinas con 8-16 GB de RAM para tareas de chat y resolución de problemas.
- Asistente de matemáticas y ciencias en el escritorio: activando `--think` se obtiene razonamiento paso a paso; la aplicación de escritorio para Mac permite elegir "Nemotron Cascade 8B" y descarga el fichero automáticamente.
- Generación y revisión de código asistida en entornos con restricciones de memoria, donde no es viable ejecutar modelos más grandes.
- Prototipado de aplicaciones con API local: lanzando `serve nemotron-cascade-8b --open` se expone una interfaz de estilo OpenAI para integrar el modelo en scripts y servicios sin dependencias de nube.
- Evaluación de estrategias de compresión de modelos: el autor publica la divergencia (0,169) y el resultado en MMLU (69,7 % frente a 70,8 % del original), útil como referencia para comparar compresores (llama.cpp, ZeroDRAM).
- Escenarios educativos o de laboratorio sobre cuantización e inferencia de modelos de 8B en CPU, con control explícito del presupuesto de memoria (`--memory`).
- Inferencia en servidores sin GPU con CPU multinúcleo: con 8 hilos de un Intel Xeon a 2,2 GHz se alcanzan 7,8 tokens por segundo, suficiente para uso interactivo.

## Benchmarks y rendimiento

| Modelo | Tamaño | Divergencia | MMLU (979 preguntas) |
|---|---|---|---|
| nvidia/Nemotron-Cascade-8B original | 16,4 GB | 0 | 70,8 % |
| zerodram/Nemotron-Cascade-8B-ZeroDRAM | 4,3 GB | 0,169 | 69,7 % |

Rendimiento de inferencia declarado: 7,8 tokens por segundo con 8 hilos de un Intel Xeon a 2,2 GHz; con GPU NVIDIA A100 (`--gpu`) se indica el dato "A100 75" sin unidad de velocidad, por lo que no es interpretable. El autor señala que este modelo pierde más por compresión que otros y remite a `docs/results.md` del repositorio para comparativas con ficheros de llama.cpp.

No se han publicado en la información disponible resultados de otros benchmarks (HumanEval, GSM8K, etc.).

## Requisitos de hardware
- RAM/VRAM estimada: unos 5 GB de límite de memoria para velocidad razonable; por debajo de ese límite sigue funcionando, pero a la velocidad de lectura del disco por token (el modelo necesita todos sus pesos en cada token).
- GPU recomendadas: NVIDIA A100 (75) con `--gpu` según la model card; no se detallan otras GPU.
- Cabe en GPU de consumo y en CPU: sí, en CPU (por ejemplo, 8 hilos de Xeon a 2,2 GHz); no se específica comportamiento en RTX 4090 ni en GPU de consumo.
- Opciones de despliegue: exclusivamente ZeroDRAM 2.1 o superior (app para Mac, CLI `chat` o `serve` con interfaz estilo OpenAI). No es compatible con llama.cpp, Transformers, vLLM, TGI, Ollama ni otros.
- Latencia y throughput: 7,8 tokens/s en CPU Xeon 2,2 GHz con 8 hilos; latencia con GPU A100 no disponible de forma clara. El parámetro `--memory` regula velocidad, no calidad de respuesta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zerodram/Nemotron-Cascade-8B-ZeroDRAM | 8B | no disponible | MMLU 69,7 % (979 preguntas); 7,8 tok/s en Xeon 8 hilos | NVIDIA Open Model License | Hugging Face; solo runtime ZeroDRAM 2.1+ |
| nvidia/Nemotron-Cascade-8B | 8B | no disponible | MMLU 70,8 % (979 preguntas) | NVIDIA Open Model License | Hugging Face; motores estándar |
| dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | 30B (MoE, activos no disponibles) | no disponible | no disponible | no disponible en la información | Hugging Face; formato ZeroDRAM |

El autor recomienda Qwen3 30B (también en formato ZeroDRAM) cuando la memoria es escasa, porque al ser MoE cada token necesita solo una parte de los pesos; el modelo de 8B necesita todos los pesos por token, por lo que es rápido solo con unos 5 GB de límite de memoria o sin límite.

## Limitaciones y advertencias
- No son los pesos originales: han sido redondeados y reajustados; las respuestas difieren del modelo base (divergencia 0,169).
- Solo funciona con ZeroDRAM 2.1 o superior; no es utilizable con llama.cpp, Transformers, vLLM u otros programas.
- No está creado ni verificado por NVIDIA; la licencia subyacente es NVIDIA Open Model License, cuyos términos de uso comercial deben consultarse en el enlace oficial.
- Idiomas: solo inglés; no se declara soporte multilingüe.
- Longitud de contexto no disponible: no se debe asumir una ventana grande para casos de multi-turno extensos.
- Con menos de ~5 GB de memoria, la velocidad cae al ritmo de lectura del disco por token.
- Riesgo de alucinación: no se detalla en la model card; por tratarse de un modelo de propósito general con razonamiento, es esperable en tareas factuales, pero no hay medidas específicas.
- Sesgos conocidos: no disponibles en la información suministrada.
- El fichero depende de una implementación de terceros (ZeroDRAM) y de su versión; cambios de versión podrían afectar a la compatibilidad.

## Enlaces
- Hugging Face: https://huggingface.co/zerodram/Nemotron-Cascade-8B-ZeroDRAM
- Modelo base: https://huggingface.co/nvidia/Nemotron-Cascade-8B
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Compresor de ZeroDRAM (large): https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Comparativa de resultados: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md#large-models
- App para Mac: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Qwen3-30B-A3B-Instruct-2507-ZeroDRAM: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM

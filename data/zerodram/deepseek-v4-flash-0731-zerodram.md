# zerodram/DeepSeek-V4-Flash-0731-ZeroDRAM

## Resumen

DeepSeek-V4-Flash-0731-ZeroDRAM es una versión comprimida y reempaquetada del modelo MoE deepseek-ai/DeepSeek-V4-Flash-0731, publicada por zerodram. El objetivo es ejecutar un modelo de 284.000 millones de parámetros en máquinas con solo 4 GB de memoria disponible, manteniendo la mayor parte de los expertos en disco (SSD) y cargando en memoria únicamente los 258 de los 11.008 expertos que cada token necesita, es decir, aproximadamente el 3 % del modelo.

El repositorio ocupa 114,1 GB frente a los 167 GB del modelo original, y su licencia es MIT, igual que la del modelo base. No usa los pesos originales sin modificar: las matrices han sido redondeadas y reajustadas por el compresor de ZeroDRAM, por lo que las respuestas difieren de las del original. Solo funciona con el runtime ZeroDRAM 3.0 o superior, no con llama.cpp, Transformers ni otros motores.

Es relevante porque demuestra que un MoE de gran tamaño puede ejecutarse en portátiles, equipos sin GPU dedicada y máquinas virtuales con poca RAM a costa de la latencia, convirtiendo la velocidad del disco en el factor determinante. La diferencia media de probabilidades respecto al original es de 0,064 y obtiene un 83,1 % en 498 preguntas de MMLU frente al 84,9 % del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de DeepSeek-V4-Flash-0731, con expertos descargados desde disco |
| Parametros totales | 284.000 millones (284 B) |
| Parametros activos | 258 de 11.008 expertos por token (aproximadamente el 3 % del modelo) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Compresion propia de ZeroDRAM (formato .zdram, 114 GB); no disponible el detalle de bits por peso |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | Archivo .zdram propio de ZeroDRAM (deepseek-v4-flash.zdram); no compatible con safetensors, GGUF ni Transformers |
| Modelo base | deepseek-ai/DeepSeek-V4-Flash-0731 (relacion: quantized) |
| Tamano del repositorio | 114,1 GB |
| Biblioteca | zerodram |
| SHA-256 del archivo | 1bc80f5fd0492c5201f528b19c51c129c66f63e767b4fbc195a08f79705a5321 |
| Memoria minima | 3,3 GB residentes; operativo desde 4 GB de limite |
| Fecha de creacion | 2026-12-24 (actualizado 2026-12-30) |

## Arquitectura y entrenamiento

La arquitectura subyacente es de mezcla de expertos (MoE): de 11.008 expertos totales, cada token activa únicamente 258, aproximadamente un 3 % de los 284.000 millones de parámetros. ZeroDRAM mantiene siempre en memoria 3,3 GB (los parámetros compartidos por todos los tokens) y carga desde disco los expertos concretos que cada token solicita, con lecturas de unos 10 MB por experto no residente. El resto del peso permanece en disco, por lo que la latencia depende de la velocidad del SSD y del límite de memoria asignado.

No se dispone de información sobre la composición del dataset de entrenamiento, el número de tokens, ni sobre las técnicas de alineación (RLHF, DPO) del modelo original en la información proporcionada. La compresión de ZeroDRAM consiste en redondear los pesos y reajustarlos de nuevo mediante su compresor, no en un entrenamiento adicional; el autor cuantifica el efecto con una divergencia de 0,064 respecto a las probabilidades del original en textos no usados para crear el archivo. La fidelidad es mayor en chat, código, matemáticas y razonamiento (divergencia de 0,012 a 0,017) y se degrada más en idiomas distintos del inglés y conocimiento enciclopédico (0,18).

## Capacidades

- Generación de texto y conversación multi-turno orientada a chat.
- Razonamiento y matemáticas, con fidelidad alta respecto al original (divergencia de 0,012 a 0,017 en estas materias).
- Generación de código, también con divergencia baja frente al modelo original.
- Modo de razonamiento explícito opcional: el modelo responde directamente por defecto y solo emite etiquetas think cuando se solicita con `--think` o con el botón de la interfaz de chat; el regulador `--memory` cambia la velocidad de respuesta pero no el resultado.
- Multilingüe limitado a inglés y chino; el autor advierte de mayor pérdida de calidad fuera del inglés.
- Interfaz compatible con la API de OpenAI mediante `zerodram serve deepseek-v4-flash`, lo que permite conectarlo a programas de terceros.
- No se documentan en la información disponible capacidades de tool calling, uso de agentes, visión ni audio.

## Casos de uso

- Ejecución local en portátiles con poca memoria: en un MacBook Air M4 de 16 GB con SSD interno y un límite de 8 GB, el modelo genera tokens a 0,7–0,8 s por token, lo que permite ofrecer un asistente de chat de gran tamaño en equipos sin GPU dedicada.
- Asistencia de código en entornos con restricciones de hardware: con divergencia baja en código (0,012 a 0,017), el modelo puede generar y revisar fragmentos de código mediante su servidor compatible con OpenAI, que se integra como backend local en un IDE o en un script de revisión.
- Investigación con máquinas virtuales sin acelerador: en una VM con AMD EPYC y disco lento (250 MB/s) el rendimiento es de 4,2 s por token con 4 GB de límite y 3,6 s con 8 GB, suficiente para lotes de evaluación y experimentos no interactivos.
- Despliegue en servidores CPU con más RAM: en un Intel Xeon virtual con 24 GB el modelo funciona a 0,75 s por token y con 100 GB llega a 0,23 s por token incluso mezclando prompts y tokens sueltos, apto para servicios internos de baja concurrencia.
- Razón y matemáticas con razonamiento explícito: activando `--think` se obtienen trazas de razonamiento con una divergencia de 0,012 a 0,017 frente al original, útil para verificación de problemas y generación de explicaciones.
- Evaluación comparativa de técnicas de compresión: el repo incluye mediciones de divergencia y MMLU por categoría que permiten reproducir estudios sobre cuantización y offload a SSD, comparando este archivo con el original de 167 GB.
- Documentación y respuesta en inglés o chino en entornos sin conexión: al ejecutarse en local con un único archivo de 114 GB en SSD, puede alimentar una wiki interna o un chatbot de consultas sin salida a internet.

## Benchmarks y rendimiento

Mediciones publicadas por el autor (MMLU con 498 preguntas, sin razonamiento explícito; divergencia 0 = idéntico al original):

| Modelo | Tamano | Divergencia | MMLU (498 preguntas) |
|---|---|---|---|
| deepseek-ai/DeepSeek-V4-Flash-0731 (original) | 167 GB | 0 | 84,9 % |
| zerodram/DeepSeek-V4-Flash-0731-ZeroDRAM | 114 GB | 0,064 | 83,1 % |

Rendimiento por límite de memoria y máquina:

| Limite de memoria | Segundos por token | Máquina |
|---|---|---|
| 8 GB | 0,7 – 0,8 | MacBook Air M4, 16 GB, SSD interno |
| 4 GB | 4,2 | AMD EPYC, VM, disco lento (250 MB/s) |
| 8 GB | 3,6 | AMD EPYC, VM, disco lento |
| 24 GB | 0,75 | Intel Xeon, VM, prompts y tokens sueltos mezclados |
| 100 GB | 0,23 | Intel Xeon, VM, prompts y tokens sueltos mezclados |

No se han publicado resultados de benchmarks en la información disponible más allá del MMLU y de las divergencias descritas. El resto de mediciones está en docs/results.md del repositorio de ZeroDRAM.

## Requisitos de hardware

- VRAM/RAM mínima: 3,3 GB siempre residentes; ejecución práctica desde 4 GB de límite de memoria total del proceso (`--memory` en MB).
- Aceleración: el autor indica que funciona sin tarjeta gráfica; la inferencia se apoya en CPU y SSD, no se documenta uso de CUDA ni de VRAM.
- GPU recomendadas: no disponible en la información; el diseño está pensado para CPU.
- Cabe en equipos de consumo: sí, por ejemplo un MacBook Air M4 de 16 GB con su SSD interno, y en general cualquier equipo con SSD rápido y al menos 4 GB libres.
- Almacenamiento: archivo único de 114,1 GB que debe situarse en un SSD rápido dentro del equipo; se recomienda verificar el SHA-256 1bc80f5fd0492c5201f528b19c51c129c66f63e767b4fbc195a08f79705a5321.
- Opciones de despliegue: exclusivamente ZeroDRAM 3.0 o superior (app para macOS, programa para Windows 10/11, binarios Linux x86-64 y arm64, o compilación desde fuente). No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Interfaz de servicio: `zerodram serve deepseek-v4-flash` expone una API compatible con OpenAI.
- Latencia y throughput: de 0,23 s/token (Xeon, 100 GB) a 4,2 s/token (EPYC con disco de 250 MB/s y 4 GB); con 8 GB en MacBook Air M4, 0,7–0,8 s/token. El autor advierte que con poca memoria hay que tener paciencia.
- Clave de rendimiento: cada experto no residente supone una lectura de 10 MB, por lo que la velocidad del disco y el límite de memoria determinan el rendimiento, no la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Motor / formato |
|---|---|---|---|---|---|
| zerodram/DeepSeek-V4-Flash-0731-ZeroDRAM | 284 B totales, 258 de 11.008 expertos por token | No disponible | 83,1 % (498 preguntas) | MIT | ZeroDRAM (.zdram, 114 GB) |
| deepseek-ai/DeepSeek-V4-Flash-0731 (original) | 284 B totales | No disponible | 84,9 % (498 preguntas) | MIT | Pesos originales (167 GB) |
| Qwen3 30B A3B Instruct 2507 ZeroDRAM (del mismo autor) | 30 B (3 B activos, segun el nombre) | No disponible | No disponible | No disponible | ZeroDRAM; recomendado por el autor para respuestas rápidas en equipos pequeños |
| Otros modelos de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

La diferencia clave frente al original es el espacio (114 GB frente a 167 GB) y el requisito de motor: el archivo ZeroDRAM solo se ejecuta con ZeroDRAM 3.0, mientras que los pesos originales son los únicos validados por DeepSeek. Frente al Qwen3 30B del mismo autor, la elección es entre un modelo mucho mayor con alta latencia en disco y un modelo de 30 B previsto para respuestas rápidas en equipos pequeños.

## Limitaciones y advertencias

- Los pesos no son los originales: han sido redondeados y reajustados por el compresor de ZeroDRAM, por lo que las respuestas difieren del modelo base.
- El modelo no está fabricado ni verificado por DeepSeek; el autor lo indica expresamente.
- Compatibilidad exclusiva con ZeroDRAM 3.0 o superior; no funciona con llama.cpp, Transformers ni otros motores habituales, lo que descarta su integración directa en la mayoría de pipelines existentes.
- Latencia alta con poca memoria: entre 0,7 y 4,2 s por token según el disco y el límite de memoria; inadecuado para aplicaciones interactivas exigentes en equipos modestos.
- Requiere SSD rápido local; con discos lentos (250 MB/s) el rendimiento cae a más de 4 s por token.
- Pérdida de fidelidad desigual: mayor degradación en idiomas distintos del inglés (divergencia 0,18) y en conocimiento enciclopédico, lo que aumenta el riesgo de respuestas incorrectas o alucinaciones en esas áreas.
- Alcance lingüístico limitado a inglés y chino, con peor comportamiento fuera del inglés.
- No se documentan capacidades de tool calling, agentes, visión ni audio; no conviene asumirlas en producción.
- Riesgo general de alucinación propio de los modelos de lenguaje; no se dispone de información sobre sesgos conocidos.
- La licencia MIT permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y la licencia del modelo base antes de redistribuir derivados.
- No se dispone de detalles de cuantización (bits por peso), longitud de contexto ni del proceso de entrenamiento del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerodram/DeepSeek-V4-Flash-0731-ZeroDRAM
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Repositorio de ZeroDRAM: https://github.com/zerodram/zerodram
- Compresor de ZeroDRAM: https://github.com/zerodram/zerodram/tree/main/large
- Mediciones completas: https://github.com/zerodram/zerodram/blob/main/docs/results.md#deepseek-v4-flash
- Aplicación para macOS: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-mac.zip
- Programa para Windows: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-windows.zip
- Binario Linux x86-64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-x86_64.tar.gz
- Binario Linux arm64: https://github.com/zerodram/zerodram/releases/latest/download/ZeroDRAM-linux-aarch64.tar.gz
- Modelo Qwen3 30B del mismo autor: https://huggingface.co/zerodram/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM

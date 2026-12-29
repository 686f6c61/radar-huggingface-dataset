# zerodram/gpt-oss-20b-ZeroDRAM

## Resumen

gpt-oss-20b-ZeroDRAM es una conversión cuantizada del modelo abierto gpt-oss-20b de OpenAI, publicada por el usuario zerodram y diseñada para ejecutarse en equipos sin GPU gracias al motor de inferencia ZeroDRAM, que descarga expertos desde SSD bajo demanda. El modelo conserva la arquitectura MoE del original (21 000 millones de parámetros totales, de los que 4 de los 32 expertos por capa se activan en cada token, en 24 capas) y reduce el peso a dos ficheros propietarios: uno de 11,5 GB con los 768 expertos intactos bit a bit y otro de 10,5 GB denominado "fast", que cuantiza a 1,6 bits por peso los 87 expertos menos usados.

La relevancia del modelo radica en que permite inferencia de un MoE de 20B en un MacBook Air M4 con 16 GB de RAM sin tarjeta gráfica, con velocidades medidas de 20 a 47 tokens por segundo (mediana 40) con el fichero completo y de 20 a 64 (mediana 49) con el fichero fast, siempre que el almacenamiento sea un SSD interno rápido. No es un formato estándar: solo funciona con ZeroDRAM 3.3 o superior, y no con llama.cpp, Transformers ni otros runners.

Los pesos fuera de los expertos se redondean a 6-9 bits y las entradas de cada matriz a 8 bits, por lo que las respuestas pueden diferir de las del modelo original; el autor reporta una divergencia de 0,007 en respuestas y un 97,2 % de coincidencia en el token más probable frente al original. El modelo no ha sido fabricado ni verificado por OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base openai/gpt-oss-20b), 24 capas, 32 expertos por capa, 4 activos por token |
| Parametros totales | 21 000 millones (según model card del autor) |
| Parametros activos | 4 de 32 expertos por capa (24 capas); cifra exacta no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Formato propietario ZeroDRAM: pesos fuera de expertos 6-9 bits, entradas de matrices 8 bits; expertos intactos (fichero completo) o 1,6 bits por peso en 87 expertos (fichero fast) |
| Idiomas soportados | Inglés, italiano, alemán, francés, español |
| Licencia | Apache-2.0 (con USAGE_POLICY heredada del original) |
| Formato de pesos | Propietario .zdram (11,5 GB completo; 10,5 GB fast); solo compatible con ZeroDRAM 3.3 o superior |

## Arquitectura y entrenamiento

No se ha entrenado un modelo nuevo: se trata de una conversión del modelo base openai/gpt-oss-20b, que es un transformer de tipo mixture-of-experts con 24 capas, 32 expertos por capa y activación de 4 expertos por token. En el fichero `gpt-oss-20b.zdram` (11,5 GB) los 768 expertos se conservan bit a bit, mientras que todos los demás pesos se redondean mediante el conversor de ZeroDRAM. En el fichero `gpt-oss-20b-fast.zdram` (10,5 GB) se mantienen intactos 681 expertos y los 87 restantes, poco solicitados, se almacenan a 1,6 bits por peso.

El entrenamiento subyacente es el del modelo original de OpenAI, sobre el que esta ficha no dispone de detalles de composición de dataset, número de tokens ni método de alineación (RLHF/DPO). La innovación técnica de esta conversión es la integración con el motor ZeroDRAM: cuando los expertos activados no caben en memoria, se leen desde el SSD, se predicen los siguientes y se retienen en RAM los más usados. El límite de memoria configurado (`--memory`) afecta únicamente a la velocidad, nunca a la respuesta. El autor advierte que la primera versión del fichero fast (8 456 175 616 bytes) producía programas incorrectos (4 de 16 tareas correctas) y fue sustituida el 29 de diciembre de 2026 por la de 10 544 218 112 bytes.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, italiano, alemán, francés y español.
- Razonamiento y matemáticas: el autor reporta 36-38 aciertos de 40 cálculos en pruebas propias.
- Generación de código en Python, JavaScript y SQL, con validación de ejecución (90/90, 15/15 y 15/15 en el fichero completo; 88/90, 15/15 y 15/15 en el fast).
- Modo de pensamiento opcional: las etiquetas think se activan con `--think` o desde el botón de la interfaz web; por defecto responde de inmediato sin razonamiento explícito.
- Interfaz compatible con OpenAI mediante `serve gpt-oss-20b --open`, lo que permite integrarlo en aplicaciones existentes que hablen ese protocolo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente local de programación sin GPU: con el fichero completo (90/90 en tareas Python validadas por ejecución) puede generar y revisar scripts, funciones y consultas SQL en un portátil con 16 GB de RAM.
- Chat de escritorio privado: la aplicación para Mac y el servidor local ofrecen conversación en cinco idiomas sin enviar datos a la nube, útil para entornos con requisitos de confidencialidad.
- Sustitución de una API compatible con OpenAI en prototipos: el modo `serve` expone un endpoint estilo OpenAI que clientes y frameworks existentes pueden consumir sin cambios de código.
- Docencia y aprendizaje de matemáticas: el modo de pensamiento (etiquetas think) permite mostrar el razonamiento paso a paso antes de la respuesta, con un rendimiento de 36-38 de 40 cálculos en las pruebas del autor.
- Despliegue en equipos de bajo consumo o sin refrigeración activa: el MacBook Air M4 (16 GB, sin ventilador) alcanza entre 20 y 64 tokens por segundo, viable para uso interactivo con pausa entre preguntas.
- Evaluación de arquitecturas MoE con descarga desde SSD: los expertos pesan 13 MB cada uno, por lo que el modelo sirve para estudiar el impacto de la memoria disponible en latencia y throughput (17-36 tok/s con 8 GB, ~6 tok/s con 4 GB).
- Procesamiento por lotes de tareas de código y datos en local: las métricas de divergencia por dominio (0,008 en código, 0,007 en matemáticas y datos) respaldan su uso en generación semi-automática con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que el fichero "no fue probado con un examen" y aporta métricas propias de fidelidad y velocidad:

| Prueba | gpt-oss-20b.zdram | gpt-oss-20b-fast.zdram |
|---|---|---|
| Python (30 tareas x 3) | 90 de 90 | 88 de 90 |
| JavaScript (5 tareas x 3) | 15 de 15 | 15 de 15 |
| SQL (5 tareas x 3) | 15 de 15 | 15 de 15 |
| Cálculos (40) | 36 de 40 | 38 de 40 |
| Tokens por segundo (mediana) | 40 (rango 20-47) | 49 (rango 20-64) |

Fidelidad frente al original (fichero completo, 16 conversaciones no usadas en la creación):

| Aspecto | Divergencia | Coincidencia token más probable | Pérdida original | Pérdida fichero |
|---|---|---|---|---|
| Respuestas | 0,007 | 97,2 % | 1,306 | 1,306 |
| Prefijo (marcas, mensaje de sistema, pregunta) | 0,055 | 88,3 % | 5,180 | 5,219 |

Fidelidad del fichero fast frente al completo (3 850 tokens): divergencia global 0,013 y 96,1 % de coincidencia en el token más probable.

Rendimiento por límite de memoria (MacBook Air M4, 16 GB, 8 preguntas):

| Límite de memoria | Tokens por segundo | Primer token |
|---|---|---|
| 8 GB | 17-36, mediana 31 | 0,8 s |
| 6 GB | 8-23, mediana 13 | 1,5 s |
| 4 GB | ~6 | 1,8 s |

## Requisitos de hardware

- VRAM: no aplica; el modelo está diseñado para CPU y memoria unificada, con descarga de expertos desde SSD.
- RAM: el fichero completo (11,5 GB) cabe casi entero en un equipo de 16 GB; el fast (10,5 GB) requiere algo menos. Con 8 GB de límite se obtienen 17-36 tok/s; con 6 GB, 8-23 tok/s; con 4 GB, unos 6 tok/s.
- GPU recomendadas: no disponibles; no se menciona soporte de GPU.
- GPU de consumo: no procede en este formato; requiere el motor ZeroDRAM.
- Almacenamiento: SSD interno rápido obligatorio (cada experto pesa 13 MB y los no residentes se leen en tiempo de inferencia).
- Opciones de despliegue: aplicación Mac, CLI (`chat`, `serve --open`) y librería Python de ZeroDRAM 3.3 o superior (el fichero fast exige 3.8.1+). No compatible con llama.cpp, Ollama, vLLM, TGI ni Transformers.
- Latencia y throughput: primer token en 0,8 s con 8 GB de límite; 40 tok/s de mediana con el fichero completo y 49 tok/s con el fast en MacBook Air M4.
- Plataformas: macOS y Linux.

## Comparativa con modelos similares

| Modelo | Formato | Parámetros | Contexto | Licencia | Requisito clave |
|---|---|---|---|---|---|
| gpt-oss-20b-ZeroDRAM | Propietario .zdram | 21B totales (MoE) | No disponible | Apache-2.0 | ZeroDRAM 3.3+, RAM 8-16 GB, SSD rápido |
| Qwen3-30B-A3B-Instruct-2507-ZeroDRAM | Propietario .zdram | ~30B totales (MoE) | No disponible | No disponible | ZeroDRAM; el autor indica que es más rápido con poca memoria |
| Qwen4-35B-A3B-ZeroDRAM | Propietario .zdram | ~35B totales (MoE) | No disponible | No disponible | ZeroDRAM; también más rápido con poca memoria según el autor |
| openai/gpt-oss-20b (original) | Pesos HF estándar | 21B totales (MoE) | No disponible | Apache-2.0 | Runner estándar con suficiente VRAM/RAM |

Los dos modelos Qwen citados son los que el propio autor señala como más rápidos que gpt-oss-20b-ZeroDRAM cuando la memoria disponible es reducida (por ejemplo, por debajo de 6 GB).

## Limitaciones y advertencias

- No es el fichero original: los pesos fuera de expertos están redondeados a 6-9 bits y las entradas de matrices a 8 bits, de modo que las respuestas pueden diferir del modelo de OpenAI.
- Solo funciona con ZeroDRAM (3.3+, y 3.8.1+ para el fichero fast); no es portable a llama.cpp, Transformers, vLLM ni otros ecosistemas.
- El fichero fast sacrifica fidelidad en 87 expertos (1,6 bits por peso); para máxima calidad el autor recomienda el fichero completo.
- La primera versión del fichero fast (8 456 175 616 bytes) generaba programas incorrectos; hay que verificar el tamaño y descargar la versión de 10 544 218 112 bytes.
- Rendimiento muy dependiente de la memoria disponible y de la velocidad del SSD interno; con 4 GB de límite baja a ~6 tok/s.
- El modelo no ha sido evaluado con benchmarks estándar; las pruebas del autor son de tamaño reducido (30 tareas Python, 40 cálculos) y él mismo señala que las diferencias de 2 cálculos pueden ser azar.
- Riesgo de alucinación inherente a los modelos de lenguaje: no disponible información específica del autor.
- Idiomas cubiertos limitados a en, it, de, fr y es; no disponible cobertura del resto.
- Licencia Apache-2.0 heredada del original, con la USAGE_POLICY de OpenAI incluida en el repositorio; conviene revisar sus términos antes de uso comercial.
- No fabricado ni verificado por OpenAI; la calidad es responsabilidad del autor de la conversión.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zerodram/gpt-oss-20b-ZeroDRAM
- Modelo base original: https://huggingface.co/openai/gpt-oss-20b
- Repositorio ZeroDRAM: https://github.com/andreaaaaaaaaa11111/ZeroDRAM
- Aplicación para macOS: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/releases/latest/download/ZeroDRAM-mac.zip
- Documentación del fichero fast: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/large.md
- Resultados completos: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/blob/main/docs/results.md
- Conversor de pesos: https://github.com/andreaaaaaaaaa11111/ZeroDRAM/tree/main/large
- Qwen3-30B-A3B-ZeroDRAM: https://huggingface.co/dgjy/Qwen3-30B-A3B-Instruct-2507-ZeroDRAM
- Qwen4-35B-A3B-ZeroDRAM: https://huggingface.co/dgjy/Qwen4-35B-A3B-ZeroDRAM

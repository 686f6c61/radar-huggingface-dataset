# Ozomozyan/hkimi

## Resumen

hkimi (Hybrid Kimi) es un motor de inferencia no oficial escrito por el usuario Ozomozyan para ejecutar el modelo de texto completo Kimi K3.1 Pro (1,56 TB de pesos, 2,8 billones de parametros) en un unico PC con una GPU de 24 GB. El proyecto lee los pesos originales desde un SSD NVMe capa a capa y combina decodificacion especulativa con un drafter externo (Kimi-K3.1-Pro-DSpark, 5 GB) para reducir el numero de pasadas completas sobre el modelo.

El repositorio de Hugging Face no contiene pesos: es un espacio de distribucion de codigo, documentacion y resultados de medicion (tamano de repo 0,0 GB, 0 descargas, 3 likes, creado el 22 de noviembre de 2026 y actualizado el 28 de diciembre de 2026). La propuesta es relevante para desarrolladores e investigadores interesados en tecnicas de offload a SSD, decodificacion especulativa y ejecucion de modelos MoE de escala frontera en hardware de consumo, aunque el rendimiento medido es muy bajo (3,58 s/token, es decir, 0,28 tokens/s).

La licencia declarada es MIT y el idioma soportado declarado en la model card es ingles. El proyecto se marca explicitamente como no oficial y no esta afiliado a Moonshot AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (93 capas; en 92 de ellas cada token usa 16 de 896 expertos) |
| Parametros totales | 2,8 billones (2,8 T) en el modelo Kimi K3.1 Pro completo |
| Parametros activos | 16 de 896 expertos por capa y token (numero absoluto de parametros activos: no disponible) |
| Longitud de contexto | no disponible (se menciona un prompt de 2.605 tokens en las pruebas) |
| Tipos de cuantizacion | El motor carga pesos originales sin perdida ("packed without loss"); no se documentan formatos cuantizados alternativos |
| Idiomas soportados | Ingles (declarado en la model card); se prueba una pregunta en frances en el panel de rendimiento |
| Licencia | MIT |
| Formato de pesos | Pesos originales del modelo Kimi K3.1 Pro (1,56 TB descargados, 1,52 TB convertidos); formato concreto no disponible |

## Arquitectura y entrenamiento

hkimi no es un modelo entrenado, sino un motor de inferencia. Su diseno se apoya en tres mecanismos: lectura selectiva de expertos desde SSD (solo se cargan los expertos necesarios, con lectura anticipada, descompresion en GPU sin perdida y cache parcial de pesos compartidos en RAM), decodificacion especulativa con el drafter DSpark (que propone hasta siete tokens y Kimi los verifica en una sola pasada, descartando el resto en el primer error) y optimizaciones para ediciones de codigo y lotes (el lanzador detecta ediciones y Kimi verifica el codigo original como borrador mientras lee el prompt; en modo lote las preguntas comparten lecturas pero mantienen historiales separados).

Los datos de entrenamiento del modelo subyacente Kimi K3.1 Pro (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada. Tampoco se documentan innovaciones del modelo en si, solo del motor: offload a SSD, especulacion con drafter y decodificacion por "sweeps" (pasadas completas por las 93 capas).

## Capacidades

- Generacion de texto en ingles con el modelo completo Kimi K3.1 Pro (2,8 T de parametros).
- Razonamiento y resolucion de problemas aritmeticos (se incluye un prompt de "arithmetic word problem" en el panel de pruebas).
- Generacion y edicion de codigo: correccion de bugs, escritura de funciones Python y edicion de archivos (11 ediciones de archivo y una edicion de CSV en las mediciones).
- Resumen de parrafos y explicacion de conceptos.
- Redaccion creativa (cuento corto en el panel de pruebas).
- Procesamiento de prompts largos (se midio un prompt de 2.605 tokens, con 466 segundos de lectura en la version original del motor).
- Procesamiento por lotes: 8 prompts en 16m 47s (46% menos tiempo que en serie) y un prototipo con 16 respuestas en 25m 52s a 1,50 s/token.
- Niveles de "thinking" y presets de chat en la version R4.1 (la model card menciona etiquetas think y niveles de razonamiento).
- Multi-turno y edicion asistida con deteccion automatica de ediciones.
- No se documentan capacidades de vision, audio ni tool calling.

## Casos de uso

- Evaluacion de tecnicas de offload a SSD: investigadores que quieran medir el impacto de la lectura selectiva de expertos, la cache en RAM y la descompresion en GPU sobre un MoE de 2,8 T, usando hkimi como banco de pruebas reproducible con una RTX 4090.
- Experimentacion con decodificacion especulativa: el proyecto publica tasas de aceptacion del drafter (39 conjeturas aceptadas en una correccion de bug, 26 en un cuento), lo que permite estudiar como varia la aceptacion segun el tipo de tarea.
- Edicion de codigo en local sin servicios en la nube: el preset de edicion verifica el codigo original como borrador mientras lee el prompt; util para entornos con requisitos de privacidad estrictos, a costa de tiempos de minutos por edicion.
- Procesamiento por lotes de preguntas independientes: el modo lote comparte lecturas de SSD entre preguntas y reduce el tiempo total un 46% frente a la ejecucion en serie, adecuado para tareas offline de analisis o generacion masiva donde la latencia no es critica.
- Docencia y divulgacion sobre inferencia de modelos frontera: el proyecto documenta exhaustivamente cada medicion (velocidad por tipo de tarea, consumo de memoria, temperatura del SSD, limites de PCIe), lo que lo convierte en material didactico sobre cuellos de botella de memoria y E/S.
- Comparacion de motores de inferencia: la model card incluye una tabla comparativa con otros proyectos (Moonshine) que ejecutan Kimi a gran escala en una sola maquina, util para decidir que enfoque adoptar segun el hardware disponible.
- Pruebas de estres de almacenamiento: el motor monitoriza la temperatura del SSD (ralentiza lecturas a 60 °C y pausa a 70 °C), lo que permite estudiar el comportamiento termico de NVMe bajo cargas sostenidas de lectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K) en la informacion disponible. Si se publican mediciones de velocidad del motor en una RTX 4090 con Core Ultra 9 285K y SSD Samsung 9100 PRO:

| Tipo de pregunta | Segundos por token (noviembre → R4) | 300 palabras estimadas | Primer token tras |
|---|---:|---:|---:|
| Corregir un bug | 4,7 → 2,77 | 31 → 18 min | 100 → 71 s |
| Resumir un parrafo | 4,7 → 2,78 | 31 → 19 min | 140 → 101 s |
| Escribir una funcion Python | 4,9 → 2,87 | 33 → 19 min | 74 → 52 s |
| Explicar un concepto | 5,6 → 3,31 | 37 → 22 min | 73 → 53 s |
| Problema aritmetico | 6,4 → 3,75 | 43 → 25 min | 90 → 65 s |
| Lista de consejos | 6,6 → 4,06 | 44 → 27 min | 66 → 48 s |
| Pregunta en frances | 6,8 → 4,18 | 45 → 28 min | 67 → 48 s |
| Cuento corto | 8,1 → 4,94 | 54 → 33 min | 65 → 47 s |
| **Media** | **6,0 → 3,58** | **40 → 24 min** | **84 → 61 s** |

| Version del motor | Segundos por token | Espera total para 8 respuestas |
|---|---:|---:|
| Motor original | 5,92 (estimado) | 46m 01s |
| R3 | 3,69 | 31m 24s |
| R4 | 3,58 | 31m 01s |
| R4 con lecturas limitadas a 7,4 GB/s | 4,07 | 35m 30s |

| Tarea | Antes | R4 | Tiempo ahorrado |
|---|---:|---:|---:|
| 11 ediciones de archivo | 66m 49s (R3) | 56m 48s | 15% |
| Una edicion de CSV | 6m 33s (R3) | 3m 27s | 47% |
| 8 prompts | 31m 01s (R4, en serie) | 16m 47s en lote | 46% |

## Requisitos de hardware

- GPU: 24 GB de VRAM; pico medido de 20,5 GiB en una RTX 4090. El proyecto esta orientado a una unica GPU de 24 GB.
- RAM: 64 GB recomendados; pico medido de 43,5 GiB para hkimi (unos 60 GiB utilizables).
- Almacenamiento: SSD NVMe de 2 TB con eliminacion de la descarga original (1,56 TB descargados, 1,52 TB convertidos). Para conservar ambas copias se necesitan 3,2 TB mas espacio de trabajo.
- CPU: Core Ultra 9 285K en las pruebas de referencia.
- Sistema operativo: Linux.
- GPU consumer: si cabe en una RTX 4090 (24 GB); no se documentan otros modelos de GPU.
- Opciones de despliegue: motor propio hkimi (requiere CUDA); se menciona Qwen2.5-Coder-7B como drafter auxiliar para ediciones. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 3,58 s/token de media (0,28 tokens/s); primer token tras 84 s de media antes de R4 y 61 s con R4. Un prompt de 2.605 tokens tardo 466 s en leerse con el motor original.
- Throughput: 0,28 tokens/s en serie; 1,50 s/token con un prototipo en lote de 16 respuestas.
- Estimaciones del autor: 3,2-3,3 s/token con mejor refrigeracion del SSD; con el motor original, 12 s/token a 3,5 GB/s (PCIe 3.0) y 4-5 s/token a 14 GB/s (PCIe 5.0).
- Advertencia termica: el motor ralentiza las lecturas a 60 °C y pausa a 70 °C o antes segun el SSD; en la prueba R4 se ralentizaron las lecturas durante el 75% del tiempo.

## Comparativa con modelos similares

| Proyecto | Pesos | Tokens/s | 300 palabras | Notas |
|---|---|---:|---:|---|
| hkimi R4 | Originales, empaquetados sin perdida | 0,28 | 24 min | Medido en RTX 4090 con SSD Samsung 9100 PRO |
| Moonshine | no disponible | no disponible | no disponible | Proyecto comparable listado en la model card; la informacion se corta en la fuente |

No hay datos suficientes en la informacion proporcionada para comparar con modelos de la misma familia (Kimi K3.1 Pro en otros motores) ni con alternativas de parametros similares.

## Limitaciones y advertencias

- Proyecto no oficial: no esta afiliado a Moonshot AI ni a los autores del modelo; la calidad y estabilidad del motor no estan garantizadas por el fabricante del modelo.
- Rendimiento muy bajo: 0,28 tokens/s de media implica unos 24 minutos para 300 palabras y 61 segundos hasta el primer token; no es apto para uso interactivo.
- El repositorio no contiene pesos (0,0 GB): el usuario debe descargar los 1,56 TB del modelo original y 5 GB del drafter por separado.
- Requisitos de almacenamiento muy altos: 2 TB de NVMe como minimo y 3,2 TB si se conservan ambas copias.
- Dependencia termica del SSD: el rendimiento depende de la refrigeracion; la model card advierte de que otros programas pueden calentar el disco.
- Consumo de RAM elevado: 43,5 GiB de pico y unos 60 GiB utilizables, con incrementos en prompts largos y lotes.
- Riesgo de alucinacion: no se documenta evaluacion de calidad del modelo en la informacion disponible, por lo que no hay datos para acotarlo.
- Idiomas: la model card declara solo ingles; la prueba en frances no confirma cobertura multilingue sistematica.
- Estado de la version R4.1: el autor indica que no la ha probado sobre el modelo completo.
- Restricciones de licencia: el repositorio declara MIT, pero no se detallan las condiciones de la licencia del modelo subyacente Kimi K3.1 Pro ni del drafter DSpark, que deben revisarse antes de un uso comercial.
- Sin soporte documentado de tool calling, agentes ni vision.
- Temperatura y potencia: el motor limita lecturas por temperatura, lo que puede alargar los tiempos de mas de lo indicado en las tablas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ozomozyan/hkimi
- Modelo base Kimi K3.1 Pro: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Drafter Kimi K3.1-Pro-DSpark: https://huggingface.co/Inferact/Kimi-K3.1-Pro-DSpark
- Documentacion de la version R4.1: https://huggingface.co/Ozomozyan/hkimi/blob/main/docs/r4.md
- Arquitectura del motor: https://huggingface.co/Ozomozyan/hkimi/blob/main/docs/architecture.md
- Funcionamiento de DSpark: https://huggingface.co/Ozomozyan/hkimi/blob/main/docs/drafter.md
- Detalles del modelo: https://huggingface.co/Ozomozyan/hkimi/blob/main/docs/model-facts.md
- Mediciones anteriores: https://huggingface.co/Ozomozyan/hkimi/blob/main/docs/acceleration.md
- Panel de pruebas R4: https://huggingface.co/Ozomozyan/hkimi/blob/main/docs/r4-panel.json
- Proyecto Moonshine (mencionado como alternativa): https://github.com/outerreac (enlace incompleto en la informacion disponible)

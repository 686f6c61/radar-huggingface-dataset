# Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit

## Resumen

Qwen3-Coder-30B-A3B-Instruct-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo Qwen3-Coder-30B-A3B-Instruct, desarrollado originalmente por el equipo Qwen de Alibaba. La conversion la publica Outlier-Ai, un equipo que empaqueta modelos para su ejecucion local en Apple Silicon a traves de su aplicacion Outlier para macOS. El objetivo es permitir que un modelo de codigo de 30.500 millones de parametros totales se ejecute en un Mac con memoria unificada, sin GPU dedicada ni conexion a la nube.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 30.532.122.624 parametros totales y activacion dispersa: la variante A3B indica que se activan aproximadamente 3.000 millones de parametros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. Esta especializado en generacion de codigo, completado de codigo, uso de herramientas (function calling) y flujos agenticos, y soporta 15 idiomas segun los metadatos del repositorio.

La relevancia de esta ficha concreta es practica: el repositorio ocupa 17,2 GB en disco y se distribuye como safetensors MLX de 4 bits con grupo de cuantizacion de tamano 64 y simetria, compatible con mlx-lm 0.31.x. Esto lo convierte en una opcion viable para desarrolladores que quieren un asistente de codigo privado y offline en un MacBook Pro, Mac Studio o Mac mini con suficiente memoria unificada. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), conversion MLX 4-bit |
| Parametros totales | 30.532.122.624 |
| Parametros activos | Aproximadamente 3.000 millones por token (designacion A3B) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit MLX, grupo de tamano 64, simetrica |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX 4-bit), con config.json, tokenizer y chat_template.jinja |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer con mezcla de expertos (MoE) identificado en los metadatos como qwen3_moe. El modelo base Qwen3-Coder-30B-A3B-Instruct emplea enrutamiento disperso: de los 30.500 millones de parametros totales solo se activan alrededor de 3.000 millones por token, lo que permite un throughput alto con un coste de computo por token mucho menor que un modelo denso equivalente. Esta conversion no modifica la arquitectura ni los pesos originales, solo el formato en disco: los pesos se almacenan como safetensors MLX de 4 bits con grupo de cuantizacion de 64 y esquema simetrico, y se incluye la plantilla de chat propia del modelo base.

No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si el modelo base paso por fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas especificas del entrenamiento en esta ficha. Lo que si es relevante a nivel de ingenieria es el proceso de cuantizacion: la conversion a 4 bits reduce el peso en disco hasta los 17,2 GB del repositorio, lo que hace manejable el modelo en equipos con memoria unificada de 24 GB o superior, a costa de una perdida de precision que el autor no cuantifica en la model card.

## Capacidades

- Generacion de codigo en multiples lenguajes, con soporte explicito para completado de codigo y generacion a partir de instrucciones.
- Razonamiento sobre codigo: refactorizacion, deteccion de errores y explicacion de fragmentos, segun los ejemplos de la model card (comprobacion de primos en Python, consulta SQL con joins y agregaciones, refactorizacion con identificacion de un bug).
- Uso de herramientas y function calling, etiquetado en el repositorio como tool-use y function-calling.
- Flujos agenticos y razonamiento multi-paso, etiquetado como agentic.
- Capacidades conversacionales multi-turno mediante chat_template.jinja.
- Soporte multilingue en 15 idiomas, incluido el castellano.
- Ejecucion completamente local y offline en Apple Silicon, sin API keys ni limites de uso.
- No se documentan capacidades de vision ni de audio en la informacion proporcionada.

## Casos de uso

- Asistente de codigo privado en el portatil: un desarrollador puede cargar el modelo con mlx-lm o con la app Outlier y trabajar sin conexion, de modo que el codigo propietario nunca sale del equipo. Es adecuado por su licencia Apache 2.0 y por el tamano de 17,2 GB, que cabe en un MacBook Pro con memoria unificada alta.
- Completado de codigo en el editor: el modelo puede integrarse en un flujo local tipo plugin que envie el contexto del fichero y reciba la continuacion. La naturaleza MoE con 3.000 millones de parametros activos reduce la latencia por token frente a un denso de 30B.
- Generacion de consultas SQL y transformacion de datos: los ejemplos de la model card incluyen consultas con joins y agregaciones sobre ventanas temporales, un caso tipico de analistas que trabajan con datos sensibles y prefieren no enviarlos a una API externa.
- Refactorizacion y revision de codigo: el modelo puede recibir un fragmento y devolver una version reescrita con un bug identificado, util en revisiones previas a un pull request o en tareas de limpieza de deuda tecnica.
- Automatizacion agentica con herramientas: gracias al soporte de function calling, puede encadenarse en un bucle de agente que llame a funciones locales (lectura de ficheros, ejecucion de tests, consultas a una base de datos) sin salir del Mac.
- Prototipado rapido de scripts en multiples lenguajes: con 15 idiomas de interfaz y un modelo afinado para codigo, sirve para generar utilidades de linea de comandos, scripts de automatizacion o tests unitarios en un entorno de desarrollo local.
- Docencia y aprendizaje de programacion: al ejecutarse offline y sin coste por token, permite a estudiantes experimentar con un modelo de codigo de gran tamano en su propio equipo sin depender de creditos de API.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la etiqueta humaneval y remite a outlier.host/benchmarks para cifras con procedencia completa, pero no incluye numeros concretos en el repositorio. No se inventan valores.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repositorio ocupa 17,2 GB, por lo que se recomienda un minimo de 24 GB de memoria unificada para dejar margen al contexto y a la cache KV; 32 GB o mas es lo aconsejable para contextos largos.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra). No esta pensado para GPU NVIDIA ni AMD.
- Equipos objetivo segun las etiquetas del repositorio: MacBook Air, MacBook Pro, Mac mini y Mac Studio con chip de la serie M.
- Cabe en GPU de consumo: si, en el sentido de que cabe en Macs de consumo con memoria unificada suficiente; no aplica a GPU discretas de consumo.
- Opciones de despliegue: mlx-lm 0.31.x (linea de comandos y API de Python), la aplicacion Outlier para macOS (cask disponible via Homebrew) y cualquier herramienta compatible con MLX que cargue safetensors MLX 4-bit.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a outlier.host/benchmarks para medidas de tokens por segundo en Macs de la serie M.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato y disponibilidad |
|---|---|---|---|---|
| Qwen3-Coder-30B-A3B-Instruct-MLX-4bit (esta ficha) | 30,5B totales, ~3B activos | no disponible | Apache 2.0 | MLX 4-bit safetensors, 17,2 GB, solo Apple Silicon |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (base) | 30,5B totales, ~3B activos | no disponible | Apache 2.0 | Pesos originales en safetensors, multiplataforma |
| Outlier-Quick-26B-MLX-4bit | no disponible | no disponible | no disponible | MLX 4-bit, Apple Silicon |
| Outlier-Core-27B-MLX-4bit | no disponible | no disponible | no disponible | MLX 4-bit, Apple Silicon |

La comparativa mas directa es con el modelo base sin cuantizar: misma arquitectura, mismos parametros y misma licencia, pero con pesos en mayor precision y mayor requisito de memoria, lo que lo hace menos practico en equipos Apple Silicon de gama media. Frente a las otras conversiones de Outlier (Quick 26B y Core 27B), esta ficha se distingue por estar especializada en codigo y uso de herramientas, mientras que las otras no declaran esa especializacion en la informacion disponible. No se dispone de datos de rendimiento comparado para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce perdida de precision respecto al modelo base; el autor no documenta la degradacion en benchmarks ni en tareas de codigo.
- Riesgo de alucinacion inherente a los modelos de lenguaje, especialmente en APIs, librerias y funciones poco comunes; conviene validar el codigo generado con tests.
- No se documenta la longitud de contexto soportada en esta ficha, lo que impide garantizar el comportamiento en contextos largos.
- El modelo esta empaquetado exclusivamente para Apple Silicon con MLX; no es utilizable en GPU NVIDIA, AMD ni en servidores x86 convencionales.
- Aunque la licencia es Apache 2.0, se recomienda consultar la model card del modelo base Qwen/Qwen3-Coder-30B-A3B-Instruct para conocer los terminos canonicos y cualquier restriccion adicional de uso.
- El soporte de 15 idiomas no implica calidad uniforme; no hay evaluaciones publicadas por idioma en la informacion disponible.
- La model card indica que las cifras mencionadas provienen de experimentos internos y no de las pruebas de release del equipo, por lo que deben tratarse con cautela.
- La aplicacion Outlier se distribuye como software de macOS arm64; el modelo puede cargarse tambien con mlx-lm sin depender de la app, pero el ecosistema de herramientas es mas reducido que el de llama.cpp o vLLM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Aplicacion Outlier: https://outlier.host/
- Benchmarks de Outlier: https://outlier.host/benchmarks
- Outlier-Nano-4B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier-Lite-9B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier-Quick-26B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier-Core-27B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Qwen3-14B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen3-14B-MLX-4bit
- Qwen3-8B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen3-8B-MLX-4bit
- Qwen3-32B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen3-32B-MLX-4bit

# omko-ai/Qwen4-35B-A3B-QNN

## Resumen

Qwen4-35B-A3B-QNN es una compilación cuantizada a 2 bits del modelo Qwen4-35B-A3B (35B de parámetros totales, arquitectura MoE) realizada por omko-ai y optimizada para ejecutarse en la NPU Hexagon del SoC Snapdragon 8 Elite Gen 5 (SM8850), presente en teléfonos Android de gama alta. El problema que resuelve es la imposibilidad práctica de ejecutar un modelo MoE de 35B en un dispositivo móvil: mediante cuantización agresiva y compilación para QAIRT, el build ocupa 12,2 GB y alcanza un pico de memoria de 10,5 GB, con una velocidad de generación de 17,6 tokens por segundo directamente en la NPU del teléfono.

La relevancia de esta ficha reside en que demuestra que la inferencia local de modelos de gran tamaño en hardware móvil de consumo ya es viable con una pérdida de calidad controlada: según el autor, el build conserva el mismo token de nivel superior que el modelo original en el 86,9% de los casos, con una divergencia KL media de 0,189, frente a otros builds de 2 bits de tamaño similar. El modelo base Qwen4-35B-A3B es un MoE de la familia Qwen4 desarrollado por el equipo Qwen, con capacidad multimodal de entrada (texto e imágenes), aunque esta compilación concreta acepta únicamente texto.

El repositorio incluye el modelo, la herramienta `omko` empaquetada como wheel de Python (que incorpora el runtime para el teléfono), los ficheros de licencia y un `config.json` con el sha256 de cada fichero. La licencia es OOML (Omko Open Model License), propia del autor, y el runtime de Qualcomm (QAIRT 2.51.200) debe obtenerse por separado desde el centro de software de Qualcomm, ya que su licencia no permite la redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), compilado para NPU Hexagon (Qualcomm) |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | A3B (aproximadamente 3B activos por token, segun la nomenclatura del modelo base) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | 2 bits (build omko-2bit); el repo GGUF hermano ofrece IQ2_XS a Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | OOML (Omko Open Model License) |
| Formato de pesos | Formato propietario para QNN/QAIRT (libreria `qnn`); no safetensors ni GGUF en este repo |
| Tamano del modelo | 12,2 GB (sin contar la tabla de embeddings n-gram de 11,5 GB) |
| Memoria pico | 10,5 GB |
| Runtime | QAIRT 2.51.200 |
| Hardware objetivo | Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon |
| Entrada | Solo texto (el modelo original tambien acepta imagenes) |
| Velocidad de generacion | 17,6 tokens/s en NPU |
| Primer token | 49,69 s para un prompt de 2.000 tokens |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 35B parámetros totales y aproximadamente 3B activos por token, según la convención de nomenclatura A3B del equipo Qwen. Esta compilación no reentrena el modelo: aplica cuantización a 2 bits de los pesos y los compila para el runtime QAIRT de Qualcomm, de modo que la inferencia se ejecuta en la NPU Hexagon del Snapdragon 8 Elite Gen 5 en lugar de en CPU o GPU. El proceso de cuantización es propio (omko-2bit) y se evaluó comparando la coincidencia del token de nivel superior y la divergencia KL frente al modelo original en BF16 sobre 854.335 tokens generados a partir de 600 prompts de dominios públicos de chat, código, uso de herramientas, matemáticas y multilingüe, sin que esos prompts se usaran para construir ni seleccionar los builds.

No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, etapas de RLHF o DPO) en la información proporcionada. La innovación técnica destacable de esta compilación es la consecución de una velocidad de 17,6 tokens/s en NPU móvil con un modelo MoE de 35B, algo que otros builds de 2 bits no logran en el mismo hardware (el build de Unsloth UD-IQ2_XS, por ejemplo, se queda en 0,8 tokens/s según la tabla del autor). El repositorio incluye además una tabla de embeddings n-gram de 11,5 GB que todos los builds comparten y que no se contabiliza en los tamaños indicados.

## Capacidades

- Generación de texto conversacional en el dispositivo, sin conexión a servicios en la nube.
- Razonamiento y respuesta multi-turno dentro de una ventana de contexto de 16.384 tokens.
- Capacidad de código y matemáticas heredada del modelo base Qwen4-35B-A3B, aunque degradada por la cuantización a 2 bits.
- Soporte de tool calling y function calling heredado del modelo base (el autor evaluó el build con prompts de uso de herramientas).
- Capacidades multilingües del modelo base, si bien los idiomas concretos no están documentados en esta ficha.
- Ejecución exclusivamente en la NPU Hexagon del Snapdragon 8 Elite Gen 5 mediante el runtime QAIRT 2.51.200.
- Entrada solo texto: no procesa imágenes, a diferencia del modelo original.

## Casos de uso

- Asistente conversacional offline en el teléfono: el modelo puede mantener conversaciones multi-turno con hasta 16.384 tokens de contexto sin enviar datos a la nube, lo que resulta adecuado para aplicaciones de privacidad estricta o entornos sin conectividad.
- Automatización de tareas de agente en movilidad: gracias al soporte de tool calling heredado, puede orquestar llamadas a funciones locales (calendario, contactos, APIs del sistema) desde una app Android que invoque el runtime omko.
- Generación y revisión de código en el dispositivo: un desarrollador puede consultar fragmentos de código o generar borradores desde el propio teléfono, con la ventaja de no depender de una conexión y de mantener el código en local.
- Procesamiento de documentos largos en local: con 16.384 tokens de contexto puede resumir o extraer información de informes, correos o transcripciones almacenadas en el dispositivo, sin salir del terminal.
- Prototipado e investigación en IA en el borde: investigadores que estudian cuantización extrema o inferencia en NPU pueden usar este build como referencia reproducible para medir calidad (KLD, coincidencia de token) y latencia en hardware móvil real.
- Aplicaciones de asistencia en campo: técnicos o personal sanitario en zonas sin cobertura pueden disponer de un asistente de consulta sobre manuales o protocolos precargados, con la latencia de 17,6 tokens/s como referencia de interactividad aceptable.
- Demostraciones y evaluación de modelos Qwen4 en móvil: equipos que quieran comparar el rendimiento del modelo base frente a su versión cuantizada pueden usar este repo junto con el build GGUF hermano para contrastar calidad y velocidad entre plataformas.

## Benchmarks y rendimiento

El autor publica una comparativa de calidad y velocidad frente a otros seis builds de baja precisión del mismo modelo base, medida sobre 854.335 tokens (600 prompts de chat, código, uso de herramientas, matemáticas y multilingüe). Los tamaños excluyen la tabla de embeddings n-gram de 11,5 GB común a todos los builds.

| Build | Tamano (GB) | Mismo token superior | KLD media | Velocidad (tok/s) |
|---|---|---|---|---|
| bartowski IQ2_XS | 12,1 | 80,3% | 0,421 | no disponible |
| omko-2bit (este build) | 12,2 | 86,9% | 0,189 | 17,6 |
| Unsloth UD-IQ2_XS | 13,0 | 85,5% | 0,223 | 0,8 |
| ISTA IQ2_S | 13,4 | 84,8% | 0,274 | no disponible |
| bartowski IQ2_M | 14,0 | 83,6% | 0,310 | no disponible |
| Unsloth UD-IQ2_S | 14,0 | 86,8% | 0,185 | no disponible |
| ISTA Q2_K_XL | 14,5 | 86,8% | 0,212 | no disponible |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La latencia de primer token es de 49,69 s para un prompt de 2.000 tokens.

## Requisitos de hardware

- Dispositivo: teléfono Android con SoC Snapdragon 8 Elite Gen 5 (SM8850) y NPU Hexagon; es el único hardware soportado por este build.
- Memoria: pico de 10,5 GB durante la inferencia; el modelo ocupa 12,2 GB (más 11,5 GB de tabla de embeddings n-gram compartida, según la model card).
- Almacenamiento: 31,2 GB de repositorio, que se descargan en la caché de Hugging Face y se instalan en `/data/local/tmp/omko` del teléfono.
- Entorno: ordenador con Linux, macOS o Windows y `adb`, con depuración USB activada en el teléfono, `pipx` y el CLI de Hugging Face.
- Runtime: QAIRT 2.51.200 de Qualcomm, que debe descargarse por separado desde el centro de software de Qualcomm (su licencia no permite redistribuirlo).
- Despliegue: herramienta `omko` (wheel de Python `omko-0.2.0-py3-none-any.whl`) con los comandos `omko chat`, `omko device install` y `omko doctor`; no es compatible con vLLM, llama.cpp, Ollama ni TGI en este repositorio (para GPU, CPU y Mac existe el build GGUF hermano).
- Throughput: 17,6 tokens/s de generación en NPU; primer token en 49,69 s para 2.000 tokens de prompt.
- No cabe en GPU de consumo convencional mediante este build; requiere el hardware móvil indicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (mismo token / KLD) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| omko-2bit (este build) | 35B MoE (3B activos) | 16.384 | 86,9% / 0,189 | OOML | Hugging Face, requiere QAIRT y Snapdragon 8 Elite Gen 5 |
| Unsloth UD-IQ2_S | 35B MoE (3B activos) | no disponible | 86,8% / 0,185 | no disponible | Hugging Face (GGUF) |
| ISTA Q2_K_XL | 35B MoE (3B activos) | no disponible | 86,8% / 0,212 | no disponible | Hugging Face (GGUF) |
| bartowski IQ2_XS | 35B MoE (3B activos) | no disponible | 80,3% / 0,421 | no disponible | Hugging Face (GGUF) |

Los tres builds alternativos son cuantizaciones GGUF del mismo modelo base Qwen4-35B-A3B, por lo que comparten arquitectura y número de parámetros; la diferencia principal es la plataforma de ejecución (este build está atado a la NPU del Snapdragon 8 Elite Gen 5, mientras que los GGUF funcionan en GPU, CPU y Mac mediante llama.cpp). En calidad medida, Unsloth UD-IQ2_S y ISTA Q2_K_XL igualan o superan ligeramente a este build en KLD, pero no ofrecen la velocidad de 17,6 tokens/s en NPU móvil.

## Limitaciones y advertencias

- Cuantización a 2 bits: la pérdida de calidad es medible (86,9% de coincidencia de token superior y KLD de 0,189 frente al BF16), por lo que no es adecuado para tareas que exijan la fidelidad del modelo original.
- Entrada solo texto: no procesa imágenes, aunque el modelo base Qwen4-35B-A3B sí es multimodal.
- Contexto limitado a 16.384 tokens, inferior al del modelo original.
- Hardware restringido: solo funciona en Snapdragon 8 Elite Gen 5 con QAIRT 2.51.200; no hay soporte para GPU, CPU ni otros SoC en este repositorio.
- Dependencia de software propietario: el runtime QAIRT de Qualcomm no se redistribuye y debe descargarse aparte, con las condiciones de licencia de Qualcomm.
- Licencia OOML propia del autor: es necesario revisar el fichero LICENSE del repositorio para conocer las restricciones de uso comercial, que no se detallan en la información disponible.
- Riesgo de alucinación inherente al modelo base, agravado por la cuantización agresiva; no se han publicado evaluaciones de sesgos en la información disponible.
- Idiomas soportados no documentados en esta ficha; la cobertura multilingüe depende del modelo base y puede degradarse con la cuantización.
- Primer token lento (49,69 s para 2.000 tokens de prompt), lo que limita su uso en escenarios de baja latencia con prompts largos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-QNN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GGUF hermano: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Equipo Qwen: https://huggingface.co/Qwen
- Centro de software de Qualcomm (QAIRT): https://softwarecenter.qualcomm.com/

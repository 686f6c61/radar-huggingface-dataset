# omko-ai/Qwen4-35B-A3B-QNN

## Resumen

Qwen4-35B-A3B-QNN es una compilacion cuantizada a 2 bits del modelo Qwen4-35B-A3B (35B parametros totales, arquitectura MoE) realizada por omko-ai, orientada especificamente a la NPU Hexagon del SoC Snapdragon 8 Elite Gen 5 (SM8850) de Qualcomm. El problema que resuelve es ejecutar un modelo de 35B parametros en un telefono movil: mediante una cuantizacion agresiva a 2 bits y la compilacion para la NPU del dispositivo, el modelo ocupa 12,2 GB de pesos y alcanza un pico de 9,5 GB de memoria, con una velocidad de generacion de 24,3 tokens/s.

La relevancia actual reside en la creciente demanda de inferencia local en dispositivos moviles sin depender de la nube, y en la demostracion de que un MoE de 35B puede correr en hardware de consumo movil con una degradacion de calidad controlada (86,9% de coincidencia en el token superior y KLD medio de 0,189 respecto al modelo original). El runtime es QAIRT 2.51.200 de Qualcomm y la herramienta de despliegue es `omko`, distribuida como paquete pip.

El modelo base es de la familia Qwen4 del equipo Qwen. Esta compilacion concreta solo acepta entrada de texto (el original tambien procesa imagenes) y esta limitada a 16.384 tokens de contexto. La licencia es OOML (no comercial, segun la model card), lo que condiciona su uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del modelo base Qwen4-35B-A3B, compilada para NPU Hexagon |
| Parametros totales | 35B (modelo base) |
| Parametros activos | no disponible (el modelo base es A3B, pero el dato exacto de activos no se detalla en la informacion proporcionada) |
| Longitud de contexto | 16.384 tokens |
| Tipos de cuantizacion | 2 bits (omko-2bit); el repo GGUF hermano ofrece IQ2_XS a Q4_K_M |
| Idiomas soportados | no disponible |
| Licencia | OOML (other) |
| Formato de pesos | `weights.bin` propietario + ficheros compilados por chip; runtime QNN/QAIRT |
| Tamano del repo | 24,4 GB (pesos del modelo: 12,2 GB; tabla de embeddings n-gram: 11,5 GB) |
| Memoria pico | 9,5 GB |
| Hardware objetivo | Snapdragon 8 Elite Gen 5 (SM8850), NPU Hexagon |
| Runtime | QAIRT 2.51.200 |
| Velocidad de generacion | 24,3 tokens/s |
| Primer token | 18,31 s para un prompt de 2.000 tokens |
| Entrada | Solo texto |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura de mezcla de expertos (MoE) de 35B parametros totales. Esta compilacion concreta no reentrena el modelo: aplica una cuantizacion a 2 bits (denominada omko-2bit) sobre los pesos originales y los compila para la NPU Hexagon del Snapdragon 8 Elite Gen 5 mediante el runtime QAIRT 2.51.200 de Qualcomm. Los pesos se almacenan en un unico fichero `weights.bin` compartido entre chips, mientras que cada chip dispone de un fichero propio con codigo compilado.

La innovacion tecnica principal es la calidad de la cuantizacion a 2 bits: segun la model card, esta build logra un 86,9% de coincidencia en el token superior y un KLD medio de 0,189 respecto al modelo original, superando en calidad a otras builds de 2 bits como bartowski IQ2_XS (80,3%, KLD 0,421) o Unsloth UD-IQ2_XS (85,5%, KLD 0,223), con un tamano comparable (12,2 GB frente a 12,1 y 13,0 GB respectivamente). No se detallan en la informacion proporcionada los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, si hubo RLHF o DPO).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo heredados del modelo base Qwen4-35B-A3B.
- Entrada exclusivamente de texto: la compilacion QNN no procesa imagenes, a diferencia del modelo original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (thinking mode, vision, audio): no disponible; solo se confirma entrada de texto.
- Ejecucion local en dispositivo movil sin conexion a la nube.

## Casos de uso

- Asistente conversacional offline en telefono movil: el modelo corre integramente en la NPU del Snapdragon 8 Elite Gen 5 con 9,5 GB de memoria pico y 24,3 tokens/s, lo que permite mantener conversaciones multi-turno sin conexion de red ni envio de datos a servidores externos.
- Procesamiento de documentos en el dispositivo: con 16.384 tokens de contexto puede resumir, extraer informacion o responder preguntas sobre textos de hasta aproximadamente 12.000 palabras sin salir del telefono, util en entornos con requisitos de privacidad.
- Generacion de codigo asistida en movilidad: hereda la capacidad de codigo del modelo base y permite autocompletar o explicar fragmentos en un telefono, aunque el contexto de 16K limita el tamano de los ficheros que se pueden pasar completos.
- Prototipado de aplicaciones de IA on-device: desarrolladores que quieran validar flujos de inferencia local en Android pueden usar `omko` y este repo como referencia de integracion con QAIRT y la NPU Hexagon.
- Demostraciones y evaluacion de cuantizacion extrema: investigadores que estudien el impacto de la cuantizacion a 2 bits pueden comparar esta build (KLD 0,189) con las alternativas listadas en la model card sobre el mismo modelo base.
- Asistencia en entornos sin conectividad: escenarios de campo, viajes o zonas con red limitada donde se necesita un modelo de razonamiento de 35B sin depender de infraestructura cloud.
- Traduccion y redaccion local: si el modelo base conserva sus capacidades multilingues (no confirmadas para esta build), podria usarse para traduccion y reescritura de textos en el dispositivo; conviene verificar el comportamiento real antes de production.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad respecto al modelo original y velocidad de generacion, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Se presentan los datos disponibles:

| Build | Tamano (GB) | Coincidencia token superior | KLD medio | Velocidad (tok/s) |
|---|---|---|---|---|
| bartowski IQ2_XS | 12,1 | 80,3% | 0,421 | no disponible |
| omko-2bit (esta build) | 12,2 | 86,9% | 0,189 | 24,3 |
| Unsloth UD-IQ2_XS | 13,0 | 85,5% | 0,223 | 0,8 |
| ISTA IQ2_S | 13,4 | 84,8% | 0,274 | no disponible |
| bartowski IQ2_M | 14,0 | 83,6% | 0,310 | no disponible |
| Unsloth UD-IQ2_S | 14,0 | 86,8% | 0,185 | no disponible |
| ISTA Q2_K_XL | 14,5 | 86,8% | 0,212 | no disponible |

Los tamanos excluyen la tabla de embeddings n-gram de 11,5 GB que comparten todas las builds. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Dispositivo objetivo: telefono Android con SoC Snapdragon 8 Elite Gen 5 (SM8850) y NPU Hexagon.
- Memoria pico en dispositivo: 9,5 GB; pesos del modelo: 12,2 GB (mas 11,5 GB de tabla de embeddings n-gram).
- Almacenamiento: el repositorio completo ocupa 24,4 GB; la instalacion se realiza en `/data/local/tmp/omko` del telefono.
- No cabe en GPU de consumo convencionales mediante este runtime: esta compilacion esta ligada a la NPU Hexagon y al runtime QAIRT 2.51.200.
- Para GPUs, CPUs y Macs existe la build hermana `omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF` con cuantizaciones IQ2_XS a Q4_K_M.
- Despliegue: herramienta `omko` (paquete pip, version 0.6.2 verificada) sobre QAIRT 2.51.200; requiere un ordenador con `adb` y depuracion USB activada en el telefono.
- Latencia: primer token en 18,31 s para un prompt de 2.000 tokens; generacion a 24,3 tokens/s.
- Comando de verificacion: `omko doctor` comprueba el ordenador y el telefono e imprime correcciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD) | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-QNN (esta build) | 35B (MoE) | 16.384 | 0,189 | 24,3 tok/s en NPU Hexagon | OOML | Hugging Face |
| Unsloth UD-IQ2_S (misma base) | 35B (MoE) | no disponible | 0,185 | no disponible | segun build | Hugging Face |
| ISTA Q2_K_XL (misma base) | 35B (MoE) | no disponible | 0,212 | no disponible | segun build | Hugging Face |
| bartowski IQ2_XS (misma base) | 35B (MoE) | no disponible | 0,421 | no disponible | segun build | Hugging Face |

La comparativa se limita a builds de cuantizacion del mismo modelo base, ya que la informacion proporcionada no incluye modelos alternativos de otros fabricantes. La ventaja diferencial de esta build es la velocidad en NPU movil (24,3 tok/s frente a 0,8 tok/s de Unsloth UD-IQ2_XS en el mismo contexto de medicion) con una calidad de cuantizacion competitiva.

## Limitaciones y advertencias

- Licencia OOML: la model card la etiqueta como `other`; es necesario revisar el fichero LICENSE del repositorio para confirmar las restricciones de uso comercial antes de desplegar en produccion.
- Solo texto: no procesa imagenes, a diferencia del modelo base Qwen4-35B-A3B.
- Contexto limitado a 16.384 tokens, inferior al del modelo original.
- Latencia de primer token alta en prompts largos: 18,31 s para 2.000 tokens, lo que penaliza casos de uso interactivos con contexto extenso.
- Dependencia de hardware especifico: solo funciona en Snapdragon 8 Elite Gen 5 con QAIRT 2.51.200; no es portable a otras NPU o GPUs sin usar la build GGUF.
- QAIRT no se redistribuye en el repositorio por restricciones de licencia de Qualcomm; el usuario debe obtenerlo por separado.
- Calidad degradada respecto al original: 86,9% de coincidencia en el token superior implica que aproximadamente 1 de cada 8 tokens difiere del modelo completo, con riesgo de mayor alucinacion en tareas sensibles.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base.
- Idiomas soportados: no disponibles; conviene validar el comportamiento en castellano antes de usarlo en produccion.
- La instalacion reemplaza el contenido previo en `/data/local/tmp/omko` del telefono.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/omko-ai/Qwen4-35B-A3B-QNN
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build GGUF hermana: https://huggingface.co/omko-ai/Qwen4-35B-A3B-llama_cpp-GGUF
- Equipo Qwen: https://huggingface.co/Qwen
- Qualcomm Software Center (QAIRT): https://softwarecenter.qualcomm.com/

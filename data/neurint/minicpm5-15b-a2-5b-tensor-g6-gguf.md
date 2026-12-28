# Neurint/MiniCPM5-15B-A2.5B-Tensor-G6-GGUF

## Resumen
Neurint/MiniCPM5-15B-A2.5B-Tensor-G6-GGUF es una cuantizacion GGUF del modelo base openbmb/MiniCPM5-15B-A2.5B de OpenBMB, adaptada especificamente para ejecutarse en la CPU del SoC Google Tensor G6. No se ha realizado ningun entrenamiento adicional: se parte del archivo Q4_K_M oficial y se introducen tres cambios tecnicos (down experts en Q4_K en lugar de Q6_K, reordenado de pesos para instrucciones Arm i8mm y neutralizacion de dos rutas en la cabecera). La arquitectura y el tamano no varian respecto al original: 15.002.556.640 parametros totales y, por el sufijo A2.5B del nombre, aproximadamente 2.500 millones activos en un esquema MoE.

Su relevancia es de nicho pero muy concreta: es una de las pocas distribuciones publicas de un modelo de ~15B MoE preparada para inferencia en Android de gama alta con 9 GB de memoria libre y ~14-22 tokens por segundo, usando un build parcheado de llama.cpp con soporte i8mm. El archivo ocupa 8,55 GB, frente a los 9,12 GB del Q4_K_M de OpenBMB. La licencia Apache 2.0 se mantiene igual que en el original.

Es importante senalar que este archivo NO funciona con llama.cpp estandar ni con aplicaciones basadas en el, ni con Ollama o vLLM sin adaptaciones. Requiere aplicar dos parches concretos sobre el commit 9835ebd del repositorio ggml-org/llama.cpp.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en esta ficha (modelo base MoE segun el nombre A2.5B) |
| Parametros totales | 15.002.556.640 (~15B) |
| Parametros activos | no disponible (el sufijo "A2.5B" del nombre sugiere ~2,5B activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M con expertos down en Q4_K; layout preempaquetado arm-i8mm-1 (`general.prepacked = arm-i8mm-1`) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`MiniCPM5-15B-A2.5B-Tensor-G6-Q4_K_M.gguf`, SHA-256 77e8efb69a7307fda713163167a3b4c5d12954931a1f9bb28a4fa0bd30fd9e69) |

## Arquitectura y entrenamiento
Este repositorio no contiene un modelo nuevo, sino una cuantizacion del MiniCPM5-15B-A2.5B original de OpenBMB, sin entrenamiento adicional. Los cambios respecto al Q4_K_M de OpenBMB son tres: (1) las matrices `down` de los expertos se cuantizan a Q4_K en lugar de Q6_K, lo que reduce el archivo de 9,12 GB a 8,55 GB; (2) los pesos se almacenan en el orden que consumen las instrucciones Arm i8mm, con la etiqueta de metadatos `general.prepacked = arm-i8mm-1`; (3) se sustituyen dos rutas en la cabecera de metadatos por texto neutro. Los valores numericos de los pesos no se modifican.

No se detalla en la informacion disponible el regimen de entrenamiento original del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO, tecnicas concretas como decodificacion especulativa o atencion lineal). La unica evaluacion de calidad reportada por el autor es una comparacion contra el Q8_0 oficial de OpenBMB sobre 32 secuencias de 512 tokens de prosa, codigo y documentacion: perplexity multiplicada por 1,036, divergencia KL de 0,058 y 88,9 % de acuerdo top-1, frente a 1,035, 0,054 y 89,1 % del Q4_K_M original. El autor advierte explicitamente que esta evaluacion es pequena y no cubre otros idiomas, contextos largos ni uso de herramientas.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles y chino (`pipeline_tag: text-generation`, tag `conversational`).
- Codigo y documentacion: el autor lo evalua sobre prose, code y documentation, aunque no se detalla que modalidades de programacion domina el modelo base.
- Razonamiento y matemáticas: no disponible en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible; el propio autor advierte que su evaluacion no cubre tool use.
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo en y zh segun los metadatos; no se ha evaluado el rendimiento en castellano.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion en dispositivo ("on-device") en Android sobre CPU Arm con i8mm.

## Casos de uso
- Asistente local en Android de gama alta: la distribucion esta pensada para ejecutarse como aplicacion movil (incluida la app open source Nobody Asked) con ~9 GB de memoria libre y 14-15 tokens por segundo en uso real, lo que permite un asistente conversacional privado sin conexion.
- Privacidad y procesamiento offline: al no requerir servidor, encaja en escenarios donde el texto no puede salir del dispositivo (notas personales, razonamiento sobre documentos locales) con la ventana de contexto que permita el modelo base.
- Resumen y reescritura de texto en movil: la evaluacion reportada cubre prosa y documentacion, asi que es razonable como asistente de redaccion rapida dentro de apps Android.
- Generacion y explicacion de codigo en el telefono: el autor evalua codigo en el conjunto de calibracion, lo que indica uso previsto para asistencia de programacion movil, siempre limitado por la ventana de contexto disponible.
- Base de pruebas para investigadores de inferencia movil: es un banco util para medir el impacto de i8mm, page-in de pesos y preempaquetado Arm en llama.cpp sobre Tensor G6 (5 hilos recomendados).
- Servicio de texto en ingles o chino dentro de una app Android con backend local: expuesto mediante `llama-completion` del build parcheado, puede envolverse en un servidor o en una app nativa sin salir del dispositivo.
- Escenarios donde la cuantizacion Q4_K_M oficial (9,12 GB) no cabe en memoria pero si un archivo de 8,55 GB: la perdida medida es minima (perplexity 1,036 vs 1,035), por lo que es una alternativa razonable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor solo reporta la siguiente comparativa de cuantizacion frente al Q8_0 de OpenBMB sobre 32 secuencias de 512 tokens de prosa, codigo y documentacion:

| Archivo | Tamano | Perplexity | Divergencia KL | Acuerdo top-1 |
|---|---|---|---|---|
| OpenBMB Q4_K_M | 9,12 GB | x1,035 | 0,054 | 89,1 % |
| Este archivo (Tensor-G6) | 8,55 GB | x1,036 | 0,058 | 88,9 % |

Rendimiento en dispositivo: hasta 22 tokens por segundo en la CPU del Tensor G6 en pico y tipicamente 14-15 en una app; depende de la temperatura y de la memoria disponible.

## Requisitos de hardware
- CPU Arm de 64 bits con instrucciones i8mm; solo se ha probado en Tensor G6. No se ha probado en otros SoCs ni en x86.
- Memoria: aproximadamente 9 GB libres para la inferencia.
- GPU recomendadas: no aplica; el archivo esta optimizado para CPU y requiere el layout preempaquetado arm-i8mm-1 del build parcheado.
- Cabe en consumer GPU: no con este archivo, que no funciona con llama.cpp estandar ni con Ollama o vLLM. Para GPU o CUDA habria que usar los GGUF oficiales de OpenBMB o el formato original.
- Despliegue: llama.cpp parcheado (commit 9835ebd + dos parches, compilado con NDK r27c, `armv8.2-a+fp16+dotprod+i8mm`, `-t 5`) o la app Android Nobody Asked. No compatible con vLLM, TGI ni Ollama en su forma actual.
- Latencia y rendimiento: hasta 22 tok/s en pico en Tensor G6, 14-15 tok/s tipicos en app; se recomienda `-t 5` hilos.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| Neurint Tensor-G6 (este) | ~15B (MoE, ~2,5B activos por nombre) | no disponible | GGUF Q4_K_M preempaquetado arm-i8mm | Apache 2.0 | Solo llama.cpp parcheado en Arm i8mm |
| openbmb/MiniCPM5-15B-A2.5B (original) | ~15B (~2,5B activos) | no disponible | Safetensors / GGUF oficial | Apache 2.0 | llama.cpp estandar, vLLM, TGI, Ollama |
| openbmb/MiniCPM5-15B-A2.5B-GGUF Q4_K_M | ~15B | no disponible | GGUF Q4_K_M estandar (9,12 GB) | Apache 2.0 | llama.cpp estandar |

No dispongo de datos oficiales de modelos alternativos comparables de otros autores (por ejemplo, de otros fabricantes de modelos MoE moviles) en la informacion proporcionada, por lo que la comparativa se limita a las tres variantes del mismo modelo base.

## Limitaciones y advertencias
- Requiere un build parcheado de llama.cpp sobre el commit 9835ebd; con fundamentalmente cualquier otra version o app basada en llama.cpp estandar falla por el distinto orden de los pesos.
- Solo funciona en CPU Arm de 64 bits con i8mm; unicamente se ha probado en Tensor G6, no hay garantias en otros chips.
- Necesita ~9 GB de memoria libre; en telefonos con menos RAM no es viable.
- La evaluacion de calidad es reducida (32 secuencias de 512 tokens) y no cubre otros idiomas, contexto largo ni uso de herramientas; el autor lo reconoce expresamente.
- Idiomas: solo en y zh; no hay datos de rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es una advertencia generica para cualquier LLM en produccion.
- Licencia Apache 2.0 sin restricciones de uso comercial adicionales por lo descrito; respetar la atribucion a OpenBMB y la nota sobre marcas registradas de Google y Arm.
- No es un producto oficial de Google, Arm ni OpenBMB; es un proyecto independiente de Neurint.
- No usar como modelo de referencia para inferencia en servidor o GPU; para eso estan los GGUF oficiales y los pesos originales.

## Enlaces
- Hugging Face: https://huggingface.co/Neurint/MiniCPM5-15B-A2.5B-Tensor-G6-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- GGUF oficiales del modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-GGUF
- Repositorio de llama.cpp: https://github.com/ggml-org/llama.cpp
- App Android "Nobody Asked": https://github.com/NeurintAI/Nobody-Asked
- Citacion del modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B#citation

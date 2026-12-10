# WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3

## Resumen

Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3 es un artefacto de inferencia publicado por WaveCut para el motor NInfer-all, derivado del checkpoint cuantizado en NVFP4 de Integral-Inference y posteriormente modificado por satellitedown para eliminar rechazos (abliteration). El modelo subyacente, Qwen4-35B-A3B, es un mixto de expertos de 35.000 millones de parametros con unos 3.000 millones activos por token, desarrollado por Alibaba Qwen, que combina capas Gated DeltaNet con atencion dispersa, incorpora una torre de vision y un bloque MTP (multi-token prediction) para decodificacion especulativa.

Este repositorio no contiene pesos en formato convencional (safetensors o GGUF), sino dos artefactos propietarios del motor NInfer v3 que preservan los codigos NVFP4 y las escalas de bloque del checkpoint original, junto con las matrices de atencion editadas para reducir rechazos. Es relevante para quienes quieran ejecutar un MoE multimodal de 35B en GPUs de consumo (RTX 5090, 4090, 3090) con cuantizacion de 4 bits de NVIDIA, a costa de depender de una bifurcacion no oficial del motor.

La licencia declarada es Apache 2.0, aunque el modelo base Qwen4-35B-A3B y sus derivados pueden estar sujetos a terminos adicionales del autor original. El checkpoint fue creado el 6 de diciembre de 2026 y actualizado al dia siguiente con un bloque MTP revisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixto de expertos (MoE) transformer hibrido: 40 capas (30 Gated DeltaNet, 10 de atencion dispersa), 256 expertos enrutados por capa, 8 activos mas un experto compartido, embedding n-gram con hash, torre de vision y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | Aproximadamente 3.000 millones (3B) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (codigos E2M1 de 4 bits, escalas de bloque E4M3, multiplicador FP32 por matriz) en los expertos enrutados; proyecciones Q8 y tabla de tokens Q8 de NInfer; cabeza Q6; variante HC8 con matrices de hiperconexion distintas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos NInfer v3 (no safetensors ni GGUF estandar); tamano del repositorio 92,8 GB, dos ficheros de 21,77 GiB y 21,46 GiB (HC8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 40 capas que combina 30 capas Gated DeltaNet (un mecanismo de estado lineal recurrente) con 10 capas de atencion dispersa, lo que reduce el coste de atencion en contextos largos frente a un transformer denso convencional. Cada capa contiene 256 expertos enrutados, de los que se activan ocho por token mas un experto compartido, lo que da unos 3B de parametros activos sobre 35B totales. Incorpora ademas un embedding n-gram con hash, una torre de vision para entrada image-text-to-text y un bloque MTP con cabeza de propuesta para decodificacion especulativa.

El checkpoint de origen es la cuantizacion NVFP4 de Integral-Inference (ModelOpt), sobre la que satellitedown aplico abliteration editando siete matrices de salida de atencion en BF16 para eliminar rechazos. Segun la model card del checkpoint, esa edicion reduce los rechazos de 285 a 21 sobre 340 prompts reservados, con una divergencia KL de 0,00816 en respuestas inocuas; NInfer no ha vuelto a medir esos valores. Este repositorio conserva los expertos enrutados tal como los almacena el checkpoint (codigos NVFP4 y escalas de bloque con multiplicador FP32 por matriz) y los multiplica en el motor. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen ese dia, tomados de la revision `aeea6b31` de Qwen/Qwen4-35B-A3B-FP8; el resto de pesos permanece identico byte a byte.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre una arquitectura MoE con 3B de parametros activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision incluida en cada artefacto.
- Decodificacion especulativa mediante el bloque MTP con cabeza de propuesta, que acelera la generacion al anticipar varios tokens por paso.
- Comportamiento abliterated: las siete matrices de atencion editadas reducen los rechazos; la model card reporta que cuatro prompts limite con el modo thinking desactivado fueron respondidos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona prompts "with thinking off", lo que implica un modo de razonamiento activable, aunque no se detallan sus caracteristicas.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto de 21,77 GiB cabe en una RTX 5090 (32 GB) o en una RTX 4090 (24 GB) con margen ajustado, lo que permite ejecutar un MoE de 35B en hardware de escritorio sin servidor dedicado.
- Asistente multimodal de escritorio: la torre de vision integrada permite describir imagenes, responder preguntas sobre capturas o extraer texto de documentos en flujos locales, sin enviar datos a la nube.
- Generacion de texto acelerada por MTP: en aplicaciones interactivas donde la latencia importa (chat, autocompletado, resumen en tiempo real), el bloque MTP con cabeza de propuesta reduce el numero de pasos de decodificacion necesarios.
- Investigacion sobre abliteration y alineacion: el contraste entre este checkpoint (21 rechazos de 340) y la cuantizacion sin editar (285 de 340) lo convierte en material para estudiar el efecto de editar matrices de atencion sobre el comportamiento de rechazo y la calidad (KL de 0,00816).
- Evaluacion de motores de inferencia alternativos: sirve para comparar NInfer-all frente a llama.cpp o vLLM en terminos de perplejidad (6,578590 en wikitext frente a 6,504584 de UD-IQ4_XS) y velocidad en el mismo modelo.
- Despliegue con cuantizacion NVFP4 en entornos NVIDIA: util para validar pipelines ModelOpt y kernels de tensor cores en GPUs Ada o Blackwell, ya que los expertos se multiplican in situ con los codigos E2M1 y escalas E4M3.
- Prototipado de aplicaciones image-text-to-text con licencia permisiva: al ser Apache 2.0, permite integrar el modelo en productos comerciales internos siempre que se respeten los terminos del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta metricas internas de calidad y rechazo:

| Metrica | Este artefacto | Referencia |
|---|---|---|
| Rechazos sobre 340 prompts reservados (checkpoint de origen) | 21 | 285 en la cuantizacion sin editar |
| Divergencia KL en respuestas inocuas (checkpoint de origen) | 0,00816 | no disponible |
| Perplejidad, primeros 40.000 bytes de wikitext/00.txt | 6,578590 (6,648882 en HC8) | 6,504584 en UD-IQ4_XS |
| Tamano en disco | 21,77 GiB (21,46 GiB en HC8) | 20,15 GiB en UD-IQ4_XS |

## Requisitos de hardware

- VRAM estimada: aproximadamente 22 GB para cargar el artefacto principal; la variante HC8 ocupa 21,46 GiB.
- GPU recomendadas: RTX 5090 (32 GB) con holgura, RTX 4090 (24 GB) y RTX 3090 (24 GB) al limite; las etiquetas del repositorio incluyen explicitamente rtx-5090, rtx-4090 y rtx-3090.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas, siempre que el motor y el contexto no consuman el margen restante.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` del repositorio iamwavecut/ninfer-all), desde el commit `0a557e2424` para cargar los ficheros y desde `114783843a` para las velocidades reportadas el 7 de diciembre de 2026. Las builds estandar de NInfer rechazan estos ficheros porque la familia del modelo y los formatos `gguf_*` solo existen en NInfer-all. No hay soporte indicado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card remite a las velocidades del 7 de diciembre de 2026 sin incluirlas en el texto extraido.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Comportamiento | Licencia |
|---|---|---|---|---|---|
| Este repositorio (NVFP4 Abliterated NInfer v3) | 35B totales, 3B activos | Artefacto NInfer v3 | 21,77 GiB | Abliterated; 21 rechazos de 340 | Apache 2.0 |
| Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3 | 35B totales, 3B activos | Conversion de GGUF Unsloth | 20,15 GiB | Stock; rechazo los mismos cuatro prompts | Apache 2.0 (heredada) |
| Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3 | 35B totales, 3B activos | Conversion de GGUF Unsloth | 23,11 GiB | Stock | Apache 2.0 (heredada) |
| Qwen4-35B-A3B-Q8_0-NInfer-v3 | 35B totales, 3B activos | Conversion de GGUF | 36,67 GiB | Stock | Apache 2.0 (heredada) |
| Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3 | 35B totales, 3B activos | Conversion de GGUF ISTA-DASLab, con drafter DFlash2 | 13,94 GiB | Stock | Apache 2.0 (heredada) |

La diferencia principal frente a las seis conversiones GGUF del mismo autor es el origen (checkpoint NVFP4 ModelOpt frente a GGUFs de llama.cpp), el comportamiento abliterated y la preservacion de los codigos NVFP4 en los expertos enrutados. La perplejidad de este artefacto es ligeramente superior a la de UD-IQ4_XS (6,578590 frente a 6,504584), aunque la model card no aclara si la comparacion es estrictamente equivalente en condiciones de ejecucion.

## Limitaciones y advertencias

- Dependencia de un motor no oficial: los ficheros solo cargan en NInfer-all, una bifurcacion de NInfer, y requieren commits concretos; las builds estandar los rechazan.
- El bloque MTP se actualizo el 7 de diciembre de 2026; los ficheros descargados antes contienen el bloque antiguo y deben descargarse de nuevo. El identificador de artefacto es nuevo, por lo que las caches de contexto en disco y los perfiles de expertos previos se reinician.
- La abliteration elimina rechazos editando siete matrices de atencion; esto puede degradar la calidad en dominios sensibles y aumenta el riesgo de generar contenido inapropiado sin salvaguardas. La divergencia KL reportada (0,00816) procede del autor del checkpoint y no ha sido verificada por NInfer.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; como todo modelo generativo, puede producir afirmaciones incorrectas con seguridad aparente.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se puede confirmar el rendimiento multilingue.
- Longitud de contexto: no disponible, lo que impide planificar cargas de trabajo con documentos largos.
- Licencia: Apache 2.0 declarada, pero el modelo base Qwen4-35B-A3B y la cuantizacion intermedia pueden imponer terminos adicionales; conviene revisar las condiciones del modelo original antes de uso comercial.
- El repositorio tiene 0 likes y 4.778 descargas en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- La perplejidad medida es superior a la de la conversion UD-IQ4_XS, lo que sugiere una posible perdida de calidad respecto a esa cuantizacion alternativa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3
- Modelo base (checkpoint abliterated): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Cuantizacion NVFP4 original: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 de Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commit del bloque MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Motor NInfer: https://github.com/Neroued/ninfer
- Bifurcacion NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit minimo para cargar los ficheros: https://github.com/iamwavecut/ninfer-all/commit/0a557e24249e7d0fc3141054edcaf1e69eb1bed3
- Commit para las velocidades del 7 de diciembre de 2026: https://github.com/iamwavecut/ninfer-all/commit/114783843a
- Ultima release de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor: https://selit.ski/#contact
- Conversion UD-IQ1_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3
- Conversion UD-IQ4_XS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3
- Conversion UD-Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3
- Conversion Q8_0: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3
- Conversion GSQ-RCO IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3
- Conversion GSQ-RCO IQ3_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3

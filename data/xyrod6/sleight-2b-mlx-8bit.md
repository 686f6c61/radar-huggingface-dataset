# xyrod6/Sleight-2B-MLX-8bit

## Resumen

Sleight-2B-MLX-8bit es una cuantizacion en 8 bits del modelo Sleight-2B, desarrollado por el usuario xyrod6, orientada a su ejecucion en equipos Mac con Apple Silicon mediante la libreria MLX. El modelo es un sistema multimodal de tipo image-text-to-text disenado especificamente para computer use: interpreta el contenido de la pantalla junto con la lista de controles de accesibilidad y decide la siguiente accion (que pulsar, donde escribir, que atajo usar).

El repositorio ocupa 2,7 GB e incluye pesos en formato safetensors para MLX, con licencia Apache 2.0 y soporte unicamente para ingles. Su relevancia radica en que ofrece un agente GUI ligero y de baja latencia (aproximadamente 31 ms por paso en un Apple M5 Max, segun el autor) que no requiere GPU dedicada ni servicios en la nube, lo que facilita automatizar interfaces de usuario en macOS y Windows desde portatiles personales.

El modelo base es Sleight-2B y esta variante es una cuantizacion de 8 bits; el autor recomienda ademas la version de 6 bits. El alcance de parametros del identificador (2B) figura sin verificar en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta de familia qwen3_5 en Hugging Face) |
| Parametros totales | no disponible (el nombre del modelo indica 2B, dato sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (biblioteca mlx) |
| Tamano del repositorio | 2,7 GB |
| Tipo de modelo | Multimodal image-text-to-text |
| Modelo base | xyrod6/Sleight-2B (relacion: quantized) |
| Fecha de creacion | 2026-12-29 |

## Arquitectura y entrenamiento

No se dispone de informacion publicada sobre la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otros metodos de alineacion en el modelo base. Los metadatos de Hugging Face etiquetan el modelo dentro de la familia qwen3_5, lo que sugiere una base de arquitectura transformer propia de esa familia, pero no se detalla en la informacion disponible.

La unica informacion tecnica concreta es el proceso de cuantizacion: esta variante es el modelo base Sleight-2B convertido a 8 bits para MLX, reduciendo el repositorio a 2,7 GB. La tarea objetivo esta claramente definida por las etiquetas (computer-use, gui-agent, accessibility) y por el ejemplo de uso de la model card, en el que el modelo recibe un objetivo del usuario y una lista de controles de accesibilidad y devuelve el siguiente paso a ejecutar.

## Capacidades

- Generacion de acciones para agentes GUI: dado un objetivo y el estado de la pantalla o controles, selecciona el siguiente paso (pulsar, escribir, usar un atajo).
- Comprension multimodal de imagen y texto (pipeline image-text-to-text): interpreta capturas de pantalla junto con instrucciones en lenguaje natural.
- Integracion con controles de accesibilidad (AXButton, AXRow, etc.) para localizar elementos de la interfaz.
- Conversacion y ejecucion multi-paso: el autor indica un resultado de 652 de 700 pasos correctos en su propia prueba.
- Soporte para macOS y Windows segun las etiquetas y la model card.
- Idiomas: solo ingles.
- No hay informacion disponible sobre tool calling, function calling, modo thinking o capacidades de audio.

## Casos de uso

- Automatizacion de tareas en macOS: el modelo lee los controles de accesibilidad de aplicaciones como Notas y genera los pasos necesarios para completar una orden del usuario, ejecutandose de forma local en Apple Silicon.
- Agentes GUI en Windows: la etiqueta windows y el enfoque en acciones de raton y teclado permiten integrarlo en scripts de automatizacion de escritorio dentro de un flujo controlado por un orquestador.
- Asistentes de accesibilidad: al trabajar sobre el arbol de accesibilidad (AXButton, AXRow), puede servir como capa de intermediacion para usuarios que necesitan controlar el escritorio mediante instrucciones en lenguaje natural.
- Automatizacion de pruebas de interfaz: con ~31 ms por paso en Apple M5 Max, es viable generar secuencias de interaccion para repetir flujos de prueba en aplicaciones de escritorio.
- Prototipado rapido de agentes de computadora: al ocupar 2,7 GB y no requerir GPU dedicada, permite experimentar con agentes GUI en portatiles antes de pasar a modelos mayores.
- Onboarding y busqueda de funciones en aplicaciones: puede guiar al usuario senalando el control concreto para abrir un documento, crear una nota o alcanzar una opcion de menu.
- Documentacion interactiva de aplicaciones: generar pasos anotados a partir de la interfaz de accesibilidad para orientar a nuevos usuarios.

## Benchmarks y rendimiento

La model card comunica un resultado propio del autor: 652 aciertos de 700 pasos evaluados, junto con una latencia aproximada de 31 ms por paso en un Apple M5 Max. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, OSWorld, ScreenSpot, etc.) en la informacion disponible.

| Metrica | Resultado | Contexto |
|---|---|---|
| Precision en tarea propia | 652/700 pasos correctos (93,1%) | Prueba interna del autor |
| Latencia por paso | ~31 ms | Apple M5 Max |

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 2,7 GB, por lo que se requiere al menos esa cantidad de memoria unificada mas un margen para activaciones y KV cache. No se proporciona una cifra precisa.
- Hardware objetivo: Macs con Apple Silicon (requisito de la libreria MLX). El autor reporta el rendimiento en un Apple M5 Max.
- GPU dedicadas: no aplica para esta variante MLX; la biblioteca mlx esta pensada para Apple Silicon. No se indica soporte para A100, H100 ni RTX 4090.
- Despliegue: la model card utiliza `mlx-vlm` y el comando `hf download`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 31 ms por paso en Apple M5 Max segun el autor. No hay datos de throughput publicados.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos cuantitativos sobre modelos comparables de computer use (tamano de parametros, contexto, resultados de benchmarks). A continuacion se comparan las caracteristicas objetivas conocidas de las variantes del mismo autor.

| Modelo | Cuantizacion | Tamano de repo | Biblioteca | Licencia |
|---|---|---|---|---|
| Sleight-2B | no especificada (modelo base) | no disponible | no disponible | Apache 2.0 (heredada) |
| Sleight-2B-MLX-8bit | 8-bit | 2,7 GB | mlx | Apache 2.0 |
| Sleight-2B-MLX-6bit | 6-bit | no disponible | mlx | no disponible |

El autor recomienda la version de 6 bits sobre la de 8 bits. No se proporcionan otros modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles (etiqueta language: en); las instrucciones en otros idiomas no estan garantizadas.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni comportamiento fuera de la tarea de computer use.
- Depende de la libreria MLX, por lo que esta variante concreta no es directamente ejecutable en Linux/Windows con GPU NVIDIA sin reconversion.
- El repositorio es muy reciente (creado el 2026-12-29, 0 descargas y 0 likes al registrarse), sin validacion independiente de la comunidad.
- La evaluacion reportada (652/700) procede del autor y no de un benchmark estandar, por lo que no es comparable directamente con otros modelos.
- Los metadatos de parametros figuran como no verificados en Hugging Face; el dato de 2B proviene unicamente del nombre del modelo.
- Restricciones de licencia: Apache 2.0, por lo que no constan restricciones adicionales para uso comercial segun la informacion disponible.
- En produccion, conviene validar el comportamiento con interfaces cambiantes y estados de accesibilidad no habituales, dado que no se documentan tasas de fallo por tipo de control.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xyrod6/Sleight-2B-MLX-8bit
- Modelo base: https://huggingface.co/xyrod6/Sleight-2B
- Version de 6 bits recomendada por el autor: https://huggingface.co/xyrod6/Sleight-2B-MLX-6bit

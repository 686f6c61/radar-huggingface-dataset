# tlpinney/runbare-lfm3-1.7b

## Resumen

runbare-lfm3-1.7b es un empaquetado de inferencia nativo para Apple Silicon del modelo LFM3-1.7B de Liquid AI, publicado por el usuario tlpinney en Hugging Face. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion binaria que combina los pesos del LFM3-1.7B con kernels Metal compilados especificamente para las familias de chips Apple M1, M2, M3 y M4, junto con un host de ejecucion propio denominado runbare-lfm3-metal. El objetivo es ejecutar el modelo en modo bare-metal sobre la GPU integrada de los Mac, sin dependencias de terceros.

El modelo subyacente, LFM3-1.7B, es un transformer de tipo tri-hibrido desarrollado por Liquid AI que combina tres mecanismos de atencion distintos: 13 capas de ShortConv, 6 capas de Full GQA (Grouped Query Attention) y 5 capas de Sliding-Window Attention. Con una dimension oculta de 2048 y una FFN de 7680, el modelo ocupa aproximadamente 1,08 GiB de RAM cuando se cuantiza en MLX affine con group_size=64 en precisiones de 4, 6 u 8 bits.

La relevancia de esta publicacion radica en su enfoque de despliegue: ofrece decodificacion especulativa exacta basada en prompt-lookup con rollback O(1), cache de prefijo de system prompt y comunicacion por socket Unix mediante el protocolo bare-engine-v1. En un Apple M3 con 100 GB/s de ancho de banda, alcanza 68,1 tok/s en decodificacion no especulativa y entre 76 y 140+ tok/s con decodificacion especulativa. Es, por tanto, una pieza orientada a desarrolladores que quieran integrar LFM3-1.7B en aplicaciones locales para macOS con latencias bajas y sin cadena de dependencias externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tri-hibrido: 13x ShortConv + 6x Full GQA + 5x Sliding-Window Attention (Lfm3ForCausalLM) |
| Parametros totales | 1.7B (aproximado, segun nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX affine group_size=64 en 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | Pesos MLX cuantizados, empaquetados con kernels Metal (.metallib); no se indica safetensors ni GGUF |
| Dimension oculta (D) | 2048 |
| Dimension FFN | 7680 |
| RAM en inferencia | 1,08 GiB |
| Kernels incluidos | lfm3.metallib (195 KB, Apple9) y lfm3_apple7.metallib (207 KB, Apple7/Apple8) |
| Host de ejecucion | runbare-lfm3-metal (bare-engine-v1, IPC por socket Unix) |

## Arquitectura y entrenamiento

La arquitectura del modelo subyacente es un transformer tri-hibrido que intercala tres tipos de capa: 13 capas de ShortConv, 6 capas de Full GQA y 5 capas de Sliding-Window Attention. Esta combinacion busca reducir el coste computacional de la atencion completa en contextos largos manteniendo capacidad expresiva, algo caracteristico de la familia LFM de Liquid AI. La dimension oculta es 2048 y la FFN es de 7680, coherente con un modelo de aproximadamente 1.700 millones de parametros.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO, ya que la model card proporcionada se centra en el empaquetado de inferencia y no en el proceso de entrenamiento del modelo original. La innovacion tecnica destacable de esta publicacion no esta en el entrenamiento sino en el runtime: kernels Metal nativos que usan bfloat nativo y simdgroup_matrix<bfloat, 8, 8> en Apple9 (M3/M4) y emulacion IEEE RNE BF16 con simdgroup_matrix<float, 8, 8> en Apple7/Apple8 (M1/M2), seleccionados automaticamente en tiempo de ejecucion segun device.supportsFamily(.apple9). Ademas, incorpora decodificacion especulativa greedy-exact basada en prompt-lookup con rollback O(1) y cache de prefijo de system prompt.

## Capacidades

- Generacion de texto autoregresiva mediante el modelo LFM3-1.7B subyacente.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, aunque no se detallan en la informacion disponible.
- Decodificacion especulativa exacta (greedy-exact) basada en prompt-lookup, que acelera la generacion cuando el prompt comparte tokens con la salida.
- Cache de prefijo de system prompt para reutilizar computo en conversaciones multi-turno.
- Comunicacion por socket Unix mediante bare-engine-v1, pensada para integrarse con el daemon bared.
- Ejecucion bare-metal sobre GPU Apple Silicon sin dependencias de terceros.
- Soporte de cuantizacion en 4, 6 y 8 bits con MLX affine group_size=64.
- Soporte de tool calling, function calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el modelo es de texto (Lfm3ForCausalLM).

## Casos de uso

- Asistentes locales en macOS: el modelo se ejecuta integramente en la GPU del Mac con 1,08 GiB de RAM, lo que permite desplegar un asistente de texto sin conexion a internet y sin enviar datos a la nube, adecuado para entornos con requisitos de privacidad.
- Generacion de texto en aplicaciones de escritorio nativas: el host runbare-lfm3-metal se comunica por socket Unix con el daemon bared, de modo que una aplicacion Cocoa o un proceso CLI puede solicitar generaciones con baja latencia (14,68 ms/token en M3 sin especulacion).
- Prototipado rapido de pipelines de IA en Apple Silicon: al no tener dependencias de terceros, el binario se puede distribuir junto con la aplicacion y arrancar en 893 ms en frio, lo que simplifica el empaquetado y las pruebas en CI sobre runners macOS con M1/M2/M3/M4.
- Chat multi-turno con cache de prefijo: la cache de system prompt evita recalcular el prefill en cada turno, lo que reduce el coste en conversaciones largas y hace viable un chatbot local con contexto repetido.
- Aceleracion de tareas de autocompletado o edicion: la decodificacion especulativa por prompt-lookup es especialmente util cuando la salida esperada comparte fragmentos con el prompt (por ejemplo, reescritura de texto, resumen extractivo o completado de plantillas), alcanzando 76-140+ tok/s en M3.
- Evaluacion comparativa de kernels Metal: investigadores que trabajen en optimizacion de inferencia pueden usar este paquete como referencia de implementacion de bfloat nativo y emulacion BF16 en distintas generaciones de GPU Apple.
- Despliegue en dispositivos con recursos limitados: con cuantizacion de 4 bits y 1,08 GiB de RAM, el modelo cabe en Mac con 8 GB de memoria unificada, lo que permite integraciones en equipos de gama de entrada.

## Benchmarks y rendimiento

Los unicos datos publicados corresponden a los benchmarks de inferencia del empaquetado en un Apple M3 con 100 GB/s de ancho de banda:

| Carga de trabajo | Metrica |
|---|---|
| Arranque en frio | 893 ms (1,08 GiB de RAM) |
| Prefill (T=395 / 512) | 816,1 / 931,2 tok/s |
| Decodificacion (B=1, no especulativa) | 68,1 tok/s (14,68 ms/tok) |
| Decodificacion especulativa (prompt-lookup, greedy-exact) | 76 - 140+ tok/s (B=4, verificacion en 19,67 ms) |

No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 1,08 GiB para los pesos cuantizados en el empaquetado MLX affine group_size=64 (precision exacta no desglosada por bit en la informacion disponible).
- GPU soportadas: Apple9 (M3 y M4) con lfm3.metallib; Apple7 y Apple8 (M1 y M2) con lfm3_apple7.metallib, seleccionado automaticamente en tiempo de ejecucion.
- GPU NVIDIA o AMD: no soportadas por este empaquetado, que es especifico de Metal.
- Cabe en GPU de consumo: si, en cualquier Mac con chip de la familia Apple Silicon M1 o posterior; no aplica a GPU discretas de consumo como RTX 4090.
- Opciones de despliegue: runbare-lfm3-metal como host nativo con el daemon bared y protocolo bare-engine-v1 sobre socket Unix. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este empaquetado.
- Latencia y throughput: 14,68 ms/token en decodificacion no especulativa y 76-140+ tok/s con especulacion en M3; el prefill alcanza 816-931 tok/s segun la longitud del prompt.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia de categoria, el modelo subyacente LFM3-1.7B de Liquid AI se situa en el rango de 1.700 millones de parametros con arquitectura hibrida, pero no se han facilitado datos de rendimiento ni de contexto que permitan una comparacion rigurosa con alternativas de la misma familia o tamano.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| runbare-lfm3-1.7b | 1.7B | no disponible | LFM Open License v1.0 | Hugging Face (tlpinney) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La informacion disponible no detalla sesgos conocidos del modelo base; se recomienda evaluar el comportamiento en dominios sensibles antes de usarlo en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 1.7B parametros; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- Limitaciones de contexto e idioma: no se especifican en la model card; la longitud de contexto y los idiomas soportados figuran como no disponibles.
- Restricciones de licencia: los pesos se distribuyen bajo la LFM Open License v1.0, que puede imponer condiciones al uso comercial; es necesario revisar el archivo LICENSE incluido antes de desplegar en produccion.
- Dependencia de hardware: el empaquetado solo funciona en Apple Silicon (M1 o posterior); no es portable a GPU NVIDIA, AMD ni a CPU generica.
- Dependencia de macOS y Metal: requiere las versiones de Metal 3.0 o 3.1 segun la familia de chip, lo que limita el soporte a versiones recientes del sistema operativo.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad ni reportes independientes de fallos.
- El host runbare-lfm3-metal se describe como de dependencias cero, pero su madurez y soporte a largo plazo no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/tlpinney/runbare-lfm3-1.7b
- Repositorio del host runbare-lfm3-metal: mencionado en la model card, sin URL disponible en la informacion proporcionada.
- Modelo base LFM3-1.7B de Liquid AI: no se proporciona enlace directo en la informacion disponible.
- Licencia LFM Open License v1.0: incluida en el repositorio como archivo LICENSE.

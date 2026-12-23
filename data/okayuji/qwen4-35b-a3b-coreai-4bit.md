# okayuji/Qwen4-35B-A3B-coreai-4bit

## Resumen

Qwen4-35B-A3B-coreai-4bit es un export cuantizado a 4 bits del modelo Qwen/Qwen4-35B-A3B, preparado por el usuario okayuji para ejecutarse en Apple Silicon mediante Core AI (framework de inferencia en dispositivo de Apple, integrado en macOS y accesible desde Swift). El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y 3.000 millones activos por token, segun indica la nomenclatura A3B.

El export no es un modelo de proposito general: la model card lo describe como un componente especializado en edicion de texto en japones, concretamente en convertir un borrador de dictado en una propuesta de correccion. Incluye un runner en Swift (`TRQwen`) que expone dos funciones sobre un unico modelo Core AI y permite rechazar sugerencias, manteniendo siempre visible el texto original. El objetivo es ofrecer una alternativa local y privada a servicios de correccion en la nube para desarrolladores Swift que evaluan edicion de texto en Mac.

Su relevancia actual radica en que demuestra un flujo completo de cuantizacion 4-bit (pesos de expertos y tabla de embeddings externa en 4 bits, junto a pesos en 8 bits y bfloat16) para un MoE de 35B ejecutandose en un M4 Max con 128 GiB de memoria unificada, con latencias de servicio en torno a 541 ms de mediana y 48,5 tokens/s de generacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun nomenclatura del modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | 3B (3.000 millones), segun nomenclatura A3B |
| Longitud de contexto | 12.288 tokens en las pruebas de servicio del runner; 4.096 tokens en las pruebas de generacion |
| Tipos de cuantizacion | 4-bit en pesos de expertos y tabla de embeddings externa; pesos adicionales en 8-bit y bfloat16 (364 registros de codificacion de pesos) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | Core AI (assets propietarios del framework de Apple), con tabla de embeddings externa; no se indica GGUF ni safetensors |
| Tamano del repositorio | 58,2 GB |
| Modelo base | Qwen/Qwen4-35B-A3B (relacion: quantized) |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts de 35.000 millones de parametros totales y 3.000 millones activos por token. El export de okayuji conserva la arquitectura y aplica una cuantizacion mixta: los pesos de los expertos y la tabla de embeddings externa se almacenan en 4 bits, mientras que otros componentes permanecen en 8 bits y bfloat16. La model card indica que el update mantiene sin cambios los 364 registros de codificacion de pesos, y que un experimento separado que reducia 30 proyecciones recurrentes de entrada de 8 a 4 bits fallo en 7 de las 14 correcciones largas evaluadas.

El export utiliza Core AI, el stack de inferencia en dispositivo de Apple, y requiere un lector especifico incluido en el repositorio porque la tabla de embeddings es externa: un loader estandar de modelos de lenguaje de dos entradas no puede ejecutarlo. El runner Swift soporta tres modos de ejecucion (`single`, `alias` e `idle`) que comparten un unico modelo Core AI y reparten el trabajo entre dos funciones: `main` para el primer token y `decode` para los tokens posteriores. El modo `idle` usa solo `main` en la primera generacion y tras pausas de al menos 1,75 segundos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La informacion proporcionada tampoco detalla innovaciones tecnicas del modelo base mas alla de su naturaleza MoE.

## Capacidades

- Edicion de texto en japones: convierte un borrador de dictado en una propuesta de correccion, con capacidad de preservar restricciones explicitas (por ejemplo, mantener el tamano de un elemento mientras se cambia su posicion).
- Rechazo de sugerencias: el runner devuelve un estado (`ok` o fallo) y el cliente debe tratar el valor devuelto como propuesta solo cuando el estado es `ok`, manteniendo el texto original en caso de fallo.
- Generacion de texto autoregresiva con decodificacion greedy en las pruebas publicadas.
- Ejecucion local en dispositivo (on-device) en Apple Silicon mediante Core AI y un runner Swift.
- Modos de servicio: `single` (funcion principal en cada llamada), `alias` (principal para el prefijo y `decode` para tokens posteriores) e `idle` (principal en la primera generacion y tras pausas de 1,75 s o mas).
- Interfaz de servicio por lineas JSON: un objeto JSON por linea de entrada y una respuesta por entrada.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada: el unico idioma declarado es japones.

## Casos de uso

- Correccion de dictado en japones en aplicaciones macOS: el modelo recibe un borrador transcrito y devuelve una propuesta de edicion; el runner incluido expone un modo `serve` con JSON por linea que se integra directamente en una app Swift.
- Edicion interactiva de texto con privacidad local: al ejecutarse en dispositivo con Core AI, el texto del usuario no sale del Mac, lo que resulta adecuado para documentos sensibles o entornos sin conectividad.
- Asistente de escritura en editores de texto para Mac: el modo `idle` mantiene la mediana de servicio en 541,33 ms con 185 peticiones, adecuado para sugerencias frecuentes sin bloquear la interfaz.
- Evaluacion de cuantizacion 4-bit en MoE sobre Apple Silicon: el repositorio publica `verification.json` y un registro de experimento que permiten reproducir y comparar el export anterior de una sola funcion con el actual de dos funciones.
- Revision de instrucciones con restricciones: las pruebas del autor evaluan 14 colocaciones de correccion larga y 108 borradores japoneses, un escenario util para validar que el modelo respeta condiciones del tipo "no cambies el tamano".
- Prototipado de pipelines de inferencia Core AI en Swift: el paquete `SwiftPackage` sirve como referencia para cargar un modelo con tabla de embeddings externa y construir un producto ejecutable con Swift Package Manager.
- Filtrado de propuestas en produccion: el contrato de estado `ok` frente a fallo permite descartar sugerencias invalidas (se registraron 6 peticiones invalidas y 2 fallidas en 185 respuestas de servicio) sin exponer el texto original a cambios no verificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor publica mediciones de inferencia del runner en un M4 Max con 128 GiB de memoria unificada, macOS 27.3 (26C62) y Xcode 27.0, con compilaciones release, un trabajo de modelo a la vez y batch uno:

| Metrica | Version anterior | Modo idle |
|---|---:|---:|
| Mediana de servicio, ms | 584,77 | 541,33 |
| p95 de servicio, ms | 823,00 | 783,98 |
| Respuesta tras pausa de dos segundos, mediana ms | 468,20 | 737,92 |
| Generacion en 83 borradores, mediana tokens/s | 45,21 | 48,51 |
| Generacion en entrada corta repetida, mediana tokens/s | 44,28 | 49,96 |
| Fin de generacion en 83 borradores, mediana ms | 683,15 | 647,52 |
| RSS pico del proceso en dos ejecuciones directas, GB | 46,66 | 46,66 |

Detalles de las pruebas: el test de servicio uso un prefijo compartido de 168 tokens, contexto de 12.288 tokens y 185 peticiones dos veces por metodo; las diferencias de mediana entre rondas fueron de 75,01 y 10,43 ms. El test de pausa uso seis observaciones por intervalo sobre el mismo borrador corto. El test de generacion uso contexto de 4.096 tokens, fragmentos de 512, decodificacion greedy, sin prefijo compartido y tope de 384 tokens incluyendo el token de parada; la diferencia de 35,63 ms en tiempo de finalizacion quedaba dentro de la variacion de 85,51 ms del test.

En calidad de edicion, ambas versiones produjeron texto crudo identico en los 108 borradores japoneses y cada una supero 104 comprobaciones; quedaron cuatro errores relacionados con restricciones o instrucciones retiradas. Las 14 colocaciones de correccion larga pasaron. El runner empaquetado reprodujo las 185 respuestas de servicio anteriores en cada modo (177 propuestas, 6 peticiones invalidas y 2 fallidas). El autor advierte que respuestas coincidentes no garantizan ediciones correctas. En memoria, tras 20 peticiones cortas el RSS fue de 24,22 y 24,32 GB para el export anterior y de 24,81 y 24,95 GB para el actual; la contabilidad de memoria GPU del sistema aumento unos 25 GB en el export anterior y unos 49 GB en el actual, contadores que se solapan con la memoria del proceso y no deben sumarse.

## Requisitos de hardware

- Memoria: el autor indica que hay que reservar 34,86 GB para los assets, ademas de espacio de compilacion, archivos temporales y una copia preparada; la memoria minima utilizable es desconocida.
- Hardware probado: Apple M4 Max con 128 GiB de memoria unificada, macOS 27.3 y Xcode 27.0 con el SDK de macOS 27 y la toolchain de Metal.
- Memoria residente observada: RSS pico de 46,66 GB en dos ejecuciones directas; entre 24,81 y 24,95 GB de RSS tras 20 peticiones cortas.
- GPU consumer: no hay datos de ejecucion en GPUs dedicadas (NVIDIA, AMD); el export depende de Core AI y Apple Silicon, por lo que no se documenta compatibilidad con RTX 4090, A100 ni H100.
- Opciones de despliegue: compilacion con Swift Package Manager (`swift build --package-path SwiftPackage -c release --product TRQwen`) y ejecucion con el binario `TRQwen` en modos `rewrite` (una pasada) y `serve` (JSON por linea). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de servicio de 541,33 ms y p95 de 783,98 ms en modo idle; 48,51 tokens/s de mediana en generacion sobre 83 borradores y 49,96 tokens/s en entrada corta repetida. Una ejecucion one-shot con modelo preparado tardo 50,04 s de lanzamiento a salida, incluyendo la verificacion completa de assets; la version anterior de una sola funcion tardo 46,79 s en su prueba del 18 de diciembre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-coreai-4bit | 35B totales / 3B activos (MoE) | 12.288 tokens en pruebas de servicio | 48,51 tokens/s en M4 Max; 541,33 ms de mediana de servicio | Apache 2.0 | Hugging Face, export Core AI con runner Swift |
| Qwen/Qwen4-35B-A3B (modelo base) | 35B totales / 3B activos (MoE) | no disponible | no disponible | no disponible en la informacion proporcionada | Hugging Face (referenciado como base_model) |
| Export anterior de una sola funcion (mismo repositorio, commit 2fa90c9) | 35B totales / 3B activos (MoE) | 12.288 tokens en pruebas de servicio | 45,21 tokens/s; 584,77 ms de mediana de servicio | Apache 2.0 | Hugging Face, snapshot anterior |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance restringido: el runner soporta unicamente edicion de texto; no es un modelo de proposito general pese a estar etiquetado como text-generation.
- Cargador no estandar: la tabla de embeddings es externa y un loader estandar de modelos de lenguaje de dos entradas no puede ejecutar el export; es obligatorio usar el lector incluido.
- Idioma: solo japones declarado; no hay evidencia de calidad en castellano ni en otros idiomas.
- Calidad de edicion: en 108 borradores japoneses se superaron 104 comprobaciones y quedaron 4 errores relacionados con restricciones o instrucciones retiradas; el autor advierte que respuestas coincidentes no garantizan ediciones correctas.
- Contrato de uso: el valor devuelto debe tratarse como propuesta solo si el estado es `ok`; en caso de fallo hay que mantener el texto original y dejar la decision al autor.
- Cuantizacion: reducir 30 proyecciones recurrentes de entrada de 8 a 4 bits provoco fallos en 7 de 14 correcciones largas y cambio 9 resultados, lo que indica sensibilidad de la precision en componentes concretos.
- Memoria: el consumo de memoria GPU contabilizada por el sistema llego a unos 49 GB en el export actual frente a unos 25 GB en el anterior; la memoria minima utilizable no esta determinada.
- Latencia tras pausa: en modo idle la respuesta tras una pausa de dos segundos empeora de 468,20 ms a 737,92 ms de mediana.
- One-shot lento: una ejecucion unica tarda 50,04 s de lanzamiento a salida con verificacion completa de assets; para edicion interactiva hay que reutilizar el proceso.
- Dependencias de plataforma: requiere macOS 27 con SDK, toolchain de Metal y acceso a red para dependencias fijadas de Swift Package Manager; no hay datos de compatibilidad con versiones anteriores de macOS.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los assets de Core AI pueden tener condiciones adicionales no detalladas en la informacion proporcionada.
- Sesgos y alucinacion: no se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Repositorio: 17 descargas y 0 likes en el momento de la consulta; el autor recomienda descargar fuentes y assets del mismo snapshot.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/okayuji/Qwen4-35B-A3B-coreai-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release anterior completa: https://huggingface.co/okayuji/Qwen4-35B-A3B-coreai-4bit/tree/2fa90c940507a8f2ebb5f50495db93904aee571d
- Registro del experimento (PR): https://github.com/oka-yuji/coreai-samples/pull/807
- Datos de verificacion: https://huggingface.co/okayuji/Qwen4-35B-A3B-coreai-4bit/blob/main/verification.json
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli

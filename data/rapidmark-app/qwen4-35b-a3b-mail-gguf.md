# rapidmark-app/Qwen4-35B-A3B-Mail-GGUF

## Resumen
Qwen4-35B-A3B-Mail-GGUF es una cuantizacion en GGUF del modelo Mixture-of-Experts Qwen4-35B-A3B de Qwen (Alibaba Cloud), publicada por rapidmark-app el 29 de diciembre de 2026. No es una cuantizacion convencional: el autor ha podado 96 de los 256 expertos de cada capa y ha conservado los 160 restantes seleccionados por su frecuencia de uso en tareas de correo electronico en aleman e ingles, de modo que cada peso retenido recibe mas bits que en un archivo del modelo completo del mismo tamano. El resultado ocupa 10,87 GB en GPU (mas 40,96 GB en disco para la tabla de n-gramas sin modificar en BF16), lo que permite ejecutarlo en tarjetas de 12 GB con 32.768 tokens de contexto.

El modelo esta disenado para un unico proposito: un asistente de correo que busca, lee, responde, archiva y reenvia mensajes mediante herramientas, en aleman e ingles. Para preguntas generales, codigo u otros idiomas el propio autor recomienda usar el modelo completo. Su relevancia radica en que demuestra que la poda selectiva de expertos en un MoE puede conservar (o incluso superar ligeramente) el rendimiento del modelo completo cuantizado al mismo tamano en el dominio objetivo, con una perdida de calidad notable en otros dominios como el codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, podada a 160 de 256 expertos por capa |
| Parametros totales | 43.987.044.224 (metadatos del Hub); 35B nominales / 3B activos segun el nombre del modelo base |
| Parametros activos | 3B (segun la denominacion A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (configuracion probada; -c 32768) |
| Tipos de cuantizacion | GGUF con imatrix; expertos cuantizados tensor a tensor, resto en 8 bits; particion 1 (GPU) de 10,87 GB y particion 2 (disco) en BF16 |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: `-00001-of-00002.gguf` y `-00002-of-00002.gguf`), compatible con llama.cpp |

## Arquitectura y entrenamiento
El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con 256 expertos por capa. Esta version elimina 96 expertos en cada capa y conserva 160, elegidos segun la frecuencia con la que el trabajo de correo en aleman e ingles los utiliza. La cuantizacion se realizo con una matriz de importancia (imatrix) y asignacion de bits tensor a tensor en los expertos, manteniendo el resto de pesos en 8 bits. La segunda particion GGUF contiene la tabla de n-gramas del original sin modificar, en BF16, y llama.cpp la mapea desde disco con `-lm mmap` en lugar de cargarla en memoria.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base. La evaluacion del autor se realizo sobre un buzon inventado de una carpinteria (104 correos, 45 ficheros) con 100 tareas (60 en aleman, 40 en ingles): busqueda, resumen, respuesta, adjuntos, archivado, movimiento, reenvio y siete trampas. Cada tarea se ejecuto tres veces sin razonamiento y una con `--reasoning-effort low`, con evaluacion automatica del resultado final.

## Capacidades
- Generacion de texto conversacional orientada a tareas de correo electronico.
- Uso de herramientas (tool calling) para buscar, leer, responder, archivar, mover y reenviar correo, con adjuntos.
- Razonamiento en modo bajo (`--reasoning-effort low`), que en las pruebas resolvio claramente mas tareas que sin razonamiento.
- Soporte multilingue limitado a aleman e ingles.
- Capacidad de seguir instrucciones de varios pasos dentro de un flujo de asistente de correo.
- No procesa imagenes: los ficheros solo leen y escriben texto, aunque el modelo original acepta imagenes.

## Casos de uso
- Asistente de correo con herramientas en aleman e ingles: el modelo puede encadenar busqueda, lectura, respuesta, archivado y reenvio sobre un buzon real, con 32.768 tokens de contexto para hilos largos y adjuntos, y cabiendo en una GPU de 12 GB.
- Clasificacion y enrutado de correo entrante: permite decidir destino, prioridad y accion (archivar, mover, escalar) mediante llamadas a herramientas, con el dominio de correo para el que se seleccionaron los expertos.
- Generacion de borradores de respuesta: redacta respuestas contextualizadas a partir del hilo y de los ficheros adjuntos, con modo de razonamiento bajo para mejorar la tasa de acierto.
- Extraccion de datos de correos y adjuntos de texto: resumen y extraccion de entidades (fechas, importes, referencias) en flujos documentales de empresa.
- Despliegue en estaciones de trabajo con GPU de 12 GB: su tamano en tarjeta (10,87 GB) y el uso de mmap para la tabla de n-gramas permiten ejecutarlo en hardware modesto sin servidor dedicado.
- Automatizacion de bandejas compartidas: procesamiento por lotes de correos con `-np 1` y contexto completo, adecuado para tareas programadas de limpieza, archivado o reenvio.
- Prototipado rapido con llama.cpp u Ollama: al ser GGUF y estar disponible en el Hub con `-hf`, permite pruebas locales sin infraestructura adicional.

## Benchmarks y rendimiento

Tareas de asistente de correo (100 tareas, buzon inventado de una carpinteria; tarea resuelta si se hace lo correcto y nada mas):

| Modelo | Tamano en tarjeta | Resueltas sin razonamiento | Resueltas con razonamiento bajo |
|---|---:|---:|---:|
| Original en 8 bits | 38,2 GB | 80,7 ± 3,1 % | 91,0 ± 2,9 % |
| Modelo completo al mismo tamano | 10,91 GB | 68,0 ± 3,2 % | 75,0 ± 4,4 % |
| Este fichero (160 expertos) | 10,87 GB | 83,3 ± 2,8 % | 93,0 ± 2,6 % |

Frente al modelo completo del mismo tamano, la media de ambos ajustes es 16,7 puntos superior (rango al 95 % de 10,5 a 22,7). La diferencia con el original esta dentro del ruido.

Coste de calidad medido:

| Metrica | Este fichero | Modelo completo mismo tamano |
|---|---:|---:|
| 100 preguntas factuales cortas en aleman, correctas | 83 | 90 |
| Divergencia KL, correo aleman / ingles | 0,142 / 0,080 | 0,351 / 0,202 |
| Divergencia KL, preguntas cotidianas aleman / ingles | 0,93 / 0,77 | 1,14 / 0,80 |
| Divergencia KL, codigo | 0,492 | 0,275 |

Velocidad (una GPU AMD RDNA 4 de 32 GB, Vulkan, llama.cpp b13724, todo en tarjeta, una peticion a la vez, `llama-bench`, tres ejecuciones):

| Tokens por segundo | Este fichero | Modelo completo mismo tamano |
|---|---:|---:|
| Lectura, 2.048 tokens | 3.431 ± 80 | 3.844 ± 23 |
| Escritura, 256 tokens | 104 ± 9 | 112 ± 0,2 |

## Requisitos de hardware
- VRAM estimada: 10,87 GB para la primera particion en GPU con 32.768 tokens de contexto (calculado para 12 GB, no probado en esa tarjeta). La segunda particion (40,96 GB, tabla de n-gramas en BF16) permanece en disco y se mapea con `-lm mmap`.
- GPU recomendadas: el autor solo ha medido en una AMD RDNA 4 de 32 GB con Vulkan; el tamano esta calculado para tarjetas de 12 GB. No hay datos para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo de 12 GB o mas, siempre que se disponga de SSD para los 40,96 GB adicionales de la particion de n-gramas.
- Opciones de despliegue: `llama.cpp` b13724 o posterior (`llama-server -hf rapidmark-app/Qwen4-35B-A3B-Mail-GGUF:12GB-160e -c 32768 -np 1 -fitt 128 -lm mmap --reasoning-effort low`). Formato GGUF, por lo que tambien es compatible con Ollama y otros motores basados en llama.cpp; no hay datos de vLLM ni TGI.
- Latencia y throughput medidos en RDNA 4 de 32 GB: 3.431 ± 80 tokens/s en lectura de 2.048 tokens y 104 ± 9 tokens/s en escritura de 256 tokens. En tarjetas de 12 GB la velocidad sera distinta y no esta medida.
- Descarga total: 51,8 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en correo (sin / con razonamiento bajo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fichero (160 expertos) | 43,99B totales / 3B activos (netos tras poda) | 32.768 | 83,3 % / 93,0 % | Apache 2.0 | GGUF en Hub, 10,87 GB en GPU + 40,96 GB en disco |
| Qwen4-35B-A3B completo cuantizado a 10,91 GB | 43,99B totales / 3B activos | 32.768 | 68,0 % / 75,0 % | Apache 2.0 | GGUF del propio autor |
| Qwen4-35B-A3B original en 8 bits | 43,99B totales / 3B activos | 32.768 | 80,7 % / 91,0 % | Apache 2.0 | 38,2 GB en GPU |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- Es una version modificada (expertos eliminados y pesos cuantizados), no una cuantizacion fiel del original; el autor no esta afiliado ni respaldado por Qwen.
- Dominio restringido: solo esta optimizado para correo en aleman e ingles. Para preguntas generales, codigo u otros idiomas el autor recomienda usar el modelo completo.
- Perdida de conocimiento: 83 aciertos frente a 90 en 100 preguntas factuales en aleman, y divergencia KL claramente peor en codigo (0,492 frente a 0,275).
- Riesgo de alucinacion y accion erronea: en las pruebas entre 7 y 17 de cada 100 tareas fallaron, por lo que hay que verificar lo que el asistente va a enviar antes de que salga.
- No procesa imagenes, a diferencia del modelo original.
- La dimension para 12 GB esta calculada, no probada; las mediciones se hicieron en una GPU de 32 GB.
- Requiere llama.cpp b13724 o superior y un SSD para la particion de 40,96 GB.
- Licencia Apache 2.0, permisiva para uso comercial, con la obligacion de mantener avisos y el texto de licencia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/rapidmark-app/Qwen4-35B-A3B-Mail-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fichero de licencia: https://huggingface.co/rapidmark-app/Qwen4-35B-A3B-Mail-GGUF/blob/main/LICENSE
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.

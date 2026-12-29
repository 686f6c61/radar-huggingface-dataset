# ryugyosoft/MiniCPM5-15B-A2.5B-onwx

## Resumen

MiniCPM5-15B-A2.5B-onwx es una conversión del modelo MoE MiniCPM5-15B-A2.5B de OpenBMB, publicada por el usuario ryugyosoft, empaquetada para ejecutarse en la NPU XDNA2 de los procesadores AMD Ryzen AI mediante la aplicación onwx 2.6.0 o superior. El modelo original cuenta con 160 expertos, 15 000 millones de parámetros totales y 2 500 millones activos por token; esta versión conserva la arquitectura de 28 capas con atención estándar y añade pesos cuantizados a int4 con GPTQ, además de los programas NPU ya compilados.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de 15B con activación dispersa sobre hardware de consumo (Ryzen AI Max+ 395) sin GPU dedicada, alcanzando unos 27 tokens por segundo en generación de texto y 16,5 tok/s con 16K de contexto. Incluye un modelo borrador DSpark para decodificación especulativa y un modo que descarga expertos desde SSD para equipos con menos memoria. No es una distribución oficial de OpenBMB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE denso por capa con atención estándar (query 32 cabezas, key/value 2 cabezas, puerta sigmoide en salida); expertos compartidos y enrutados |
| Parametros totales | 15B (indicado en el nombre del modelo) |
| Parametros activos | 2.5B por token |
| Longitud de contexto | 262 144 tokens en esta conversión (el modelo original soporta 524 288) |
| Tipos de cuantizacion | int4 (escala y mínimo bf16 por grupo de 128 entradas), GPTQ con rotación Hadamard y signos aleatorios; caché KV en int8 tras rotación; router y normalizaciones en precisión original |
| Idiomas soportados | japonés, inglés, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | `blobs/L*.wgt` (int4, orden de lectura NPU), `blobs/L*.host.npz` (router), `blobs/head.wgt`, `embed.bf16`, programas NPU en `plans/` y `dspark/`; tokenizer y plantilla de chat del modelo original |
| Numero de expertos | 160 expertos enrutados, 16 activos por token, más 1 experto compartido, desde la capa 2 hasta la 28 |
| Tamano del repositorio | 8,8 GB (incluye 0,33 GB del modelo borrador de decodificación especulativa) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 28 capas. Todas las capas emplean atención estándar con 32 cabezas de query, 2 de key/value y una puerta sigmoide en la salida de atención. A partir de la segunda capa, cada bloque incluye una mezcla de expertos con 160 expertos enrutados de los que se activan 16 por token más un experto compartido. El router se ejecuta en CPU y las matrices lineales, la atención, los expertos y la cabeza LM se ejecutan en los 32 motores de IA de la NPU XDNA2.

Los pesos se cuantizaron a int4 con GPTQ y rotación Hadamard del lado de entrada junto con signos aleatorios (las matrices down de los expertos no se rotan). El router y las normalizaciones se mantuvieron en precisión original. La precisión resultante frente al modelo BF16 original reporta una divergencia KL de aproximadamente 0,06 y una coincidencia de top-1 del 89 % en 3 427 tokens de prueba (chat y documentos, fuera del conjunto de ajuste); la cuantización int4 sin GPTQ daba KL 0,32 y 78 %. La decodificación especulativa utiliza el modelo borrador MiniCPM5-15B-A2.5B-DSpark de OpenBMB (5 capas, int4), que predice 7 tokens a la vez leyendo cinco puntos intermedios del modelo principal y estima su confianza para elegir cuántos tokens verificar (entre 2 y 8).

## Capacidades

- Generación de texto y conversación multi-turno en japonés, inglés y chino.
- Modo de razonamiento activable y desactivable (etiquetas think) y soporte de llamada a herramientas.
- Decodificación especulativa integrada mediante el modelo DSpark, con verificación adaptativa según confianza y tiempo de cálculo medido.
- Ejecución local en NPU AMD XDNA2 con programas precompilados y API compatible con OpenAI en `http://127.0.0.1:8100/v1`.
- Gestión de memoria configurable: los expertos pueden residir íntegramente en RAM o leerse desde SSD.
- Soporte de contexto largo de hasta 262 144 tokens, con degradación de rendimiento a medida que crece el contexto.
- No dispone de capacidad de visión: no puede leer imágenes.

## Casos de uso

- Asistente de código local en un portátil con Ryzen AI Max: el modelo genera código a unos 38-42 tok/s con contexto corto y 27 tok/s tras un documento de 28K, lo que permite integrarlo en editores o scripts de refactorización sin conexión a servicios externos.
- Automatización de tareas estructuradas con salida JSON: la decodificación especulativa alcanza unos 48 tok/s en JSON, adecuada para pipelines de extracción de datos o formularios.
- Atención al cliente en japonés, inglés o chino: el contexto de 262K permite mantener historiales extensos y el modo de razonamiento ayuda en consultas técnicas, con la salvedad de que la velocidad baja a 16,5 tok/s con 16K.
- Inferencia soberana o en entornos sin GPU: al ejecutarse sobre la NPU del propio Ryzen, evita enviar datos a la nube y funciona en un portátil con 9,7 GB de RAM más unos 30 MB por cada 1K de contexto.
- Prototipado con API compatible con OpenAI: se puede sustituir un endpoint remoto por el local en aplicaciones existentes cambiando la base URL, útil para desarrollo offline en entornos corporativos.
- Equipos con memoria limitada: configurando 4 GB de expertos en memoria el consumo baja a unos 6,7 GB con 20-23 tok/s, permitiendo ejecutar el modelo en máquinas modestas con SSD NVMe.
- Razonamiento matemático asistido: con decodificación especulativa alcanza 43-53 tok/s en tareas matemáticas, adecuado para tutoría o resolución de problemas paso a paso en local.
- Evaluación e investigación de decodificación especulativa: el repositorio expone el comportamiento del borrador DSpark, útil para estudiar trade-offs entre latencia y precisión en hardware NPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye métricas de fidelidad de cuantización y rendimiento del sistema:

| Metrica | Valor |
|---|---|
| KL frente a BF16 original | ~0,06 |
| Coincidencia top-1 | ~89 % (3 427 tokens, chat y documentos) |
| Velocidad de carga de prompt (1K / 2K / 4K / 8K / 16K) | 1 249 / 1 489 / 1 523 / 1 294 / 1 000 tok/s |
| Generación (contexto corto / 2K / 8K / 16K) | ~27 / 25 / 20 / 16,5 tok/s |
| Generación con especulación (código, JSON, matemáticas) | ~38-42, ~48, ~43-53 tok/s |
| Generación de código tras 2K / 8K / 16K / 28K | ~41 / 34 / 31 / 27 tok/s |
| Modo con expertos en SSD (4 GB en RAM) | ~20-23 tok/s generación; 770-830 tok/s carga de prompt |
| Plataforma medida | Ryzen AI Max+ 395, Windows 11, onwx 2.6.0 |

## Requisitos de hardware

- NPU XDNA2: Ryzen AI Max (verificado en Ryzen AI Max+ 395) y Ryzen AI 300 (el fabricante lo incluye como soportado, sin verificar en ese caso).
- CPU con AVX-512 y, en Ubuntu, controlador amdxdna además de XRT; en Windows 11, controlador NPU de AMD.
- Memoria: aproximadamente 9,7 GB de RAM más unos 30 MB por cada 1 000 tokens de contexto con todos los expertos en memoria; alrededor de 6,7 GB configurando 4 GB de expertos en caché y leyendo el resto desde SSD NVMe.
- Almacenamiento: 8,8 GB para el modelo (incluido el borrador DSpark).
- Despliegue: aplicación onwx 2.6.0 o superior, con servidor local y API compatible con OpenAI; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, ya que los pesos están en formato propio de la NPU.
- No cabe en GPU de consumo por su formato específico de NPU; no se han publicado requisitos para GPU.
- Latencia y throughput medidos en Ryzen AI Max+ 395: 27 tok/s con contexto corto, 16,5 tok/s a 16K, y hasta ~53 tok/s con especulación en matemáticas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-onwx | 15B totales, 2.5B activos | 262 144 | Apache-2.0 | Hugging Face (esta ficha) |
| openbmb/MiniCPM5-15B-A2.5B | 15B totales, 2.5B activos | 524 288 | Apache-2.0 | Hugging Face (modelo base, pesos BF16) |
| openbmb/MiniCPM5-15B-A2.5B-DSpark | Modelo borrador de 5 capas | No disponible | Apache-2.0 | Hugging Face |
| Alternativas MoE de ~15B activando ~2-3B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es una distribución oficial de OpenBMB; los cambios respecto al modelo base se documentan en `NOTICE`.
- El formato propio (`*.wgt`, programas NPU compilados) impide cargar los pesos en frameworks estándar como vLLM, llama.cpp o Ollama; requiere onwx 2.6.0 o posterior.
- No dispone de capacidades multimodales: no puede procesar imágenes.
- La decodificación especulativa puede tardar un 2-3 % más en respuestas cortas y, aunque a temperatura 0 la salida es determinista, puede diferir de la versión sin especulación en tokens con probabilidades casi empatadas.
- En Ubuntu el funcionamiento y el rendimiento no han sido verificados por el autor.
- La cuantización int4 introduce una divergencia de KL de ~0,06 frente a BF16; el 11 % de tokens con menor probabilidad pueden cambiar.
- El contexto máximo es la mitad del modelo original (262 144 frente a 524 288) y la velocidad cae notablemente con contextos largos.
- El modelo está orientado a japonés, inglés y chino; el rendimiento en castellano no está documentado.
- Riesgo de alucinación y sesgos heredados del modelo base; no se han publicado evaluaciones de sesgo en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución recogidas en `NOTICE`.

## Enlaces

- https://huggingface.co/ryugyosoft/MiniCPM5-15B-A2.5B-onwx
- https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-DSpark
- https://huggingface.co/ryugyosoft/onwx

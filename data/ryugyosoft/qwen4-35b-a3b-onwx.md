# ryugyosoft/Qwen4-35B-A3B-onwx

## Resumen

Qwen4-35B-A3B-onwx es una conversión del modelo Qwen4-35B-A3B de Alibaba Cloud, publicada por el usuario ryugyosoft, para ejecutarse en la NPU XDNA2 de los procesadores AMD Ryzen AI mediante la aplicación onwx. El modelo original es un MoE de 35.000 millones de parámetros totales con 256 expertos, de los que se activan unos 3.000 millones por token, e incorpora visión (pipeline image-text-to-text). Esta conversión mantiene la licencia Apache-2.0 y empaqueta los pesos en int4 junto con los programas NPU ya compilados (xclbin), de modo que no hace falta compilar en el equipo del usuario.

La relevancia de esta ficha es doble: por un lado documenta las innovaciones arquitectónicas de la familia Qwen4 (hyper-connections, n-gram embeddings, DeltaNet con compuerta sigmoide y atención dispersa QSA), y por otro muestra un caso real de despliegue de un MoE de 35B en hardware de consumo con NPU, con un uso de memoria de aproximadamente 21,5 GB y velocidades de generación en torno a 16 tok/s en un Ryzen AI Max+ 395.

El repositorio ocupa 33 GB, de los cuales 11,5 GB corresponden a la tabla de n-gram embeddings almacenada en disco. La conversión cuantiza a int4 con escalas bf16 cada 128 entradas de entrada, aplica rotación Hadamard y ajuste GPTQ en determinadas matrices, y ofrece un modo de decodificación especulativa (MTP) que eleva el throughput hasta 20 tok/s en código con temperatura 0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con capas DeltaNet (30) y de atención (10), hyper-connections (4 flujos residuales), n-gram embeddings y atención dispersa QSA; ViT de 27 capas y anchura 1152 para visión |
| Parametros totales | 35B (modelo base Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B por token (256 expertos) |
| Longitud de contexto | Hasta 262.144 tokens (el rendimiento decae con la longitud) |
| Tipos de cuantizacion | int4 con escalas bf16 cada 128 entradas y rotación Hadamard; matrices de atención en doble int4 (aprox. 8 bits); GPTQ en DeltaNet, atención y expertos compartidos; router en fp32; caché KV en int8; tabla n-gram en IQ4_NL |
| Idiomas soportados | Japonés e inglés (según la model card de esta conversión) |
| Licencia | Apache-2.0 |
| Formato de pesos | Formato propietario de onwx: `blobs/L*.wgt` (int4 empaquetado para NPU), `blobs/L*.hc.npz` (int8 CPU), `ple.npz`, `ple_table.bin`, `vision.npz` (bf16), `plans/` con xclbin e instrucciones; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen4-35B-A3B mantiene la forma de capas de Qwen3.6 (30 capas DeltaNet, 10 capas de atención y un MoE de 256 expertos) y añade tres elementos nuevos. El primero son las hyper-connections: cuatro flujos residuales en paralelo, donde la entrada de cada bloque se construye normalizando cada flujo, aplicando una compuerta de bajo rango y promediando, y la salida se reparte de vuelta con pesos por flujo; esta mezcla se ejecuta en CPU con AVX-512 e int8 (80 veces por token). El segundo son los n-gram embeddings en la segunda capa: un hash de las secuencias de 2 a 3 tokens previos indexa una tabla de 160 millones de filas de la que se leen 16 filas por paso, que pasan por compuerta y convolución antes de sumarse al residual. El tercero es un cambio en la compuerta de salida de DeltaNet, que pasa de silu a sigmoide.

La atención incorpora QSA (atención dispersa): hasta 2.048 tokens se comporta como atención densa y más allá aproxima la atención a todos los tokens; la diferencia frente a fp32 medida por el autor es KL 0,007 hasta 4.000 tokens. La cuantización es especialmente delicada en Qwen4: con el mismo int4 que Qwen3.6 la divergencia KL frente a fp32 era de 0,16 (frente a 0,004 en Qwen3.6), por lo que se aplicaron doble int4 en atención, GPTQ en DeltaNet, atención y expertos compartidos (calibrado con unos 4.000 tokens de documentación y código de onwx) y round-to-nearest en los expertos enrutados. El resultado declarado es KL 0,11 frente a fp32, o 0,095 con el redondeo equivalente a Q4_K de llama.cpp.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto conversacional multi-turno en japonés e inglés.
- Razonamiento con modo de pensamiento configurable en tres niveles de profundidad: low, high y xhigh.
- Comprensión de imágenes (image-text-to-text) mediante el ViT de Qwen4; no admite vídeo.
- Llamada a herramientas (tool calling) y uso como agente con razonamiento multi-paso.
- Generación de código, con mejora de throughput mediante decodificación especulativa MTP a temperatura 0.
- Procesamiento de contextos largos de hasta 262.144 tokens, con degradación progresiva de velocidad.
- Servidor compatible con la API de OpenAI en `http://127.0.0.1:8100/v1`, lo que permite integrarlo con clientes existentes.
- Ejecución en NPU XDNA2 con los 32 motores de IA del chip para las capas DeltaNet, atención, expertos y LM head.

## Casos de uso

- Asistente de código en local: con tool calling y MTP activo a temperatura 0, el modelo genera código a unos 20 tok/s en un Ryzen AI Max+ 395, suficiente para autocompletado interactivo y revisión de parches sin enviar código a la nube.
- Análisis de documentación técnica con imágenes: al aceptar entradas image-text-to-text, puede procesar capturas de diagramas de arquitectura o errores de consola junto con el texto explicativo, con una codificación de imagen de aproximadamente 2 segundos a 512×512.
- Atención al cliente en japonés e inglés: la ventana de 262.144 tokens permite mantener conversaciones largas con historial completo y documentos de referencia adjuntos, y la API compatible con OpenAI facilita integrarlo en un backend existente.
- Procesamiento de repositorios completos: con contexto largo y QSA, se pueden cargar miles de tokens de código y documentación (el autor mide 13.000 tokens de contexto a unos 12,8 tok/s) para tareas de resumen, búsqueda semántica o generación de pruebas.
- Agente local con acceso a herramientas: el soporte de function calling y razonamiento multi-paso permite construir flujos que consulten APIs internas, ejecuten comandos o consulten bases de datos, todo ejecutado en la NPU del equipo.
- Despliegue en estaciones de trabajo sin GPU dedicada: en equipos con Ryzen AI 300 o Max y 32 GB o más de memoria, el modelo cabe en unos 21,5 GB y ofrece inferencia privada sin depender de servicios externos.
- Prototipado de aplicaciones multimodales: la combinación de visión, contexto largo y API local permite validar productos de análisis de documentos o asistencia visual antes de migrar a infraestructura en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros). El autor únicamente reporta métricas de fidelidad de cuantización y de velocidad en hardware concreto:

| Metrica | Valor declarado |
|---|---|
| Divergencia KL frente a fp32 | 0,11 (0,095 con redondeo equivalente a Q4_K) |
| Carga de prompt, 2.000 tokens (Windows 11) | Aproximadamente 6,6 s |
| Carga de prompt, 4.000 tokens (Windows 11) | Aproximadamente 13,5 s |
| Carga de prompt, 7.400 tokens (Windows 11) | Aproximadamente 29 s |
| Carga de prompt, 13.000 tokens (Ubuntu 26.04) | Aproximadamente 57 s |
| Generación de texto | Aproximadamente 16 tok/s |
| Generación con MTP a temperatura 0 | 17-20 tok/s (código hasta 20; japonés 17-18) |
| Generación con 13.000 tokens de contexto (Ubuntu) | Aproximadamente 12,8 tok/s |
| Codificación de imagen 512×512 | Aproximadamente 2 s |
| Generación con expertos en SSD (4 GB en memoria) | Aproximadamente 9 tok/s, uso total de unos 8 GB |

## Requisitos de hardware

- NPU XDNA2 de AMD: Ryzen AI Max (Strix Halo, p. ej. Ryzen AI Max+ 395) o Ryzen AI 300 (Strix Point, p. ej. Ryzen AI 9 HX 370).
- Sistema operativo: Windows 11 con el driver NPU de AMD, o Ubuntu con driver amdxdna y XRT.
- CPU con AVX-512 obligatorio, ya que las hyper-connections y los n-gram embeddings se calculan en CPU.
- Memoria: aproximadamente 21,5 GB si todos los pesos residen en RAM, más unos 24 MB por cada 1.000 tokens de contexto; con expertos en SSD el uso baja a unos 8 GB.
- Almacenamiento: 33,1 GB de descarga, con la tabla n-gram (11,5 GB) permaneciendo en disco.
- Despliegue: aplicación onwx 1.7.0 o superior, que expone un servidor compatible con OpenAI; no se contemplan vLLM, llama.cpp, Ollama ni TGI para este formato de pesos.
- Throughput y latencia: los indicados en la tabla de benchmarks; no se dispone de datos para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-onwx | 35B totales, aprox. 3B activos | 262.144 tokens | Apache-2.0 | Solo NPU AMD XDNA2 vía onwx; pesos en formato propietario |
| Qwen/Qwen4-35B-A3B (base) | 35B totales, aprox. 3B activos | 262.144 tokens | Apache-2.0 | Pesos originales en Hugging Face; requiere infraestructura GPU convencional |
| Qwen3.6-35B-A3B | 35B totales, aprox. 3B activos | No disponible en la información proporcionada | No disponible en la información proporcionada | Referenciado por el autor como base de los programas NPU reutilizados |

No se dispone de datos de benchmarks que permitan comparar el rendimiento cualitativo con estas alternativas.

## Limitaciones y advertencias

- Solo funciona en NPU AMD XDNA2 con la aplicación onwx; no es portable a GPU NVIDIA, Apple Silicon ni a motores de inferencia estándar.
- El formato de pesos es propietario (`blobs/L*.wgt`, xclbin), por lo que no se puede cargar en llama.cpp, vLLM ni transformers.
- Requiere CPU con AVX-512; procesadores sin esta extensión no pueden ejecutar las hyper-connections ni los n-gram embeddings.
- Idiomas declarados limitados a japonés e inglés; el rendimiento en castellano no está verificado.
- No admite entrada de vídeo.
- La decodificación MTP puede divergir del resultado de generar token a token y vuelve automáticamente a generación normal cuando la predicción falla; se puede desactivar con `ONWX_MTP=0`.
- La cuantización int4 es sensible en Qwen4: el autor reporta KL 0,11 frente a fp32, superior al 0,004 de Qwen3.6 con la misma cuantización, lo que implica una pérdida de fidelidad mayor que en generaciones anteriores.
- El rendimiento decae con contextos largos (de 16 a 12,8 tok/s con 13.000 tokens) y la carga de prompts largos puede tardar decenas de segundos.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones independientes de esta conversión.
- La licencia Apache-2.0 permite uso comercial, pero los pesos derivan del modelo de Alibaba Cloud y la tabla n-gram del GGUF de Unsloth, cuyas condiciones deben respetarse.
- El repositorio no registra descargas ni valoraciones, por lo que no hay evidencia comunitaria de estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryugyosoft/Qwen4-35B-A3B-onwx
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Aplicación onwx: https://huggingface.co/ryugyosoft/onwx
- GGUF de referencia (tabla n-gram IQ4_NL): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF

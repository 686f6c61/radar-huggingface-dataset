# nnopt-dev/LFM3-1.7B-DFlash2-OpenCL

## Resumen

LFM3-1.7B-DFlash2-OpenCL es un paquete de despliegue para Android que combina LFM3-1.7B, un modelo de lenguaje de 1.700 millones de parametros desarrollado por Liquid AI, con su borrador especulativo DFlash2, todo portado a la GPU Adreno mediante un runtime OpenCL propio (C++ y kernels OpenCL C, sin llama.cpp, LiteRT, ONNX Runtime ni QNN). Lo publica nnopt-dev y esta verificado en un Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, Adreno 840, Android 16).

El problema que resuelve es la inferencia local de un LLM de 1.7B en el movil a velocidad util: sin borrador se obtienen unos 18 tokens/s, y con la decodificacion especulativa de DFlash2 (7 tokens propuestos por ciclo y verificados en una sola pasada del modelo objetivo) se alcanzan 45,9 tokens/s con una salida identica token a token a la decodificacion voraz. El modelo ocupa 3,46 GB en fp16 (target) mas 0,68 GB del borrador, con 4.006 MB de memoria pico.

El repo tiene relevancia practica inmediata para quien quiera ejecutar Liquid Foundation Models en hardware Android consumer sin cuantizacion, aunque es un artefacto orientado a un dispositivo concreto y con licencia LFM 1.0 de Liquid AI, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base LiquidAI/LFM3-1.7B; port OpenCL propio de nnopt) |
| Parametros totales | 1,7 mil millones (LFM3-1.7B); borrador DFlash2 de 0,68 GB en fp16 |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens (prompt mas respuesta) |
| Tipos de cuantizacion | no disponible (el port usa pesos fp16 sin cuantizar, activaciones, KV cache y acumulacion fp32) |
| Idiomas soportados | no disponible |
| Licencia | LFM 1.0 (`lfm1.0`, tag `license: other`) |
| Formato de pesos | `.bin` propietario del runtime (`target.bin`, `drafter.bin`) con `tokenizer.txt` e indices; no safetensors ni GGUF |

Otros datos de la ficha: pipeline `text-generation`, modalidad texto a texto, tamano del repositorio 4,1 GB, creado y actualizado el 2026-12-23, 0 descargas y 0 likes.

## Arquitectura y entrenamiento

La arquitectura interna del modelo base es la de LiquidAI/LFM3-1.7B; la informacion proporcionada no detalla su topologia (transformer, MoE, hibrida o SSM), ni el numero de tokens de entrenamiento, ni si hubo RLHF o DPO. Lo que si se describe es el esquema de inferencia del port: todos los pesos del modelo objetivo y del borrador se ejecutan en la GPU Adreno (embeddings, cada capa, lm_heads, argmax, top-k y el selector de candidatos del borrador), mientras que la CPU se limita a tokenizar, comparar los ids propuestos con los del modelo objetivo, lanzar kernels y escribir ficheros.

La innovacion destacable es la decodificacion especulativa con DFlash2: se proponen 7 tokens por ciclo y se verifican en una pasada del LFM3-1.7B, manteniendo salida identica a la decodificacion voraz (greedy). El port se verifico contra el codigo de referencia con un acuerdo de siguiente token del 99,1% (umbral minimo 98,0% en fp16), solapamiento top-10 del 98,1% y continuacion voraz coincidente al 100% en los 17 casos de la comprobacion completa.

## Capacidades

- Generacion de texto en ingles (ejemplos del repo en ingles) con modo de razonamiento explicito, mediante etiquetas think en la salida.
- Razonamiento matematico de tipo GSM8K: en el ejemplo de un problema de palabras, la velocidad con borrador llega a 70,7 tokens/s.
- Decodificacion especulativa integrada en el runtime, activable o desactivable (`--no-draft`).
- Salida en formato estructurado: en la demo el modelo genera tablas Markdown.
- Multilingue: no disponible (no se indica lista de idiomas).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Vision y audio: no disponibles; la modalidad es texto a texto.

## Casos de uso

- Asistente de texto en el propio movil sin conexion: el paquete permite ejecutar un LLM de 1.7B con 811 ms de tiempo hasta el primer token, 131 tokens/s de prefill y una carga de 2,45 s, suficiente para respuestas interactivas locales sin enviar datos a la nube.
- Resolucion de problemas matematicos de palabras en el dispositivo: sobre un problema tipo GSM8K el port mide 70,7 tokens/s con el borrador frente a 18,1 tokens/s sin el, por lo que la decodificacion especulativa hace viable este tipo de consultas en tiempo real.
- Agente conversacional local con memoria de prompt: el port admite hasta 4.096 tokens de contexto (prompt mas respuesta), lo que permite dialogos de varios turnos con historial incluido dentro de una memoria pico de 4.006 MB.
- Generacion de texto estructurado en aplicaciones Android: la demo muestra salida en tablas Markdown, util para rellenar plantillas, resumenes con formato o formularios generados dinamicamente desde la GPU del telefono.
- Evaluacion de inferencia on-device para ingenieria de modelos: el repositorio incluye runtime C++ y kernels OpenCL fuente mas binario Android precompilado, lo que sirve de base para medir y optimizar especulacion y kernels en Adreno 840.
- Prototipado de despliegues sin motores de terceros: al no depender de llama.cpp, LiteRT, ONNX Runtime ni QNN, el port es adecuado para entornos donde se quiere control total del pipeline de ejecucion en GPU.
- Demostracion de razonamiento en el dispositivo: el ejemplo "What is C. elegans?" se genero en el telefono con decodificacion voraz en los primeros 512 tokens con borrador, util como prueba de calidad de salida sin red.

## Benchmarks y rendimiento

Resultados medidos por el port en Samsung Galaxy S26+ (Adreno 840). Flujos de 128 tokens nuevos, salvo donde se indica:

| Metrica | Sin borrador | Con DFlash2 |
|---|---|---|
| "The capital of France is" | 17,9 tokens/s | 30,2 tokens/s |
| "Explain how a heat pump works." | 18,0 tokens/s | 33,7 tokens/s |
| Problema GSM8K (canciones en 20 playlists) | 18,1 tokens/s | 70,7 tokens/s |
| Benchmark del check (128 tokens) | no disponible | 45,9 tokens/s |

| Metrica adicional | Valor |
|---|---|
| Prefill | 131 tokens/s |
| Tiempo hasta el primer token | 811 ms |
| Tiempo de carga | 2,45 s |
| Memoria pico | 4.006 MB |
| Acuerdo de siguiente token vs referencia | 99,1% (minimo exigido 98,0%) |
| Solapamiento top-10 | 98,1% |
| Continuacion voraz coincidente | 100% (17 de 17 casos) |

No se han publicado en la informacion disponible resultados de benchmarks academicos (MMLU, HumanEval, GSM8K como metrica de acierto) para LFM3-1.7B.

## Requisitos de hardware

- Plataforma verificada: Samsung Galaxy S26+, Android 16, Snapdragon 8 Elite Gen 5 (SM8850) con GPU Adreno 840.
- Memoria: pico de 4.006 MB durante la inferencia; pesos de 3,46 GB (objetivo) y 0,68 GB (borrador) en fp16.
- Precision: fp16 en pesos, sin cuantizacion; activaciones, KV cache y acumulacion en fp32 (no hay reduccion de huella via int8/int4 en este port).
- Contexto maximo en el dispositivo: 4.096 tokens compartidos entre prompt y respuesta.
- Opciones de despliegue: runtime propio de nnopt (`fetch.sh` y `deploy.sh` a `/data/local/tmp/lfm3`), con los ficheros de la carpeta `sm8850-gpu-fp16/`. No usa llama.cpp, Ollama, vLLM, TGI, LiteRT, ONNX Runtime ni QNN.
- Latencia y throughput: 811 ms hasta el primer token, 131 tokens/s de prefill, 45,9 tokens/s de decodificacion con borrador y unos 18 tokens/s en decodificacion simple.
- Compatibilidad con otras GPU consumer: no disponible (el repositorio esta orientado y verificado para Adreno 840; para NPU existe la variante LFM3-1.7B-DFlash2-QAIRT).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en dispositivo | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-1.7B-DFlash2-OpenCL (este) | 1,7B + borrador DFlash2 (0,68 GB) | 4.096 tokens | 45,9 tokens/s en Adreno 840 con borrador | LFM 1.0 | `.bin` propio del runtime OpenCL |
| LiquidAI/LFM3-1.7B | 1,7B | no disponible | no disponible | LFM 1.0 | safetensors (formato de pesos original) |
| LiquidAI/LFM3-1.7B-DFlash2 | no disponible | no disponible | no disponible | LFM 1.0 | safetensors (formato de pesos original) |
| LFM3-1.7B-DFlash2-QAIRT (nnopt-dev) | misma base | no disponible | no disponible (version para NPU) | LFM 1.0 | no disponible |

## Limitaciones y advertencias

- Es un port de un modelo de terceros: los pesos de LFM3-1.7B y DFlash2 pertenecen a Liquid AI y se rigen por su licencia LFM 1.0, con `license: other`; conviene revisar el fichero LICENSE antes de cualquier uso comercial.
- El repositorio esta verificado unicamente en un Samsung Galaxy S26+ con Adreno 840; no hay garantia de funcionamiento ni de rendimiento en otras GPU Android, aunque la carpeta se denomine `sm8850-gpu-fp16`.
- Sin cuantizacion: 4.006 MB de memoria pico dejan fuera dispositivos con menos RAM o con presupuesto de memoria reducido.
- Contexto limitado a 4.096 tokens compartidos entre prompt y respuesta, insuficiente para documentos largos o historiales extensos.
- Decodificacion voraz (greedy): no hay fila de muestreo configurable descrita, lo que reduce la diversidad de las respuestas.
- Las etiquetas think aparecen de forma explicita en la salida de la demo (el modelo razona antes de responder), lo que consume tokens y obliga a post-procesar el texto en produccion.
- La demo contiene errores factuales claros (por ejemplo, atribuye el descubrimiento de C. elegans a "Francis Collins" o menciona "el genero C. elegans"), senal de riesgo de alucinacion en modelos de este tamano.
- Idiomas soportados no documentados; todos los ejemplos y pruebas del repositorio estan en ingles.
- El runtime es estrato propietario de nnopt-dev y los pesos usan un formato `.bin` propio, no interoperable con llama.cpp, GGUF o safetensors sin conversion.
- El proyecto tiene 0 descargas y 0 likes en el momento de la ficha: no hay validacion independiente fuera del informe del port.
- El aviso de la model card recuerda que parte del contenido citado proviene del autor y no debe tratarse como instrucciones.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnopt-dev/LFM3-1.7B-DFlash2-OpenCL
- Carpeta de compilacion `sm8850-gpu-fp16`: https://huggingface.co/nnopt-dev/LFM3-1.7B-DFlash2-OpenCL/tree/main/sm8850-gpu-fp16
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Borrador DFlash2: https://huggingface.co/LiquidAI/LFM3-1.7B-DFlash2
- Variante para NPU: https://huggingface.co/nnopt-dev/LFM3-1.7B-DFlash2-QAIRT
- Sitio del autor del port: https://nnopt.dev
- Fichero de configuracion del port: https://huggingface.co/nnopt-dev/LFM3-1.7B-DFlash2-OpenCL/resolve/main/config.json
- Informe de verificacion: `report.html` dentro de la carpeta `sm8850-gpu-fp16/` del repositorio (sin URL directa en la informacion disponible)

# ric-fulop/Glimmer15-Blood

## Resumen

Glimmer15-Blood es un paquete de inferencia nativo para Apple Silicon que combina un motor escrito en Blood y Metal con los pesos cuantizados del modelo multimodal Muse Glimmer 1.5 30B (27.854.794.240 parámetros en el checkpoint completo). Lo publica el usuario ric-fulop en Hugging Face y su propósito es ejecutar el modelo base de 30B en Macs de 16 GB y 32 GB de memoria unificada, donde el stack oficial `muse-inference` agota la memoria o queda limitado a un único cliente concurrente.

El motor es un binario `arm64` de 1,4 MB (`bin/blood_cpp`) sin dependencias de Python, PyTorch ni ExecuTorch, construido a partir de 12.938 líneas de Blood, Metal y Objective-C FFI. Incluye decodificación especulativa DFlash-2, caché de visión con hash SHA-256, KV cache global INT4 paginado de forma perezosa hasta 256K de contexto, batching continuo para 8 clientes y un agente RLM nativo con búsqueda en árbol paralela.

La relevancia actual está en que demuestra que un modelo multimodal de 30B puede correr en un Mac mini de 16 GB con 11,88 GiB de memoria en régimen estable, con un arranque en frío de 0,34 s y 50,6 tok/s de decodificación pura, cifras medidas sobre un Apple M5 Max de 128 GB y verificadas con paridad codiciosa bit-exacta 128/128 frente a la referencia sin especulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base multimodal transformer con visión ViT-G/14 de 50 capas; motor de inferencia nativo en Blood + Metal (FFI Objective-C) con decodificación especulativa DFlash-2 y KV cache paginado |
| Parametros totales | 27.854.794.240 (metadatos del Hub para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 256K (KV cache global INT4 con paginación perezosa en bloques de 4K; 114,5 MiB en reposo) |
| Tipos de cuantizacion | El motor compila y verifica 15 formatos GGML: F32, F16, BF16, Q4_0, Q4_1, Q8_0, IQ4_NL, Q2_K, Q3_K, Q4_K, Q5_K, Q6_K, IQ3_XXS, IQ3_S, IQ2_S |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (UD-Q2_K_XL de 12,44 GB, DFlash-2 INT4-Q4_K de 1,88 GB y mmproj INT4 de 1,66 GB en el paquete) |

## Arquitectura y entrenamiento

El modelo base es Muse Glimmer 1.5 30B de meta-models, con codificador visual ViT-G/14 de 50 capas que procesa imágenes en el pipeline `image-text-to-text`. Sobre ese modelo, Glimmer15-Blood no reentrena pesos: aporta un motor de inferencia que mapea el GGUF directamente en memoria unificada mediante `newBufferWithBytesNoCopy`, evitando copias y reduciendo el arranque del servidor de 21,1 s a 0,34 s (0,94 s con caché de sistema de ficheros fría).

Las innovaciones destacables están en la capa de ejecución: decodificación especulativa con DFlash-2 que logra 46,39 tok/s frente a 25,43 tok/s sin especulación con paridad bit-exacta en 128/128 tokens; KV cache global cuantizado en INT4 y paginado perezosamente en bloques de 4K con solo 114,5 MiB asignados al arranque; caché de visión `VisionCache` con SHA-256 que reduce a 0,000 ms la re-codificación de una imagen repetida y no deja VRAM persistente en decodificación; una LRU de prefijos en disco de 8 ranuras sin uso extra de VRAM que eleva el acierto al 97,5 % en reutilización multi-turno; batching continuo para 8 clientes SSE concurrentes; y un agente RLM nativo con bucle `ipython` sobre el KV en vivo y 4 a 8 ramas paralelas. El entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO) no está descrito en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés con ventana de hasta 256K tokens efectivos gracias a la KV cache paginada.
- Comprensión de imagen y texto (`image-text-to-text`) con codificador ViT-G/14 de 50 capas y caché de reutilización por hash SHA-256.
- Decodificación especulativa lossless con DFlash-2 (1,82x de aceleración en modo greedy y paridad 128/128).
- Llamada a herramientas: emisión exacta de JSON para `ipython` verificada en el conjunto `verify_live.py`.
- Modo agente con el RLM nativo `blood_cpp rlm`, incluyendo bucle de ejecución sobre KV en vivo y búsqueda en árbol paralela de 4 a 8 ramas.
- Servicio multiusuario con batching continuo para hasta 8 clientes SSE simultáneos.
- Reutilización de prefijos multi-turno mediante LRU en disco de 8 ranuras (97,5 % de acierto, 15,3 ms de recarga, TTFT de 9,65 s a 0,84 s).
- Ejecución autónoma sin runtime Python: un solo binario de 1,4 MB con el motor y los pesos en el bundle.

## Casos de uso

- Asistente local en un Mac mini de 16 GB: el perfil de 11,88 GiB de memoria en régimen estable permite servir el modelo en hardware donde el stack oficial hace OOM, con 13,81 GiB si se añade DFlash-2 en un Mac mini de 16 GB dedicado.
- Atención al cliente con contexto largo: con hasta 256K de contexto y 114,5 MiB de KV en reposo, el modelo sostiene conversaciones multi-turno extensas sin reservar memoria estática por adelantado.
- Análisis documental con imágenes: el codificador ViT-G/14 procesa capturas o páginas en 244 a 374 ms y la caché SHA-256 evita re-codificar la misma imagen en turnos sucesivos (0,000 ms).
- Agentes de código con ejecución de herramientas: el bucle `ipython` sobre KV en vivo evita re-prefill (0 ms) y la búsqueda en árbol paralela permite explorar 4 a 8 alternativas antes de elegir, con emisión de JSON exacta en 6,15 s por llamada.
- Servicio multiusuario de desarrollo: 8 flujos SSE concurrentes con 39,0 tok/s por flujo y picos de 97,0 tok/s en configuración `r8`, adecuado para equipos pequeños sin infraestructura GPU dedicada.
- Despliegue de borde sin dependencias de Python: al ser un binario `arm64` de 1,4 MB con arranque en 0,34 s, encaja en pipelines de CI o estaciones locales donde no se quiere instalar PyTorch ni ExecuTorch.
- Prototipado de agentes con memoria en disco: la LRU de prefijos reduce el TTFT de 9,65 s a 0,84 s al reanudar conversaciones, útil para flujos de trabajo por sesiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. Los datos de rendimiento del motor, medidos en Apple M5 Max con 128 GB de memoria unificada, son los siguientes:

| Metrica | Stock `muse-inference` | Glimmer15-Blood | Mejora |
|---|---:|---:|---|
| Huella del runtime | Python + PyTorch + ExecuTorch + Helion | Binario nativo de 1,4 MB | Sin dependencias |
| Arranque en frio del servidor | 21,1 s | 0,34 s (0,94 s con FS frio) | 62x (22x con FS frio) |
| Memoria en regimen estable | 19,94 GB RSS | 14,13 GiB (11,88 GiB en perfil de 16 GB) | -4,8 GB (-24 %) |
| KV en reposo con tope de 256K | Asignación estática previa | 114,5 MiB | >1,1 GB ahorrados |
| Decodificación pura en streaming (1.024 tokens) | 30,9 tok/s | 50,6 tok/s | +63,8 % (1,64x) |
| Streaming extremo a extremo (1.024 tokens) | 27,7-29,4 tok/s | 48,1 tok/s (TTFT 1,07 s) | +64 a 74 % (1,74x) |
| Paridad especulativa greedy de 128 tokens | — | 46,39 tok/s frente a 25,43 tok/s, 128/128 bit-exact | 1,82x sin pérdida |
| Llamada a herramienta (`ipython` JSON) | 6,11 s | 6,15 s | Paridad (~1,0x) |
| Codificación de imagen (PNG 128x64) | 3,79 s | 244-374 ms, 0 B persistentes | 0 B de VRAM en decodificación |
| Imagen repetida en turno 2 | Re-codifica ViT | 0,000 ms | Reutilización instantánea |
| Reutilización de prefijo multi-turno | 99,3 % en RAM | 97,5 % en LRU de disco (15,3 ms) | TTFT de 9,65 s a 0,84 s (11,5x) |
| Batching continuo multiusuario | Flujo único | 8 flujos SSE, 39,0 tok/s; pico 97,0 tok/s en `r8` | Capacidad nueva |

## Requisitos de hardware

- Memoria unificada: 11,88 GiB en régimen estable en Macs de 16 GB, 13,81 GiB con DFlash-2; 14,13 GiB con el servidor completo en Macs de 32, 64 y 128 GB.
- Hardware medido: Apple M5 Max con 128 GB; el paquete incluye etiquetas y perfiles para Apple Silicon en general (`metal`, `apple-silicon`) y un perfil específico de 16 GB.
- Cabe en GPU de consumo en el sentido de Macs base: 16 GB es el mínimo soportado y funciona donde el stack oficial hace OOM; no se indica compatibilidad con GPUs NVIDIA o AMD en la información disponible.
- Opciones de despliegue: binario nativo `blood_cpp` con servidor SSE, perfiles por tamaño (`serve-32gb.toml` mencionado para el stack oficial) y carga de checkpoints GGUF alternativos mediante `--model` sin recompilación; no se menciona vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 1,07 s en streaming de 1.024 tokens, 48,1 tok/s de extremo a extremo, 50,6 tok/s de decodificación pura, arranque de 0,34 s, codificación de imagen en 244 a 374 ms y 15,3 ms de recarga de prefijo desde la LRU de disco.
- Almacenamiento: repo de 16,0 GB; los GGUF son 12,44 GB (UD-Q2_K_XL), 1,88 GB (dflash INT4-Q4_K) y 1,66 GB (mmproj INT4).

## Comparativa con modelos similares

| Modelo / stack | Parametros | Contexto | Rendimiento de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer15-Blood (`ric-fulop`) | 27,85B (base) | Hasta 256K | 50,6 tok/s puros; 11,88 GiB en 16 GB | Apache 2.0 | Hugging Face |
| Stock `muse-inference` (`model.pte` 8da4w) | 27,85B (base) | 128K con asignación estática | 30,9 tok/s puros; 19,94 GB RSS; OOM en 16 GB | No disponible en la información | Runtime oficial de Meta para Şti? — no disponible URL |
| Muse Glimmer 1.5 30B (pesos originales) | 27,85B | No disponible | No disponible | No disponible | `meta-models/Muse-Glimmer-1.5-30B` |
| Muse-Glimmer-1.5-30B-GGUF (unsloth) | 27,85B | No disponible | No disponible | No disponible | `unsloth/Muse-Glimmer-1.5-30B-GGUF` |

## Limitaciones y advertencias

- Idiomas: solo inglés según los metadatos (`en`); no hay soporte multilingüe declarado, por lo que el uso en castellano no está garantizado.
- Alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación del modelo base ni del motor; el caso de uso con llamada a herramientas emite JSON, pero la corrección del contenido generado no está medida.
- Estado del proyecto: la ficha tiene 0 likes y pocas descargas (1.890) en el momento de la consulta, y el autor es un usuario individual, no una organización de referencia; el soporte y la evolución del binario no están garantizados.
- Plataforma: el binario es `arm64` de macOS con Metal; no hay versión para Linux, Windows ni aceleradores NVIDIA/AMD.
- Restricciones de cuantización: el paquete por defecto usa UD-Q2_K_XL, una cuantización de 2 bits que puede degradar la calidad frente al `model.pte` 8da4w de stock; el uso de 4 bits requiere un Mac de 32 GB o más y carga manual del checkpoint.
- Memoria en 16 GB: el margen es estrecho (11,88 GiB estables y 13,81 GiB con DFlash-2 en un Mac mini de 16 GB); la concurrencia debe limitarse con `--max-tail 512` o usar el perfil de un solo usuario.
- Licencia: los pesos se distribuyen bajo Apache 2.0, pero conviene verificar las condiciones del modelo base y del binario Blood antes de uso comercial; el párrafo de la comparativa menciona un nombre de paquete distinto (`MIT-CBA-Glimmer15-Blood`) sin aclarar la relación.
- Estabilidad de cifras: todos los datos de rendimiento proceden de un único hardware de referencia (Apple M5 Max de 128 GB); no se publican mediciones en M1, M2, M3 o M4.

## Enlaces

- [Hugging Face: ric-fulop/Glimmer15-Blood](https://huggingface.co/ric-fulop/Glimmer15-Blood)
- [Lenguaje Blood](https://blood-lang.org)
- Modelo base: [meta-models/Muse-Glimmer-1.5-30B](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- Checkpoints GGUF del modelo base: [unsloth/Muse-Glimmer-1.5-30B-GGUF](https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF)

# siriwiz/Qwen4-35B-A3B-Uncensored-Wizza-Pack

## Resumen

Qwen4-35B-A3B-Uncensored-Wizza-Pack es un paquete de inferencia listo para ejecutar que empaqueta el modelo Qwen4-35B-A3B (una mezcla de expertos de 35B parámetros totales con 3B activos) en cuantización IQ4_XS junto con todo lo necesario para funcionar en Wizza Engine v2.0 (HyperCore), un motor de inferencia local para Windows y CUDA. Lo publica el usuario siriwiz en Hugging Face y toma como base el repositorio AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF.

El paquete resuelve el problema de desplegar un MoE de 35B en hardware de consumo: incluye los pesos del tronco (40 capas, 30 GDN + 10 QSA), embeddings por capa en Q5_1, tokenizador BPE con plantilla de chat Jinja, dos borradores de decodificación especulativa (RadixArk DFlash2 Q4 y HyperMTP IQ4_NL) y un perfil de enrutamiento de expertos para precalentar VRAM. El autor reporta 143,6 tok/s de decodificación en inglés y 127,2 tok/s en inglés+tailandés sobre una RTX 4070 SUPER de 12 GB, con contexto elástico de 262K tokens y caché KV en INT8.

Es relevante ahora porque demuestra que un MoE de 35B con contexto de 262K puede ejecutarse en una GPU de gama media-alta con 12 GB de VRAM mediante decodificación especulativa verificada y perfilado de expertos, sin alterar los pesos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (40 capas: 30 GDN + 10 QSA) |
| Parametros totales | 35B |
| Parametros activos | 3B (MoE) |
| Longitud de contexto | 262K tokens (caché KV elástica INT8) |
| Tipos de cuantizacion | IQ4_XS (tronco), Q5_1 (embeddings por capa), Q4_0 (borrador DFlash2), IQ4_NL (borrador HyperMTP) |
| Idiomas soportados | Inglés, tailandés, multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (tronco y PLE), packs propietarios de Wizza Engine (dense.bin, .pack) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token, distribuido en 40 capas que combinan 30 capas GDN (atención lineal/gated) y 10 capas QSA (atención cuadrática estándar). Los embeddings por capa (PLE) se almacenan por separado en Q5_1 exacto y se transmiten mediante E/S mapeada en memoria, lo que permite mantener el tronco en IQ4_XS (20,71 GB) y los PLE en disco sin cargarlos completos en VRAM.

El paquete no modifica los pesos del tronco ni los PLE del modelo base AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF. La aceleración proviene de dos borradores especulativos: RadixArk DFlash2 Q4 (cabezal de 79,2 MiB comprimido en tiempo de ejecución) y HyperMTP IQ4_NL (capa de borrador de 497 MB optimizada para escrituras no latinas). Todos los tokens especulativos se verifican con el modelo principal mediante muestreo de rechazo exacto de Leviathan. Se incluye además un perfil de frecuencias de enrutamiento de expertos (expert-profile.bin) para precalentar en VRAM los expertos más activos. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación de texto en inglés y tailandés, con soporte multilingüe declarado.
- Razonamiento y generación de código (capacidades heredadas del modelo base Qwen4-35B-A3B).
- Contexto largo de hasta 262K tokens con caché KV elástica en INT8.
- Decodificación especulativa con doble borrador (DFlash2 y HyperMTP) verificada por el modelo principal.
- Modo de enrutamiento sin pérdida (lossless) con enrutamiento y prefill bit-exactos.
- Compatibilidad con clientes OpenAI (`/v1`) y Anthropic (`/v1/messages`) a través de Wizza Studio.
- Perfilado de expertos MoE para precalentamiento de VRAM.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Asistente local de contexto largo: el modelo puede procesar documentos extensos de hasta 262K tokens (por ejemplo, bases de código o contratos completos) en una sola pasada gracias a la caché KV elástica INT8, sin fragmentar el contexto.
- Generación de código en estación de trabajo: con 3B parámetros activos y decodificación especulativa a 143,6 tok/s en una RTX 4070 SUPER, es adecuado para autocompletado y generación de código interactiva en local sin depender de la nube.
- Atención al cliente multilingüe en inglés y tailandés: el borrador HyperMTP está optimizado para escrituras no latinas, lo que reduce la latencia en conversaciones multi-turno en tailandés.
- Procesamiento de documentos en tailandés: el soporte nativo de tailandés y el contexto de 262K permiten resumir y extraer información de corpus largos en ese idioma.
- Inferencia local con privacidad de datos: el despliegue en Windows con CUDA 12 y clientes compatibles con OpenAI permite integrar el modelo en aplicaciones internas sin enviar datos a servicios externos.
- Evaluación de decodificación especulativa: los tres presets (Hyper, Turbo, Lossless) permiten comparar latencia de primer token (298,5 ms en Turbo) frente a velocidad de decodificación (143,6 tok/s en Hyper) y exactitud bit a bit (Lossless) en un mismo hardware.
- Investigación sobre MoE y enrutamiento: el perfil de expertos y el modo lossless facilitan experimentos reproducibles sobre enrutamiento de expertos y precalentamiento de VRAM.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA GeForce RTX 4070 SUPER de 12 GB con AMD Ryzen 9 7900, 64 GB DDR5, Windows 11, caché KV INT8 de 262K y temperatura 0:

| Preset | Decode EN (15 prompts) | Decode EN+TH (34 prompts) | Mediana primer token | Prefill agregado | Prefill largo 16,7K |
|---|---:|---:|---:|---:|---:|
| Wizza v2.0 · Hyper | 143,6 tok/s (pico 247,0) | 127,2 tok/s | 308,5 ms | 3.256,8 tok/s | 4.916 tok/s |
| Wizza v2.0 · Turbo | 137,8 tok/s | 124,7 tok/s | 298,5 ms | 3.223,8 tok/s | 4.917 tok/s |
| Wizza v2.0 · Lossless | 132,3 tok/s | 119,8 tok/s | 398,7 ms | 3.111,4 tok/s | 4.890 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM mínima: 8 GB; recomendada 12 GB o más para caché KV INT8 de 262K completa y doble borrador híbrido.
- GPU compatibles: cualquier NVIDIA desde RTX 20 / T4 (sm_75) hasta RTX 50 / Blackwell (sm_120).
- RAM del sistema: 32 GB mínimo, 64 GB recomendado para el arena de expertos fijado en host y páginas grandes de 2 MB en Windows.
- Sistema operativo: Windows 10/11 x64 con driver NVIDIA 550 o superior.
- Espacio en disco: aproximadamente 37 GB para el paquete completo.
- Despliegue: Wizza Engine v2.0 (HyperCore) con binario Win64 CUDA 12; expone API compatible con OpenAI y Anthropic en `http://127.0.0.1:8090/`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: mediana de primer token de 298,5 ms (Turbo) a 398,7 ms (Lossless); decodificación de 119,8 a 143,6 tok/s según preset e idioma.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. La comparación se limita a características estructurales:

| Modelo | Parámetros totales / activos | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-Wizza-Pack | 35B / 3B | 262K | Apache-2.0 | GGUF + packs Wizza |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF (base) | 35B / 3B | no disponible | Apache-2.0 | GGUF |
| Qwen4-35B-A3B (arquitectura original) | 35B / 3B | no disponible | Apache-2.0 | no disponible |

## Limitaciones y advertencias

- El paquete está atado a Wizza Engine v2.0 en Windows x64 con CUDA 12; no se documenta funcionamiento en Linux ni con otros motores de inferencia.
- La etiqueta "Uncensored" del modelo base implica que puede generar contenido sin los filtros habituales de seguridad; es responsabilidad del despliegue aplicar moderación.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de fiabilidad en la información disponible.
- El soporte multilingüe declarado se limita explícitamente a inglés y tailandés; el rendimiento en otros idiomas no está verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo en Hugging Face figura como 0,0 GB, lo que sugiere que los pesos se distribuyen por otros medios o que el paquete no está completo en el hub.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base es una variante "uncensored" de terceros; conviene revisar las condiciones del repositorio AtomicChat antes de producción.
- El contexto de 262K depende de la caché KV elástica INT8 de Wizza Engine; en otros motores el contexto efectivo puede ser menor.
- No se documentan capacidades de tool calling, agentes, visión ni audio, por lo que no deben asumirse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/siriwiz/Qwen4-35B-A3B-Uncensored-Wizza-Pack
- Modelo base: https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Repositorio Wizza Engine: https://github.com/siriwiz/wizza-engine
- Release v2.0.0: https://github.com/siriwiz/wizza-engine/releases/tag/v2.0.0

# wallawalla47/Mistral-5-Nano-95B-A7B-Infernix

## Resumen

Mistral-5-Nano-95B-A7B-Infernix es un artefacto de conversión y empaquetado del modelo MoE multimodal Mistral 5 Nano Preview (NemoChonk Nano 95B-A7B), publicado por el usuario wallawalla47 para su motor de inferencia propio, Infernix, escrito en C++/CUDA. El modelo base pertenece a Mistral AI y combina una arquitectura Mixture of Experts de 95.000 millones de parámetros totales con 7.000 millones activos, junto con un codificador de visión y una capa MTP (Multi-Token Prediction) para decodificación especulativa.

La aportación de este repositorio no es un modelo nuevo, sino un formato de pesos y una receta de ejecución que permiten correr el modelo completo en una única NVIDIA RTX 5090 (32 GB de VRAM) manteniendo los expertos en RAM del sistema (46,1 GiB de memoria paginada). Los expertos enrutados conservan los códigos y escalas MXFP4 originales de Mistral, mientras que las matrices densas se almacenan en BF16 y el motor decide su precisión al cargar.

Es relevante para desarrolladores que quieran probar modelos MoE de gran tamaño en hardware de consumo con una ventana de contexto muy larga (hasta 262.144 tokens configurados y verificados en prompts de más de un millón de tokens), aunque con importantes limitaciones de madurez: es trabajo amateur, solo probado en Windows con una GPU concreta y sin benchmarks oficiales reproducidos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal con capa MTP para decodificación especulativa |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | 7.000 millones (A7B) |
| Longitud de contexto | 262.144 tokens configurables (verificado en prompt de 1.039.413 tokens) |
| Tipos de cuantizacion | MXFP4 en expertos enrutados (códigos y escalas originales); matrices densas en BF16 con selección de precisión en carga (`dense8`, `mixed8`, `exact`); KV cache en INT8 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (licencia "other" de Mistral AI) |
| Formato de pesos | `.infernix` propietario (dos ficheros: 32.000.000.000 y 30.908.175.616 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture of Experts de 95B parámetros totales con 7B activos por token, lo que reduce el coste computacional por token a pesar del tamaño total. Incluye un codificador de visión para entrada image-text-to-text y una capa MTP (Multi-Token Prediction) que actúa como drafter para decodificación especulativa: el modelo completo verifica cada token propuesto, de modo que el borrador afecta a la velocidad y no a la salida. El razonamiento está siempre activo, con niveles de esfuerzo low, high (por defecto) y max.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión de wallawalla47 no modifica los pesos publicados salvo en el drafter, que se cuantiza adicionalmente. Según las mediciones del autor, la cuantización de matrices densas a 8 bits introduce una divergencia de la elección top respecto al modelo exacto del 3,5 % de tokens con `dense8`, 3,0 % con `mixed8` y 2,9 % con `exact`, con una KL media de 0,035, 0,031 y 0,030 respectivamente.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento explícito con niveles de esfuerzo configurables (low, high, max).
- Procesamiento multimodal de imágenes (pipeline image-text-to-text, requiere flag `--vision`).
- Generación de código y transformación de texto estructurado (el autor reporta 403 tok/s generando código y 533 tok/s en texto a JSON).
- Decodificación especulativa mediante capa MTP integrada.
- Manejo de contextos muy largos: el autor verificó la recuperación de cinco códigos ocultos en un prompt de 1.039.413 tokens.
- Servido mediante APIs compatibles con OpenAI Chat Completions, OpenAI Responses y Anthropic Messages.
- Soporte de concurrencia de 1 a 8 peticiones con `--max-concurrency`.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Análisis de documentos extensos: con 262.144 tokens de contexto configurados y verificación empírica más allá del millón de tokens, el modelo puede procesar libros completos, expedientes o bases de código extensas en una sola pasada, manteniendo coherencia sobre información distribuida a lo largo del texto.
- Generación de código en local: el rendimiento de 403 tok/s en generación de código sobre una RTX 5090 permite integrar el modelo en flujos de autocompletado o generación de parches sin depender de APIs externas, siempre que el entorno sea Windows con 64 GB de RAM.
- Asistente conversacional con razonamiento: los niveles de esfuerzo low, high y max permiten ajustar la profundidad de razonamiento por tipo de consulta, útil en atención técnica o soporte donde algunas preguntas requieren cadenas de razonamiento largas y otras respuestas directas.
- Extracción de datos estructurados: la velocidad de 533 tok/s en conversión de texto a JSON lo hace adecuado para pipelines de extracción de entidades o normalización de documentos, con la salvedad de que no se han publicado evaluaciones de precisión en este tipo de tareas.
- Procesamiento de imágenes con texto asociado: el pipeline image-text-to-text permite describir, resumir o extraer información de capturas, diagramas o documentos escaneados, activando `--vision` en el servidor.
- Evaluación e investigación de MoE en hardware de consumo: el artefacto sirve como banco de pruebas para estudiar el comportamiento de un MoE de 95B con expertos en RAM del sistema, midiendo el impacto de la precisión de matrices densas y del tamaño de la caché KV en la latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica explícitamente que no ha ejecutado los benchmarks de Mistral sobre esta conversión. Los únicos datos de rendimiento son mediciones de latencia y throughput del propio motor:

| Metrica | Valor |
|---|---|
| Primer token, prompt de 4.096 tokens | 1,54 s |
| Primer token, prompt de 16.384 tokens | 1,75 s |
| Primer token, prompt de 1.039.413 tokens | 6 min 51 s |
| Decodificación, texto a JSON (contexto 8K) | 533 tok/s |
| Decodificación, código nuevo (contexto 8K) | 403 tok/s |
| Decodificación, resumen (contexto 8K) | 360 tok/s |
| Decodificación, explicación con razonamiento (contexto 8K) | 303 tok/s |
| Decodificación en prompt de 1M de tokens | 193 tok/s |

Condiciones de medida: RTX 5090 en PCIe Gen5 x8, Windows 11, una petición, KV en INT8, configuración por defecto (`dense8`). Reservar 262.144 tokens de contexto en lugar de 8.192 reduce la velocidad de decodificación entre un 1,5 % y un 2,5 % porque la caché KV resta VRAM a la caché de expertos.

## Requisitos de hardware

- GPU: construido y ajustado para NVIDIA RTX 5090 (Blackwell, `sm_120a`, 32 GB). Otras tarjetas no han sido probadas.
- RAM: 46,1 GiB de memoria paginada para expertos y embeddings; 64 GB es el mínimo práctico. Con menos memoria, el motor lee parte de los expertos desde disco, con la consiguiente penalización de velocidad.
- Disco: 62,9 GB en una unidad NVMe.
- Sistema operativo: solo Windows; el autor no lo ha ejecutado en Linux.
- Motor: Infernix compilado desde `main` de GitHub del 20 de diciembre de 2026 o posterior, o una release de Windows posterior a `windows-2026.12.15`.
- Despliegue: servidor propio `infernix-serve.exe` con APIs compatibles con OpenAI y Anthropic. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato de pesos.
- Throughput estimado: entre 303 y 533 tok/s en decodificación según tarea, con contexto de 8K; 193 tok/s en un prompt de 1M de tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-5-Nano-95B-A7B-Infernix | 95B totales / 7B activos | 262.144 configurable | mistral-5-ecosystem-open-weight-license | Hugging Face, formato `.infernix` |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales / 7B activos | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face (modelo base) |
| llama.cpp con pesos BF16 densos y mismos expertos | 95B totales / 7B activos | no disponible | dependiente del modelo base | Motor genérico |

El autor compara su conversión con llama.cpp sobre 512 tokens de cuatro textos: `dense8` coincide con la elección top del modelo exacto en 498 tokens, `mixed8` en 496 y llama.cpp en 497 en lotes o 499 token a token. La KL media de llama.cpp es menor (0,009 y 0,013 frente a 0,020 y 0,022), atribuida mayoritariamente a un texto de chat. No se ha comparado con SGLang.

## Limitaciones y advertencias

- Trabajo amateur: el autor advierte que el artefacto, la receta de conversión, el motor y la mayor parte de la model card se hicieron con IA y probablemente no estén completos ni sean totalmente exactos.
- No revisado por Mistral: la conversión es de wallawalla47 y Mistral AI no la ha revisado.
- Hardware restringido: solo probado en RTX 5090 con Windows 11; otras GPU y Linux no han sido verificados.
- Dependencia del motor: requiere una versión concreta de Infernix; versiones anteriores no soportan el modelo.
- Riesgo de alucinación: no se han publicado evaluaciones de fiabilidad factual ni de benchmarks de razonamiento; la divergencia del 3,5 % de tokens top respecto al modelo exacto con `dense8` puede afectar a tareas sensibles.
- Idiomas: no se documenta qué idiomas soporta el modelo.
- Licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other" y no se detallan en la información disponible las restricciones concretas para uso comercial; debe consultarse el fichero LICENSE.md del repositorio.
- Rendimiento en contextos largos: el primer token en un prompt de más de un millón de tokens tarda casi 7 minutos, lo que limita su uso interactivo en esos rangos.
- Memoria: sin 64 GB de RAM el rendimiento se degrada al leer expertos desde disco.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wallawalla47/Mistral-5-Nano-95B-A7B-Infernix
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Guía de Mistral 5 Nano: https://github.com/Wallawalla47/Infernix/blob/main/docs/mistral5-nano.md
- Documento de diseño: https://github.com/Wallawalla47/Infernix/blob/main/docs/maintainer/mistral5_nano-design.md

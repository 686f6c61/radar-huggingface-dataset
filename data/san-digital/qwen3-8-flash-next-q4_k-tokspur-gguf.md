# san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF

## Resumen

Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF es una cuantización en formato GGUF del modelo Qwen3.8-Flash-Next, publicada por el usuario san-digital y empaquetada específicamente para el runtime tokspur sobre Apple Silicon. Se trata de un modelo de texto de gran escala con arquitectura de mezcla de expertos (MoE): la model card del autor cifra el modelo completo en 177B parámetros, mientras que el recuento de safetensors del modelo base asciende a 51.835.944.960 parámetros (la diferencia se explica porque el recuento de Hugging Face incluye los embeddings del fichero base y no los pesos GPU del segundo fichero). El paquete incluye los 512 expertos y una cabeza draft MTP integrada.

El objetivo del autor es permitir ejecutar el modelo completo en un Mac con Apple Silicon y al menos 128 GB de memoria unificada, algo que no es posible con los shards GGUF estándar de llama.cpp. Para ello emplea un formato propietario denominado Planar Pack v3 y un runtime con aceleración Metal, incluyendo decodificación especulativa mediante la cabeza MTP y un drafter opcional DFlash2.

La relevancia actual del modelo reside en su enfoque: cuantización Q4_K selectiva (expertos en Q4_K, atención, routers y cabeza de salida en Q8_0 o superior) con una pérdida de perplejidad muy contenida frente a la referencia UD-Q4_K_XL, y un rendimiento declarado de 230,5 tokens/s en un MacBook Pro con M5 Max de 40 núcleos. Es, por tanto, una pieza pensada para inferencia local de alta capacidad en hardware de consumo profesional, no para servidores GPU convencionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con 512 expertos enrutados; transformer con cabeza MTP integrada |
| Parametros totales | 177B según la model card del autor; 51.835.944.960 en el recuento de safetensors del modelo base (incluye embeddings) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card cita prompts de 2.048 tokens en las pruebas, sin declarar el máximo) |
| Tipos de cuantizacion | Q4_K para la mayoría de expertos enrutados; Q8_0 o superior para atención, routers y cabeza de salida; cabeza MTP en Q8_0; formato Planar Pack v3 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (runtime tokspur bajo Apache 2.0) |
| Formato de pesos | GGUF (Planar Pack v3), dividido en tres ficheros |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 512 expertos enrutados, según detalla la model card del autor. La cuantización se realizó convirtiendo los 131 shards BF16 originales de Qwen, aplicando Q4_K a la mayoría de los expertos enrutados y manteniendo atención, routers y cabeza de salida en Q8_0 o mayor precisión para preservar la calidad. El paquete se distribuye en tres ficheros que deben mantenerse juntos: los pesos GPU (85,9 GB), el fichero base con embeddings, vocabulario, metadatos y plantilla de chat (29,5 GB), y la cabeza draft MTP compartida en Q8_0 (2,79 GB).

La innovación técnica principal es el formato Planar Pack v3, propietario del runtime tokspur, que no es compatible con llama.cpp. Sobre él se apoya la decodificación especulativa: la cabeza MTP actúa como drafter integrado y, opcionalmente, puede añadirse un drafter DFlash2 de 1,21 GB con caché de prefijo compartida. En la comparación de `llama-perplexity` sobre 32 fragmentos de 2.048 tokens, el pack obtiene una perplejidad de 4,539 frente a 4,565 de la referencia UD-Q4_K_XL, con una coincidencia del 90,52 % en el token principal entre ambas cuantizaciones. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base.

## Capacidades

- Generación de texto conversacional, con plantilla de chat incluida en el fichero base y pipeline `text-generation`.
- Razonamiento y generación de código: las pruebas del autor emplean completados en Rust validados con comprobaciones de compilador.
- Decodificación especulativa mediante cabeza MTP integrada y drafter DFlash2 opcional, con vocabulario de draft de 8K o 32K.
- Servicio compatible con Chat Completions a través de un endpoint local (`http://127.0.0.1:18081/v1`), lo que permite integrarlo con clientes compatibles con la API de OpenAI.
- Caché de prefijo compartida (`--shared-prefix-cache`) para reutilizar prompts largos entre peticiones.
- Soporte de modo greedy y muestreado en la generación.
- Capacidades multilingües: no disponible.
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistente de código local en Mac: el modelo puede generar completados en Rust y otros lenguajes desde un MacBook Pro con M5 Max, manteniendo el código y los prompts en el dispositivo. Los 230,5 tokens/s declarados con DFlash2 lo hacen viable para autocompletado interactivo en el editor.
- Servicio de chat interno autoalojado: mediante el endpoint compatible con Chat Completions, se puede exponer el modelo a herramientas internas (IDE, chatbots de documentación) sin depender de APIs externas, aprovechando la caché de prefijo compartida para prompts de sistema repetidos.
- Procesamiento por lotes de documentos largos: la reutilización de los 2.048 tokens de prompt en cada petición de las pruebas sugiere un buen comportamiento en tareas de resumen o extracción sobre contextos fijos repetidos, como plantillas de análisis o informes periódicos.
- Evaluación e investigación de cuantizaciones: el pack incluye datos de perplejidad y coincidencia de tokens frente a UD-Q4_K_XL, lo que lo convierte en una referencia útil para estudiar el impacto de esquemas Q4_K selectivos en modelos MoE de gran tamaño.
- Desarrollo y pruebas de runtimes alternativos: al requerir tokspur y no ser compatible con llama.cpp, sirve como banco de pruebas para validar decodificación especulativa con MTP y DFlash2 sobre Metal en Apple Silicon.
- Despliegue en estaciones de trabajo Apple de gama alta: equipos con 128 GB de memoria unificada pueden ejecutar un modelo de 177B parámetros sin GPU dedicada, cubriendo escenarios de prototipado y demostraciones que antes exigían servidores con múltiples A100/H100.

## Benchmarks y rendimiento

| Metrica | Este pack | Referencia UD-Q4_K_XL |
|---|---|---|
| Perplejidad (`llama-perplexity`, 32 fragmentos de 2.048 tokens) | 4,539 | 4,565 |
| Coincidencia de token principal | 90,52 % | — |

| Prueba de velocidad (M5 Max 40 núcleos, 128 GB, tokspur 0.7.0) | Resultado |
|---|---|
| Throughput con DFlash2, vocabulario de draft 32K, 4 completados Rust | 230,5 tokens/s |
| Throughput con DFlash2, vocabulario de draft 8K | 231,1 tokens/s |
| Respuestas que pasan comprobaciones de compilador | 12 de 12 en 3 configuraciones |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: al menos 128 GB en Apple Silicon; el autor probó con un MacBook Pro de 40 núcleos M5 Max y 128 GB.
- Almacenamiento: 118,2 GB para el repositorio completo (85,9 GB de pesos GPU, 29,5 GB de fichero base, 2,79 GB de cabeza MTP) más 1,21 GB adicionales si se usa el drafter DFlash2.
- GPU: exclusivamente Apple Silicon con Metal; no se contemplan A100, H100 ni RTX 4090 porque el formato Planar Pack v3 no es compatible con llama.cpp ni con los runtimes CUDA habituales.
- Cabe en GPU de consumo: no en el sentido convencional; requiere un Mac de gama alta con memoria unificada de 128 GB o superior.
- Sistema operativo: macOS 26 o posterior para tokspur; la aceleración Metal 4 NAX en M5 requiere macOS 27 o posterior.
- Despliegue: runtime tokspur (servidor local con API compatible con Chat Completions); no compatible con vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: 230,5-231,1 tokens/s medidos sobre HTTP completo con reutilización de 2.048 tokens de prompt y decodificación especulativa DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF | 177B (MoE, 512 expertos) | no disponible | GGUF Planar Pack v3, solo tokspur | Qwen Community License 1.0 | Hugging Face, 4.168 descargas |
| Qwen/Qwen3.8-Flash-Next (original) | 51.835.944.960 según safetensors | no disponible | BF16 safetensors (131 shards) | Qwen Community License 1.0 | Hugging Face |
| ggml-org/Qwen4-35B-A3B-GGUF | 35B (MoE, 3B activos) | no disponible | GGUF estándar, llama.cpp | no disponible | Hugging Face |
| san-digital/Qwen3.8-Flash-Next-DFlash2 | drafter de 1,21 GB | no disponible | GGUF para tokspur | no disponible | Hugging Face |

La comparación directa con alternativas de propósito general no está disponible en la información proporcionada; las referencias anteriores son las que el propio autor cita como relacionadas.

## Limitaciones y advertencias

- Dependencia total del runtime tokspur: los ficheros no funcionan con llama.cpp, vLLM, Ollama ni TGI, lo que limita el despliegue a macOS sobre Apple Silicon.
- Requisito de hardware muy restrictivo: 128 GB de memoria unificada como mínimo, lo que excluye la mayoría de equipos de consumo.
- Formato propietario (Planar Pack v3) sin especificación pública en la información disponible, con riesgo de dependencia de un único proveedor de runtime.
- Licencia Qwen Community License 1.0: la model card remite a las secciones 1 y 2 para los umbrales de atribución comercial y advierte de una licencia separada para negocios de Model as a Service y AI Work Assistant; es imprescindible revisarla antes de un uso comercial.
- Idiomas soportados no declarados: no se puede garantizar calidad multilingüe ni un comportamiento concreto fuera del inglés sin evaluación adicional.
- Longitud máxima de contexto no disponible: las pruebas solo cubren prompts de 2.048 tokens, por lo que el rendimiento en contextos largos no está verificado.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de sesgo, toxicidad o fidelidad factual para esta cuantización ni para el modelo base en la información disponible.
- La cuantización Q4_K introduce una divergencia medible frente al BF16 original (90,52 % de coincidencia de token principal), relevante en tareas sensibles a la precisión.
- Los datos de rendimiento proceden del propio autor y de un único equipo de pruebas, sin verificación independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pesos originales (revisión citada): https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/34567a4712bc9766c4449e2e98e4468bfa24d915
- Licencia de pesos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/LICENSE
- Créditos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/NOTICE
- Runtime tokspur en GitHub: https://github.com/san-digital/tokspur
- Instalación de tokspur: https://tokspur.com/get-started/
- Documentación de integraciones: https://tokspur.com/docs/integrations/
- Condiciones de las pruebas de rendimiento: https://tokspur.com/results/#flash-next-rust
- Drafter DFlash2: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Shards GGUF estándar para llama.cpp: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Drafter para llama.cpp: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2

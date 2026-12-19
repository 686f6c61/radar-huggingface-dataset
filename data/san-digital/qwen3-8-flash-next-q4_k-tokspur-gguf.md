# san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF

## Resumen

Qwen3.8-Flash-Next Q4_K for tokspur es una cuantizacion GGUF en formato Planar Pack v3 del modelo base Qwen/Qwen3.8-Flash-Next, publicada por san-digital. El paquete permite ejecutar el modelo completo de 177B parametros (51.835.944.960 parametros en los metadatos del Hub) en un Mac con 128 GB de memoria unificada, algo que con los pesos BF16 originales resultaria inviable en hardware de consumo. La cuantizacion se ha disenado especificamente para el runtime tokspur sobre Apple Silicon con Metal.

La distribucion consta de tres archivos que deben mantenerse juntos: un GGUF principal de 85,9 GB con los pesos de GPU (todos los 512 expertos enrutados y el drafter MTP integrado), un GGUF base de 29,5 GB con embeddings, vocabulario, metadatos y plantilla de chat, y una cabeza MTP Q8_0 de 2,79 GB para decodificacion especulativa. El modelo es de tipo MoE con 177B parametros totales, si bien el numero de parametros activos no se detalla en la informacion disponible.

Es relevante porque demuestra una via practica para inferencia local de un modelo de razonamiento y codigo de gran escala en equipos Apple Silicon, con soporte para ventanas de contexto experimentales de hasta 1.048.576 tokens mediante el drafter DFlash2 y cache de prefijo compartido. La licencia de los pesos es Qwen Community License 1.0, con umbrales de atribucion comercial y licencias separadas para productos Model as a Service y AI Work Assistant.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con 512 expertos enrutados y cabeza MTP; cuantizacion Planar Pack v3 sobre GGUF |
| Parametros totales | 51.835.944.960 (metadatos del Hub); la model card indica "full 177B model" |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (experimental, M5 con >=128 GB y macOS 27); contexto estandar no disponible |
| Tipos de cuantizacion | Q4_K para expertos enrutados; Q8_0 o superior para atencion, routers y cabeza de salida; MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (pesos); runtime tokspur bajo Apache 2.0 |
| Formato de pesos | GGUF (Planar Pack v3), dividido en tres archivos |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 512 expertos enrutados y una cabeza MTP (Multi-Token Prediction) integrada para decodificacion especulativa. La cuantizacion de san-digital convierte los 131 shards BF16 originales de Qwen en un pack Planar Pack v3: los expertos enrutados se cuantizan a Q4_K, mientras que la atencion, los routers y la cabeza de salida mantienen Q8_0 o mayor precision. El drafter MTP se distribuye aparte en Q8_0 (2,79 GB) y se carga junto al modelo principal.

Segun la model card, en 32 chunks de 2.048 tokens con `llama-perplexity`, el pack obtiene una perplejidad de 4,539 frente a 4,565 del referencia UD-Q4_K_XL de 4 bits, con un 90,52% de acuerdo en el token de mayor probabilidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La innovacion tecnica destacable es la combinacion de cuantizacion selectiva por capas con decodificacion especulativa MTP y un drafter opcional DFlash2 que anade 1,21 GB y habilita cache de prefijo compartido.

## Capacidades

- Generacion de texto conversacional en formato chat (pipeline text-generation, tag conversational).
- Razonamiento y generacion de codigo: la model card reporta la escritura de 4 programas Rust que compilaron y pasaron pruebas de ejecucion.
- Trabajo sobre codigo en agentes tipo Claude Code o Codex CLI, con servidor local compatible con la API de OpenAI en `http://127.0.0.1:18081/v1`.
- Procesamiento de contextos muy largos: ventana experimental de 1.048.576 tokens con DFlash2, cache de prefijo compartido y reutilizacion del prompt ya leido.
- Revision de documentos largos, como contratos frente a politicas, con edicion posterior en Word.
- Decodificacion especulativa mediante cabeza MTP integrada y drafter DFlash2 opcional.
- Capacidades multilingues: no disponible.

## Casos de uso

- Agente de codigo local en Mac: ejecutar Claude Code o Codex CLI contra el servidor local de tokspur para trabajar sobre un repositorio completo, aprovechando la ventana de contexto larga y la reutilizacion de prompt.
- Revision de contratos y politicas: cargar un contrato extenso y las politicas internas en el mismo prompt, hacer preguntas sucesivas con cache de prefijo y exportar las ediciones a Word.
- Analisis de archivos sinteticos de mas de un millon de tokens: la model card mide 208 preguntas sobre dos archivos de ~1M tokens con respuestas cacheadas de 435 ms de mediana en el build de diciembre de 2026.
- Generacion de codigo Rust en produccion local: el modelo escribe programas completos a 232,4 tokens/s sobre peticiones HTTP completas en un M5 Max de 128 GB, con pruebas de compilacion y ejecucion.
- Asistente de desarrollo con ventana de contexto de proyecto: mantener el codigo base en el prefijo cacheado y consultar cambios puntuales sin reprocesar el prompt.
- Evaluacion e investigacion de modelos MoE de gran escala en hardware de consumo: permite experimentar con un modelo de 177B en Apple Silicon sin infraestructura de datacenter.
- Automatizacion de tareas de razonamiento multi-paso con tool calling a traves de la API compatible con OpenAI que expone tokspur.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| Perplejidad (llama-perplexity, 32 chunks de 2048 tokens) | 4,539 | Frente a 4,565 del UD-Q4_K_XL de 4 bits; 90,52% top-token agreement |
| Velocidad de codigo (toksppur 0.11.0 + DFlash2) | 232,4 tokens/s | 4 programas Rust, peticiones HTTP completas, 2.048 tokens de prompt reutilizados, M5 Max 128 GB |
| Preguntas sobre archivos de ~1M tokens (build 17 dic 2026) | 136/208 exactas, mediana 435 ms en respuestas cacheadas, 24m 24s totales | M5 Max 128 GB, DFlash2, cache de prefijo |
| Preguntas sobre archivos de ~1M tokens (v0.12.0) | 122/208 exactas, mediana 931 ms, 55m 10s totales | M5 Max 128 GB, DFlash2, cache de prefijo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el pack completo ocupa 118,2 GB en disco y requiere un Mac con 128 GB de memoria unificada para ejecutarse; la model card indica `--native-memory-gib 116` para el modo de contexto extendido.
- GPU recomendadas: Apple Silicon M1 a M4 con Metal 3.2 (macOS 26 o posterior); M5 con Metal 4 requiere macOS 27 o posterior. El modo de contexto de 1M tokens es experimental y solo se recomienda en M5 con al menos 128 GB.
- No cabe en GPU consumer de NVIDIA/AMD convencionales por el tamano del pack; la model card no reporta soporte para CUDA.
- Opciones de despliegue: runtime tokspur (obligatorio segun la model card), con comandos `toksppur --model flash-next pull`, `serve` y `key`. No se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: 232,4 tokens/s en generacion de codigo Rust con DFlash2 en M5 Max; mediana de 435 ms en respuestas cacheadas sobre prompts de ~1M tokens; primera respuesta de aproximadamente 11 minutos por archivo en el build nuevo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next Q4_K tokspur (este) | 177B (51.835.944.960 en metadatos Hub) | hasta 1.048.576 experimental | Perplejidad 4,539; 232,4 tok/s en codigo | Qwen Community License 1.0 | GGUF para tokspur en Apple Silicon |
| Qwen/Qwen3.8-Flash-Next (BF16 original) | 177B | no disponible | Referencia BF16 | Qwen Community License 1.0 | 131 shards BF16, requiere hardware de datacenter |
| Qwen4-35B-A3B-tokspur-DFlash2 | 35B (A3B) | no disponible | no disponible | no disponible | GGUF para tokspur, desde 32 GB de memoria |
| UD-Q4_K_XL de 4 bits (referencia de cuantizacion) | no disponible | no disponible | Perplejidad 4,565 | no disponible | GGUF de 4 bits |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: en la prueba de 208 preguntas sobre archivos de ~1M tokens, el build nuevo acerto 136/208 (65,4%), lo que indica una tasa de error considerable en tareas de recuperacion de informacion en contexto largo.
- Limitaciones de contexto: la ventana de 1.048.576 tokens es experimental, requiere M5 con >=128 GB y macOS 27, y el limite incluye prompt y respuesta; la primera respuesta tarda unos 11 minutos por archivo.
- Restricciones de licencia: la Qwen Community License 1.0 establece umbrales de atribucion comercial (secciones 1 y 2) y licencias separadas para productos Model as a Service y AI Work Assistant; revisar antes de uso comercial.
- Dependencia de runtime: el pack solo funciona con tokspur; requiere los tres archivos juntos y no es compatible con otros motores GGUF.
- Requisito de hardware estricto: 128 GB de memoria unificada en Apple Silicon; no hay soporte documentado para GPUs NVIDIA o AMD.
- Idiomas soportados no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pesos originales Qwen (revision): https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/34567a4712bc9766c4449e2e98e4468bfa24d915
- Licencia de pesos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/LICENSE
- Creditos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/NOTICE
- Runtime tokspur en GitHub: https://github.com/san-digital/tokspur
- Instalacion de tokspur: https://tokspur.com/get-started/
- Documentacion de integracion con agentes: https://tokspur.com/docs/integrations/agents/
- Guia de revision de contratos: https://tokspur.com/guides/review-a-contract/
- Resultados de rendimiento: https://tokspur.com/results/#flash-archive
- Resultados Rust: https://tokspur.com/results/#flash-next-rust
- Release v0.12.0: https://github.com/san-digital/tokspur/releases/tag/v0.12.0
- Pull request del build de diciembre de 2026: https://github.com/san-digital/tokspur/pull/42
- Drafter DFlash2: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Modelo alternativo Qwen4 con DFlash2: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Servicios de ingenieria: https://tokspur.com/consulting/

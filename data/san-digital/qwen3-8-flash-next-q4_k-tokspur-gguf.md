# san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF

## Resumen

Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF es una cuantización en formato GGUF del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario san-digital y empaquetada específicamente para el runtime tokspur sobre Apple Silicon (Metal). El modelo base es un transformer MoE de 177 mil millones de parámetros totales (51.835.944.960 parámetros según los metadatos del Hub) con todos los 512 expertos enrutados incluidos en el paquete. La cuantización emplea Planar Pack v3: los expertos enrutados se cuantizan a Q4_K mientras que la atención, los routers y la cabeza de salida mantienen Q8_0 o mayor precisión.

La relevancia de este paquete radica en que permite ejecutar el modelo completo en un Mac con 128 GB de memoria unificada, algo inviable con los pesos BF16 originales. Incluye además un cabezal de borrador MTP (multi-token prediction) integrado para decodificación especulativa, y un drafter opcional DFlash2 que habilita una ventana de contexto experimental de un millón de tokens. El paquete se distribuye en tres archivos que deben mantenerse juntos (pesos GPU, base con embeddings y vocabulario, y cabezal MTP) y requiere el runtime tokspur v0.13.0 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con 512 expertos enrutados y cabezal MTP integrado |
| Parametros totales | 51.835.944.960 (según metadatos del Hub; la model card menciona 177B para el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1.048.576 tokens (ventana de un millón, experimental, con DFlash2 y M5 con 128 GB); 262.144 tokens en configuración por defecto |
| Tipos de cuantizacion | Q4_K para expertos enrutados; Q8_0 o superior para atención, routers y cabeza de salida; Q8_0 para el cabezal MTP |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (pesos); Apache 2.0 (runtime tokspur) |
| Formato de pesos | GGUF (Planar Pack v3, dividido en tres archivos: 85,9 GB GPU + 29,5 GB base + 2,79 GB MTP) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer con arquitectura de mezcla de expertos que contiene 512 expertos enrutados. Esta cuantización convierte los 131 shards BF16 originales de Qwen en el formato Planar Pack v3 de tokspur, separando los pesos GPU del archivo base que contiene embeddings, vocabulario, metadatos y plantilla de chat. Los expertos enrutados se cuantizan a Q4_K, mientras que las capas de atención, los routers y la cabeza de salida conservan Q8_0 o mayor precisión para preservar la calidad.

El paquete incorpora un cabezal de borrador MTP (multi-token prediction) en Q8_0 de 2,79 GB para decodificación especulativa nativa, y soporta un drafter externo opcional DFlash2 de 1,21 GB que añade decodificación especulativa adicional y caché de prefijo compartido. Según la model card, la cuantización obtiene una perplejidad de 4,539 en `llama-perplexity` (32 fragmentos de 2.048 tokens) frente a 4,565 de la referencia UD-Q4_K_XL, con un 90,52% de acuerdo en el token principal. No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con contexto muy largo (hasta 262.144 tokens por defecto, 1.048.576 en modo experimental).
- Generación de código: la model card reporta la escritura de 4 programas en Rust que compilaron y pasaron pruebas de ejecución.
- Integración con agentes de código (Claude Code, Codex CLI) mediante endpoint local compatible con la API de OpenAI en `http://127.0.0.1:18081`.
- Revisión de documentos: la model card menciona la comprobación de contratos contra políticas y la apertura de ediciones en Word.
- Recuperación y aplicación de reglas sobre archivos de más de un millón de tokens con caché de prefijo compartido.
- Decodificación especulativa mediante cabezal MTP integrado y drafter opcional DFlash2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles en la información proporcionada.

## Casos de uso

- Asistente de código en local para desarrolladores con Mac: el modelo puede conectarse a Claude Code o Codex CLI apuntando a `http://127.0.0.1:18081/v1`, permitiendo que un agente recorra un repositorio completo sin enviar código a servicios externos, gracias a la ventana de 262.144 tokens por defecto.
- Revisión de contratos y documentos legales: la model card describe el uso para comprobar contratos contra políticas internas y abrir las ediciones en Word, aprovechando la capacidad de procesar documentos extensos con caché de prefijo.
- Análisis de archivos de más de un millón de tokens: con DFlash2 y `--shared-prefix-cache`, el modelo reutiliza la parte del prompt ya leída; en la medición publicada respondió 208 preguntas sobre dos archivos sintéticos de más de un millón de tokens en 24 minutos y 24 segundos en un M5 Max de 128 GB.
- Preguntas de seguimiento de baja latencia sobre un corpus ya cargado: la model card reporta una mediana de 435 ms en respuestas cortas con caché caliente.
- Generación de código en Rust en un flujo local: la model card reporta 232,4 tokens/s en peticiones HTTP completas con DFlash2 y reutilización de 2.048 tokens de prompt, con 4 de 4 programas compilando y pasando pruebas.
- Despliegue de un modelo de 177B en hardware de escritorio Apple Silicon: permite trabajar con un modelo de esta escala en un Mac de 128 GB de memoria unificada, sin GPU dedicada ni clúster.
- Prototipado de agentes con contexto largo: el endpoint local compatible con OpenAI facilita conectar frameworks de agentes que necesiten ventanas de contexto de cientos de miles de tokens.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| Perplejidad (`llama-perplexity`, 32×2.048 tokens) | 4,539 | Frente a 4,565 de UD-Q4_K_XL; 90,52% de acuerdo en token principal |
| Archivo de 1M tokens, v0.13.0 candidate con DFlash2 | 24m 24s totales; mediana 435 ms; 136/208 respuestas exactas | M5 Max 128 GB, caché vacía inicial |
| Archivo de 1M tokens, v0.12.0 con DFlash2 | 55m 10s totales; mediana 931 ms; 122/208 respuestas exactas | M5 Max 128 GB, caché vacía inicial |
| Generación de código Rust (4 programas) | 232,4 tokens/s | tokspur 0.11.0, DFlash2, M5 Max 128 GB, 2.048 tokens de prompt reutilizados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Memoria unificada: 128 GB recomendados para el paquete completo con ventana de contexto grande; la model card indica que el límite de 96 GiB por defecto del worker se mantiene con `--context-length 262144`. Para la ventana de un millón de tokens se sugiere `--native-memory-gib 116`.
- GPU: Apple Silicon con Metal. M1 a M4 requieren Metal 3.2 (macOS 26 o posterior); M5 con Metal 4 requiere macOS 27 o posterior.
- No cabe en GPU consumer NVIDIA ni en Mac con menos de 128 GB para el paquete completo; la model card remite a Qwen4-35B-A3B-tokspur-DFlash2 para Macs desde 32 GB.
- Despliegue: exclusivamente mediante el runtime tokspur v0.13.0 o superior (`tokspur --model flash-next pull` y `tokspur --model flash-next serve --speed-preset`). No se menciona compatibilidad con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput: mediana de 435 ms en respuestas cortas con caché caliente y 232,4 tokens/s en generación de código con DFlash2 en un M5 Max de 128 GB.
- Almacenamiento: 118,2 GB para el paquete completo (85,9 GB + 29,5 GB + 2,79 GB), más 1,21 GB si se añade el drafter DFlash2.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF | 51,8B (metadatos Hub; 177B según model card) | Hasta 1.048.576 tokens (experimental); 262.144 por defecto | qwen-community-license-1.0 | GGUF para tokspur en Apple Silicon |
| Qwen/Qwen3.8-Flash-Next (BF16 original) | 177B | no disponible | qwen-community-license-1.0 | Safetensors BF16, 131 shards |
| Qwen4-35B-A3B-tokspur-DFlash2 | 35B (A3B) | no disponible | no disponible | GGUF para tokspur, desde 32 GB de memoria unificada |
| UD-Q4_K_XL (referencia de cuantización) | no disponible | no disponible | no disponible | GGUF; perplejidad 4,565 frente a 4,539 de este paquete |

## Limitaciones y advertencias

- Requiere el runtime tokspur v0.13.0 o superior y macOS 26 (o 27 para Metal 4 en M5); no es un GGUF estándar utilizable en llama.cpp, Ollama ni vLLM.
- Los tres archivos del paquete deben mantenerse juntos en la estructura indicada; el archivo base contiene embeddings y vocabulario y el archivo GPU el resto del modelo.
- La ventana de un millón de tokens es experimental, solo para M5 con al menos 128 GB y macOS 27 o posterior, y requiere cerrar otras aplicaciones con uso intensivo de memoria; el límite incluye prompt y respuesta.
- La licencia Qwen Community License 1.0 establece umbrales de atribución comercial y licencias separadas para Model as a Service y productos de AI Work Assistant; hay que revisar las secciones 1 y 2 antes de uso comercial.
- La model card no documenta sesgos conocidos, tasas de alucinación ni idiomas soportados.
- En la medición de archivos de 1M tokens, la versión v0.13.0 candidate corrigió 16 errores pero falló en 2 respuestas que v0.12.0 acertó, lo que indica variabilidad entre versiones.
- El paquete ocupa 118,2 GB en disco y exige 128 GB de memoria unificada para el contexto largo; en Macs menores hay que reducir el contexto o usar otro modelo.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este paquete.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pesos originales Qwen (revisión concreta): https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/34567a4712bc9766c4449e2e98e4468bfa24d915
- Drafter DFlash2: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Modelo alternativo para Macs pequeños: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Licencia de pesos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/LICENSE
- Créditos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/NOTICE
- Runtime tokspur en GitHub: https://github.com/san-digital/tokspur
- Release v0.12.0: https://github.com/san-digital/tokspur/releases/tag/v0.12.0
- Pull request v0.13.0 candidate: https://github.com/san-digital/tokspur/pull/42
- Guía de instalación de tokspur: https://tokspur.com/get-started/
- Documentación de integración con agentes: https://tokspur.com/docs/integrations/agents/
- Resultados de rendimiento (archivo de 1M tokens): https://tokspur.com/results/#flash-archive
- Resultados de rendimiento (Rust): https://tokspur.com/results/#flash-next-rust
- Guía de revisión de contratos: https://tokspur.com/guides/review-a-contract/
- Servicios de ingeniería personalizada: https://tokspur.com/consulting/

# san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF

## Resumen

Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF es una cuantización en formato GGUF del modelo Qwen3.8-Flash-Next de Qwen, publicada por el usuario san-digital y optimizada para el runtime tokspur sobre Apple silicon. El paquete redistribuye el modelo completo de 177.000 millones de parámetros (con 52.000 millones de parámetros contabilizados en los metadatos del Hub para el fichero base de embeddings) en un formato propietario denominado Planar Pack v3, que combina pesos de expertos enrutados en Q4_K con atención, routers y cabeza de salida en Q8_0 o superior.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo de arquitectura Mixture-of-Experts de gran escala en un Mac con al menos 128 GB de memoria unificada, sin coste por token en API. El paquete incluye además una cabeza borrador MTP (multi-token prediction) integrada y la posibilidad de añadir un drafter DFlash2 para decodificación especulativa, con una ventana de contexto escalable hasta 1.048.576 tokens.

La licencia de los pesos es la Qwen Community License 1.0, mientras que el runtime tokspur se distribuye bajo Apache 2.0. El repositorio ocupa 118,2 GB y se distribuye en tres ficheros que deben mantenerse juntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 512 expertos enrutados y cabeza MTP integrada |
| Parametros totales | 177.000 millones (52.000 millones contabilizados en metadatos del Hub para el fichero base) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 1.048.576 tokens (1M) con `--max-context-len 1048576` |
| Tipos de cuantizacion | Q4_K para expertos enrutados; Q8_0 o superior para atención, routers y cabeza de salida; Q8_0 para la cabeza MTP |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (pesos); Apache 2.0 (runtime tokspur) |
| Formato de pesos | GGUF en Planar Pack v3 (tres ficheros: 85,9 GB + 29,5 GB + 2,79 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura Transformer con mezcla de expertos (MoE) de 512 expertos enrutados. La cuantización de san-digital convierte los 131 shards originales en BF16 de Qwen en un formato propio llamado Planar Pack v3, donde los expertos enrutados se almacenan en Q4_K y las capas de atención, los routers y la cabeza de salida mantienen Q8_0 o mayor precisión. El paquete incluye una cabeza borrador MTP (multi-token prediction) en Q8_0 de 2,79 GB, que actúa como drafter integrado para decodificación especulativa.

Según la model card, la evaluación con `llama-perplexity` sobre 32 fragmentos de 2.048 tokens arroja una perplejidad de 4,539 frente a 4,565 del paquete de referencia UD-Q4_K_XL, con un 90,52 % de acuerdo en el token principal. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en formato chat.
- Razonamiento y generación de código, con verificación de compilación en Rust según los benchmarks publicados por el autor.
- Decodificación especulativa mediante cabeza MTP integrada y drafter DFlash2 opcional.
- Ventana de contexto escalable hasta 1.048.576 tokens con caché de prefijo compartida entre agentes.
- Soporte de agentes concurrentes: hasta 8 agentes en paralelo compartiendo prefijos de proyecto en caché.
- Compatibilidad con clientes OpenAI (`/v1/chat/completions`, `/v1/responses`) y Anthropic (`/v1/messages`) a través del servidor local de tokspur.
- Integración con Claude Code, Codex, Claude Desktop vía MCP y exportación de redlines de contratos en `.docx` con `tokspur review --export-docx`.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Programación asistida local en Mac: el modelo puede servir como backend de Claude Code o Codex a través de `http://127.0.0.1:18081/v1`, con verificación de compilación en Rust y reutilización de prefijos de proyecto en caché para reducir latencia en peticiones repetidas.
- Agentes de código concurrentes: con `--max-context-len 1048576 --agents 8` y caché de prefijo compartida, hasta 8 agentes pueden trabajar en paralelo sobre un mismo repositorio, alcanzando 59,6 tokens/s agregados según el autor.
- Revisión de contratos con exportación a Word: el comando `tokspur review --export-docx` permite generar redlines anotados en `.docx` a partir de documentos legales, aprovechando la ventana de contexto larga para procesar contratos completos.
- Asistente de desarrollo sin coste por token: al ejecutarse en local con memoria unificada de 128 GB, elimina el gasto de API en flujos de generación de código intensivos en iteraciones.
- Servidor compatible con OpenAI y Anthropic para herramientas existentes: cualquier cliente que hable con `/v1/chat/completions`, `/v1/responses` o `/v1/messages` puede apuntar al servidor local con modelo `tokspur` y la clave generada por `tokspur --model flash-next key`.
- Procesamiento de contexto largo en local: la ventana de 1M tokens permite analizar repositorios completos, libros técnicos o expedientes extensos sin truncar, algo inviable en la mayoría de modelos locales de este tamaño.
- Integración en pipelines MCP: mediante `tokspur mcp`, el modelo puede exponerse como herramienta a Claude Desktop y otros clientes compatibles con Model Context Protocol.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput (4 completions Rust HTTP) | 232,4 tokens/s | MacBook Pro 128 GB, M5 Max 40 núcleos, tokspur 0.11.0, vocabulario draft 32K |
| Throughput (8K draft vocab) | 233,4 tokens/s | Mismas condiciones |
| Throughput en peticiones cacheadas de 256 tokens | 254,7 tokens/s | Respuesta completa en 1,01 s, primer payload en 1,59 s |
| Throughput agregado con 8 agentes | 59,6 tokens/s | `--max-context-len 1048576 --agents 8`, prefijo compartido, 16/16 respuestas verificadas |
| Perplejidad (`llama-perplexity`, 32×2048 tokens) | 4,539 | Frente a 4,565 del UD-Q4_K_XL de referencia |
| Acuerdo en token principal | 90,52 % | Frente al UD-Q4_K_XL de referencia |
| Verificación de compilación Rust | 12/12 respuestas | 3 configuraciones, greedy y sampling, 2.048 tokens de prompt reutilizados |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: al menos 128 GB de memoria unificada en Apple silicon para ejecutar el modelo completo de 177B con el paquete de 118,2 GB.
- GPU recomendadas: Apple M5 Max con 40 núcleos (aceleración Metal 4 NAX en macOS 27 o superior; Metal 4 en macOS 26 o superior). No se especifican GPU NVIDIA.
- Consumer GPU: no cabe en GPU de consumo convencionales (RTX 4090 con 24 GB, etc.) por el tamaño del paquete; el diseño está orientado a Apple silicon con memoria unificada compartida.
- Opciones de despliegue: runtime tokspur 0.12.0 o superior (macOS 26+), con servidor HTTP compatible con OpenAI y Anthropic. Para equipos desde 32 GB o configuraciones llama.cpp, la model card remite a los shards Qwen4 Q4_K y al drafter DFlash2.
- Latencia y throughput: 232,4–254,7 tokens/s en M5 Max 40 núcleos según las mediciones del autor; 59,6 tokens/s agregados con 8 agentes concurrentes.
- Ficheros necesarios: `Qwen3.8-Flash-Next-Q4_K.tokspur.gguf` (85,9 GB), `Qwen3.8-Flash-Next-base.gguf` (29,5 GB) y `MTP/mtp-Qwen3.8-Flash-Next-shared-Q8_0.gguf` (2,79 GB), que deben mantenerse juntos en la misma carpeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF | 177B (52B en metadatos Hub) | 1.048.576 tokens | Qwen Community License 1.0 | Planar Pack v3, runtime tokspur, MTP integrado |
| Qwen/Qwen3.8-Flash-Next (original BF16) | 177B | no disponible | Qwen Community License 1.0 | 131 shards BF16, requiere mucha más memoria |
| UD-Q4_K_XL de referencia | no disponible | no disponible | no disponible | Perplejidad 4,565 frente a 4,539 del paquete tokspur |
| Qwen4-35B-A3B-GGUF (ggml-org) | 35B | no disponible | no disponible | Alternativa para Macs desde 32 GB |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El paquete requiere Apple silicon con al menos 128 GB de memoria unificada; no es viable en GPU de consumo con 24 GB ni en equipos x86 convencionales.
- Depende del runtime tokspur 0.12.0 o superior y de macOS 26 o posterior; la aceleración Metal 4 NAX en M5 exige macOS 27 o superior.
- El formato Planar Pack v3 es propietario de tokspur; no es un GGUF estándar directamente consumible por llama.cpp sin conversión.
- La licencia Qwen Community License 1.0 impone umbrales de atribución comercial y licencias separadas para productos de Model as a Service y AI Work Assistant, según las secciones 1 y 2 del enlace de licencia.
- Los parámetros activos del MoE no están documentados en la información disponible, lo que dificulta estimar el coste computacional por token.
- Los idiomas soportados no están documentados; no se garantiza cobertura multilingüe fuera del inglés.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo ni de seguridad en la información disponible.
- Los benchmarks publicados por el autor se limitan a tareas de generación de código Rust y perplejidad; no hay evaluación en tareas generales (MMLU, matemáticas, razonamiento).
- El rendimiento medido (232–254 tokens/s) corresponde a un M5 Max de 40 núcleos con 128 GB; en configuraciones inferiores el throughput será sustancialmente menor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Modelo base Qwen3.8-Flash-Next: https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/34567a4712bc9766c4449e2e98e4468bfa24d915
- Licencia de pesos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/LICENSE
- Créditos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/NOTICE
- Runtime tokspur (GitHub): https://github.com/san-digital/tokspur
- Web de tokspur: https://tokspur.com/
- Guía de instalación: https://tokspur.com/get-started/
- Documentación de integraciones: https://tokspur.com/docs/integrations/
- Resultados de benchmarks: https://tokspur.com/results/#flash-next-rust
- Drafter DFlash2: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Alternativa Qwen4-35B-A3B-GGUF: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Alternativa Qwen4-35B-A3B-tokspur-DFlash2: https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2
- Ingeniería personalizada: https://tokspur.com/consulting/

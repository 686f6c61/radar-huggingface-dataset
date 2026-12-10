# san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF

## Resumen

Qwen3.8-Flash-Next es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por el equipo Qwen de Alibaba. Esta ficha concreta documenta la cuantización Q4_K preparada por el usuario san-digital para el runtime propietario tokspur, orientada a ejecutar el modelo completo (incluidos los 512 expertos enrutados) en un Mac con Apple Silicon y memoria unificada de 128 GB. El paquete pesa 118,2 GB y se distribuye en tres ficheros GGUF empaquetados en un formato planar propietario ("Planar Pack v3") que solo tokspur sabe interpretar.

El modelo base cuenta con 51.835.944.960 parámetros según los pesos en safetensors, aunque la model card del cuantizador describe el modelo original como un "177B Flash-Next" con 512 expertos, lo que sugiere que la cifra de safetensors corresponde a los parámetros activos o a un subconjunto de los pesos publicados. La discrepancia entre ambas cifras no queda aclarada en la información disponible y conviene tratarla con cautela.

La relevancia de esta publicación es doble: por un lado, demuestra que es posible servir un MoE de gran tamaño con cuantización de 4 bits en hardware de consumo de gama alta (M5 Max, 128 GB); por otro, introduce una dependencia fuerte del runtime tokspur, ya que los pesos no son cargables directamente en llama.cpp ni en otras herramientas estándar. El modelo incluye además una cabeza MTP (multi-token prediction) integrada para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con 512 expertos enrutados; cabeza MTP integrada para decodificación especulativa |
| Parametros totales | 51.835.944.960 (safetensors del modelo base); la model card del cuantizador menciona "177B" para el modelo Flash-Next original, cifra no reconciliada |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la prueba de velocidad usa prompts de 2.048 tokens y un preset de 32K) |
| Tipos de cuantizacion | Q4_K para la mayoría de expertos enrutados; Q8_0 o superior para atención, routers y cabeza de salida; MTP en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Qwen Community License 1.0 (pesos); runtime tokspur bajo Apache 2.0 |
| Formato de pesos | GGUF con layout planar propietario (Planar Pack v3), compatible únicamente con tokspur |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un transformer MoE con 512 expertos enrutados y una cabeza MTP (multi-token prediction) compartida, empaquetada aparte en Q8_0 (2,79 GB). El cuantizador convirtió los 131 shards BF16 originales de Qwen: la mayoría de expertos enrutados pasaron a Q4_K, mientras que atención, routers y cabeza de salida se mantuvieron en Q8_0 o superior para preservar calidad. El resultado se empaqueta en un formato planar que separa los pesos de GPU (85,9 GB) de las embeddings, vocabulario, metadatos y plantilla de chat (29,5 GB).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o ajuste por preferencias. La model card del cuantizador no documenta el proceso de entrenamiento del modelo base, solo el de conversión y cuantización. La innovación técnica destacable es el uso de decodificación especulativa mediante la cabeza MTP integrada, que en las pruebas del autor alcanzó 230,5 tokens/s en un M5 Max de 40 núcleos con el preset DFlash2 de 32K.

## Capacidades

- Generación de texto conversacional multi-turno (la model card menciona plantilla de chat incluida).
- Razonamiento y completado de código: las pruebas de velocidad del autor usan prompts y evaluaciones en Rust, con 12 calificaciones superadas en tres configuraciones.
- Decodificación especulativa mediante cabeza MTP integrada, con opción de usar un drafter externo DFlash2.
- Compatibilidad con endpoints estilo OpenAI: el servidor tokspur expone `http://127.0.0.1:18081/v1`.
- Soporte de caché de prefijo compartido (`--shared-prefix-cache`) para reutilizar contexto entre peticiones.
- Ejecución en Apple Silicon con Metal.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistencia de código en local sobre Mac: el modelo puede generar y completar código Rust (y presumiblemente otros lenguajes) en un MacBook Pro con M5 Max, sin enviar datos a la nube, gracias a los 230 tokens/s medidos en el preset DFlash2.
- Servidor de inferencia personal con API compatible OpenAI: usar `tokspur serve --speed-preset` para exponer el modelo en `127.0.0.1:18081/v1` y conectarlo a clientes existentes que hablen el protocolo OpenAI.
- Prototipado de agentes con contexto reutilizado: la caché de prefijo compartido permite reutilizar prompts largos entre llamadas, útil en pipelines agénticos donde el system prompt y las herramientas ocupan miles de tokens.
- Evaluación de modelos MoE de gran tamaño en hardware de consumo: investigadores que quieran estudiar el comportamiento de un MoE de 512 expertos sin acceso a clústeres multigpu pueden usar este paquete en un solo equipo.
- Generación de documentación técnica y resúmenes largos: el contexto de 32K del preset permite procesar documentos extensos, aunque la longitud máxima real no está confirmada.
- Desarrollo y pruebas de runtimes de inferencia: el formato planar y la cabeza MTP lo convierten en un banco de pruebas para quienes trabajan en decodificación especulativa o empaquetado de pesos.
- Sustitución local de APIs comerciales en flujos sensibles: al ejecutarse íntegramente en local, evita la exposición de datos a terceros, siempre que se cumpla la licencia Qwen.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de velocidad y de fidelidad de la cuantización:

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput end-to-end | 230,5 tokens/s | M5 Max 40 núcleos, 128 GB, tokspur 0.7.0, preset DFlash2 32K |
| Throughput con vocabulario draft 8K | 231,1 tokens/s | Misma configuración |
| Perplejidad (llama-perplexity) | 4,539 | 32 chunks de 2.048 tokens |
| Perplejidad referencia UD-Q4_K_XL | 4,565 | Misma prueba |
| Acuerdo de top-token vs. UD-Q4_K_XL | 90,52 % | Misma prueba |
| Pruebas Rust superadas | 12/12 | Tres configuraciones |

## Requisitos de hardware

- VRAM/memoria unificada: 128 GB recomendados (el paquete completo ocupa 118,2 GB en disco y debe residir en memoria unificada para el runtime Metal).
- GPU recomendada: Apple M5 Max de 40 núcleos con macOS 27 o superior. No se documenta soporte para GPU NVIDIA, AMD ni otras plataformas.
- GPU de consumo: no cabe en ninguna GPU de consumo con memoria dedicada (RTX 4090 con 24 GB, por ejemplo); el modelo está diseñado exclusivamente para Apple Silicon de gama alta.
- Opciones de despliegue: únicamente tokspur (runtime propietario, Apache 2.0 en su código). No es compatible con llama.cpp, vLLM, TGI ni Ollama, ya que el layout planar es propietario y el fichero base carece de los pesos del transformer.
- Latencia y throughput: 230,5 tokens/s end-to-end en la configuración de referencia; el autor no publica latencia de primer token.
- Almacenamiento: 118,2 GB para los tres ficheros, que deben mantenerse juntos en su estructura original.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next Q4_K (tokspur) | 51,8 B (safetensors); "177B" según model card | no disponible (preset 32K) | Qwen Community License 1.0 | Solo tokspur | Cuantización Q4_K con layout planar; MTP integrada |
| Qwen3.8-Flash-Next UD-Q4_K_XL (referencia) | mismo modelo base | no disponible | Qwen Community License 1.0 | llama.cpp y compatibles | Referencia de perplejidad usada por el autor (4,565) |
| Qwen4-35B-A3B (GGUF estándar) | 35 B totales, 3 B activos | no disponible | no disponible | llama.cpp, tokspur y otros | Alternativa citada por el autor para pesos que funcionan en ambos runtimes |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- Dependencia total del runtime tokspur: los pesos no cargan en llama.cpp ni en otras herramientas estándar; el fichero base solo contiene embeddings y metadatos, por lo que cargarlo aislado deja el transformer sin pesos.
- Plataforma restringida a Apple Silicon con macOS 27 o superior; no hay soporte documentado para Linux, Windows ni GPU dedicadas.
- Discrepancia no resuelta entre los 51,8 B parámetros de safetensors y los "177B" que menciona la model card; conviene verificar el tamaño real y los parámetros activos antes de planificar despliegues.
- Riesgo de alucinación: no documentado por el autor; aplicable el riesgo habitual de los modelos generativos, sin datos específicos.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia Qwen Community License 1.0: incluye umbrales de atribución comercial y una licencia separada para negocios de Model as a Service y AI Work Assistant; es necesario revisar las secciones 1 y 2 antes de un uso comercial.
- El uso de un drafter externo DFlash2 requiere descargar un repositorio adicional y no está incluido en este paquete.
- La cuantización Q4_K introduce una pérdida de fidelidad medible (90,52 % de acuerdo de top-token frente a la referencia), aceptable para generación pero no para tareas que exijan máxima precisión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Pesos originales (revisión concreta): https://huggingface.co/Qwen/Qwen3.8-Flash-Next/tree/34567a4712bc9766c4449e2e98e4468bfa24d915
- Drafter DFlash2: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-DFlash2
- Runtime tokspur (GitHub): https://github.com/san-digital/tokspur
- Guía de inicio de tokspur: https://tokspur.com/get-started/
- Resultados y condiciones de prueba: https://tokspur.com/results/
- Licencia de los pesos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/LICENSE
- Créditos: https://huggingface.co/san-digital/Qwen3.8-Flash-Next-Q4_K-Tokspur-GGUF/blob/main/NOTICE
- Shards Q4_K estándar de referencia (Qwen4-35B-A3B): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Drafter Q8_0 de referencia (Qwen4-35B-A3B): https://huggingface.co/san-digital/Qwen4-35B-A3B-tokspur-DFlash2

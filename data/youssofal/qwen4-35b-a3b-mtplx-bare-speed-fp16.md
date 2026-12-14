# Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16

## Resumen

Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16 es un empaquetado cuantizado del modelo Qwen4-35B-A3B de Qwen, distribuido por el usuario Youssofal bajo el paraguas del proyecto MTPLX. No es un modelo entrenado desde cero, sino una conversión de precisión mixta del modelo base (relación declarada: quantized) orientada a ejecución local en Macs con Apple Silicon de primera y segunda generación (M1 y M2). El modelo base es un Mixture-of-Experts híbrido de 35 000 millones de parámetros totales con 3000 millones activos por token, ventana de contexto de 1 millón de tokens, torre de visión integrada y una cabeza de borrador especulativa incorporada.

La relevancia de este pack concreto reside en su estrategia de precisión: como las GPU de M1 y M2 carecen de unidades hardware BF16, este build almacena todas las escalas, normas y la torre de visión completa en FP16 nativo para evitar la sobrecarga de conversión de tipo por software, manteniendo los mismos pesos enteros cuantizados que el pack BF16 hermano. El resultado son 22,92 GB de pesos (35,72 GB de descarga total, incluyendo una tabla n-gram de 12,80 GB), lo que lo convierte en la variante más ligera y rápida del autor para Macs de 32 a 192 GB de RAM.

El modelo cubre generación de texto, razonamiento, código y comprensión de imágenes (pipeline image-text-to-text), y se distribuye con licencia Apache 2.0. Su ecosistema de referencia son arneses de agente como Claude Code, Codex, OpenCode, Pi y Hermes, lo que sitúa el pack en el segmento de asistentes de código locales sobre macOS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts híbrida (Qwen4 MoE con Gated DeltaNet, Qwen Sparse Attention y cabeza de borrador especulativa) |
| Parametros totales | 35 000 millones (35B), según nomenclatura del modelo base |
| Parametros activos | 3000 millones (3B) por token |
| Longitud de contexto | 1 000 000 de tokens |
| Tipos de cuantizacion | 4-bit no uniforme con lookup table (grupo 32) en expertos enrutados; 8-bit affine (grupo 64) en capas sensibles; 6-bit en embeddings de token; escalas y normas en FP16; torre de visión en FP16 nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería mtplx) |
| Tamano de pesos | 22,92 GB (35,72 GB de descarga total con tabla n-gram de 12,80 GB) |
| Memoria n-gram | Tabla de 20 000 millones de parámetros (12,80 GB) |
| Torre de visión | 0,89 GB en FP16 nativo |
| Hardware objetivo | Apple Silicon M1 y M2 (MacBook Pro, Mac Studio) |
| Runtime | MTPLX 3.0 (motor V3 Metal puro) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture-of-Experts híbrida con 35B parámetros totales y 3B activos por token. Incorpora capas Gated DeltaNet y Qwen Sparse Attention, además de una tabla de memoria n-gram de 20B parámetros y una cabeza de borrador especulativa (speculative draft head) integrada que permite decodificación multi-token. La ventana de contexto alcanza 1 millón de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base.

Este pack concreto no reentrena el modelo: aplica una receta de cuantización de precisión mixta. Los expertos MoE enrutados pasan por una pre-rotación Hadamard de bloque 32 antes de la cuantización 4-bit con lookup table no uniforme (grupo 32, escalas FP16), refinada mediante optimización de codebook y destilación consciente de cuantización para controlar canales atípicos. Las tres capas de down-projection más propensas a outliers (capas 8, 11 y 28), todos los expertos compartidos, todas las capas Gated DeltaNet y Qwen Sparse Attention, los routers y el `lm_head` se mantienen en 8-bit affine (grupo 64, escalas FP16), mientras que los embeddings de token usan 6-bit. La conversión a FP16 nativo de escalas, normas y torre de visión elimina la conversión de tipo por software en GPUs M1/M2 sin unidades BF16.

## Capacidades

- Generación de texto y razonamiento multi-paso con contexto de hasta 1 millón de tokens.
- Generación y edición de código, con evaluación específica del autor sobre 40 conversaciones de programación y runs de contexto largo hasta 64K tokens.
- Comprensión de imágenes (image-text-to-text): la torre de visión completa se conserva en FP16 nativo, por lo que admite capturas de pantalla y diagramas.
- Decodificación especulativa integrada mediante la cabeza de borrador del modelo base, con modo Lossless DFlash2 por defecto y modo S-Mode opcional.
- Memoria n-gram de 20B parámetros para recuperación de secuencias largas.
- Integración con arneses de agente: Claude Code, Codex, OpenCode, Pi y Hermes.
- Capacidades multilingües: no disponible.
- Soporte explícito de tool calling o function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de código en local sobre macOS: el pack está dimensionado para sesiones largas de programación en Macs de 64 a 192 GB, con decodificación de 202,8 tok/s en M5 Max y 273,9 tok/s en M5 Ultra (referencia del autor), suficiente para flujos interactivos de edición de código con contexto extenso.
- Agentes autónomos de terminal: la integración declarada con Claude Code, Codex, OpenCode, Pi y Hermes permite usar el modelo como backend local de agentes que encadenan comandos, leen ficheros y ejecutan tareas multi-paso sin enviar datos a la nube.
- Análisis de capturas y diagramas: la torre de visión en FP16 nativo (0,89 GB) habilita la interpretación de screenshots de interfaces, diagramas de arquitectura y errores visuales dentro del mismo flujo de trabajo del agente.
- Refactorización con contexto largo: la ventana de 1M tokens y la tabla n-gram de 20B permiten procesar repositorios completos o historiales extensos de conversación sin truncar, útil para revisiones de código coherentes a nivel de proyecto.
- Desarrollo en entornos con requisitos de privacidad: al ejecutarse íntegramente en local sobre Apple Silicon, es adecuado para equipos que no pueden enviar código propietario a APIs externas, con licencia Apache 2.0 que permite uso comercial.
- Prototipado de pipelines multimodales: investigadores pueden montar flujos image-text-to-text en un Mac Studio sin GPU dedicada, usando el runtime MTPLX 3.0 y el formato safetensors.
- Evaluación de cuantización: el pack publica métricas de divergencia KL frente al modelo BF16 upstream, lo que lo convierte en un caso de estudio práctico para medir el impacto de la cuantización 4/6/8-bit en tareas reales de código.

## Benchmarks y rendimiento

Calidad medida contra el modelo upstream `Qwen/Qwen4-35B-A3B` en BF16 (KL divergence, menor es mejor; Top-1 match, mayor es mejor), con el sampler oficial de Qwen 4 (temperatura 1.0, top-p 0.95, top-k 20):

| Pack | Pesos / Descarga | KL 12K Lossless (Top-1) | KL 12K S-Mode | KL 40 chats de código (Lossless / S-Mode) | Vision |
|---|---:|---:|---:|---:|---|
| Upstream BF16 | 113,65 GB | 0,0000 (100,0%) | 0,0000 | 0,0000 | BF16 completo |
| Bare Speed FP16 (este pack) | 22,92 / 35,72 GB | 0,0379 (93,4%) | 0,0388 (93,1%) | 0,0182 / 0,0189 | FP16 completo |

Velocidad de referencia medida por el autor en Apple M5 Max (40 núcleos GPU, 128 GB) y M5 Ultra (80 núcleos GPU, 512 GB), prompts en frío y sin límite de `max_tokens`:

| Modo | Decode M5 Max | Prefill 4K M5 Max (TTFT) | Decode M5 Ultra | Código 4K M5 Ultra | Prefill 4K M5 Ultra (TTFT) |
|---|---:|---:|---:|---:|---:|
| Default (Lossless DFlash2) | 202,8 tok/s | 5.664 tok/s (0,73 s) | 273,9 tok/s | 239,3 tok/s | 2.999 tok/s (1,53 s) |
| S-Mode (opt-in) | 229,3 tok/s | 5.499 tok/s (0,75 s) | 289,5 tok/s | 230,6 tok/s | 9.259 tok/s (0,53 s) |

Consumo energético declarado en M5 Max: 0,204 J/tok en modo Default y 0,175 J/tok en S-Mode. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- RAM: los pesos ocupan 22,92 GB; la descarga completa son 35,72 GB. El autor indica que encaja con holgura en Macs M1/M2 de 64 a 192 GB y "ajustadamente" en Macs de 32 GB mediante streaming de la tabla n-gram desde SSD.
- GPU: exclusivamente Apple Silicon M1 y M2 (MacBook Pro, Mac Studio). Para M3, M4 o M5 el autor recomienda el build BF16 hermano.
- VRAM dedicada: no aplica; la memoria es unificada. No se dispone de estimaciones para GPUs NVIDIA o AMD.
- Despliegue: runtime MTPLX 3.0 (app de Mac y CLI con motor Metal V3). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Throughput: 202,8 tok/s (M5 Max, Default) y 273,9 tok/s (M5 Ultra, Default); las cifras para M1/M2 escalan según ancho de banda de memoria y número de núcleos GPU, sin valores concretos publicados.
- Latencia de primer token: 0,73 s para prefill de 4K en M5 Max (Default).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (upstream BF16) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face | Referencia de calidad (KL 0,0000); 113,65 GB, no apto para Macs pequeños |
| Bare Speed FP16 (este pack) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face | 22,92 GB de pesos; KL 12K de 0,0379 (93,4% Top-1); objetivo M1/M2 |
| Bare Speed (BF16) | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face | Mismo pack en BF16 para M3/M4/M5 |
| Optimized Speed FP16 / Optimized Quality FP16 | 35B totales / 3B activos | 1M | Apache 2.0 | Hugging Face | Variantes con mayor precisión de código para Macs M1/M2 de 64 GB o más |

No se dispone de datos para comparar con modelos de otros fabricantes de tamaño o tarea equivalentes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce deriva medible: KL de 0,0379 en 12K y Top-1 del 93,4% frente al BF16 upstream; en tareas de código la KL baja a 0,0182, pero la pérdida no es nula.
- El pack está optimizado exclusivamente para Apple Silicon M1 y M2; en M3, M4 o M5 el autor recomienda el build BF16, y no hay soporte declarado para GPUs NVIDIA, AMD ni CPU genérica.
- En Macs de 32 GB la tabla n-gram requiere streaming desde SSD, lo que puede degradar la latencia y el throughput respecto a las cifras de referencia en M5.
- Las cifras de velocidad publicadas corresponden a M5 Max y M5 Ultra; no hay mediciones concretas para M1 ni M2, por lo que el rendimiento real en el hardware objetivo es una extrapolación del autor.
- Los benchmarks de calidad son mediciones propias del distribuidor (MTPLX) contra el modelo upstream, no evaluaciones independientes.
- No se dispone de información sobre sesgos, idiomas soportados ni tasas de alucinación del modelo base.
- El recuento de parámetros no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4-35B-A3B y de la app MTPLX 3.0, que es un producto separado del pack de pesos.
- El autor comercializa la app y CLI MTPLX; los enlaces de la model card apuntan a su sitio, lo que conviene tener en cuenta al evaluar la independencia de las métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed-FP16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build BF16 hermano (Bare Speed): https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Bare-Speed
- Variante Optimized Speed FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Speed-FP16
- Variante Optimized Quality FP16: https://huggingface.co/Youssofal/Qwen4-35B-A3B-MTPLX-Optimized-Quality-FP16
- Sitio del runtime MTPLX: https://mtplx.com

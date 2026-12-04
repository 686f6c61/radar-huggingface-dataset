# primitive-ai/MiniCPM5-15B-A2.5B-FP8

## Resumen

MiniCPM5-15B-A2.5B-FP8 es una cuantización en FP8 del modelo MiniCPM5-15B-A2.5B publicado por openbmb, empaquetada por primitive-ai. Se trata de un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) con 15.000 millones de parámetros totales y 2.500 millones activos por token, pensado para generación de texto y conversación con soporte de razonamiento y de llamadas a herramientas. La versión FP8 reduce el peso de 30,01 GB a 15,60 GB manteniendo la licencia Apache-2.0 del modelo base.

La relevancia de esta build es de tipo práctico: permite servir el modelo en una sola GPU con una ventana de 32.768 tokens y una reserva de KV cache de 2.643.968 tokens, frente a los 2.117.632 del release BF16 en la misma tarjeta. Según las mediciones del autor, el throughput pasa de 159,3 a 216,2 tokens por segundo en un solo flujo y de 884 a 1.215 tokens por segundo con concurrencia 32, con una deriva de +20,90×10⁻³ nats por token respecto a BF16 y un 94,8% de acuerdo en top-1.

El modelo está orientado a inglés y chino, se distribuye en formato safetensors con metadatos compressed-tensors y requiere vLLM con soporte de minicpm5_moe, añadido a la rama principal el 29 y 30 de noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención con compuerta (gated attention), primera capa densa y capas MoE con expertos enrutados y compartido |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | 2,5B por token |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de despliegue) |
| Tipos de cuantizacion | FP8 W8A8 (pesos por canal, activaciones dinámicas por token) en proyecciones de atención, expertos enrutados, expertos compartidos y MLP de la capa 0; routers, norms, embeddings y LM head en BF16 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 28 capas con atención con compuerta (32 cabezas de consulta y 2 cabezas KV), una primera capa densa y, a continuación, capas MoE con 160 expertos enrutados (top 16) y un experto compartido por capa. Esta configuración explica la relación entre parámetros totales y activos: de los 15B totales solo se activan 2,5B por token, lo que reduce el coste de cómputo en inferencia manteniendo la capacidad del modelo.

Esta build concreta no reentrena ni afina el modelo: aplica cuantización FP8 a todas las capas lineales excepto routers y LM head, que se conservan en BF16 byte-idénticos al release original. El checkpoint incorpora un `quantization_config` de compressed-tensors en `config.json`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y chino.
- Modo de razonamiento (thinking) activable y desactivable mediante `chat_template_kwargs: {"enable_thinking": false}`; el parser de razonamiento recomendado es qwen3.
- Llamada a herramientas y function calling, con parser `minicpm5` y `--enable-auto-tool-choice` en vLLM.
- Razonamiento multi-paso orientado a agentes, con una puntuación de 76,0 en la suite de tool calling del autor.
- Capacidad de abstención medida en 60,0 sobre la suite de 200 ítems, por encima de los 56,7 del release BF16.
- Conocimiento general evaluado en 84,7 sobre la suite de 1.170 ítems.
- No se documentan capacidades de visión, audio ni multimodalidad en la información disponible.

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens de contexto y un KV cache de más de 2,6 millones de tokens en una tarjeta de 96 GB, el modelo puede gestionar conversaciones multi-turno largas y sesiones concurrentes sin recargar el contexto.
- Agentes con llamadas a herramientas: el soporte de tool calling con parser dedicado y la puntuación de 76,0 en la suite del autor lo hacen adecuado para flujos de automatización que encadenan APIs externas.
- Generación de código asistida en pipelines: puede integrarse en vLLM con el endpoint compatible con OpenAI y utilizarse para completar, revisar o transformar código dentro de flujos de CI/CD, aunque el modelo no está especializado exclusivamente en código.
- Asistentes de razonamiento con modo thinking: útil en tareas que requieren descomposición de problemas, con la posibilidad de desactivar el razonamiento para respuestas rápidas y de menor latencia.
- Despliegue en una sola GPU para producción: al ocupar 15,60 GB, cabe en tarjetas de 24 GB o superiores con cuantización FP8 y permite servir a concurrencia 32 con 1.215 tok/s según el autor.
- Procesamiento de documentos largos en inglés o chino: resumen, extracción y pregunta-respuesta sobre textos que quepan en la ventana de 32.768 tokens.
- Evaluación comparativa de cuantizaciones: sirve como referencia FP8 frente a la build NVFP4/FP8 del mismo autor para medir el compromiso entre tamaño, deriva y throughput.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX PRO 6000 Blackwell (96 GB), con 8K de entrada y 512 de salida, sin prefix cache, dos semillas por celda. La precisión procede de una suite de conocimiento de 1.170 ítems y una de tool calling de 200 ítems, con temperatura 0,6, top_p 0,95, top_k 20, thinking activado y presupuesto de 16.384 tokens.

| Build | Formato | Tamano | Deriva (×10⁻³ nats/token) | Acuerdo top-1 | Conocimiento | Tool call | Abstención | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|
| BF16 (openbmb) | BF16 | 30,01 GB | 0 (referencia) | 100% | 84,8 | 73,8 | 56,7 | 159,3 | 884 |
| Este repo | FP8 W8A8 | 15,60 GB | +20,90 | 94,8% | 84,7 | 76,0 | 60,0 | 216,2 | 1.215 |
| Mixed NVFP4/FP8 | NVFP4 W4A4 + FP8 | 9,61 GB | +49,06 | 92,9% | 85,3 | 75,0 | 58,3 | 218,2 | 1.461 |

El error estándar de la deriva sobre las 400 trazas (224.325 tokens de completado) es de 0,95 para esta build. Las mediciones de tool calling son tres ejecuciones por build y pueden variar hasta 2,5 puntos entre ejecuciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 15,60 GB de pesos en FP8; con ventana de 32.768 tokens y utilización de memoria 0,92, el autor reporta un KV cache de 2.643.968 tokens en una GPU de 96 GB.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la tarjeta de referencia del autor; cualquier GPU con soporte FP8 y al menos 24 GB de VRAM puede alojar los pesos, aunque la ventana efectiva dependerá de la memoria restante.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB o más con soporte FP8 (por ejemplo, RTX 4090 o RTX 5090), con contexto reducido respecto a la configuración de referencia.
- Opciones de despliegue: vLLM es la vía documentada, con builds nightly posteriores al 30 de noviembre de 2026 (PRs #69127 y #69128). El formato compressed-tensors y FP8 limitan el uso de llama.cpp u Ollama sin conversión adicional.
- Latencia y throughput: 216,2 tok/s en un solo flujo y 1.215 tok/s con concurrencia 32 en una RTX PRO 6000 Blackwell, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-FP8 (este repo) | 15B | 2,5B | 32.768 | FP8 W8A8, 15,60 GB | Apache-2.0 | Deriva +20,90×10⁻³, 1.215 tok/s @32 |
| MiniCPM5-15B-A2.5B (BF16) | 15B | 2,5B | 32.768 | BF16, 30,01 GB | Apache-2.0 | Referencia sin deriva, 884 tok/s @32 |
| MiniCPM5-15B-A2.5B mixed NVFP4/FP8 | 15B | 2,5B | 32.768 | NVFP4 W4A4 + FP8, 9,61 GB | Apache-2.0 | Deriva +49,06×10⁻³, 1.461 tok/s @32 |

Las tres builds comparten arquitectura y modelo base; la comparación relevante es el compromiso entre tamaño, deriva y throughput. No se dispone de datos de benchmarks frente a modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización FP8 introduce una deriva de +20,90×10⁻³ nats por token y un acuerdo top-1 del 94,8% respecto a BF16; en tareas sensibles a la fidelidad exacta puede ser preferible el release BF16.
- Solo se documentan inglés y chino; el rendimiento en castellano no está evaluado y probablemente sea inferior.
- Riesgo de alucinación inherente a los modelos de lenguaje; la puntuación de abstención de 60,0 indica que el modelo no siempre reconoce cuándo no sabe.
- El soporte en vLLM requiere builds nightly posteriores al 30 de noviembre de 2026; versiones estables anteriores no cargarán el modelo.
- El formato compressed-tensors con FP8 limita la portabilidad a otros runtimes sin conversión previa.
- Las mediciones del autor son de una sola GPU y de un conjunto de evaluación propio; la variabilidad entre ejecuciones de tool calling llega a 2,5 puntos.
- Licencia Apache-2.0 permite uso comercial, pero al ser una versión modificada del modelo base conviene conservar los avisos de atribución correspondientes.

## Enlaces

- Hugging Face: https://huggingface.co/primitive-ai/MiniCPM5-15B-A2.5B-FP8
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Build mixed NVFP4/FP8: https://huggingface.co/primitive-ai/MiniCPM5-15B-A2.5B-mixed-NVFP4-FP8
- Perfil del autor: https://huggingface.co/primitive-ai
- Web del autor: https://primitive.com

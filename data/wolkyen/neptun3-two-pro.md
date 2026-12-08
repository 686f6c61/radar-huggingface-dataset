# Wolkyen/Neptun3-Two-Pro

## Resumen

Neptun3 Two Pro es un modelo de lenguaje compacto de 1.700 millones de parámetros desarrollado por Wolkyen, orientado específicamente a la ejecución agéntica y al uso de herramientas (function calling). Emplea una arquitectura de atención híbrida con 28 capas que intercala capas de atención de ventana deslizante (ventana de 512 tokens) con capas de atención completa, proyección QKV fusionada, 8 cabezas de consulta y 2 cabezas KV (GQA 4:1, dimensión de cabeza 256, tamaño oculto 2048). Esta combinación reduce el coste de prefill y mantiene una caché KV pequeña, lo que lo hace adecuado para despliegues locales y en dispositivos de borde.

El modelo declara soporte de contextos de hasta 1.048.576 posiciones mediante embeddings rotatorios parciales (25% de RoPE en las capas de atención completa) y un vocabulario de 131.072 tokens. Se distribuye en formato GGUF con un espectro completo de cuantizaciones, desde Q8_0 casi sin pérdida hasta variantes IQ3_* calibradas con una importance matrix real derivada de datos de chat y uso de herramientas.

Su relevancia actual radica en que combina un tamaño muy contenido (1,7B parámetros) con capacidades declaradas de agente, tool calling, contexto largo y razonamiento, compitiendo con modelos de 2 a 5 mil millones de parámetros en tareas agénticas y de código según los resultados publicados por el autor. La licencia Apache 2.0 facilita su adopción comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención híbrida (sliding-window + full attention), 28 capas, GQA 4:1 |
| Parametros totales | 1.707.657.216 (1,7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 1.048.576 posiciones (1M); ventana deslizante de 512 en capas intermedias |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, Q4_0, IQ3_M, IQ3_XS, IQ3_XXS (IQ3_* y K-quants con imatrix real) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería gguf) |

## Arquitectura y entrenamiento

La arquitectura es un transformer de 28 capas con atención híbrida: capas de atención de ventana deslizante (window 512) intercaladas con capas de atención completa periódicas. Usa proyección QKV fusionada, 8 cabezas de consulta y 2 cabezas KV (GQA 4:1), con head_dim de 256 y hidden_size de 2048. El modelo emplea embeddings rotatorios parciales, aplicando RoPE al 25% de las dimensiones en las capas de atención completa, lo que permite extender la longitud de contexto hasta 1.048.576 posiciones con un coste reducido de caché KV. El vocabulario es de 131.072 tokens.

La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. Sí se indica que las cuantizaciones IQ3_* y K-quants se calibraron con una importance matrix real calculada a partir de datos de chat y de uso de herramientas, no con un placeholder, con el objetivo de preservar la precisión en anchos de bit bajos. La plantilla de chat incluye soporte nativo de tool calling mediante bloques de herramientas, llamada y respuesta.

## Capacidades

- Generación de texto conversacional y razonamiento en modo thinking (las evaluaciones se realizan en thinking mode con temperatura 1.0, top_p 0.95).
- Uso nativo de herramientas y function calling mediante plantilla de chat dedicada (bloques de herramientas, llamada y respuesta).
- Ejecución agéntica y razonamiento multi-paso: browsing, tareas de múltiples pasos y entornos de operaciones empresariales.
- Capacidades de código: resolución de issues, parches y tareas de ingeniería de software.
- Razonamiento matemático y científico.
- Manejo de contexto largo: recuperación y razonamiento sobre ventanas de 256k a 1M posiciones.
- Capacidades multilingües limitadas al inglés según la model card.
- Seguimiento de instrucciones (IFEval, IFBench).

## Casos de uso

- Automatización de atención al cliente: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de hasta 1M posiciones y su plantilla de chat conversacional, manteniendo el hilo de la conversación en sesiones extensas.
- Agentes con tool calling en producción: su plantilla nativa de llamada a herramientas permite integrarlo en pipelines de agentes que invocan APIs, bases de datos o servicios externos de forma estructurada.
- Asistente de código en local: con 1,7B parámetros y cuantización Q4_K_M (~1,1 GiB), puede desplegarse en un portátil para autocompletado, generación de parches y resolución de issues sin depender de la nube.
- Navegación web automatizada: sus resultados en BrowseComp y SWebBench sugieren idoneidad para agentes de browsing que interpretan páginas y ejecutan acciones multi-paso.
- Procesamiento de documentos largos: la ventana de hasta 1M posiciones permite resumir, extraer información o responder preguntas sobre contratos, informes o expedientes extensos en una sola pasada.
- Automatización de operaciones empresariales: los resultados en EnterpriseOps-Gym y τ³-bench Banking apuntan a su uso en flujos de trabajo con herramientas internas y reglas de negocio.
- Despliegue en dispositivos de borde: las variantes IQ3_XS e IQ3_XXS (~0,8-0,9 GiB) permiten ejecución en CPU, ARM o GPUs de gama baja con presupuestos de memoria muy ajustados.

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación en thinking mode, temperatura 1.0, top_p 0.95). El asterisco indica resultados reportados en model cards o papers públicos de los modelos comparados; "-" indica no disponible.

| Benchmark | Neptun3 Two Pro | Qwen3.5 2B | Gemma4 E2B | MiniCPM5 2B | LFM2.5-2.6B |
|---|---|---|---|---|---|
| Parámetros totales | 1,7B | 2,3B | 5,1B (2,3B) | 2,5B | 2,7B |
| BFCL-V4 | 55,2 | 43,6* | 36,6* | 66,6* | 61,1* |
| τ²-bench | 85,3 | 48,8* | 24,5* | 82,2 | 69,7 |
| τ³-bench Banking | 21,3 | 4,1 | 8,8 | 20,8* | 7,1 |
| VitaBench2.0 | 22,6 | 5,2 | 4,4 | 3,4 | 3,7 |
| MCP-Atlas | 41,8 | 14,8 | 12,6 | 32,2 | 3,0 |
| EnterpriseOps-Gym | 26,1 | 6,8 | 8,6 | 14,8 | - |
| ClawEval-EN | 66,9 | 47,7 | 53,1* | 58,4 | 62,9* |
| BrowseComp | 41,7 | 3,1 | 3,7 | 23,4 | 16,6 |
| SWebBench | 53,9 | 22,8 | 15,6 | 45,7 | - |
| PAgentBench | 58,8 | 34,9 | 32,8 | 59,5 | - |
| SWE Pro | 26,7 | 1,9 | - | 14,4* | 0,6* |
| SWE Verified | 59,8 | 6,8 | - | 46,4* | 6,0* |
| SWE Multilingual | 57,3 | 5,0 | - | 23,7 | 5,3 |
| SciCode | 20,1 | 6,0 | 20,5 | 26,3* | 14,2* |
| Gaokao 2026 | 118,9 | 94,0 | 81,8 | 107,9 | 93,8 |
| AIME 2026 | 70,1 | 30,8 | 37,5* | 86,5* | 45,2* |
| HMMT Feb 26 | 48,8 | 21,5 | 20,5 | 63,8* | 33,7* |
| IMO-AnswerBench | 47,1 | - | 22,6 | 63,9 | 41,2 |
| AA-LCRv1.1 | 48,0 | 21,0* | 16,3* | 59,3* | 5,7* |
| LongBench v2 | 40,4 | 38,7* | 20,5 | 43,7* | 30,3* |
| Graphwalks bfs 256k f1 | 85,1 | 60,2 | 42,5 | 71,1 | 27,0 |
| Graphwalks bfs 1M f1 | 25,7 | 7,7 | - | - | - |
| OpenAI-MRCR v2 256k-512k | 56,1 | 16,9 | - | - | - |
| OpenAI-MRCR v2 512k-1M | 19,9 | 6,0 | - | - | - |
| IFEval | 89,4 | 78,6* | 34,8 | 86,7* | 93,4* |
| IFBench | 65,5 | 41,3* | 22,7 | 66,3* | 59,2* |
| HLE (sin herramientas) | 8,7 | 2,1 | 2,5 | 8,9* | 6,2* |
| HLE (con herramientas) | 19,9 | 5,7 | 6,6 | 15,1 | 5,9 |
| GPQA | 51,3 | 44,6 | 43,8 | 55,1 | 60,7 |
| GPQA Diamond | 56,1 | 58,5 | 43,4* | 70,2* | 55,8* |
| Promedio | 49,6 | 22,0 | 22,5 | 46,9 | 30,4 |

## Requisitos de hardware

- VRAM/RAM mínima (2k de contexto): aproximadamente el tamaño del archivo más unos 200 MB de overhead de runtime y caché KV. Para Q4_K_M (~1107 MiB) supone unos 1307 MB; para IQ3_XS (~841 MiB) unos 1041 MB.
- VRAM/RAM mínima (8k de contexto): aproximadamente el tamaño del archivo más unos 350 MB con caché KV en q8_0 o f16. Para Q4_K_M unos 1457 MB; para IQ3_XS unos 1191 MB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cualquier GPU consumer con 2-4 GB de VRAM libre puede alojar las cuantizaciones Q4 o IQ3 con offload completo (-ngl 99); una RTX 4090 o A100 no son necesarias para el modelo base, pero permiten mayor paralelismo y contexto.
- Cabe en GPU consumer: sí, en tarjetas con 2 GB o más de VRAM para Q4_K_M/IQ3_XS; también en CPU y ARM.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio) por el formato GGUF; el tag endpoints_compatible sugiere compatibilidad con endpoints de inferencia estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Punto fuerte declarado |
|---|---|---|---|---|
| Neptun3 Two Pro | 1,7B | 1M | Apache 2.0 | Agentes y tool use con contexto muy largo |
| Qwen3.5 2B | 2,3B | no disponible | no disponible | Referencia generalista de tamaño similar |
| Gemma4 E2B | 5,1B (2,3B activos) | no disponible | no disponible | Modelo eficiente de Google |
| MiniCPM5 2B | 2,5B | no disponible | no disponible | Razonamiento matemático (AIME 2026: 86,5) |

En el promedio de la batería publicada, Neptun3 Two Pro obtiene 49,6 frente a 46,9 de MiniCPM5 2B, 30,4 de LFM2.5-2.6B, 22,5 de Gemma4 E2B y 22,0 de Qwen3.5 2B. Destaca en tareas agénticas (τ²-bench 85,3; MCP-Atlas 41,8) y en contexto largo (Graphwalks bfs 1M f1 25,7; OpenAI-MRCR v2 512k-1M 19,9), mientras que MiniCPM5 2B le supera en matemáticas (AIME 2026, HMMT) y GPQA Diamond.

## Limitaciones y advertencias

- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado ni evaluado.
- Sesgos: no se documentan análisis de sesgo en la información disponible; al ser un modelo entrenado principalmente con datos en inglés, puede heredar sesgos culturales y lingüísticos de esos corpus.
- Alucinación: como todo modelo generativo, puede producir contenido incorrecto; los resultados en HLE sin herramientas (8,7) y GPQA (51,3) indican un conocimiento factual limitado que conviene verificar en producción.
- Contexto: aunque declara 1M posiciones, el rendimiento degrada con la longitud (Graphwalks bfs 1M f1 cae a 25,7 y OpenAI-MRCR v2 512k-1M a 19,9), por lo que el contexto efectivo útil es menor que el máximo declarado.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni documentación sobre procedencia de los datos de entrenamiento.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin métricas de adopción ni auditorías externas; los benchmarks son autoinformados por el autor.
- Producción: no hay datos publicados de latencia, throughput ni estabilidad en cargas concurrentes; conviene validar el comportamiento en el hardware objetivo antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/Wolkyen/Neptun3-Two-Pro
- Sitio del autor: https://wolkyen.com
- Paper, blog o repositorio adicional: no disponible en la información proporcionada.

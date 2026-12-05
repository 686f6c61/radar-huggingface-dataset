# Shokou1/Looped-Qwen4-35B-A3B-2x-q4

## Resumen

Looped Qwen4-35B-A3B · 2x-q4 es una edición experimental del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente Shokou1. No se trata de un modelo entrenado desde cero, sino de un parche de runtime para llama.cpp que ejecuta dos veces el bloque de capas intermedias 20-23 (numeración desde cero) reutilizando los mismos pesos originales. El resultado es una red con 44 pasos de capa ejecutados sobre 40 capas de parámetros almacenadas, emulando un transformer recurrente en profundidad sin incrementar el número de pesos.

El modelo base es un Mixture-of-Experts de 35B de parámetros totales con aproximadamente 3B activos por token (de ahí el sufijo A3B), con arquitectura híbrida que combina atención QSA (atención dispersa con indexador) y capas Gated DeltaNet de estado recurrente, además de una cabeza MTP (multi-token prediction) para decodificación especulativa. La edición looped mantiene las rutas de texto e imagen del original y se distribuye en cuantización Q4_K_M con un tamaño de repositorio de 37,3 GB, pensada para caber en GPUs de consumo con 24 GB de VRAM.

La relevancia de esta ficha es doble: por un lado documenta una técnica de investigación (weight sharing con recurrent depth) aplicada a un modelo frontera open source; por otro, los propios datos del autor muestran que el bucle no mejora de forma consistente. En GPQA Diamond con modo de pensamiento desactivado, la variante 2x-q4 a intensidad completa obtiene 65/198 frente a 81/198 del modelo de una sola pasada, una caída de precisión estadísticamente significativa (McNemar bilateral, p = 0,040 sin corregir). Es, por tanto, una pieza de investigación reproducible más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención QSA y capas Gated DeltaNet; runtime looped sobre capas 20-23 (2 pasadas) |
| Parametros totales | 55.518.065.792 (55,5B en safetensors del modelo base); 35B nominales en la familia Qwen4-35B-A3B |
| Parametros activos | Aproximadamente 3B por token (MoE, sufijo A3B) |
| Longitud de contexto | No disponible (los ejemplos de ejecución usan `--context 2048`) |
| Tipos de cuantizacion | Q4_K_M (esta edición); variantes Q3 y Q4 en versiones 2x y 3x |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más cabeza MTP sidecar; proyector visual mmproj separado en BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer disperso con mezcla de expertos y una arquitectura híbrida que intercala atención QSA (con caché de claves/valores e indexador propio) y capas Gated DeltaNet con estado recurrente y convolucional. Incluye una cabeza MTP para decodificación especulativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de alineación (RLHF/DPO) en la documentación proporcionada.

La modificación de Shokou1 no reentrena pesos: es un parche de runtime que hace ejecutar el bloque de cuatro capas (índices 20-23) dos veces en total, compartiendo los pesos originales pero manteniendo cachés de atención QSA, indexadores y estados recurrentes de Gated DeltaNet independientes para cada pasada. El grafo resultante ejecuta 44 pasos de capa sobre 40 capas de parámetros almacenadas. El paquete incluye los pesos cuantizados completos, el parche de llama.cpp, scripts de lanzamiento (`serve.py 2x-q4`) y trazas de prueba. El informe técnico asociado describe el estudio original sobre un modelo de 4B y su extensión al runtime de Qwen4-35B-A3B. La ruta de imagen se conserva mediante el proyector visual oficial de Qwen4, descargable por separado.

## Capacidades

- Generación de texto conversacional multi-turno en inglés y chino.
- Razonamiento con modo de pensamiento (thinking) configurable, incluyendo niveles de esfuerzo como `xhigh` con presupuestos de hasta 16.384 y 32.768 tokens de salida.
- Entrada de imagen y texto (pipeline image-text-to-text): lectura de formas, colores y texto renderizado en imágenes, con limitaciones en OCR de baja resolución.
- Razonamiento matemático y de opción múltiple (evaluado en GPQA Diamond).
- Generación y reparación de código, con trazas de prueba publicadas sobre un caso de reparación de código MSW.
- Decodificación especulativa mediante cabeza MTP (desactivada en las pruebas de humo del autor).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no documentadas explícitamente en la información proporcionada.
- Compatibilidad con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Investigación sobre recurrent depth y weight sharing: el modelo sirve como banco de pruebas reproducible para medir el efecto de reejecutar bloques de capas sin añadir parámetros, con trazas y hashes de pesos publicados para verificar resultados.
- Reparación de código asistida: el autor documenta un caso de reparación de código MSW donde la variante 3x pasa 6/6 tests generando un 3,7% menos de tokens de salida (8.557 frente a 8.888), lo que lo hace útil para estudiar eficiencia de tokens en tareas de código con verificación automática.
- Evaluación comparativa de modos de pensamiento: permite medir cómo afectan los presupuestos de razonamiento (`xhigh`, 16.384 tokens) al acierto en preguntas de opción múltiple, como en el experimento de 12 preguntas de GPQA Diamond.
- Inferencia local en GPU de consumo: con Q4_K_M y un peso de repositorio de 37,3 GB, está pensado para equipos con 24 GB de VRAM usando llama.cpp, útil para prototipado offline de un MoE de 35B.
- Análisis de imágenes en local: con el proyector mmproj de Qwen4 se pueden hacer preguntas sobre imágenes renderizadas (formas, colores, texto en fuentes regulares) sin salir del equipo, aceptando que el OCR de baja resolución falla.
- Docencia y experimentación con cuantización: las cuatro variantes (2x/3x en Q3 y Q4) permiten comparar el compromiso entre profundidad efectiva, precisión y tamaño en un mismo hardware.
- Pruebas de decodificación especulativa: la cabeza MTP incluida permite experimentar con speculative decoding en llama.cpp sobre un modelo MoE cuantizado.

## Benchmarks y rendimiento

| Benchmark | Configuración | Looped 2x-q4 | Single-pass Q4 |
|---|---|---|---|
| GPQA Diamond (198 preguntas) | Sin thinking, opciones en orden original, temperatura 0, máx. 3 tokens, respuesta A-D, intensidad completa | 65/198 | 81/198 |
| GPQA Diamond (12 preguntas seleccionadas) | Sin thinking, respuesta directa | 8/12 (media intensidad) | 5/12 |
| GPQA Diamond (12 preguntas seleccionadas) | `xhigh`, máx. 16.384 tokens de salida, temperatura 1,0, semilla 42 | 9/12 (media intensidad) | 8/12 |
| GPQA Diamond (12 preguntas, 3 con tope ampliado) | Reintento a 32.768 tokens | 10/12 (media intensidad) | 11/12 |
| Reparación de código MSW (6 tests) | Variante 3x-q4 frente a single-pass | 6/6 tests, 8.557 tokens (3x) | 6/6 tests, 8.888 tokens |

En el conjunto completo de 198 preguntas, el análisis pareado indica 19 ítems que pasan de incorrecto a correcto y 35 de correcto a incorrecto, con p = 0,040 sin corrección (McNemar bilateral), en dirección de pérdida de precisión. El autor señala que la comparación completa con thinking en las 198 preguntas queda pendiente de medir.

## Requisitos de hardware

- VRAM estimada: el tag del repositorio apunta a `24gb-vram`; el peso GGUF Q4_K_M más la cabeza MTP ocupa 37,3 GB en disco, por lo que se necesita gestión de offload o GPU de 24 GB con parte de capas en CPU.
- GPU recomendadas: RTX 4090 (24 GB) para el caso objetivo; A100 o H100 para ejecución íntegra en GPU sin offload.
- Cabe en GPU de consumo: sí, en el perfil de 24 GB indicado por el autor, con llama.cpp y el parche incluido.
- Despliegue: llama.cpp con el parche del repositorio y el script `serve.py` (por ejemplo, `serve.py 2x-q4 --models ./models --context 2048`); el proyector visual se carga con `--mmproj` o se mantiene en CPU con `--mmproj-cpu`.
- Latencia y throughput: no disponibles. El único dato de eficiencia publicado es la reducción del 3,7% en tokens de salida en el caso de reparación de código con la variante 3x.
- Nota: vLLM, Ollama y TGI no están documentados para esta edición; el soporte es específico de llama.cpp con el parche.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Looped Qwen4-35B-A3B 2x-q4 (este) | 55,5B (35B nominales) | ~3B | No disponible | Apache 2.0 | GGUF Q4_K_M | Runtime looped, GPQA 65/198 sin thinking |
| Qwen4-35B-A3B (single-pass) | 55,5B (35B nominales) | ~3B | No disponible | Apache 2.0 | GGUF, safetensors | Referencia del autor; GPQA 81/198 sin thinking |
| Looped Qwen4-35B-A3B 3x-q4 | 55,5B (35B nominales) | ~3B | No disponible | Apache 2.0 | GGUF Q4_K_M | Tres pasadas sobre capas 20-23; 6/6 tests con 3,7% menos tokens |
| Looped Qwen4-35B-A3B 2x-q3 / 3x-q3 | 55,5B (35B nominales) | ~3B | No disponible | Apache 2.0 | GGUF Q3 | Variantes de menor precisión del mismo runtime |

No se dispone de datos de benchmarks de modelos externos comparables en la información proporcionada; la comparación se limita a las variantes del propio autor.

## Limitaciones y advertencias

- Pérdida de precisión medida: en GPQA Diamond sin thinking, el bucle 2x a intensidad completa baja de 81/198 a 65/198, con significación estadística (p = 0,040 sin corregir).
- Resultados inconsistentes: en las 12 preguntas con thinking, la media intensidad mejora (9/12 frente a 8/12), pero al ampliar el presupuesto a 32.768 tokens el single-pass supera al looped (11/12 frente a 10/12). El autor reconoce que la causa de la caída global no está aislada.
- Protocolos de evaluación heterogéneos: los grupos con y sin thinking cambian muestreo, formato de respuesta y presupuesto de salida, lo que limita la comparación directa.
- OCR poco fiable: dígitos de siete segmentos en baja resolución se leen mal; una imagen devolvió `31` en todas las variantes. Las pruebas verifican la ruta de imagen, no la precisión de OCR.
- Idiomas: solo inglés y chino documentados; el rendimiento en castellano no está evaluado.
- Contexto: no se publica la longitud máxima de contexto del modelo base ni del runtime; los ejemplos usan 2.048 tokens.
- Dependencia de un parche no oficial: requiere el parche de llama.cpp incluido y scripts propios; no hay soporte documentado en vLLM, TGI u Ollama.
- Madurez: 0 descargas y 1 like en el momento de la consulta; es un artefacto de investigación con pesos congelados en las pruebas de humo y MTP desactivado en las mismas.
- Licencia Apache 2.0 permite uso comercial, pero el comportamiento degradado en razonamiento desaconseja su uso en producción sin validación propia.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo habitual de los modelos generativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q4
- Variante 3x-q4: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q4
- Variante 2x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-2x-q3
- Variante 3x-q3: https://huggingface.co/Shokou1/Looped-Qwen4-35B-A3B-3x-q3
- Informe técnico: https://huggingface.co/Shokou1/looped-qwen4-report
- PDF del informe: https://huggingface.co/Shokou1/looped-qwen4-report/blob/main/paper.pdf
- Repositorio GitHub: https://github.com/ShokouP/looped-qwen4
- GGUF original Q4_K_M: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/tree/139730111990ae9f6dee8c4660d15a3b7a127c95
- Proyector visual mmproj BF16: https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF-old/blob/139730111990ae9f6dee8c4660d15a3b7a127c95/mmproj-Qwen4-35B-A3B-BF16.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia arXiv: arxiv:2611.05724

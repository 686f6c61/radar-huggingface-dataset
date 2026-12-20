# netprojects/BitNet-b1.58-2B-4T-MLX-1.75bit

## Resumen

BitNet-b1.58-2B-4T-MLX-1.75bit es un reempaquetado sin pérdida del modelo ternario microsoft/bitnet-b1.58-2B-4T de Microsoft, adaptado para Apple Silicon mediante la librería mlx-ternary-pack. El modelo original es un transformer ternario de 2.000 millones de parámetros entrenado sobre 4 billones de tokens, donde cada peso empaquetado toma los valores -1, 0 o +1 multiplicados por una escala por grupo. Este repositorio mantiene exactamente los mismos pesos que el checkpoint de Microsoft, pero cambia el empaquetado de 2 bits por peso (4 pesos por byte) a 1,75 bits por peso (5 pesos por byte), reduciendo el tamaño de descarga de 1,18 GB a 1,11 GB y las capas empaquetadas en un 12%.

La relevancia de este repositorio es práctica: permite ejecutar un modelo ternario de 2B en hardware Apple Silicon con MLX, con dos modos de carga (small, manteniendo los pesos empaquetados en memoria, y fast, desempaquetando a 2 bits estándar de MLX al cargar). Según el autor, los primeros 32 tokens greedy coinciden con el modelo original en ambos modos, y todas las métricas de calidad del modelo base se mantienen sin cambios. El repositorio incluye el runtime como mlx_ternary_pack_model.py, de modo que también puede cargarse con mlx-lm 0.32.2 o superior usando --trust-remote-code.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer ternario (BitNet b1.58), pesos en {-1, 0, +1} con escala por grupo |
| Parametros totales | 768.378.880 (metadatos del Hub); el modelo base se denomina 2B-4T |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Ternaria empaquetada a 1,75 bits por peso (5 pesos por byte) con escala de grupo en fp16; modo fast desempaca a 2 bits estándar de MLX |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con trit-manifest.json de hashes SHA-256 |

## Arquitectura y entrenamiento

El modelo base es BitNet b1.58 de Microsoft, una arquitectura transformer en la que las matrices de pesos se restringen a valores ternarios {-1, 0, +1} con una escala por grupo, lo que reduce drásticamente el coste de memoria y cómputo en inferencia. El sufijo 4T indica que fue entrenado sobre 4 billones de tokens. Los detalles concretos de composición del dataset, uso de RLHF o DPO y número exacto de capas no están disponibles en la información proporcionada.

La innovación de este repositorio es exclusivamente de empaquetado: no se recuantiza nada. Cada capa empaquetada se verificó bit a bit contra el original (0 diferencias), y el manifiesto trit-manifest.json contiene un SHA-256 por archivo y por tensor para verificar la integridad de la descarga con mlx-ternary-pack verify. El repositorio conserva los archivos de licencia y avisos originales de Microsoft.

## Capacidades

- Generación de texto en modo conversacional (pipeline text-generation).
- Razonamiento básico y generación de código heredados del modelo base BitNet b1.58-2B-4T.
- Ejecución en Apple Silicon mediante MLX, con dos modos: small (pesos empaquetados en memoria, menor uso de memoria) y fast (desempaquetado a 2 bits estándar de MLX al cargar).
- Servidor compatible con la API de OpenAI mediante mlx-ternary-pack server.
- Carga directa con mlx-lm 0.32.2 o superior usando --trust-remote-code.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe en 1,1 GB de descarga y puede ejecutarse con mlx-lm o mlx-ternary-pack en equipos con memoria unificada moderada, ideal para prototipos y desarrollo offline.
- Servidor local compatible con OpenAI: mlx-ternary-pack server expone una API compatible con OpenAI en un puerto local, lo que permite sustituir llamadas a la nube por inferencia local en herramientas que ya hablan ese protocolo.
- Experimentación con modelos ternarios: investigadores que quieran estudiar el comportamiento de BitNet b1.58 en hardware Apple pueden usar este repack sin modificar el modelo original, verificando la integridad bit a bit con el manifiesto SHA-256.
- Aplicaciones de chat y generación de texto de baja latencia: con 270-289 tokens por segundo en decodificación (medido en un M5 Max en una prueba corta), es adecuado para asistentes conversacionales locales.
- Integración en pipelines de CI/CD para pruebas de modelos cuantizados: el modo fast reproduce la velocidad y memoria del 2-bit estándar de MLX, útil para comparar modos de ejecución en entornos de integración.
- Educación y demostraciones: el tamaño reducido y la licencia MIT facilitan su uso en talleres y demos sobre cuantización ternaria y empaquetado de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que los primeros 32 tokens greedy coinciden con el modelo original en ambos modos, y que todas las métricas de calidad del modelo base aplican sin cambios, pero no se incluyen tablas de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 1,1 GB en disco; en modo small los pesos permanecen empaquetados en memoria (menor uso), en modo fast se desempaquetan a 2 bits estándar de MLX (uso similar al checkpoint original de 1,18 GB).
- GPU recomendadas: Apple Silicon con MLX (el autor midió 270 tok/s en modo small y 289 tok/s en modo fast en un M5 Max en una prueba corta).
- GPU consumer: no está pensado para GPU NVIDIA; requiere Apple Silicon. No hay datos de compatibilidad con CUDA en la información proporcionada.
- Opciones de despliegue: mlx-ternary-pack (generate, chat, server con API compatible con OpenAI) y mlx-lm 0.32.2+ con --trust-remote-code. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 270 tok/s (modo small) y 289 tok/s (modo fast) en decodificación, medidos en un M5 Max en una prueba corta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/BitNet-b1.58-2B-4T-MLX-1.75bit | 768.378.880 (metadatos Hub); base 2B-4T | No disponible | 270-289 tok/s en M5 Max (prueba corta) | MIT | Hugging Face, MLX |
| microsoft/bitnet-b1.58-2B-4T | 2B (denominación) | No disponible | Calidad idéntica según el autor del repack | MIT | Hugging Face |
| Otros modelos ternarios o cuantizados de 2B | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo base es de 2B parámetros; su capacidad de razonamiento y conocimiento es limitada en comparación con modelos de mayor tamaño.
- No hay información sobre sesgos, idiomas soportados ni riesgo de alucinación en la documentación proporcionada.
- La longitud de contexto no está disponible; no debe asumirse una ventana larga.
- Requiere Apple Silicon y MLX; no es ejecutable directamente en GPU NVIDIA con las herramientas mencionadas.
- El modo fast consume más memoria que el modo small al desempaquetar los pesos a 2 bits estándar de MLX.
- La licencia MIT permite uso comercial, pero se deben conservar los archivos de licencia y avisos originales de Microsoft incluidos en el repositorio.
- Las mediciones de rendimiento (270-289 tok/s) provienen de una prueba corta en un M5 Max y no constituyen un benchmark exhaustivo.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/BitNet-b1.58-2B-4T-MLX-1.75bit
- Modelo base: https://huggingface.co/microsoft/bitnet-b1.58-2B-4T
- Repositorio mlx-ternary-pack: https://github.com/internet-projects/mlx-ternary-pack
- NetProjects: https://netprojects.com

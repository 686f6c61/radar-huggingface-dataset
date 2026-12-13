# tudor-iustin22/LFM3-1.7B-PrismMLX

## Resumen

LFM3-1.7B-PrismMLX es un checkpoint cuantizado a 4 bits del modelo LiquidAI/LFM3-1.7B, convertido y empaquetado por el usuario tudor-iustin22 para el motor de inferencia PrismMLX sobre Apple Silicon. No se trata de una release oficial de Liquid AI, sino de una conversión comunitaria que preserva la arquitectura del modelo base (LFM3 causal language model) mientras reduce los pesos de las capas lineales y de embedding a cuantización afín de 4 bits con grupo de tamaño 64.

El modelo base es un transformer causal de 1.728.801.536 parámetros con 24 capas y un tamaño oculto de 2048. La configuración del checkpoint declara una longitud de contexto de 262.144 tokens, aunque los ejemplos de despliegue del autor limitan `--max-model-len` a 4096. La relevancia de esta ficha radica en que es una de las primeras conversiones MLX nativas de la familia LFM3, orientada a inferencia local en hardware Apple con memoria unificada limitada.

El paquete ocupa aproximadamente 945 MiB en disco (1.0 GB de repositorio) e incluye los pesos cuantizados, el tokenizador, la plantilla de chat y un manifiesto con checksums SHA-256. La licencia es la LFM Open License v1.0, heredada del modelo original, por lo que conviene revisarla antes de cualquier uso comercial o redistribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM3 causal language model (transformer decoder-only) |
| Parametros totales | 1.728.801.536 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens en la configuracion del checkpoint; 4096 en el ejemplo de despliegue del autor |
| Tipos de cuantizacion | 4-bit afin (MLX native affine quantization), grupo de tamano 64 |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 |
| Formato de pesos | safetensors (13 shards) con cuantizacion MLX nativa |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base LFM3 de Liquid AI: un transformer causal decoder-only con 24 capas y un tamaño oculto de 2048. La conversión a MLX preserva la arquitectura y solo modifica el layout de los tensores, reduciendo a 4 bits los pesos de las capas lineales y de embedding, mientras que los tensores de normalización y convolución se mantienen en su precisión de origen. El payload empaquetado de tensores es de 973.008.384 bytes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineamiento. Tampoco se documentan innovaciones técnicas específicas del modelo base más allá de su naturaleza causal. La conversión en sí incorpora un `manifest.json` con la revisión de origen (`f382538cba9c99c6706a608e91c567c7b530b751`), layouts de tensores, alias y checksums SHA-256 para cada archivo.

## Capacidades

- Generación de texto y conversación multi-turno, con plantilla de chat incluida (`chat_template.jinja`).
- Razonamiento y generación de código, heredados del modelo base LFM3-1.7B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (los idiomas no están documentados).
- Capacidades especiales (thinking mode, visión, audio): no disponible.
- Inferencia optimizada para Apple Silicon con decodificación especulativa por lookup (`--compile-conv`, `--optimized-attention`, `--table-rope`, `--upstream-long`).

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede servir chats multi-turno mediante la API compatible con OpenAI de PrismMLX, con un contexto de despliegue de 4096 tokens, lo que encaja en flujos de asistencia personal sin conexión.
- Generación de código en el editor: con 1.7B parámetros y 4 bits, cabe en memoria unificada de 8 GiB y permite autocompletado y explicación de fragmentos (por ejemplo, decoradores de Python) con baja latencia.
- Prototipado rápido de aplicaciones LLM: la API HTTP local con `--api-key` facilita integrar el modelo en scripts y demos sin depender de servicios en la nube.
- Educación y experimentación: el tamaño reducido y el formato MLX permiten estudiar cuantización, decodificación especulativa y rendimiento en Apple Silicon con un coste de hardware mínimo.
- Procesamiento de documentos cortos: con 4096 tokens de contexto práctico, sirve para resumir correos, notas o fragmentos de documentación técnica.
- Evaluación comparativa de motores de inferencia: útil para medir throughput decode-only y end-to-end frente a otras implementaciones (llama.cpp, MLX estándar) en el mismo hardware.
- Despliegue en dispositivos con memoria limitada: el checkpoint de ~945 MiB permite ejecutar el modelo en equipos Apple con 8 GiB de memoria unificada compartida con el sistema.

## Benchmarks y rendimiento

El autor reporta mediciones en un MacBook Neo con Apple A18 Pro y 8 GiB de memoria unificada, dentro del benchmark de 10 tareas de PrismMLX:

| Metrica | Valor |
|---|---|
| Throughput maximo decode-only (con lookup speculation) | 199,43 tokens/s |
| Throughput end-to-end (96 tokens generados) | ~104,06 tokens/s |
| Hardware | MacBook Neo, Apple A18 Pro, 8 GiB memoria unificada |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El propio autor advierte que el throughput decode-only depende del prompt, la ruta de decodificación y el texto generado, y no debe interpretarse como la tasa end-to-end de cada petición.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~945 MiB para los pesos en 4 bits, más overhead de KV cache y runtime; viable en equipos con 8 GiB de memoria unificada.
- GPU recomendadas: hardware Apple Silicon (serie M y chips A recientes); el autor cita un Apple A18 Pro como referencia.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; no está pensado para GPUs NVIDIA/AMD, ya que el formato es MLX nativo.
- Opciones de despliegue: PrismMLX (`prism-mlx serve`), con flags `--compile-conv`, `--optimized-attention`, `--table-rope`, `--upstream-long`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: hasta 199,43 tokens/s decode-only y ~104,06 tokens/s end-to-end en el hardware de referencia, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LFM3-1.7B-PrismMLX | 1,73B | 262.144 (config) / 4096 (ejemplo) | safetensors MLX 4-bit | LFM Open License v1.0 | Hugging Face (comunidad) |
| LiquidAI/LFM3-1.7B | 1,73B | no disponible en esta ficha | safetensors | LFM Open License v1.0 | Hugging Face (oficial) |
| Alternativas de ~1-2B en MLX | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de calidad que permitan una comparación rigurosa con otros modelos de tamaño similar. La comparación con el modelo base oficial es la más directa: misma arquitectura y licencia, pero distinto formato (cuantizado MLX frente a pesos completos) y distinto mantenedor (comunidad frente a Liquid AI).

## Limitaciones y advertencias

- No es una release oficial de Liquid AI: el mantenimiento, la validación y el soporte dependen del autor de la conversión.
- Solo funciona con el runtime PrismMLX; no se documenta compatibilidad con otros motores de inferencia.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo base en tareas sensibles (matemáticas, código complejo, razonamiento largo).
- El contexto práctico del ejemplo de despliegue es de 4096 tokens, muy inferior a los 262.144 declarados en la configuración; usar ventanas mayores requiere ajustar flags y puede aumentar el consumo de memoria.
- Idiomas soportados no documentados: riesgo de rendimiento desigual fuera del inglés.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros, especialmente en dominios especializados.
- Sesgos conocidos: no disponible en la información proporcionada.
- Licencia LFM Open License v1.0: revisar restricciones de uso comercial y redistribución antes de desplegar en producción.
- Throughput medido en hardware concreto (A18 Pro, 8 GiB) y con decodificación especulativa; no extrapolable a otros equipos sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/tudor-iustin22/LFM3-1.7B-PrismMLX
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B
- Repositorio PrismMLX: https://github.com/tudor-22/PrismMLX
- Herramientas de cuantización PrismMLX: https://github.com/tudor-22/PrismMLX/tree/main/quantization
- Script de instalación: https://github.com/tudor-22/PrismMLX/raw/refs/heads/main/install.sh
- Licencia: LICENSE (incluida en el repositorio)

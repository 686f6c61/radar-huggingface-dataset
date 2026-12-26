# ugmaa/Yahu-v1.1

## Resumen

Yahu-v1.1 (también denominado YahLLM-v1.1 en la model card) es un modelo de lenguaje conversacional en ruso de 279,6 millones de parámetros, desarrollado por el usuario ugmaa y entrenado desde cero. Se distribuye en formato GGUF, lo que permite su ejecución local tanto en CPU como en GPU mediante llama.cpp. El modelo está diseñado específicamente para conversación e instrucciones en ruso, con un contexto de 4096 tokens.

La relevancia de este lanzamiento reside en su carácter "from-scratch": no es un ajuste fino de un modelo existente, sino un entrenamiento completo con tokenizador propio (Byte-Level BPE de 16 384 tokens), orientado íntegramente al idioma ruso. Con 22 capas, `d_model` de 896 y atención GQA 14/7 junto con SwiGLU y RMSNorm, su tamaño lo sitúa en la categoría de modelos ligeros (sub-500M) aptos para equipos de consumo.

El repositorio publica tres cuantizaciones (F16, Q8_0 y Q4_0) que oscilan entre 560 MB y 159 MB, facilitando el despliegue en hardware limitado. La licencia Apache 2.0 es permisiva para uso comercial. El modelo se encuentra en una fase muy temprana de adopción (0 descargas y 1 like en el momento de la consulta), por lo que carece de documentación sobre datos de entrenamiento y benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (22 capas, d_model=896, GQA 14/7, SwiGLU, RMSNorm, RoPE theta=100000) |
| Parametros totales | 279.649.664 (~279,6M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens |
| Tipos de cuantizacion | F16 (560 MB), Q8_0 (299 MB, recomendado), Q4_0 (159 MB) |
| Idiomas soportados | Ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer decoder-only estándar con 22 capas, dimensión de modelo de 896 y atención por grupos de consulta (GQA) con 14 cabezas de consulta y 7 de clave/valor. Incorpora activación SwiGLU y normalización RMSNorm, junto con codificación posicional rotacional (RoPE) con theta=100000, lo que permite extender el contexto hasta 4096 tokens. El tokenizador es propio, un Byte-Level BPE entrenado para ruso con un vocabulario de 16 384 tokens, y la plantilla de diálogo sigue el formato ChatML con los marcadores `<|system|>`, `<|user|>`, `<|assistant|>` y `<|endoftext|>`.

El autor indica que el modelo se ha entrenado "desde cero" (from-scratch), lo que implica inicialización aleatoria de pesos y entrenamiento completo sobre corpus en ruso. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni la aplicación de técnicas de alineación como RLHF, DPO o instrucción supervisada. Tampoco se documentan innovaciones técnicas adicionales más allá de la configuración estándar descrita.

## Capacidades

- Generación de texto conversacional en ruso, orientada a asistencia e instrucciones.
- Formato de chat mediante plantilla ChatML con roles de sistema, usuario y asistente.
- Ejecución local en CPU y GPU gracias a la conversión a GGUF.
- Compatibilidad con llama.cpp (y, por extensión, con herramientas derivadas como Ollama).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al ruso según los metadatos del modelo.

## Casos de uso

- **Asistente conversacional en ruso en local**: el modelo puede mantener conversaciones multi-turno con contexto de hasta 4096 tokens en aplicaciones de escritorio o móvil, gracias a sus cuantizaciones Q4_0 (159 MB) y Q8_0 (299 MB) ejecutables en equipos de consumo.
- **Prototipado y pruebas de pipelines de chat en ruso**: al ser un modelo pequeño, permite iterar rápidamente sobre prompt engineering y flujos de chat con la plantilla ChatML sin depender de APIs externas.
- **Chatbots básicos en entornos sin conexión**: su despliegue con llama.cpp permite integraciones offline para atención de consultas sencillas en ruso, sin coste de inferencia en la nube.
- **Educación e investigación en modelos desde cero**: sirve como referencia reproducible para estudiar tokenizadores rusos propios (Byte-Level BPE de 16 384 tokens) y arquitecturas ligeras con GQA.
- **Análisis comparativo de cuantizaciones**: las tres variantes publicadas (F16, Q8_0, Q4_0) permiten medir degradación de calidad frente a reducción de memoria en hardware diverso.
- **Aplicaciones embebidas y móviles**: la versión Q4_0 de 159 MB cabe en dispositivos con poca memoria, permitiendo integraciones de chatbots muy ligeros en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia** (aproximada, según tamaño de archivo y memoria de contexto):
  - F16: ~0,6-1 GB de memoria.
  - Q8_0: ~0,3-0,7 GB de memoria.
  - Q4_0: ~0,2-0,5 GB de memoria.
- **GPU recomendadas**: no se especifican recomendaciones del autor. Por tamaño, el modelo cabe sin problemas en GPU de consumo como RTX 3060, RTX 4060, RTX 4090 y superiores, así como en GPUs de servidor (A100, H100) aunque puede resultar sobredimensionado para ellas.
- **Cabe en consumer GPU**: sí, en cualquier GPU con más de 1 GB de VRAM; también en CPU.
- **Opciones de despliegue**: llama.cpp (documentado), y por compatibilidad de formato GGUF también herramientas derivadas como Ollama, LM Studio o llama-cpp-python (no verificadas en la model card).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Yahu-v1.1 (YahLLM-v1.1) | 279,6M | 4096 | Ruso | Apache 2.0 | GGUF (F16/Q8_0/Q4_0) | 0 descargas, 1 like |
| Qwen2.5-0.5B | 0,49B | 32768 | Multilingüe (incl. ruso) | Apache 2.0 | Safetensors, GGUF | Ampliamente distribuido |
| SmolLM2-360M | 360M | 8192 | Principalmente inglés | Apache 2.0 | Safetensors, GGUF | Ampliamente distribuido |
| ruGPT-3 Small | ~125M-400M | 2048 | Ruso | Según variante | Safetensors, GGUF | Disponible en Hugging Face |

No se dispone de comparativas de rendimiento publicadas por el autor. La comparativa anterior se basa únicamente en parámetros, contexto, idioma y licencia; la disponibilidad y adopción de alternativas como Qwen2.5-0.5B o SmolLM2-360M es notablemente superior en el ecosistema.

## Limitaciones y advertencias

- **Datos de entrenamiento no documentados**: no se ha publicado información sobre el corpus, número de tokens, composición del dataset ni procesos de alineación (RLHF, DPO o SFT), lo que dificulta evaluar su rigor y seguridad.
- **Sin benchmarks publicados**: no existen resultados en MMLU, HumanEval, GSM8K ni pruebas en ruso que permitan validar calidad o comparar de forma objetiva con alternativas.
- **Restricción idiomática**: el modelo está entrenado solo en ruso; su rendimiento en castellano u otros idiomas será previsiblemente pobre.
- **Riesgo de alucinación**: al ser un modelo pequeño de 280M, es probable que el riesgo de alucinaciones sea elevado en preguntas factuales y razonamiento complejo, aunque no hay verificación empírica publicada.
- **Madurez del proyecto**: con 0 descargas y 1 like en el momento de la consulta y un autor sin historial documentado, se recomienda validación exhaustiva antes de usar en producción.
- **Integración con herramientas**: no hay evidencia de soporte documentado para tool calling, function calling ni agentes; funcionalidades avanzadas no están garantizadas.
- **Licencia**: Apache 2.0 permite uso comercial y modificación con atribución y sin garantías; revisar los términos completos de la licencia en caso de redistribución.

## Enlaces

- Hugging Face: https://huggingface.co/ugmaa/Yahu-v1.1
- Perfil del autor: https://huggingface.co/ugmaa

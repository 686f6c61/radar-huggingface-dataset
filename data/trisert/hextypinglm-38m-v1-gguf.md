# Trisert/HexTypingLM-38M-v1-GGUF

## Resumen

HexTypingLM-38M-v1 es un modelo de lenguaje neuronal de muy pequeño tamaño (37,4 millones de parámetros) diseñado específicamente para predicción de siguiente palabra y autocorrección contextual retroactiva en teclados móviles. Lo desarrolla el proyecto Hex (anomalyco/hex) y se distribuye originalmente como paquete CoreML para iOS (`ios-typing-lm-v1`); esta ficha corresponde a una conversión independiente a GGUF realizada por el usuario Trisert para su uso con llama.cpp en Android (fork Tdy, `ly.anoma.hex`).

El modelo emplea una arquitectura tipo Llama con atención GQA (hidden 384, 12 capas, 6 cabezas de consulta y 2 de clave/valor, FFN de 1024, vocabulario de 48.128 tokens con embeddings atados) y una ventana de contexto de solo 32 tokens. Está pensado para funcionar íntegramente en el dispositivo, sin acceso a red en el momento de la escritura, y cubre 21 idiomas europeos e indonesio.

Su relevancia radica en que demuestra que un LM de ~37M parámetros puede ejecutarse a velocidad de teclado en CPU de móvil (unos 370 tok/s en decodificación según el autor) con un peso de ~40 MB cuantizado en Q8_0, lo que lo hace viable como componente de sistema en lugar de servicio en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con GQA (hidden 384, 12 capas, 6 cabezas Q / 2 KV, FFN 1024, embeddings atados) |
| Parámetros totales | 37.365.120 (~37,4 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantización | Q8_0 y F16 (los dos ficheros publicados) |
| Idiomas soportados | en, it, es, fr, de, pt, pl, tr, nl, cs, sv, da, nb, hu, ro, ru, uk, el, fi, id, sk (21 idiomas) |
| Licencia | ODC-By 1.0 y Apache-2.0 (licencia compuesta; ver LICENSES.md) |
| Formato de pesos | GGUF (convertido desde CoreML fp16); tokenizer ByteLevel BPE en `tokenizer.json` |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only de estilo Llama con atención de consultas agrupadas (GQA), 12 capas, dimensión oculta 384, 6 cabezas de consulta y 2 de clave/valor, FFN de 1024 y embeddings atados de vocabulario 48.128. El contexto máximo es de 32 tokens, lo que refleja su propósito: cláusulas cortas y contexto de la última línea del teclado, no generación conversacional ni de formato largo.

El modelo se entrenó en el proyecto upstream Hex (anomalyco/hex) con un conjunto de datos multilingüe dominado por los 21 idiomas listados, bajo un "firewall" de datos y licencias documentado en el repositorio upstream. No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas de RLHF o DPO. La conversión a GGUF se realizó con `gguf-py` de llama.cpp en formato `llama-gqa`; el autor verificó paridad frente a una referencia NumPy en fp32 sobre la frase "The capital of France is": solapamiento top-10 de 10/10, top-1 " Paris" y diferencia máxima absoluta de logits de 0,00418.

## Capacidades

- Predicción de siguiente palabra para teclados móviles (next-word prediction).
- Autocorrección contextual retroactiva sobre la última línea o cláusula escrita.
- Generación de texto muy corta limitada a la ventana de 32 tokens.
- Soporte multilingüe en 21 idiomas (europeos mayoritarios más indonesio).
- Ejecución on-device sin acceso a red en tiempo de inferencia.
- Inferencia vía llama.cpp (JNI `libtypinglm.so` en la app Android Tdy).
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión, audio ni capacidades de agente multi-paso.

## Casos de uso

- Predicción de siguiente palabra en teclados Android/iOS: el modelo recibe los últimos hasta 32 tokens del texto en curso y devuelve una distribución sobre el vocabulario para sugerir la siguiente palabra; su tamaño (~40 MB en Q8_0) y latencia (~12 ms para 32 tokens en Exynos 2400e) permiten ejecutarlo en cada pulsación sin salir del dispositivo.
- Autocorrección contextual retroactiva: al detectar una palabra mal escrita en la última cláusula, el modelo puntúa candidatos alternativos usando el contexto de hasta 32 tokens, lo que mejora frente a diccionarios locales en casos de ambigüedad (p. ej. confusiones entre idiomas o teclas contiguas).
- Sugerencia de puntuación y cierre de frase: al final de una cláusula, el modelo puede proponer signos o palabras de cierre frecuentes en el idioma activo del teclado.
- Teclados multilingües con detección de idioma implícita: al cubrir 21 idiomas, el mismo modelo sirve para usuarios que alternan entre idiomas sin cambiar de paquete de modelo.
- Aplicaciones de accesibilidad con entrada predictiva: usuarios con movilidad reducida que escriben palabra a palabra pueden beneficiarse de sugerencias de siguiente palabra con latencia de milisegundos y sin conexión.
- Integración en pipelines de teclado con privacidad estricta: al no requerir red ni servicios externos, encaja en productos con requisitos de privacidad (banca, salud, administración) donde el texto no puede salir del dispositivo.
- Evaluación de técnicas de cuantización en modelos muy pequeños: el par Q8_0/F16 y la paridad documentada frente a fp32 lo convierten en un banco de pruebas útil para medir el impacto de la cuantización en modelos de menos de 50M de parámetros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor sí documenta dos métricas de rendimiento de inferencia:

| Métrica | Valor | Contexto |
|---|---|---|
| Prefetch Q8_0 (32 tokens) | ~12 ms | Samsung S24 FE (Exynos 2400e), CPU, 4 hilos |
| Decodificación (llama-bench) | ~370 tok/s | Samsung S24 FE (Exynos 2400e), CPU, 4 hilos |
| Paridad vs. referencia NumPy fp32 | top-10 10/10, top-1 " Paris", max abs logit diff 0,00418 | Frase "The capital of France is" |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: ~40 MB para Q8_0 (41.447.456 bytes) y ~73 MB para F16 (77.356.576 bytes), más el overhead del runtime de llama.cpp.
- GPU recomendadas: no requiere GPU; está diseñado para CPU de móvil. Cualquier CPU moderna de escritorio o móvil puede ejecutarlo.
- Cabe en cualquier GPU de consumo (incluso integradas) y en cualquier móvil actual; el caso objetivo son SoCs móviles como Exynos 2400e.
- Opciones de despliegue: llama.cpp (vía JNI `libtypinglm.so` en la app Tdy), y en general cualquier runtime compatible con GGUF (llama.cpp CLI, bindings de Python, etc.). No se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: ~12 ms de prefetch para 32 tokens y ~370 tok/s de decodificación en Exynos 2400e con 4 hilos de CPU en Q8_0.

## Comparativa con modelos similares

No se dispone en la información proporcionada de comparativas publicadas frente a otros modelos de teclado o LMs de tamaño similar. Como referencia estructural, el propio modelo se describe como un Llama-style GQA de 37,4M de parámetros con contexto de 32 tokens y licencia ODC-By 1.0 / Apache-2.0; no se han encontrado en la información disponible alternativas comparables con datos verificables.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HexTypingLM-38M-v1 | 37,4 M | 32 tokens | ODC-By 1.0 / Apache-2.0 | GGUF en Hugging Face (conversión no oficial); CoreML upstream |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de contexto de solo 32 tokens: no es apto para chat, generación de formato largo ni tareas que requieran memoria más allá de la última cláusula.
- Uso previsto restringido a predicción de palabras y autocorrección de teclado; el autor indica explícitamente que no debe usarse como LLM de propósito general.
- Cobertura multilingüe sesgada hacia los 21 idiomas listados; no se garantiza calidad fuera de ellos.
- Riesgo de alucinación y de sugerencias incorrectas inherente a un LM de 37M parámetros; en producción conviene combinarlo con diccionarios y heurísticas del teclado.
- La conversión GGUF es independiente y no oficial respecto al proyecto Hex upstream; para producción conviene verificar la procedencia y los hashes SHA-256 publicados.
- Licencia compuesta ODC-By 1.0 y Apache-2.0 con requisitos de atribución heredados del upstream; es necesario revisar `LICENSES.md` antes de un uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria amplia de la conversión.
- El modelo no incluye filtros de seguridad ni moderación; la salida depende del contexto introducido por el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Trisert/HexTypingLM-38M-v1-GGUF
- Fichero Q8_0 (recomendado): https://huggingface.co/Trisert/HexTypingLM-38M-v1-GGUF/resolve/main/HexTypingLM-38M-v1-q8_0.gguf
- Licencias y atribución: https://huggingface.co/Trisert/HexTypingLM-38M-v1-GGUF/blob/main/LICENSES.md
- Proyecto upstream Hex: `anomalyco/hex` (referenciado en la model card; no se proporciona URL directa en la información disponible)

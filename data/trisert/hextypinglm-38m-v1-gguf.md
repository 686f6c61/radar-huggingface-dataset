# Trisert/HexTypingLM-38M-v1-GGUF

## Resumen

HexTypingLM-38M-v1-GGUF es un modelo de lenguaje de 37,4 millones de parámetros en formato GGUF, convertido por Trisert a partir del lanzamiento original en CoreML de HexTypingLM-38M-v1 (proyecto `anomalyco/hex`). Está diseñado específicamente para funcionar en el teclado Android Tdy (`ly.anoma.hex`), donde proporciona predicción de la siguiente palabra y autocorrección retroactiva basada en contexto, de forma totalmente offline.

Arquitectura Llama-style con GQA (hidden 384, 12 capas, 6 cabezas de consulta y 2 de clave/valor, FFN 1024, vocabulario de 48.128 tokens con embeddings ligados). Su ventana de contexto es de solo 32 tokens, pensada para cláusulas cortas y la última línea escrita, no para generación conversacional.

Su relevancia radica en ser un ejemplo de modelo ultrapequeño orientado a inferencia en dispositivo (on-device) con presupuesto de memoria inferior a 50 MB en cuantización Q8_0, lo que permite ejecutarlo en CPU de móviles de gama media con latencias de milisegundos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama con GQA (hidden 384, 12 capas, 6/2 cabezas, FFN 1024) |
| Parámetros totales | 37.365.120 (37,4M) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 32 tokens |
| Tipos de cuantización | Q8_0 y F16 |
| Idiomas soportados | en, it, es, fr, de, pt, pl, tr, nl, cs, sv, da, nb, hu, ro, ru, uk, el, fi, id, sk |
| Licencia | ODC-By 1.0 y Apache-2.0 (atribución obligatoria) |
| Formato de pesos | GGUF (llama.cpp), tokenizer ByteLevel BPE en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer densa de estilo Llama con Grouped Query Attention: 12 capas, dimensión oculta 384, 6 cabezas de consulta y 2 de clave/valor, FFN de 1024 y embeddings ligados con vocabulario de 48.128 tokens. El tokenizador es ByteLevel BPE heredado del lanzamiento upstream en CoreML.

Los detalles de entrenamiento (número de tokens, composición exacta del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La model card indica que el entrenamiento es multilingüe con predominio de los 21 idiomas listados y que el proyecto upstream aplica un "firewall" de datos y licencias documentado en el repositorio `anomalyco/hex`. La conversión a GGUF se realizó con `gguf-py` de llama.cpp desde el paquete CoreML `HexTypingLM-38M-v1-fp16.zip`, con verificación de paridad frente a una referencia NumPy fp32 (solapamiento top-10 de 10/10 y diferencia máxima de logits de 0,00418 en la frase de prueba "The capital of France is").

## Capacidades

- Predicción de la siguiente palabra en contexto de teclado.
- Autocorrección retroactiva de palabras anteriores basada en la cláusula en curso.
- Puntuación neuronal de cláusulas (neural clause scoring) para desambiguar correcciones.
- Soporte multilingüe en 21 idiomas (europeos, eslavos y algunos asiáticos como indonesio).
- Ejecución completamente offline en Android vía JNI (`libtypinglm.so` sobre llama.cpp).
- Integración con función de deshacer de un toque en la app Tdy.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Predicción de siguiente palabra en teclados Android: el modelo consume los últimos 32 tokens de la cláusula y devuelve candidatos de continuación; su tamaño (40 MB en Q8_0) permite cargarlo en memoria de forma permanente sin impacto apreciable.
- Autocorrección retroactiva en escritura rápida: al detectar una palabra mal escrita varias posiciones atrás, el modelo evalúa la coherencia de la cláusula completa y propone la corrección, algo que los diccionarios clásicos no pueden hacer.
- Teclados para dispositivos de gama media o baja: con ~12 ms de prefetch para 32 tokens y ~370 tok/s de decodificación en un Exynos 2400e con 4 hilos, es viable en CPU sin GPU ni NPU.
- Aplicaciones de escritura asistida en entornos sin conectividad (aviones, zonas rurales, entornos sanitarios o militares con requisitos de privacidad), donde no se puede depender de servicios en la nube.
- Investigación sobre modelos ultrapequeños: sirve como referencia reproducible de un LM de 37M parámetros con conversión CoreML a GGUF y verificación de paridad numérica.
- Integración en teclados personalizados o forks de Tdy: el formato GGUF y la licencia permisiva con atribución permiten redistribuir el modelo dentro de apps Android propias.
- Evaluación de técnicas de cuantización en modelos por debajo de 50M: comparar Q8_0 frente a F16 en términos de latencia y calidad en tareas de puntuación de cláusulas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento reportados son:

| Métrica | Valor | Entorno |
|---|---|---|
| Prefetch de 32 tokens | ~12 ms | Samsung S24 FE (Exynos 2400e), CPU, 4 hilos, Q8_0 |
| Decodificación | ~370 tok/s | llama-bench en el mismo dispositivo |
| Paridad con referencia fp32 | top-10 10/10, diff máx. 0,00418 | "The capital of France is" → " Paris" |

## Requisitos de hardware

- VRAM/RAM estimada: ~40 MB para Q8_0 y ~73 MB para F16, incluyendo tokenizador embebido.
- GPU recomendadas: no requiere GPU; está pensado para CPU de móvil.
- Cabe en cualquier dispositivo Android moderno, incluidos móviles de gama media; validado en Samsung S24 FE (Exynos 2400e).
- Opciones de despliegue: llama.cpp (vía JNI en Tdy Android), `llama-bench` para medición, y cualquier runtime compatible con GGUF.
- Latencia y throughput: ~12 ms de prefetch para 32 tokens y ~370 tok/s de decodificación en CPU con 4 hilos según la model card.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de una comparativa publicada frente a otros modelos de teclado on-device (por ejemplo, modelos de predicción en CoreML de iOS o soluciones basadas en n-gramas). La información disponible no permite establecer una comparación cuantitativa fiable.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| HexTypingLM-38M-v1-GGUF | 37,4M | 32 tokens | ODC-By 1.0 + Apache-2.0 | Hugging Face (GGUF) |
| HexTypingLM-38M-v1 (upstream CoreML) | 37,4M | 32 tokens | ODC-By 1.0 + Apache-2.0 | Repositorio `anomalyco/hex` |
| Alternativas de teclado on-device | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Ventana de contexto de solo 32 tokens: no apta para chat, generación larga ni razonamiento multi-paso.
- No es un LLM de propósito general; la model card indica explícitamente que su uso previsto es la inferencia en teclado.
- La calidad fuera de los 21 idiomas listados no está garantizada; el entrenamiento está dominado por esos idiomas.
- Riesgo de alucinación en predicciones de palabras raras o nombres propios, aunque el impacto se limita a sugerencias de teclado.
- Licencia con atribución obligatoria (ODC-By 1.0 y Apache-2.0): cualquier redistribución debe conservar la atribución y el aviso de firewall de datos del proyecto upstream.
- Es una conversión no oficial: no es un repositorio oficial de Hugging Face del proyecto Hex, sino una conversión independiente de Trisert.
- El paquete CoreML upstream no se usa en Android; si se necesita esa ruta, hay que acudir al repositorio original.
- No se han publicado evaluaciones de sesgo; al ser un modelo de teclado, el sesgo se manifiesta en sugerencias de vocabulario y correcciones, no en discurso generado.

## Enlaces

- Hugging Face: https://huggingface.co/Trisert/HexTypingLM-38M-v1-GGUF
- Licencias y atribución: https://huggingface.co/Trisert/HexTypingLM-38M-v1-GGUF/blob/main/LICENSES.md
- Proyecto upstream Hex: `anomalyco/hex` (repositorio citado en la model card; no se proporciona URL directa en la información disponible)
- Descarga directa Q8_0: https://huggingface.co/Trisert/HexTypingLM-38M-v1-GGUF/resolve/main/HexTypingLM-38M-v1-q8_0.gguf

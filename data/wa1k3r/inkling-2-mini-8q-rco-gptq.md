# Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ

## Resumen

Inkling-2-Mini 8Q RCO-GPTQ es una cuantización de 8 bits del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Wa1k3r. El objetivo declarado del autor es hacer viable la inferencia del modelo original en una única GPU de consumo de 24 GB manteniendo una ventana de contexto de 524.288 tokens. El modelo base es un mixture-of-experts con arquitectura de transformer con bucles (looped transformer): 24 capas, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, con 128 expertos por capa y 8 activos por token.

La relevancia de esta ficha radica en que el archivo no es una conversión estándar a GGUF. El autor conserva los expertos en el formato de coma flotante de 4 bits original del proveedor (NVFP4) copiados bit a bit, cuantiza las 176 matrices de atención a 8 bits con GPTQ y calibración, y empaqueta la cabeza de borrador (draft head) del propio modelo dentro del archivo para decodificación especulativa. El resultado es un archivo de 18,3 GB que, según las mediciones del autor, cabe entero en una Radeon RX 7900 XTX junto con las cachés de 524.288 posiciones.

El modelo solo está pensado para ejecutarse en LexiEngine, un motor de inferencia en Rust con backend Vulkan desarrollado por el mismo autor. No es un archivo compatible con llama.cpp estándar. La licencia del modelo base es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts con transformer con bucles (looped transformer); 24 capas, 12 centrales ejecutadas 3 veces (48 aplicaciones por token) |
| Parametros totales | 26.388.288.144 (26,4 mil millones) |
| Parametros activos | 128 expertos por capa, 8 activos por token (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 524.288 tokens (20 capas con ventana de 1.024 tokens; 4 capas con contexto completo) |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits, copiados del checkpoint original); matrices de atención en Q8_0 con GPTQ calibrado; resto en Q8_0 u 8 bits |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (18.263.767.520 bytes; SHA-256 e2033b2d8b54335f22c1cbe3bbb4cfa5da642c70750443958ef4d65e064b37fa) |
| Cabeza de borrador | Incluida en el archivo (54 tensores, 0,64 GB) |
| Motor de inferencia | LexiEngine (Vulkan), no compatible con llama.cpp estándar |
| Tamaño del repo | 22,9 GB |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts con arquitectura de transformer con bucles. Dispone de 24 capas, de las cuales las 12 intermedias se ejecutan tres veces reutilizando los mismos pesos, de modo que cada token atraviesa 48 aplicaciones de capa y el runtime debe mantener 48 cachés. Cada capa contiene 128 expertos y activa 8 por token. Veinte capas operan con una ventana de atención local de 1.024 tokens, mientras que cuatro capas atienden al contexto completo, lo que permite la ventana efectiva de 524.288 tokens.

El proceso de cuantización documentado por el autor se realizó con la herramienta Quant Forge de LexiPanel sobre los pesos en precisión completa: calibración con 16 ventanas de 512 tokens registrando las entradas de cada matriz de atención, ajuste GPTQ de las 176 matrices de atención, búsqueda RCO del mejor mix de formatos bajo un presupuesto de tamaño ("caber con 524k de contexto en 24 GB") y construcción final del archivo. Los expertos no se recuantizan: se copian bit a bit desde el checkpoint del proveedor. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si hubo fases de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de múltiples pasos y contexto largo: recuperación de información en ventanas de hasta 524.288 tokens (10 de 10 aciertos en la prueba de recuperación del autor).
- Decodificación especulativa mediante la cabeza de borrador incluida en el archivo, con ganancias medidas de hasta 1,9 veces en generación a 16k de contexto.
- Procesamiento de prompts extensos con velocidades de prefill de 2.417 tok/s a 4k y 787,6 tok/s a 523k en la RX 7900 XTX.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-step: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Análisis de documentos extensos: el modelo puede procesar libros completos, expedientes o bases de código de hasta 524.288 tokens en una sola pasada, con recuperación fiable de hechos distribuidos a lo largo del contexto (10 de 10 en la prueba del autor), lo que lo hace adecuado para resumen y extracción sobre corpus de gran tamaño en una GPU de consumo.
- Asistencia conversacional de contexto largo: conversaciones multi-turno con historial muy extenso sin truncado, gracias a la ventana de medio millón de tokens y a las 48 cachés que mantiene el runtime.
- Inferencia local en hardware de consumo: despliegue en una Radeon RX 7900 XTX de 24 GB con todo el modelo y las cachés en VRAM, útil para desarrolladores que quieren un modelo de 26,4 mil millones de parámetros sin depender de la nube.
- Generación interactiva con decodificación especulativa: la cabeza de borrador empaquetada acelera la generación hasta 105,7 tok/s a 16k de contexto, adecuada para aplicaciones de chat o autocompletado con baja latencia percibida.
- Procesamiento por lotes de prompts largos: la velocidad de prefill (2.300-2.400 tok/s a 4k-16k) permite digerir grandes volúmenes de texto de entrada en pipelines de análisis documental.
- Investigación sobre cuantización y arquitecturas MoE con bucles: el archivo sirve como referencia reproducible para estudiar el impacto de NVFP4 en expertos, GPTQ en atención y cachés de 4 bits sobre la fidelidad del modelo (KL 0,00549 con cachés de 4 bits frente a referencia).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica mediciones de rendimiento y fidelidad de la cuantización:

| Metrica | Valor |
|---|---|
| Divergencia KL (cachés sin redondear) | 0,00141; mismo token top 99,02% |
| Divergencia KL (cachés de 4 bits) | 0,00549; mismo token top 97,56% |
| Test de aceptación de Quant Forge (ventana reservada) | KL 0,00214 (límite 0,02); mismo token top 99,02% (mínimo 95%) |
| Recuperación a 523.264 tokens | 10 de 10 |
| Prefill a 4.096 tokens | 2.417 tok/s |
| Prefill a 16.384 tokens | 2.300 tok/s |
| Prefill a 523.264 tokens | 787,6 tok/s (11 min 4 s) |
| Generación a 4.096 tokens (plana) | 66,3 tok/s |
| Generación a 16.384 tokens (plana / con draft head) | 64,9 / 105,7 tok/s (5,7 tokens por paso) |
| Generación a 523.264 tokens (plana / con draft head) | 40,1 / 39,6 tok/s |

Medido en una Radeon RX 7900 XTX (24 GB), Intel i7-9700, Linux, Vulkan, decodificación greedy, 22 de noviembre de 2026, imagen de pruebas 3a376f8.

## Requisitos de hardware

- VRAM estimada para inferencia: 17,62 GB de pesos + 5,02 GB de cachés a 524.288 posiciones + 0,58 GB de scratch = aproximadamente 23,2 GB en total con cachés de 4 bits.
- GPU recomendada según el autor: Radeon RX 7900 XTX (24 GB) con backend Vulkan.
- Cabe en GPU de consumo de 24 GB (RX 7900 XTX); no se documenta compatibilidad con GPUs NVIDIA ni con CUDA.
- Motor de despliegue: exclusivamente LexiEngine (Rust, Vulkan). No es compatible con llama.cpp estándar, vLLM, TGI ni Ollama.
- Throughput medido: 2.417 tok/s de prefill a 4k, 66,3 tok/s de generación a 4k y 40,1 tok/s a 523k en la RX 7900 XTX.
- Nota de compatibilidad: la imagen de pruebas b753bf3 carga el archivo pero no lee la cabeza de borrador; se requiere la imagen 3a376f8 o posterior para las velocidades con decodificación especulativa.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de rendimiento de modelos comparables de la misma categoría (MoE con contexto largo de 26,4 mil millones de parámetros) que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- El archivo no es compatible con llama.cpp estándar ni con motores de inferencia convencionales: requiere LexiEngine, un motor propietario del mismo autor, lo que limita la portabilidad y crea dependencia de un único proyecto.
- El hardware validado es exclusivamente AMD Radeon RX 7900 XTX con Vulkan; no hay datos de funcionamiento en GPUs NVIDIA, Apple Silicon ni otros backends.
- La cuantización introduce divergencia respecto al modelo de referencia: KL de 0,00549 con cachés de 4 bits, y el propio autor señala que la caché de 4 bits (no el archivo de pesos) es la mayor fuente de error en ese régimen.
- Con cachés de 4 bits, el archivo ajustado con GPTQ y el redondeo simple quedan dentro del ruido (KL 0,00549 frente a 0,00499), por lo que la ventaja del ajuste GPTQ es marginal en el escenario de 524k de contexto.
- La cabeza de borrador pierde eficacia en contextos muy profundos (39,6 tok/s frente a 40,1 tok/s planos a 523k), por lo que la aceleración especulativa solo es relevante a profundidades cortas y medias.
- Riesgo de alucinación: no cuantificado en la información disponible; aplicable el riesgo general de los modelos generativos.
- Sesgos conocidos: no documentados en la información proporcionada.
- Licencia Apache-2.0 en el modelo base, lo que permite uso comercial, pero la viabilidad práctica en producción depende de un motor de inferencia con soporte limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LexiSuite: https://huggingface.co/Wa1k3r/LexiSuite

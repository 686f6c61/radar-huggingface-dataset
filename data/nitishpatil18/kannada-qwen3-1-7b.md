# nitishpatil18/kannada-qwen3-1.7b

## Resumen

kannada-qwen3-1.7b es una adaptación del modelo Qwen3-1.7B de Alibaba, publicada por el usuario nitishpatil18, orientada a reducir el coste computacional de procesar texto en kannada. La intervención consiste en ampliar el vocabulario del tokenizador con 16.000 tokens nuevos específicos de kannada y entrenar únicamente las 16.000 filas correspondientes de la matriz de embeddings, manteniendo congelado el resto de pesos del modelo original. Con ello se consigue que el mismo texto en kannada requiera 5,59 veces menos tokens (en Wikipedia) y 5,56 veces menos (en texto web) que con el tokenizador original.

El modelo conserva la arquitectura y los 1.752.818.688 parámetros de Qwen3-1.7B, con licencia Apache 2.0 y soporte para kannada (kn) e inglés (en). El autor lo describe explícitamente como un artefacto de investigación y no como un asistente finalizado en kannada: la calidad de generación en kannada no se evaluó, y el trabajo se centra en métricas de eficiencia de tokenización, bits por byte y una evaluación de clasificación (IndicXNLI) mediante ajuste LoRA.

Su relevancia actual radica en que demuestra una técnica de adaptación de bajo coste (solo se entrenan filas de embeddings, con el cuerpo congelado) que reduce drásticamente el tiempo de decodificación y el tamaño del KV cache para lenguas con escritura no latina, un cuello de botella habitual en modelos pequeños multilingües.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), con embeddings y cabeza de salida atados (tied) |
| Parametros totales | 1.752.818.688 (1,7B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada (el repo contiene safetensors; el autor reporta mediciones en fp16) |
| Idiomas soportados | Kannada (kn) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); tamaño del repo 7,0 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso. La modificación afecta exclusivamente al tokenizador y a la matriz de embeddings: se añaden 16.000 tokens de kannada al vocabulario (tokenizer.json con sha256_16 `64ae2e7f0748c442`), lo que eleva el vocabulario real a 167.669 filas. La matriz de embeddings tiene 167.680 filas, de las cuales las 11 últimas son de relleno y se suprimen en `generation_config.json`. Como la cabeza de salida está atada a los embeddings, las nuevas filas sirven tanto de entrada como de salida.

El entrenamiento se realizó en dos etapas con el cuerpo del modelo congelado. La etapa 1 consistió en 1.190 pasos con learning rate 3e-3 sobre aproximadamente 39 millones de tokens (38.080 secuencias de 1.024 tokens, con un 10 % de Wikipedia en inglés). La etapa 2, de 300 pasos con learning rate 3e-4 y lotes de 16 secuencias en kannada más 16 en inglés, introdujo dos penalizaciones: una sobre la masa de probabilidad asignada a los nuevos tokens de kannada en posiciones de inglés, y otra sobre la masa asignada a tokens de otras escrituras índicas en posiciones de kannada. Los datos de entrenamiento fueron Wikipedia en kannada y texto web en kannada (25.561 y 5.378 documentos de entrenamiento, 35,1 millones de tokens con el tokenizador extendido) y Wikipedia en inglés (2.600 documentos, 12,1 millones de tokens). No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en inglés y en kannada, con el cuerpo de Qwen3-1.7B congelado y embeddings adaptados.
- Tokenización eficiente de kannada: 5,59 veces menos tokens en Wikipedia y 5,56 veces menos en texto web respecto al tokenizador original.
- Clasificación de texto en kannada mediante ajuste LoRA (evaluado en IndicXNLI).
- Capacidades heredadas del modelo base Qwen3-1.7B (no documentadas específicamente en la ficha del autor).
- No se documenta soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre adaptación de tokenizadores para lenguas de baja representación: el modelo sirve como referencia reproducible para medir el efecto de añadir tokens y entrenar solo filas de embeddings con el cuerpo congelado.
- Evaluación de eficiencia de inferencia en escrituras no latinas: útil para cuantificar reducción de tokens, tiempo hasta el primer token y tamaño de KV cache en entornos con GPU limitada (el autor midió en una Kaggle T4).
- Clasificación de textos en kannada: con un ajuste LoRA ligero, el modelo alcanza un 75,83 % de precisión en IndicXNLI (kannada) frente al 72,24 % del modelo original, con 5,31 veces menos tokens por ejemplo.
- Procesamiento de corpus en kannada a gran escala: la reducción de tokens y de KV cache (5,85 veces menor por 1.000 palabras) abarata el preprocesado y el análisis de documentos largos.
- Sistemas bilingües inglés-kannada: el modelo mantiene el rendimiento en inglés (ratio de bits por byte de 1,0001 respecto al original) y reduce la deriva a otras escrituras índicas (1 de 200 continuaciones en la última versión).
- Prototipado de asistentes conversacionales en kannada: aunque la calidad de generación no está evaluada, el modelo puede usarse como base para experimentos de ajuste fino posteriores.

## Benchmarks y rendimiento

Resultados reportados por el autor (todos los umbrales se fijaron en SPEC.md antes de los entrenamientos):

| Comprobación | Resultado |
|---|---|
| Tokens de kannada por texto (wiki / web) respecto al original | 5,59x / 5,56x menos |
| Ratio de bits por byte (adaptado / original, menor es mejor), Wikipedia en kannada | 0,7341 (límite 1,05) |
| Mismo ratio, texto web en kannada | 0,8150 (límite 1,05) |
| Mismo ratio, inglés | 1,0001 (límite 1,02) |
| IndicXNLI (kannada) con ajuste LoRA, precisión de test | 75,83 % frente a 72,24 % del original (n=5010, una semilla), 5,31x menos tokens por ejemplo |
| Texto en inglés con caracteres de kannada en salida muestreada | 0 de 200 prompts (cota superior del 95 %: 1,9 %) |
| Prompt en kannada continuado en otra escritura índica | 1 de 200 prompts nuevos (0,1 % a 2,8 %) y 4 de 100 prompts anteriores (1,6 % a 9,8 %) |

Coste de inferencia medido en una Kaggle T4 (fp16, filas de la etapa 1; la arquitectura y las formas son idénticas, por lo que los costes no dependen de los valores de las filas):

| Métrica | Mejora |
|---|---|
| Tiempo de decodificación por 1.000 palabras en kannada | 5,30x menor (530,8 s a 100,2 s) |
| Tiempo hasta el primer token para un prompt de 200 palabras | 9,78x menor (1,322 s a 0,135 s) |
| KV cache por 1.000 palabras | 5,85x menor (1.328,6 MB a 227,1 MB) |
| Tiempo por token generado | prácticamente igual (50,1 ms y 49,8 ms) |
| Tamaño de pesos | 1,9 % mayor (3,44 GB a 3,51 GB) |

## Requisitos de hardware

- VRAM estimada: el autor reporta 3,51 GB de pesos en fp16 (3,44 GB para el original), más el KV cache, que se reduce 5,85 veces por 1.000 palabras en kannada (227,1 MB frente a 1.328,6 MB).
- GPU probada: Kaggle T4 (16 GB) en fp16.
- Cabe en GPU de consumo: sí, con pesos de ~3,5 GB en fp16 y KV cache reducido, es viable en tarjetas de 8-12 GB como RTX 3060/4070; no se han publicado mediciones específicas en esas GPUs.
- Opciones de despliegue: transformers (librería indicada en la ficha), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (tag `endpoints_compatible`). No se documenta compatibilidad con llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput: tiempo por token generado de 50,1 ms en T4 (fp16); tiempo hasta el primer token de 0,135 s para un prompt de 200 palabras en kannada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Idioma principal | Adaptación |
|---|---|---|---|---|---|
| kannada-qwen3-1.7b | 1,7B | No disponible | Apache 2.0 | Kannada + inglés | 16.000 tokens nuevos, solo embeddings entrenados |
| Qwen/Qwen3-1.7B (original) | 1,7B | No disponible | Apache 2.0 | Multilingüe | Tokenizador original; 5,59x más tokens en kannada |
| Otras adaptaciones de tokenizador para lenguas índicas | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El autor la declara expresamente como artefacto de investigación, no como asistente finalizado en kannada; la calidad de generación en kannada no se evaluó.
- Deriva de escritura: aunque reducida, persiste en 1 de 200 prompts nuevos (0,1 % a 2,8 %) y 4 de 100 prompts anteriores (1,6 % a 9,8 %), donde la continuación de un prompt en kannada puede cambiar a otra escritura índica (por ejemplo, devanagari). La causa de la deriva no se investigó.
- Riesgo de mezcla de idiomas en inglés: la etapa 1 provocaba inserción de kannada en continuaciones en inglés (30 de 200 prompts); la etapa 2 lo reduce a 0 de 200 en un conjunto nuevo, pero el problema no está garantizado como eliminado en todos los contextos.
- Las métricas de bits por byte miden probabilidad y no texto muestreado, por lo que no detectan el code-switching en inglés.
- Los datos de coste de inferencia en T4 se recalcularon a partir del fichero de detalle por prompt porque la salida de pantalla se perdió, y ese conjunto exacto de pesos no se volvió a medir.
- El tamaño del vocabulario real (167.669) no coincide con las filas de la matriz de embeddings (167.680); las 11 filas finales son de relleno y se suprimen mediante `generation_config.json`.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; el modelo base Qwen3-1.7B también es Apache 2.0.
- Solo se declaran soportados kannada e inglés; no hay información sobre otros idiomas ni sobre longitudes de contexto superiores a las probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nitishpatil18/kannada-qwen3-1.7b
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de código y resultados: https://github.com/nitishpatil18/kannada-lm
- Demo (contador de tokens): https://huggingface.co/spaces/nitishpatil18/kannada-lm-demo

# yourdick/Ergo-1.1T-A55B-TFQ-3.50

## Resumen

Ergo-1.1T-A55B-TFQ-3.50 es una cuantización de 3,50 bits por peso (bpw) del modelo Amazon-FMR/Ergo-bf16, un transformer de mezcla de expertos (MoE) con 1,1 billones de parámetros totales y 55 mil millones activos por token, desarrollado originalmente por Amazon FMR. Esta versión concreta, publicada por el usuario yourdick, aplica el formato propietario TFQ6 (TFP6 v6 con FLAG_A8_HADAMARD) sobre los pesos MoE y conserva los pesos no-MoE en BF16/F32 originales, reduciendo el checkpoint de 2.063,60 GiB en BF16 a 489,40 GiB.

El modelo resuelve el problema de desplegar un modelo de billones de parámetros en hardware de gama profesional: reduce el peso por GPU en TP8 de aproximadamente 88,4 GiB (MXFP4 oficial con vLLM) a unos 61,3-62,5 GiB, lo que permite ejecutarlo en 8 GPU de 96 GB como las RTX PRO 6000 Blackwell. Mantiene una ventana de contexto nativa de 1M tokens y está orientado a tareas de código y flujos agénticos.

La relevancia actual radica en su método de cuantización: una asignación global Cross-Layer MCKP que reparte el presupuesto de bits entre capas y proyecciones (down_proj a 3,8609 bpw, up_proj a 3,1391 bpw) para minimizar la distorsión, con verificación de logits en FP64 sobre el vocabulario completo de 262.144 tokens. El checkpoint no es compatible con vLLM, SGLang ni llama.cpp sin aplicar un parche al runtime TensorFold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) |
| Parametros totales | 1,1 billones (1.1T) |
| Parametros activos | 55 mil millones (55B) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantizacion | TFQ6 3,50 bpw (TFP6 v6, FLAG_A8_HADAMARD); pesos no-MoE en BF16/F32 |
| Idiomas soportados | en, ko, multilingue |
| Licencia | amazon-ergo-open-weights-license |
| Formato de pesos | safetensors (no-MoE) + .tffp6 (MoE, 63 shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 1,1T de parámetros totales y 55B activos, distribuidos en 63 capas MoE enrutadas. Los pesos no-MoE (1.023 tensores, 47,502 GiB) se mantienen en su precisión original: proyecciones en BF16 y embeddings/norms en F32. Los pesos MoE enrutados (32.256 tensores, capas L01 a L63) se cuantizan a TFQ6 con 441,866 GiB en 63 shards .tffp6 con verificación de integridad XXH64 embebida.

La receta de cuantización emplea una asignación global Cross-Layer MCKP que logra un promedio de 3,5000 bpw, con una reducción del 87,45% en distorsión proxy frente a una asignación uniforme. Las capas L01 a L04 se cuantizaron con `--quality exact --polish --polish-su` y las L05 a L63 con `--quality fast --polish --no-polish-su`, usando matemática cuBLAS IEEE FP32 pedante (CUBLAS_PEDANTIC_MATH). No se aplicó fine-tuning ni ablación de rechazos: la alineación de seguridad original se preserva por completo. El modelo soporta decodificación especulativa mediante el drafter oficial Amazon-FMR/Ergo-dspark. No se dispone de información sobre el número de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con contexto de hasta 1M tokens.
- Generación y razonamiento sobre código, con rendimiento destacado en tareas de código de larga longitud (long_code_qa).
- Razonamiento matemático y resolución de problemas.
- Capacidades multilingües, con soporte específico para inglés y coreano.
- Decodificación especulativa mediante el drafter Amazon-FMR/Ergo-dspark para acelerar la inferencia.
- Modo de razonamiento extendido con presupuesto de tokens configurable (hasta 131.072 tokens de salida en el launcher incluido).
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: orientado a flujos agénticos según los tags del modelo, aunque sin detalles técnicos en la model card.

## Casos de uso

- Asistencia de código en producción: el modelo mantiene una alta fidelidad en código (KL de 0,017953 y Top-1 del 96,835% frente al BF16) y obtiene 10/10 en long_code_qa de 124K tokens, lo que lo hace adecuado para revisión y generación de código sobre repositorios extensos.
- Razonamiento sobre bases de código completas: con 1M de contexto nativo puede ingerir repositorios enteros o documentación técnica extensa en una sola pasada sin truncar.
- Evaluación de problemas de programación competitiva: alcanza 52/80 (65%) en LiveCodeBench v6 Hard con presupuesto de 32K y 41/47 (87,2%) en el subconjunto que termina de forma natural, útil para entornos de evaluación automatizada.
- Despliegue en clústeres de GPU profesionales: al reducir el peso por GPU a unos 61,3 GiB en TP8, permite servir el modelo en 8 RTX PRO 6000 Blackwell de 96 GB en lugar de requerir hardware de mayor gama.
- Atención al cliente multilingüe: soporta inglés y coreano con ventanas de contexto largas para gestionar conversaciones multi-turno con historial extenso.
- Investigación sobre cuantización extrema: sirve como referencia para estudiar el impacto de esquemas de asignación de bits no uniformes (MCKP) en modelos MoE de gran escala.
- Pipelines agénticos de larga duración: el contexto de 1M tokens y el modo de razonamiento extendido permiten cadenas de pasos con estado acumulado sin pérdida de información.

## Benchmarks y rendimiento

Verificación de logits en FP64 sobre vocabulario completo (262.144 tokens), 32.768 tokens de held-out, frente a Amazon-FMR/Ergo-bf16:

| Dominio | Divergencia KL | Acuerdo Top-1 | Perplejidad (BF16 → TFQ 3.50) | Δ PPL |
|---|---:|---:|---:|---:|
| Global | 0,037736 | 94,135% | 5,7560 → 5,7831 | +0,470% |
| Coreano | 0,014418 | 91,789% | 6,8072 → 6,8167 | +0,138% |
| Código | 0,017953 | 96,835% | 2,5722 → 2,5875 | +0,595% |
| Matemáticas | 0,051103 | 94,868% | 5,3917 → 5,4314 | +0,736% |
| Inglés | 0,067469 | 93,047% | 11,6275 → 11,6755 | +0,412% |

Evaluación downstream:

| Prueba | TFQ 3.50 | Referencia MXFP4 oficial |
|---|---:|---:|
| long_code_qa 124K | 10/10 (100%) | 10/10 (100%) |
| LiveCodeBench v6 Hard 80 (32K) | 52/80 (65,00%) | 41/80 (51,25%) en vLLM sin SoftLand |
| LiveCodeBench v6 Hard, subconjunto natural (n=47) | 41/47 (87,2%) | 41/47 (87,2%) |

Rendimiento en 8× RTX PRO 6000 Blackwell 96 GB (TP8, 280 W por GPU, decodificación especulativa activa):

| Métrica | TFQ 3.50 v10b | MXFP4 oficial (vLLM, 300 W) |
|---|---:|---:|
| Tamano en disco | 489,40 GiB | 583,10 GiB |
| Memoria de pesos / GPU | 61,33 GiB (~65,1 GiB VRAM) | ~88,4-90,5 GiB VRAM |
| Carga en frío (0% cold load) | 65,7 s (v9) | no disponible |

## Requisitos de hardware

- VRAM estimada: aproximadamente 61,3 GiB de pesos por GPU en TP8 (unos 65,1 GiB reportados por nvidia-smi con overhead de runtime); requiere 8 GPU para el despliegue probado.
- GPU recomendadas: 8× NVIDIA RTX PRO 6000 Blackwell 96 GB (sm_120, configuración probada); no se ha validado en A100 ni H100 según la información disponible.
- No cabe en GPU de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de 80 GB.
- Opciones de despliegue: exclusivamente mediante el runtime TensorFold (repositorio ashhart/TensorFold, commit 85e9f15c) con el parche runtime/tensorfold-ergo-cuda-v10b.patch (Apache-2.0). No es compatible con vLLM, SGLang ni llama.cpp sin parchear.
- Decodificación especulativa: usar el drafter Amazon-FMR/Ergo-dspark.
- Configuración de referencia: CONTEXT=262144, MAX_TOKENS=131072, KV global en FP8 E4M3 y KV local BF16 con ventana deslizante de 512.
- Throughput y latencia: no se han publicado métricas de tokens por segundo en la información disponible; sí se documenta el tiempo de carga en frío (65,7 s en v9, con mejora en v10b).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Compatibilidad runtime |
|---|---|---|---|---|---|
| Ergo-1.1T-A55B-TFQ-3.50 (este) | 1,1T total / 55B activos | 1M | TFQ6 3,50 bpw | amazon-ergo-open-weights-license | Solo TensorFold parcheado |
| Amazon-FMR/Ergo (MXFP4 oficial) | 1,1T total / 55B activos | 1M | MXFP4 | amazon-ergo-open-weights-license | vLLM |
| Amazon-FMR/Ergo-bf16 | 1,1T total / 55B activos | 1M | BF16 (2.063,60 GiB) | amazon-ergo-open-weights-license | vLLM y otros |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Compatibilidad restringida: el checkpoint no funciona directamente en vLLM, SGLang, llama.cpp ni TensorFold sin parchear; requiere aplicar el parche incluido y compilar el runtime, lo que añade complejidad operativa y riesgo de mantenimiento.
- Hardware específico: solo se ha probado en GPU Blackwell sm_120; el soporte en arquitecturas anteriores no está confirmado.
- Licencia: amazon-ergo-open-weights-license, con posibles restricciones para uso comercial que deben revisarse en el archivo LICENSE.md antes de desplegar en producción.
- Alucinación: no se documentan tasas de alucinación; como todo modelo generativo de gran escala, presenta riesgo inherente, especialmente en dominios fuera de código y matemáticas (la divergencia KL en inglés es la más alta, 0,067469).
- Idiomas: el soporte declarado se limita a inglés, coreano y multilingüe genérico; el rendimiento en castellano no está verificado y la fidelidad de cuantización en inglés es la más baja de los dominios evaluados.
- Presupuesto de razonamiento: con topes de 32K tokens se pierden problemas que requieren cadenas más largas (la brecha frente a ejecuciones de 128K es de 66/80 a 52/80 en LiveCodeBench); es necesario configurar MAX_TOKENS alto para reproducir el rendimiento completo.
- Alineación de seguridad: se preserva la del modelo original, pero al ser una cuantización de terceros no hay garantía formal de que el comportamiento de rechazo sea idéntico en todos los casos.
- Autor y procedencia: el checkpoint lo publica un usuario independiente (yourdick), no Amazon; la reproducibilidad depende de la integridad de los shards .tffp6 (verificables por XXH64).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yourdick/Ergo-1.1T-A55B-TFQ-3.50
- Modelo base (BF16): https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo base (oficial): https://huggingface.co/Amazon-FMR/Ergo
- Drafter de decodificación especulativa: https://huggingface.co/Amazon-FMR/Ergo-dspark
- Runtime TensorFold: https://github.com/ashhart/TensorFold (commit 85e9f15c)

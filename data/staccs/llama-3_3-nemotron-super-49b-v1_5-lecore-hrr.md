# staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-hrr

## Resumen

Llama-3_3-Nemotron-Super-49B-v1_5-lecore-hrr es un experimento de investigación publicado por el usuario staccs sobre el modelo base nvidia/Llama-3_3-Nemotron-Super-49B-v1_5. No se trata de un modelo completo ni de un fine-tune convencional: el repositorio contiene únicamente las puertas (gates) entrenadas por destilación para sustituir la atención completa del modelo base por un mecanismo híbrido de ventana deslizante más estado recurrente HRR (holographic reduced representation). El objetivo declarado es conseguir memoria de decodificación O(1) respecto a la longitud de contexto, sustituyendo la caché KV creciente por un estado de atención de tamaño fijo.

El autor es explícito sobre el estado del trabajo: "work in progress, not a working model yet". La recuperación de passkeys (passkey recall) falla, por lo que el modelo no es utilizable en producción. Lo que sí está verificado es la afirmación de memoria constante: un estado de atención fijo de 3,3 MB independientemente del contexto, y que la sustitución es una destilación pura de la propia atención del modelo base sin modificar ningún peso original (0 bits base modificados).

La relevancia es metodológica más que práctica: publica los tensores de puertas entrenados, el código del módulo de atención, el kernel Triton de escaneo y los registros de entrenamiento para que el experimento sea reproducible. Además, el autor documenta evidencia en contra en un modelo pequeño emparejado (lecore-303m-rerun), donde gated-HRR resulta un 41,5% peor en pérdida de validación que softmax, lo que cuantifica el precio en calidad de la memoria constante barata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base (Llama 3.3 Nemotron Super 49B) con atención sustituida por ventana deslizante softmax (W=256) + estado recurrente HRR con puertas |
| Parametros totales | 49B (heredados del modelo base; este repo solo aporta gates de 3,3 MB) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (el mecanismo HRR está diseñado para memoria O(1) en longitud de contexto, ventana local de 256 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | other (sujeta a la licencia del modelo base nvidia/Llama-3_3-Nemotron-Super-49B-v1_5) |
| Formato de pesos | hrr_gates.pt (PyTorch); pesos base en safetensors según el modelo base |

## Arquitectura y entrenamiento

El módulo HRRSWAAttention(old, cfg, window=256) reemplaza la atención completa de cada capa por una combinación de dos mecanismos: una ventana deslizante softmax de 256 tokens y un estado recurrente basado en representaciones holográficas reducidas (HRR) con puertas entrenables (theta, beta, hnorm, mix). El resultado buscado es que la memoria de decodificación sea O(1) en la longitud de contexto, en lugar de una caché KV que crece linealmente. El repositorio incluye un kernel de escaneo en Triton (gated_scan_triton.py) que, según el autor, es 10 veces más rápido que el bucle en Python y reduce el uso de memoria de 75 a 42 GB.

El entrenamiento es una destilación por conocimiento (KD) en la que se carga una copia del modelo base, se congela como profesor su atención original y se entrenan exclusivamente los nuevos parámetros HRR del alumno. Los registros de train_log.json reportan 620 pasos, 1,27 millones de tokens vistos, 536 tok/s de throughput y 39,5 minutos de reloj. La pérdida KD tiene mediana de 0,1553 en los últimos 10 pasos registrados y un mínimo de 0,0702, con ruido notable entre pasos (picos en lotes difíciles). No se modificó ningún peso del modelo base.

## Capacidades

- El modelo no es funcional en su estado actual: la recuperación de passkeys falla, por lo que no se puede afirmar ninguna capacidad de razonamiento o recall de contexto largo.
- El mecanismo de atención híbrido está implementado y el modelo sustituido ejecuta, pero con degradación de calidad no cuantificada en este checkpoint.
- Soporte de tool calling / function calling: no disponible en este repositorio (dependería del modelo base, pero el checkpoint no es usable).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés declarado (en).
- Capacidad especial: memoria de atención constante de 3,3 MB independiente de la longitud de contexto, verificada en la prueba pequeña.

## Casos de uso

- Investigación sobre atención lineal y memoria constante: el repositorio sirve como artefacto reproducible para estudiar si un estado recurrente HRR puede sustituir la caché KV; se usaría cargando hrr_gates.pt en módulos HRRSWAAttention convertidos y comparando la pérdida KD frente al profesor.
- Reproducción de experimentos de destilación de atención: el código bigjob.py permite replicar el pipeline profesor-alumno con un solo paso de carga del modelo y entrenamiento exclusivo de los parámetros nuevos.
- Evaluación de kernels Triton para escaneo con puertas: gated_scan_triton.py puede reutilizarse como referencia de implementación de un scan gated eficiente en memoria (75 a 42 GB según el autor).
- Estudio del compromiso calidad-memoria: el modelo emparejado lecore-303m-rerun documenta la penalización del 41,5% en pérdida de validación, útil para decidir si merece la pena el mecanismo en otros tamaños.
- Base para futuros trabajos de atención híbrida: las puertas entrenadas y los registros de pérdida permiten partir de un estado conocido en lugar de entrenar desde cero.
- Docencia y divulgación sobre caché KV y estados recurrentes: el contraste entre atención softmax completa y HRR con ventana deslizante es un caso práctico para explicar costes de memoria en decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos numéricos son de entrenamiento y de la prueba emparejada:

| Metrica | Valor |
|---|---|
| Pasos de destilacion | 620 |
| Tokens vistos | 1,27 M |
| Throughput | 536 tok/s |
| Tiempo de reloj | 39,5 min |
| Perdida KD, mediana ultimos 10 pasos | 0,1553 |
| Perdida KD, minimo | 0,0702 |
| Perdida de validacion gated-HRR (lecore-303m-rerun, 303M / 1B tokens) | 4,5138 |
| Perdida de validacion softmax (misma prueba) | 3,1902 |
| Penalizacion relativa | 41,5% peor |
| Bits/byte gated-HRR vs softmax | 6,5120 vs 4,6025 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 49B requiere del orden de 98 GB en FP16, 49 GB en 8 bits y unos 25-30 GB en 4 bits; estas cifras son estimaciones por tamaño de parámetros, no publicadas en el repositorio.
- GPU recomendadas: A100 80 GB o H100 para FP16; múltiples RTX 4090 (24 GB) para cuantización 4 bits con sharding; no cabe en una sola GPU de consumo en FP16.
- Cabe en consumer GPU: solo en cuantización agresiva (4 bits) y con reparto entre varias GPU.
- Opciones de despliegue: vLLM (el autor cita `vllm serve`), y el cliente qwencoin (`uvx qwencoin run`) que autoajusta RAM/VRAM y expone una API compatible con OpenAI `/v1`.
- Latencia y throughput: no disponibles para el modelo sustituido; el entrenamiento reportó 536 tok/s en el pipeline de destilación, no en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Memoria de atencion | Licencia | Estado |
|---|---|---|---|---|---|
| Este repositorio (lecore-hrr sobre Nemotron Super 49B) | 49B base + 3,3 MB gates | no disponible | O(1), 3,3 MB | other | Experimental, no funcional |
| nvidia/Llama-3_3-Nemotron-Super-49B-v1_5 (base) | 49B | no disponible | Cache KV lineal | other | Modelo publicado y usable |
| staccs/lecore-303m-rerun (prueba emparejada) | 303M | no disponible | O(1) | no disponible | Evidencia de investigacion |
| staccs/lecore-hrr-gpt2 (prueba pequena) | GPT-2 | no disponible | O(1) | no disponible | Evidencia de investigacion |

## Limitaciones y advertencias

- El propio autor declara que no es un modelo funcional: la recuperación de passkeys falla y el checkpoint no debe usarse en producción.
- La evidencia emparejada muestra una penalización del 41,5% en pérdida de validación frente a softmax a 303M y 1B tokens, lo que sugiere un coste de calidad sustancial del mecanismo.
- La destilación se hizo con solo 1,27 millones de tokens, una cantidad muy reducida para un modelo de 49B; la pérdida KD tiene ruido y picos entre pasos.
- Solo se declara inglés; no hay evaluación multilingüe.
- La licencia es "other" y los pesos base pertenecen a NVIDIA: cualquier uso comercial queda sujeto a los términos de nvidia/Llama-3_3-Nemotron-Super-49B-v1_5.
- El repositorio incluye componentes promocionales del ecosistema Qwencoin/Leanify (hosting en aichat.fyi, cliente uvx, circuitos QWork/1) que no forman parte del modelo y no deben interpretarse como garantías técnicas.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K) para este checkpoint.
- Riesgo de alucinación y sesgos: no evaluados en este repositorio; serían los del modelo base, pero el checkpoint no es fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-hrr
- Modelo base: https://huggingface.co/nvidia/Llama-3_3-Nemotron-Super-49B-v1_5
- Evidencia emparejada a 303M: https://huggingface.co/staccs/lecore-303m-rerun
- Prueba pequeña y mediciones de huella: https://huggingface.co/staccs/lecore-hrr-gpt2
- Chat alojado: https://aichat.fyi/?model=staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-hrr
- Plugin Buzz: https://aichat.fyi/buzz?model=staccs/Llama-3_3-Nemotron-Super-49B-v1_5-lecore-hrr
- Coleccion Qwencoin Universal Models: https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53
- Coleccion Leanify: https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04
- Leanify-1-Kernel: https://huggingface.co/staccs/Leanify-1-Kernel
- Verificador de circuitos en navegador: https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector
- Codigo fuente: https://github.com/staccdotsol/qwencoin

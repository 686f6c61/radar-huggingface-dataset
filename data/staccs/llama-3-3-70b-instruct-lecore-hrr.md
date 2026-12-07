# staccs/Llama-3.3-70B-Instruct-lecore-hrr

## Resumen

Llama-3.3-70B-Instruct-lecore-hrr es un adaptador experimental publicado por el usuario staccs sobre el modelo meta-llama/Llama-3.3-70B-Instruct. No se trata de un modelo nuevo completo, sino de un conjunto de tensores de compuerta (theta, beta, hnorm, mix) entrenados por destilación para sustituir la atención completa del modelo base por un mecanismo híbrido de ventana deslizante y estado recurrente HRR (holographic reduced representation). El objetivo declarado es conseguir memoria de decodificación O(1) respecto a la longitud de contexto, eliminando la caché KV que crece con el contexto.

El autor lo etiqueta explícitamente como trabajo en curso y no funcional: la recuperación de passkey sigue fallando, por lo que el checkpoint no es utilizable como modelo de generación. Lo verificado es únicamente la constancia del estado de atención (3,3 MB fijos independientemente del contexto) y que la sustitución se realizó por destilación pura de la atención original, sin modificar ningún peso del modelo base (0 bits base modificados).

La relevancia es fundamentalmente de investigación: documenta el coste real en calidad de la memoria constante. En un experimento pareado a 303M de parámetros y 1B de tokens (staccs/lecore-303m-rerun), el operador gated-HRR obtuvo una pérdida de validación un 41,5 % peor que softmax. El repositorio ocupa 3,0 GB y contiene principalmente las compuertas entrenadas (5,4 MB), el código de entrenamiento y los logs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.3) con atención sustituida por ventana deslizante softmax (W=256) + estado recurrente HRR con compuertas |
| Parametros totales | 70B (modelo base); el adaptador entrena solo los parámetros HRR (theta, beta, hnorm, mix) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana fija de 256 tokens en la atención híbrida; contexto efectivo del modelo base no aplicable en este checkpoint |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | llama3.3 |
| Formato de pesos | hrr_gates.pt (PyTorch); pesos base en safetensors según el modelo original |

## Arquitectura y entrenamiento

La arquitectura parte del transformer de Llama-3.3-70B-Instruct. Cada capa de atención se reemplaza por HRRSWAAttention, que combina una ventana deslizante softmax de tamaño fijo W=256 con un estado recurrente basado en representaciones holográficas reducidas (HRR) gobernado por compuertas entrenables. El resultado es un estado de atención de tamaño constante (3,3 MB en la prueba pequeña) en lugar de una caché KV proporcional a la longitud del contexto. El módulo está en code/hrr_swa.py y el kernel de escaneo en Triton en code/gated_scan_triton.py, que según el autor es unas 10 veces más rápido que el bucle en Python y reduce el uso de memoria de 75 a 42 GB.

El entrenamiento es una destilación por knowledge distillation: se carga una copia del modelo, se congela la atención original como profesor y se entrenan únicamente los nuevos parámetros HRR (theta, beta, hnorm, mix). Según train_log.json, se realizaron 190 pasos, 0,39 millones de tokens vistos, 341 tok/s de throughput y 19,1 minutos de reloj. La pérdida KD mediana de los últimos 10 pasos registrados es 0,1440 y la mínima 0,0511, con alta varianza entre pasos. No se reportan datos sobre composición del dataset, número total de tokens de entrenamiento previsto ni uso de RLHF o DPO.

## Capacidades

- El checkpoint no es funcional: la recuperación de passkey falla, por lo que no puede usarse para generación fiable.
- Las compuertas cargan correctamente y el modelo sustituido ejecuta inferencia, pero sin calidad verificada.
- Capacidad teórica de atención con memoria constante independiente de la longitud de contexto.
- No hay evidencia de soporte de tool calling, function calling ni agentes en este checkpoint.
- Capacidades multilingües: solo inglés declarado, heredadas del modelo base pero no verificadas tras la sustitución.
- No se documentan modos especiales (thinking, visión, audio) en la información disponible.

## Casos de uso

- Investigación sobre atención de memoria constante: el repositorio sirve como base reproducible para estudiar el equilibrio entre memoria O(1) y calidad, partiendo del código de sustitución y del kernel Triton.
- Reproducción de experimentos de destilación de atención: el driver bigjob.py y train_log.json permiten replicar el proceso de destilación sobre Llama-3.3-70B-Instruct y comparar curvas de pérdida.
- Evaluación de kernels Triton para escaneo con compuertas: gated_scan_triton.py puede reutilizarse como referencia de implementación de un scan gated eficiente en memoria.
- Estudio de representaciones holográficas reducidas en transformers: el módulo HRRSWAAttention permite medir el impacto de HRR frente a softmax en tareas controladas.
- Benchmarking de memoria en decodificación: útil para cuantificar el ahorro de VRAM frente a la caché KV tradicional en contextos largos, aunque sin modelo funcional de producción.
- Docencia y análisis de resultados negativos: el par pareado de 303M documenta el coste de calidad del operador y sirve como caso de estudio metodológico.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Perdida KD, mediana ultimos 10 pasos | 0,1440 |
| Perdida KD, minimo | 0,0511 |
| Pasos de entrenamiento | 190 |
| Tokens vistos | 0,39 M |
| Throughput | 341 tok/s |
| Tiempo de reloj | 19,1 min |
| Estado de atencion | 3,3 MB constantes |
| Evidencia pareada 303M/1B tokens (gated-HRR vs softmax) | 41,5 % peor en perdida de validacion (4,5138 vs 3,1902; 6,5120 vs 4,6025 bits/byte) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para este checkpoint; el modelo base de 70B requiere aproximadamente 140 GB en FP16, 70 GB en 8 bits y 35-40 GB en 4 bits.
- GPU recomendadas para el modelo base: A100 80GB, H100 80GB, o múltiples RTX 4090/3090 en paralelo.
- En consumer GPU: el modelo base de 70B no cabe en una sola GPU de consumo en FP16; en cuantización de 4 bits podría caber en una RTX 4090 de 24 GB con holgura limitada.
- Opciones de despliegue mencionadas: vLLM (vllm serve), llama.cpp, SGLang y Transformers; el autor también referencia uvx qwencoin run como lanzador.
- Latencia y throughput estimados: 341 tok/s durante el entrenamiento; no se reportan cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Estado | Licencia |
|---|---|---|---|---|
| Llama-3.3-70B-Instruct-lecore-hrr | 70B (adaptador HRR) | ventana 256 + estado HRR | No funcional (passkey falla) | llama3.3 |
| meta-llama/Llama-3.3-70B-Instruct | 70B | 128K | Producción | llama3.3 |
| staccs/lecore-303m-rerun | 303M | no disponible | Experimental (evidencia pareada) | no disponible |
| staccs/lecore-hrr-gpt2 | GPT-2 (tamaño base) | no disponible | Experimental (benchmarks tiny-twin) | no disponible |

No se dispone de datos de rendimiento comparables en benchmarks estándar para el checkpoint principal.

## Limitaciones y advertencias

- Modelo no funcional: la recuperación de passkey falla, por lo que no debe usarse en producción ni para generación fiable.
- Pérdida de calidad documentada: el operador gated-HRR es un 41,5 % peor en pérdida de validación que softmax en la prueba pareada a 303M.
- Entrenamiento muy limitado: solo 0,39 M de tokens y 190 pasos, insuficiente para una destilación representativa.
- Idiomas: solo inglés declarado; no se verifica el comportamiento multilingüe tras la sustitución de atención.
- Licencia llama3.3: impone restricciones de uso comercial y obligaciones de atribución heredadas del modelo base de Meta.
- Riesgo de alucinación: no evaluado en este checkpoint; el modelo base ya presenta este riesgo y la sustitución de atención puede agravarlo.
- Los pesos base no se modifican (0 bits), pero el checkpoint publicado no es un modelo autónomo: requiere cargar el modelo base y aplicar convert() con las compuertas.
- El ecosistema Qwencoin/Leanify referenciado en la model card es ajeno al modelo y no aporta garantías adicionales de calidad.

## Enlaces

- [Hugging Face: staccs/Llama-3.3-70B-Instruct-lecore-hrr](https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-hrr)
- [Modelo base: meta-llama/Llama-3.3-70B-Instruct](https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct)
- [Evidencia pareada: staccs/lecore-303m-rerun](https://huggingface.co/staccs/lecore-303m-rerun)
- [Benchmarks tiny-twin: staccs/lecore-hrr-gpt2](https://huggingface.co/staccs/lecore-hrr-gpt2)
- [Colección Qwencoin Universal Models](https://huggingface.co/collections/staccs/qwencoin-universal-models-6b0f2c3099ecdf79a6e34e53)
- [Colección Leanify](https://huggingface.co/collections/staccs/leanify-6b14afe133d79537dcc10c04)
- [staccs/Leanify-1-Kernel](https://huggingface.co/staccs/Leanify-1-Kernel)
- [Space: qwencoin-circuit-inspector](https://huggingface.co/spaces/staccs/qwencoin-circuit-inspector)
- [Repositorio GitHub: qwencoin](https://github.com/staccdotsol/qwencoin)
- [Chat web: aichat.fyi](https://aichat.fyi/?model=staccs/Llama-3.3-70B-Instruct-lecore-hrr)

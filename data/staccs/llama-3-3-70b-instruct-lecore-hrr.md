# staccs/Llama-3.3-70B-Instruct-lecore-hrr

## Resumen

`staccs/Llama-3.3-70B-Instruct-lecore-hrr` es un experimento de investigación publicado en Hugging Face por el usuario `staccs`, no un modelo entrenado de principio a fin. Se trata de un "open bake" sobre `meta-llama/Llama-3.3-70B-Instruct` en el que se sustituye la atención completa por un módulo híbrido de ventana deslizante (W=256) más un estado recurrente HRR (holographic reduced representation) con compuertas, de forma que la memoria durante la decodificación sea O(1) respecto a la longitud de contexto en lugar de un KV cache creciente.

El repositorio no contiene pesos del modelo base ni safetensors/GGUF: solo incluye `hrr_gates.pt` (5,4 MB con las compuertas entrenadas theta, beta, hnorm y mix), código de conversión, un kernel Triton de scan y un log de entrenamiento. El propio autor indica que el modelo no es utilizable todavía: la recuperación de passkey falla y el estado del bake está marcado como "pending".

Es relevante como artefacto de investigación sobre alternativas de memoria constante a la atención cuadrática, no como modelo listo para producción. La evidencia aportada por el autor en un experimento emparejado a 303M parámetros y 1B tokens muestra que gated-HRR empeora la pérdida de validación un 41,5 % (4,5138 frente a 3,1902).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Llama-3.3-70B con atención sustituida por HRRSWAAttention (sliding-window softmax W=256 + estado recurrente gated-HRR) |
| Parametros totales | No disponible en el repositorio (el modelo base Llama-3.3-70B-Instruct tiene 70B; el repo solo publica compuertas de 5,4 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la ventana local es W=256 y el estado recurrente es de memoria constante (3,3 MB según el autor) |
| Tipos de cuantizacion | No disponible; el autor menciona "HRR gates" pero no publica pesos cuantizados |
| Idiomas soportados | Inglés (`en`) |
| Licencia | llama3.3 |
| Formato de pesos | `hrr_gates.pt` (PyTorch); no hay safetensors ni GGUF en el repositorio |

## Arquitectura y entrenamiento

La arquitectura propuesta reemplaza la atención completa de Llama-3.3-70B-Instruct por `HRRSWAAttention(old, cfg, window=256)`, que combina una softmax de ventana deslizante fija de 256 tokens con un estado recurrente gated-HRR (theta, beta, hnorm, mix). El objetivo es reducir la memoria de decodificación a O(1) respecto al contexto: el autor reporta un estado de atención constante de 3,3 MB independientemente de la longitud de contexto. El kernel de scan está implementado en Triton (`code/gated_scan_triton.py`), con una mejora reportada de 10x frente al bucle en Python y una reducción de memoria de 75 a 42 GB.

El entrenamiento es una destilación de la atención original del propio modelo base: el driver `code/bigjob.py` carga una copia del modelo, activa la atención original como profesor y entrena únicamente los nuevos parámetros HRR (theta, beta, hnorm, mix). Según `train_log.json`, se realizaron 190 pasos, se vieron 0,39 M tokens a 341 tok/s durante 19,1 minutos, con una pérdida KD mediana de las últimas 10 entradas de 0,1440 y un mínimo de 0,0511. No se modifican los pesos del modelo base.

## Capacidades

- El repositorio no publica un modelo funcional: el autor indica que la recuperación de passkey falla y que el bake está en estado "pending".
- La atención con estado constante (3,3 MB) está verificada como propiedad del módulo, no como capacidad de generación utilizable.
- No hay evidencia publicada de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües más allá del inglés declarado en la model card.
- No se reporta modo de razonamiento (etiquetas think), visión, audio ni otras capacidades especiales.
- El autor retira explícitamente las afirmaciones de la tarjeta anterior sobre circuitos SHA-256, QWork/1 o Leanify/1 en los pesos.

## Casos de uso

- Investigación sobre atención de memoria constante: el repositorio sirve como banco de pruebas para evaluar si un estado recurrente gated-HRR puede sustituir al KV cache en un modelo de 70B, comparando pérdida de destilación y recuperación de passkey frente a la atención original.
- Reproducción de experimentos de destilación de atención: el driver `code/bigjob.py` y el kernel Triton permiten reproducir el pipeline de destilación sobre Llama-3.3-70B-Instruct con acceso al repo restringido de Meta.
- Estudio de kernels Triton para scan con compuertas: `code/gated_scan_triton.py` documenta una implementación 10x más rápida que el bucle Python y con menor huella de memoria (75 → 42 GB), útil como referencia para otros proyectos de atención lineal.
- Benchmarking de operadores alternativos a softmax: el experimento emparejado en `staccs/lecore-303m-rerun` (303M parámetros, 1B tokens) cuantifica el coste de calidad de gated-HRR (41,5 % peor pérdida de validación), lo que sirve para calibrar expectativas antes de escalar a 70B.
- Evaluación de viabilidad de memoria constante en inferencia de contexto largo: la propiedad de estado de 3,3 MB independiente del contexto es un dato medible para decidir si merece la pena continuar la línea de investigación.
- Referencia para integración con TensorFold (ROCm, MLX, MPS): los PR abiertos (#4, #5, #6) del repositorio `staccDOTsol/TensorFold` documentan el trabajo de portabilidad, aunque el autor indica que aún no se ha generado ningún token desde ningún checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este modelo. El autor solo reporta métricas de destilación (KD loss mediana 0,1440, mínimo 0,0511 en 190 pasos y 0,39 M tokens) y un resultado comparativo en un experimento emparejado a 303M parámetros:

| Experimento (303M, 1B tokens) | Validación loss | Bits/byte |
|---|---:|---:|
| Softmax (referencia) | 3,1902 | 4,6025 |
| Gated-HRR | 4,5138 | 6,5120 |
| Diferencia | +41,5 % peor | +41,5 % peor |

## Requisitos de hardware

- No hay pesos del modelo en el repositorio, por lo que no se puede estimar VRAM de inferencia para este checkpoint concreto.
- El modelo base Llama-3.3-70B-Instruct requiere, en la práctica, varias GPU de 80 GB (A100/H100) en FP16/BF16, o configuraciones con cuantización en GPUs consumer de gama alta; estos datos corresponden al modelo base y no están verificados en el repositorio.
- El kernel Triton de scan reporta una reducción de memoria de 75 a 42 GB durante el entrenamiento, según el autor.
- No se publican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencia o throughput de inferencia para este checkpoint.
- El autor indica que los loaders para TensorFold (ROCm, MLX, MPS) están en PR abiertos y que aún no se ha generado ningún token desde ningún checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque de atención | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| `staccs/Llama-3.3-70B-Instruct-lecore-hrr` | No disponible (base 70B) | No disponible (ventana local W=256 + estado HRR) | Sliding-window softmax + gated-HRR recurrente | llama3.3 | Solo compuertas (5,4 MB); sin safetensors/GGUF |
| `meta-llama/Llama-3.3-70B-Instruct` | 70B | 128K (según la model card de Meta) | Atención completa con RoPE | llama3.3 | Pesos completos en HF (repo con acceso restringido) |
| `staccs/lecore-303m-rerun` | 303M | No disponible | Comparativa softmax vs gated-HRR | No disponible | Pesos del experimento emparejado |
| `staccs/lecore-hrr-gpt2` | No disponible | No disponible | Gated-HRR sobre GPT-2 | No disponible | Referencia metodológica |

## Limitaciones y advertencias

- El modelo no es utilizable: el autor indica que la recuperación de passkey falla y que el bake está en estado "pending".
- No contiene pesos del modelo base: el repositorio solo incluye compuertas de 5,4 MB, código y logs. No se puede ejecutar sin descargar Llama-3.3-70B-Instruct por separado y aplicar la conversión.
- El acceso al repo base `meta-llama/Llama-3.3-70B-Instruct` está restringido (GatedRepoError 403 en la tabla de gate del autor), lo que bloquea la verificación de identidad del modelo base.
- La evidencia empírica a 303M parámetros muestra un empeoramiento del 41,5 % en pérdida de validación frente a softmax, lo que sugiere un coste de calidad real de la memoria constante.
- La pérdida de destilación es ruidosa entre pasos y el autor recomienda usar la mediana de las últimas 10 entradas como referencia.
- El autor retira afirmaciones de la tarjeta anterior sobre circuitos SHA-256, QWork/1 o Leanify/1 en los pesos; no deben considerarse válidas.
- La licencia llama3.3 impone las restricciones de uso de la licencia de Llama 3.3 de Meta, que deben revisarse antes de cualquier uso comercial.
- Solo se declara inglés como idioma soportado.
- El repositorio está marcado como "work-in-progress" y "research"; no hay garantía de mantenimiento ni de que los gates carguen correctamente en futuras versiones del código.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Llama-3.3-70B-Instruct-lecore-hrr
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Experimento emparejado a 303M: https://huggingface.co/staccs/lecore-303m-rerun
- Referencia metodológica gated-HRR sobre GPT-2: https://huggingface.co/staccs/lecore-hrr-gpt2
- PR de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Radio del autor (enlace promocional de la model card): https://fullstacc.fun

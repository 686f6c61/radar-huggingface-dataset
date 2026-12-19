# staccs/Qwen3-32B-lecore-hrr

## Resumen

`staccs/Qwen3-32B-lecore-hrr` es un experimento de investigación publicado en Hugging Face por el usuario `staccs` que propone sustituir la atención completa de `Qwen/Qwen3-32B` por un módulo híbrido de ventana deslizante softmax (W=256) más un estado recurrente basado en representaciones holográficas reducidas (HRR) con compuerta. El objetivo es conseguir memoria de decodificación O(1) respecto a la longitud de contexto, eliminando el crecimiento de la caché KV, mediante destilación de la atención original del modelo base.

El repositorio se declara explícitamente como un "open bake" en estado de trabajo en curso: no contiene pesos safetensors ni GGUF del modelo completo, solo un fichero de compuertas entrenadas (`hrr_gates.pt`, 4,3 MB), código de conversión y un registro de entrenamiento. La model card indica que el recuerdo de passkey sigue fallando y que el modelo no es utilizable todavía. El tamaño del repositorio (3,1 GB) no corresponde a un checkpoint funcional del modelo de 32B.

Es relevante como artefacto de investigación sobre alternativas de memoria constante a la caché KV, pero no como modelo desplegable. La evidencia propia del autor en un modelo pequeño emparejado (303M) muestra una degradación del 41,5 % en pérdida de validación con respecto a softmax, lo que sugiere un coste de calidad real asociado a la memoria constante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: sliding-window softmax (W=256) + estado recurrente HRR con compuerta, sobre `Qwen3ForCausalLM` (`model_type: qwen3`) |
| Parametros totales | 32B (heredados de Qwen/Qwen3-32B; el repo no incluye los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la ventana local es de 256 tokens; el contexto efectivo depende del estado recurrente, no verificado) |
| Tipos de cuantizacion | No disponible (la card menciona "HRR gates" como tipo, no cuantizaciones del modelo) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No hay pesos en el repositorio; la card declara `safetensors` como formato de la familia, pero el único artefacto es `hrr_gates.pt` (PyTorch) |

## Arquitectura y entrenamiento

El módulo propuesto (`HRRSWAAttention(old, cfg, window=256)` en `code/hrr_swa.py`) combina una ventana deslizante softmax fija de 256 tokens con un estado recurrente HRR compuado por cuatro parámetros entrenables: `theta`, `beta`, `hnorm` y `mix`. El escaneo recurrente se implementa en un kernel Triton (`code/gated_scan_triton.py`) que, según la card, es unas 10 veces más rápido que un bucle en Python y reduce el uso de memoria de 75 GB a 42 GB durante el entrenamiento. El estado de atención resultante ocupa 3,3 MB con independencia de la longitud de contexto.

El entrenamiento es una destilación de la atención original del propio Qwen3-32B: se carga una copia del modelo, se mantiene la atención original como profesor y se entrenan únicamente los nuevos parámetros HRR del estudiante. Según `train_log.json`, se ejecutaron 1.060 pasos, 2,17 millones de tokens, a 606 tok/s durante 59,8 minutos. La pérdida KD mediana de los últimos 10 pasos registrados es 0,0611, con un mínimo de 0,0355; la propia card advierte que la pérdida es ruidosa entre pasos y que la mediana es la métrica comparable. No se modifican los pesos del modelo base.

## Capacidades

- Generación de texto en inglés, heredada del modelo base Qwen3-32B (no verificada en la variante con atención sustituida).
- Razonamiento y matemáticas: capacidades del base, no evaluadas en esta variante.
- Generación de código: capacidades del base, no evaluadas en esta variante.
- Tool calling y function calling: no documentado para esta variante.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: limitadas al inglés según la metadata del repo.
- Memoria de atención constante: el estado de atención ocupa 3,3 MB independientemente del contexto, verificado por el autor.
- Recuerdo de passkey: falla según la propia card; el modelo no es utilizable en su estado actual.

## Casos de uso

- Investigación sobre memoria constante en atención: el repositorio sirve como base reproducible para estudiar la sustitución de la caché KV por un estado recurrente HRR, con código de conversión y kernel Triton incluidos.
- Evaluación de destilación de atención: el driver `code/bigjob.py` permite replicar el esquema profesor-estudiante sobre Qwen3-32B y medir la pérdida KD frente a softmax completa.
- Benchmarking de kernels Triton: `code/gated_scan_triton.py` puede reutilizarse para medir rendimiento y consumo de memoria de escaneos con compuerta en GPU.
- Estudio de compromisos calidad-memoria: la comparación publicada en `staccs/lecore-303m-rerun` (41,5 % peor en pérdida de validación) sirve para cuantificar el coste de la memoria constante antes de adoptar la técnica.
- Prototipado de inferencia de contexto largo: el estado de 3,3 MB constante es un punto de partida para experimentos de decodificación con contexto muy largo, aunque el recuerdo de passkey aún no funcione.
- Docencia y divulgación: el repositorio ilustra de forma transparente el ciclo de vida de un experimento fallido con su lista de trabajo y compuertas de verificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de este modelo en la información disponible. La única evidencia cuantitativa es del modelo emparejado de 303M en `staccs/lecore-303m-rerun`:

| Metrica | Softmax | Gated-HRR | Diferencia |
|---|---|---|---|
| Pérdida de validación | 3,1902 | 4,5138 | +41,5 % |
| Bits por byte | 4,6025 | 6,5120 | +41,5 % |

Datos de entrenamiento de la destilación sobre Qwen3-32B:

| Metrica | Valor |
|---|---|
| Pasos | 1.060 |
| Tokens vistos | 2,17 M |
| Throughput | 606 tok/s |
| Tiempo total | 59,8 min |
| Pérdida KD (mediana últimos 10) | 0,0611 |
| Pérdida KD (mínimo) | 0,0355 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene pesos del modelo de 32B.
- GPU recomendadas: no disponible para esta variante; para Qwen3-32B en precisión completa se requieren varias GPU de 80 GB (A100/H100) o cuantización en una sola.
- GPU de consumo: no aplica en el estado actual; no hay pesos que cargar.
- Opciones de despliegue: la card menciona TensorFold (ROCm, MLX, MPS) con PRs abiertos (#4, #5, #6) y ningún token generado aún desde ningún checkpoint. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible para inferencia; solo se reporta 606 tok/s durante el entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria de atención | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| staccs/Qwen3-32B-lecore-hrr | 32B (base) | No disponible | Constante (3,3 MB) | Apache 2.0 | Sin pesos; WIP |
| Qwen/Qwen3-32B | 32B | No disponible en la información | Caché KV estándar | Apache 2.0 | Pesos completos |
| staccs/lecore-303m-rerun | 303M | No disponible | Constante | No disponible en la información | Evidencia de investigación |

La comparación directa con Qwen3-32B es la más relevante: mismo modelo base, misma licencia, pero la variante HRR no es desplegable y presenta una degradación de calidad documentada en el modelo emparejado de 303M.

## Limitaciones y advertencias

- Estado de trabajo en curso: la card declara explícitamente que el modelo no es utilizable y que el recuerdo de passkey falla.
- Sin pesos: el repositorio no contiene safetensors ni GGUF del modelo completo; solo compuertas de 4,3 MB.
- Degradación de calidad: la evidencia del modelo emparejado de 303M muestra un 41,5 % peor en pérdida de validación frente a softmax.
- Compuertas de verificación incompletas: las filas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` están pendientes; `forward-reads-circuit` falla.
- Reclamaciones retiradas: la card retira afirmaciones previas sobre circuitos SHA-256, QWork/1 o Leanify/1 en los pesos.
- Idioma: solo inglés según la metadata.
- Riesgo de alucinación: no evaluado en esta variante; el modelo base Qwen3-32B tiene los riesgos habituales de un LLM de su tamaño.
- Licencia Apache 2.0: permite uso comercial, pero el estado no funcional del artefacto hace irrelevante esa permisión en la práctica.
- Contenido promocional en la card: enlaces a un servicio de radio en streaming ajeno al modelo; no afectan a la licencia pero conviene ignorarlos al evaluar el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/staccs/Qwen3-32B-lecore-hrr
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Evidencia del operador (303M): https://huggingface.co/staccs/lecore-303m-rerun
- Twin pequeño y mediciones: https://huggingface.co/staccs/lecore-hrr-gpt2
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Enlace promocional de la card (no relacionado con el modelo): https://fullstacc.fun

# trishtan/re-use-onnx

## Resumen

RE-USE (onnx) es una exportación no oficial a formato ONNX del modelo NemotronLabs RE-USE de NVIDIA, un sistema de mejora de voz (speech enhancement) de 9,6 millones de parámetros basado en la arquitectura SEMamba. El modelo original resuelve la restauración de audio degradado: elimina ruido, reverberación, recorte (clipping), limitaciones de ancho de banda y artefactos de códec, devolviendo una señal limpia a partir de una grabación deteriorada. Esta exportación la firma el usuario independiente trishtan y no cuenta con el respaldo de NVIDIA.

La relevancia de esta ficha no está en el modelo en sí (cuyo peso real es el original de NVIDIA), sino en el ejercicio de portabilidad que representa: sustituye los kernels fusionados de `mamba_ssm` por una formulación de escaneo paralelo construida con operadores estándar de ONNX, de modo que la red puede ejecutarse en runtimes sin extensiones CUDA ni Triton. El precio de esa portabilidad es un rendimiento muy degradado: el propio autor advierte que es una exportación de referencia, no una vía rápida de inferencia.

La arquitectura es un encoder convolucional denso seguido de 30 bloques Mamba bidireccionales en tiempo-frecuencia, con decodificadores de magnitud y fase. El modelo trabaja sobre la magnitud comprimida y la fase de la STFT, procesa fragmentos fijos de 5 segundos a 16 kHz y devuelve la magnitud y fase mejoradas. El grafo ONNX ocupa 47 MiB en FP32, con opset 17 y 50.500 nodos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SEMamba (encoder convolucional denso + 30 bloques Mamba bidireccionales tiempo-frecuencia + decodificadores de magnitud y fase) |
| Parámetros totales | 9,6 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; procesa fragmentos fijos de 5 s (80.000 muestras a 16 kHz) con solapamiento del 50 % |
| Tipos de cuantización | no disponible (exportación en FP32) |
| Idiomas soportados | no disponible (modelo de audio, independiente del idioma) |
| Licencia | OpenMDW-1.1 (más avisos de terceros) |
| Formato de pesos | ONNX (opset 17, FP32, 50.500 nodos) |

## Arquitectura y entrenamiento

El grafo reproduce la red SEMamba de NVIDIA para un fragmento: un encoder convolucional denso que reduce la frecuencia a la mitad y el tiempo a la cuarta parte, 30 bloques Mamba en tiempo-frecuencia (cada uno con un Mamba bidireccional a lo largo del tiempo y después a lo largo de la frecuencia) y decodificadores de magnitud y fase. Opera sobre la magnitud comprimida con `log1p` y la fase de la STFT (FFT de 640 puntos, hop 80, ventana Hann periódica, 321 bins × 1001 frames por fragmento).

La exportación no modifica los pesos de NVIDIA: el único cambio es la sustitución de los kernels fusionados de `mamba_ssm` por la misma computación expresada con operadores estándar, lo que permite escribir la red como grafo ONNX. El driver en numpy (`reuse_driver.py`) replica el pipeline de inferencia de NVIDIA: troceado en fragmentos de 5 s con 50 % de solapamiento, STFT, ejecución del modelo, corrección de tramas silenciosas (deshace la compresión y pone a cero las tramas en las que más de la mitad de los bins son exactamente cero, arreglo de NVIDIA para un artefacto de barrido) e iSTFT con overlap-add. No se dispone de información sobre datos de entrenamiento, número de tokens ni procesos de RLHF o DPO en la información proporcionada; remite a la model card original de NVIDIA.

## Capacidades

- Mejora de voz genérica: restauración de audio con ruido, reverberación, recorte, limitación de ancho de banda y artefactos de códec.
- Procesamiento audio-a-audio a 16 kHz mono, con salida de la misma longitud que la entrada.
- Manejo de audio de cualquier duración mediante troceado con solapamiento e overlap-add.
- Ejecución en runtimes sin extensiones CUDA ni Triton (ONNX Runtime con proveedor CPU o CUDA).
- Base para compiladores y optimizadores de grafos (TensorRT, transformaciones de grafo de ONNX Runtime, OpenVINO, operadores de escaneo fusionados escritos a mano).
- Implementación de referencia independiente de framework para RE-USE.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües de texto; es un modelo puramente de audio.

## Casos de uso

- Limpieza de grabaciones de voz para transcripción: el modelo elimina ruido y reverberación antes de pasar el audio a un sistema ASR, lo que puede mejorar la precisión en entornos ruidosos; encaja por su entrenamiento específico en restauración de voz.
- Restauración de archivos históricos o de baja calidad: recuperación de bandas limitadas y artefactos de códec en material digitalizado, usando el pipeline de troceado para ficheros largos.
- Preprocesado en pipelines de vídeo o podcast: mejora de pistas de voz antes de la mezcla final, aunque el factor de tiempo real de esta exportación (~30) obliga a procesamiento por lotes y no a tiempo real.
- Evaluación de plataformas sin CUDA: despliegue en entornos donde no se pueden cargar kernels personalizados, usando el proveedor CPU de ONNX Runtime como referencia funcional.
- Investigación en compiladores de grafos: banco de pruebas para experimentar con TensorRT u OpenVINO y medir el coste de materializar el estado del escaneo Mamba.
- Referencia para portar RE-USE a otros frameworks: el script de exportación y el driver permiten reproducir el comportamiento del modelo sin depender de PyTorch ni de Triton.
- Validación cruzada de implementaciones: comparación de una implementación propia contra este grafo como referencia de corrección (no de velocidad).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (PESQ u otras métricas) en la información disponible. El autor menciona que el kernel Triton de la vía rápida reproduce los kernels fusionados de NVIDIA con PESQ dentro de 0,001, pero no se aportan cifras absolutas. Los únicos datos medidos son de rendimiento de inferencia de esta exportación:

| Entorno | Medida |
|---|---|
| ONNX Runtime 1.32, proveedor CUDA, RTX 4070 (12 GB) | 65–83 s por fragmento de 5 s; pico de memoria GPU de 11,8 GB |
| Factor de tiempo real (con solapamiento del 50 %) | ~30 (10 minutos de audio ≈ 5 horas) |
| ONNX Runtime, proveedor CPU | 287 s por fragmento de 5 s |
| Vía rápida (PyTorch + kernel Triton, referencia) | factor de tiempo real de 0,18 en la misma GPU |

La causa de la lentitud es estructural: RE-USE ejecuta 120 escaneos selectivos Mamba por fragmento y el estado oculto de cada escaneo, para todas las posiciones a la vez, ocupa 161 × 251 × 256 × 16 floats (660 MB). El kernel fusionado de NVIDIA nunca escribe ese estado; la formulación de escaneo paralelo en ONNX lo materializa varias veces por escaneo, lo que convierte el cómputo en limitado por memoria y desborda la tarjeta de 12 GB hacia memoria compartida del sistema.

## Requisitos de hardware

- VRAM estimada: pico de 11,8 GB con el proveedor CUDA en un fragmento de 5 s; en la práctica requiere una GPU de al menos 12 GB para no desbordar a memoria del sistema.
- GPU recomendadas: RTX 4070 (12 GB) es el mínimo medido; para evitar el desbordamiento conviene una GPU con más de 12 GB (RTX 4090, A100, H100), aunque no se han publicado medidas en esas tarjetas.
- GPU de consumo: cabe en tarjetas de 12 GB o más, pero con un rendimiento muy bajo (65–83 s por cada 5 s de audio).
- Despliegue: ONNX Runtime (proveedor CUDA o CPU), con `onnxruntime-gpu` y `preload_dlls` si las bibliotecas CUDA/cuDNN vienen de wheels de pip; el driver solo necesita numpy, onnxruntime y soundfile.
- Latencia y throughput: factor de tiempo real de ~30 en GPU y de ~57 en CPU (287 s por 5 s); no apto para tiempo real ni para streaming interactivo.
- Alternativa de rendimiento: la vía rápida es PyTorch con kernel Triton (factor de tiempo real de 0,18), que el autor publicará por separado.

## Comparativa con modelos similares

| Modelo | Parámetros | Enfoque | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RE-USE (onnx, esta ficha) | 9,6 M | SEMamba, exportación ONNX de referencia | ONNX FP32 | OpenMDW-1.1 | Hugging Face (no oficial) |
| NVIDIA NemotronLabs RE-USE (original) | 9,6 M | SEMamba con kernels fusionados `mamba_ssm` | PyTorch | OpenMDW-1.1 | Hugging Face (oficial) |
| Vía rápida PyTorch + Triton (anunciada) | 9,6 M | Mismo modelo con kernel de escaneo Triton | PyTorch | no disponible | Pendiente de publicación |

No se dispone de información sobre otros modelos de mejora de voz comparables en la documentación proporcionada; los datos de calidad comparativa entre el original y esta exportación no están publicados más allá de la equivalencia funcional declarada.

## Limitaciones y advertencias

- Rendimiento muy bajo: factor de tiempo real de ~30 en GPU y ~57 en CPU; no es una vía práctica para producción ni para tiempo real.
- Pico de memoria de 11,8 GB en una GPU de 12 GB, con desbordamiento a memoria compartida del sistema que agrava la lentitud.
- Exportación no oficial: NVIDIA no la ha producido ni la respalda; los pesos son suyos, pero el grafo y el driver son del autor de la exportación.
- Solo audio mono a 16 kHz; cualquier otra frecuencia de muestreo requiere remuestreo previo.
- Procesa fragmentos fijos de 5 s con 50 % de solapamiento; una entrada más corta consume un fragmento completo.
- No se han publicado métricas de calidad (PESQ, STOI) de esta exportación en la información disponible; la equivalencia se afirma de forma cualitativa.
- Licencia OpenMDW-1.1 con avisos de terceros; conviene revisar el fichero LICENSE antes de un uso comercial.
- Riesgo de artefactos residuales en tramas silenciosas, mitigado por la corrección de tramas silenciosas de NVIDIA que replica el driver.
- Sin información sobre sesgos demográficos o de idioma del modelo original en la documentación proporcionada.

## Enlaces

- Hugging Face (esta exportación): https://huggingface.co/trishtan/re-use-onnx
- Modelo original de NVIDIA: https://huggingface.co/nvidia/NVIDIA-NemotronLabs-RE-USE
- Referencia arXiv 2603.02641: https://arxiv.org/abs/2603.02641
- Referencia arXiv 2606.25621: https://arxiv.org/abs/2606.25621

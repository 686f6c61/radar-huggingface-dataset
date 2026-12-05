# nvidia/failure-gen-yam-bimanual-inference

## Resumen

FailureGen YAM bimanual inference bundle es un paquete de inferencia publicado por NVIDIA que contiene un checkpoint adaptado del modelo de generación de vídeo Cosmos3-Nano, junto con los activos necesarios para reproducir tres transferencias fijas de movimiento robótico: caída en un traspaso (handover drop), fallo de agarre (pickup miss) y deslizamiento en el agarre (pickup slip). El modelo predice una continuación de vídeo a partir de una observación anfitriona (host), unas acciones robóticas transferidas desde una demostración donante (donor) y un texto de tarea neutro.

El bundle está orientado a la investigación en dinámica directa (forward dynamics) aplicada a robótica bimanual, concretamente a un montaje YAM de transferencia de carrete. Incluye el checkpoint adaptado en la iteración 1.243 (809 tensores en FP32, distribuidos en cuatro shards de PyTorch), el tokenizador de vídeo Wan2.2 VAE, el tokenizador y configuración de Qwen3-VL-8B-Instruct, seis episodios de grabación con vídeo cenital y de ambas muñecas (18 MP4), y seis archivos de acciones preparadas con observaciones/acciones EEF de 20 dimensiones.

Es relevante porque ejemplifica el uso de modelos generativos de vídeo como simuladores de dinámica para estudiar fallos en manipulación robótica, aunque el propio autor advierte que transferir movimiento asociado a fallo no garantiza que la continuación generada muestre dicho fallo. El paquete está pensado exclusivamente para inferencia, no para reanudar entrenamiento, y la configuración de referencia requiere cuatro GPUs NVIDIA GB200 en un solo nodo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo de generación de vídeo Cosmos3-Nano (checkpoint adaptado para forward dynamics) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP32 en almacenamiento; cómputo en BF16 según configuración |
| Idiomas soportados | no disponible (texto de tarea neutro, tokenizador Qwen3-VL-8B-Instruct) |
| Licencia | Componentes con licencias separadas: datos y acciones CC BY 4.0; modelo base Cosmos3-Nano bajo OpenMDW 1.1; tokenizador Qwen Apache 2.0; VAE Wan Apache 2.0 |
| Formato de pesos | PyTorch distributed-checkpoint (cuatro shards); VAE en `.pth`; tokenizador en formato Hugging Face |

## Arquitectura y entrenamiento

El modelo es un checkpoint de Cosmos3-Nano adaptado para predicción de continuación de vídeo condicionada por observación, acciones robóticas y texto. El checkpoint corresponde a la iteración 1.243 y almacena 809 tensores regulares en FP32 distribuidos en cuatro shards de PyTorch; la configuración del modelo emplea cómputo en BF16. El export omite pesos EMA y estado de optimizador/entrenador, por lo que está destinado únicamente a inferencia.

El pipeline combina un tokenizador de vídeo (Wan2.2 VAE), un tokenizador y configuración de texto procedentes de Qwen3-VL-8B-Instruct, y el checkpoint adaptado. Las acciones se representan como observaciones/acciones EEF de 20 dimensiones con estadísticas de normalización incluidas. El bundle documenta un contrato de acciones de entrenamiento y hashes de verificación (`SHA256SUMS.json`) que garantizan la correspondencia entre checkpoint, representación de acciones, normalización y manifiesto. La receta de referencia describe tres ventanas fijas donante/anfitrión (42/79, 40/43 y 61/46) con semilla de generación 0. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición completa del dataset más allá de los seis episodios de ejemplo (40, 42, 43, 46, 61, 79) de una colección de 80 episodios.

## Capacidades

- Generación de vídeo condicionada: predice una continuación de vídeo de 17 fotogramas a 5 FPS y resolución 960 × 960 a partir de una observación anfitriona.
- Transferencia de movimiento robótico: aplica acciones EEF de 20 dimensiones procedentes de una demostración donante sobre un entorno anfitrión.
- Modelado de dinámica directa (forward dynamics) en manipulación bimanual.
- Condicionamiento por texto de tarea neutro mediante tokenizador Qwen3-VL-8B-Instruct.
- Reproducción de tres escenarios de fallo predefinidos: handover drop, pickup miss y pickup slip.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión o audio más allá del condicionamiento visual: no disponible.

## Casos de uso

- Estudio de fallos en manipulación bimanual: el bundle permite generar continuaciones de vídeo para los tres escenarios de fallo fijos (handover drop, pickup miss, pickup slip) y compararlas con las previsualizaciones donante y anfitrión, lo que facilita analizar cómo se propaga un movimiento fallido en un entorno distinto.
- Investigación en forward dynamics para robótica: el checkpoint adaptado sirve como base para experimentos de predicción de dinámica a partir de acciones y observaciones, sin necesidad de reentrenar desde cero.
- Generación de datos sintéticos de vídeo para entrenamiento de detectores de fallo: aunque el autor advierte que los ejemplos no miden ganancias downstream, el pipeline permite producir continuaciones etiquetadas por escenario que pueden usarse como material de aumento de datos.
- Validación de pipelines de inferencia Cosmos: el bundle incluye contrato de acciones, estadísticas de normalización y hashes, lo que lo hace útil para verificar la integración de la revisión compatible del framework Cosmos (`cf5d68c00d97ccd2480a2320ed652b92dec63102`) con PyTorch/CUDA y FFmpeg.
- Reproducibilidad de experimentos: las tres ventanas fijas con semilla 0 y los hashes permiten reproducir exactamente las generaciones de referencia en un nodo con cuatro GB200.
- Docencia y demostraciones de robótica generativa: el paquete compacto (seis episodios con vídeo cenital y de muñecas) sirve para ilustrar el flujo completo desde grabación hasta continuación generada sin necesidad de descargar el dataset LeRobot completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Configuración de referencia validada: cuatro GPUs NVIDIA GB200 en un solo nodo. Otras configuraciones no han sido validadas según el autor.
- VRAM estimada para inferencia: no disponible (el repo ocupa 63,6 GB, pero no se desglosa el peso del checkpoint frente a datos y activos).
- GPUs recomendadas: NVIDIA GB200 (única configuración validada). A100, H100, RTX 4090 u otras no están validadas.
- ¿Cabe en GPU consumer? no disponible; no validado.
- Opciones de despliegue: framework Cosmos (revisión `cf5d68c00d97ccd2480a2320ed652b92dec63102`), PyTorch/CUDA, FFmpeg y la receta FailureGen con `failuregen.release.materialize_run` para resolver rutas de VAE y tokenizador.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FailureGen YAM bimanual inference | no disponible | no disponible | sin benchmarks publicados | componentes: CC BY 4.0 (datos), OpenMDW 1.1 (base), Apache 2.0 (tokenizador/VAE) | Hugging Face (nvidia/failure-gen-yam-bimanual-inference) |
| Cosmos3-Nano | no disponible | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (nvidia/Cosmos3-Nano) |
| Wan2.2-TI2V-5B | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (Wan-AI/Wan2.2-TI2V-5B) |
| Qwen3-VL-8B-Instruct | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (Qwen/Qwen3-VL-8B-Instruct) |

Los tres modelos listados no son alternativas equivalentes, sino componentes o bases del bundle; no se dispone de información sobre modelos comparables de la misma categoría (forward dynamics bimanual con generación de vídeo) para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- El checkpoint está adaptado a un único montaje YAM de transferencia de carrete bimanual; no se garantiza su generalización a otras configuraciones robóticas.
- Transferir movimiento asociado a fallo no garantiza que la continuación generada muestre un fallo; los resultados y los bytes del vídeo pueden variar entre versiones de framework y hardware.
- Los tres ejemplos no miden ganancias downstream en detectores de fallo.
- El bundle no es el dataset LeRobot completo: excluye etiquetas de resultado de episodio, documentos de anotación y archivos Parquet crudos; solo incluye vídeos y acciones de seis episodios de ejemplo.
- El export omite pesos EMA y estado de optimizador/entrenador; no sirve para reanudar entrenamiento.
- El bloque de adaptación FD/ID comentado requiere anotaciones y exports EEF que no están incluidos en el paquete compacto.
- Solo está validada la configuración de cuatro GB200; otras configuraciones de hardware no han sido verificadas.
- Riesgo de alucinación visual: el autor recomienda inspeccionar cada continuación generada para verificar consistencia de escena y el evento que realmente ocurre.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: los pesos del modelo base están bajo OpenMDW 1.1 (no es una licencia permisiva tipo Apache); los datos y acciones bajo CC BY 4.0 requieren atribución a NVIDIA Corporation, enlace a la fuente y licencia, e indicación de cambios. El uso comercial debe revisarse contra los términos de OpenMDW 1.1.
- Se requiere autenticación en el repositorio cuando el acceso está restringido.

## Enlaces

- Hugging Face: https://huggingface.co/nvidia/failure-gen-yam-bimanual-inference
- Modelo base Cosmos3-Nano: https://huggingface.co/nvidia/Cosmos3-Nano
- Framework Cosmos (revisión compatible): https://github.com/NVIDIA/cosmos-framework/commit/cf5d68c00d97ccd2480a2320ed652b92dec63102
- Tokenizador Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct/tree/0c351dd01ed87e9c1b53cbc748cba10e6187ff3b
- VAE Wan2.2-TI2V-5B: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B/tree/921dbaf3f1674a56f47e83fb80a34bac8a8f203e
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

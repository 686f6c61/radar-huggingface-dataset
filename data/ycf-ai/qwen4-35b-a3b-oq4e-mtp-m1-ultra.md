# YCF-AI/Qwen4-35B-A3B-oQ4e-MTP-M1-Ultra

## Resumen

Qwen4-35B-A3B-oQ4e-MTP-M1-Ultra es un derivado cuantizado y "abliterated" (con supresión de rechazos) del modelo Qwen4-35B-A3B de Qwen, empaquetado específicamente para su ejecución local en Apple Silicon mediante la librería MLX y el entorno oMLX. Lo publica el usuario YCF-AI y combina dos linajes: por un lado, la versión sin censura de huihui-ai (youtonghy/Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp) como columna vertebral cuantizada, y por otro, un donante de tensores MTP (multi-token prediction) procedente de mlx-community/Qwen4-35B-A3B-oQ4e-mtp. El resultado es un paquete de 8 shards con 3.260 tensores que conserva los pesos enteros cuantizados y solo repaqueta los 2.381 tensores en coma flotante de BF16 a FP16.

El modelo se presenta como una receta de inferencia probada (denominada C2) para una máquina M1 Ultra con 64 GiB de memoria unificada, 20 núcleos de CPU y 64 de GPU. No hay reentrenamiento: es un trabajo de cuantización mixta, trasplante de cabezas MTP y ajuste de configuración. La arquitectura subyacente es un transformer MoE (tag `qwen4_moe`) con capacidades de imagen y texto (`image-text-to-text`), aunque la model card no detalla el reparto exacto de parámetros activos ni la composición del dataset original.

Su relevancia actual radica en que demuestra un flujo reproducible para llevar un MoE de gran tamaño a memoria unificada de Apple Silicon con decodificación especulativa MTP y embeddings PLE residentes, algo poco habitual en el ecosistema MLX. Aun así, el propio autor advierte de que la repetibilidad no está garantizada y de que el proceso de abliteration puede degradar la fiabilidad factual y las salvaguardas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), con cabezas MTP y torre visual (pipeline image-text-to-text) |
| Parametros totales | 56.823.261.843 (según safetensors) |
| Parametros activos | no disponible (etiqueta A3B sugiere ~3B activos, sin confirmar en la model card) |
| Longitud de contexto | 196.608 tokens de entrada (límite configurado); salida total 65.536; razonamiento 32.768; recomendado ≤128K para respuestas largas |
| Tipos de cuantizacion | oQ4e mixta (4 bits con tensores en coma flotante), FP16 para los 2.381 tensores flotantes repaquetados |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (8 shards), librería `mlx` |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos (MoE) procedente de la familia Qwen4, con una torre de visión que lo habilita para pipelines `image-text-to-text`. Sobre esa base, el autor aplica una cuantización mixta oQ4e: mantiene los tensores enteros cuantizados a 4 bits y solo convierte a FP16 los 2.381 tensores que estaban en BF16, reduciendo el peso sin tocar la parte ya cuantizada. Además, trasplanta 76 tensores MTP desde un donante de mlx-community, lo que habilita decodificación especulativa con profundidad de predicción fija de 3 tokens, verificados posteriormente por el modelo principal.

No hay reentrenamiento ni ajuste fino: la model card indica explícitamente "no retraining was performed". La procedencia se documenta con cuatro revisiones fijas (Qwen base, referencia de abliteration de huihui-ai, backbone cuantizado de youtonghy y donante MTP de mlx-community), todas Apache-2.0. La innovación técnica destacable es la configuración para M1 Ultra: la tabla de embeddings PLE permanece residente en memoria unificada, el prefill se ejecuta en GPU con chunks de 4.096 tokens, se usa caché de prefijo en SSD y se desactivan ANE, offload de expertos, compresión KV y DFlash. No se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto muy amplia (hasta 196.608 tokens de entrada).
- Razonamiento con modo "thinking" configurable mediante `reasoning_effort` (xhigh, off) y presupuesto de tokens dedicado.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), incluyendo recursos visuales heredados del modelo base.
- Decodificación especulativa MTP con profundidad 3 para acelerar la generación.
- Soporte de tool calling y function calling, mencionado en la guía de pruebas ("probar herramientas").
- Capacidades de agente y razonamiento multi-paso, implícitas en el modo thinking y el soporte de herramientas.
- Generación de código y artefactos como SVG o HTML, aunque con repetibilidad limitada según el autor.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo cabe en 64 GiB de memoria unificada y permite conversaciones multi-turno con contexto de hasta 196K tokens, adecuado para usuarios que quieren privacidad sin depender de la nube.
- Análisis de documentos largos e imágenes: gracias a su ventana de contexto y a la torre visual, puede procesar informes extensos con figuras y extraer conclusiones en una sola pasada.
- Generación de código en local: el soporte de tool calling y el modo thinking permiten integrarlo en flujos de asistencia a la programación, aunque el autor recomienda aislar el código generado por seguridad.
- Prototipado de agentes multi-paso: la combinación de razonamiento extendido, herramientas y MTP lo hace útil para experimentar con pipelines agénticos en estaciones de trabajo Mac.
- Investigación sobre abliteration y alineación: sirve para estudiar el comportamiento de modelos sin censura y comparar tasas de rechazo frente al modelo base.
- Evaluación de cuantización mixta y decodificación especulativa: útil como banco de pruebas para medir el impacto de oQ4e y MTP en latencia y calidad sobre MLX.
- Generación de artefactos visuales (SVG, HTML): puede producir prototipos de interfaz o gráficos vectoriales, con la advertencia de que la repetibilidad no está garantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el paquete completo ocupa unos 32,8 GiB, más espacio para cachés y sistema; se probó en 64 GiB de memoria unificada.
- GPU recomendadas: Apple M1 Ultra (20 núcleos CPU, 64 núcleos GPU) es el entorno de referencia; no se documentan pruebas en A100, H100 ni RTX 4090, y el formato MLX no es portable directamente a CUDA.
- Cabe en GPU de consumo: sí, en Apple Silicon con memoria unificada suficiente (64 GiB probados); no hay datos para GPUs discretas de consumo.
- Opciones de despliegue: oMLX 0.8.5 (build 4100), MLX 0.32.5, mlx-lm 0.32.3.dev8, mlx-vlm 0.8.1, transformers 5.25.1; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card solo indica el uso de MTP con profundidad 3 y chunks de prefill de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| YCF-AI/Qwen4-35B-A3B-oQ4e-MTP-M1-Ultra | 56,8B totales (activos no disponibles) | 196.608 entrada | Apache-2.0 | Hugging Face, formato MLX | Derivado abliterated con MTP, orientado a M1 Ultra |
| mlx-community/Qwen4-35B-A3B-oQ4e-mtp | no disponible | no disponible | Apache-2.0 | Hugging Face, MLX | Donante MTP, sin abliteration |
| youtonghy/Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp | no disponible | no disponible | Apache-2.0 | Hugging Face, MLX | Backbone cuantizado abliterated |
| Qwen/Qwen4-35B-A3B | no disponible | no disponible | Apache-2.0 | Hugging Face | Modelo base original de Qwen |

## Limitaciones y advertencias

- Modelo abliterated: la supresión de rechazos puede degradar salvaguardas y aumentar la probabilidad de contenido peligroso o inexacto; el autor lo reconoce explícitamente.
- Riesgo de alucinación: la model card advierte de que puede "fabricar hechos" y recomienda verificar salidas importantes.
- Repetibilidad limitada: el autor señala que una muestra SVG correcta no garantiza resultados estables en HTML; se observaron pedales omitidos, articulaciones fijas y créditos de modelo incompletos en repeticiones.
- Contexto: aunque el límite es 196.608 tokens, se recomienda mantenerse en o por debajo de 128K para generaciones largas, y no se ha probado la saturación simultánea de entrada y salida.
- Idiomas: no se documenta la cobertura lingüística.
- Licencia: Apache-2.0 permite uso comercial, pero se deben conservar LICENSE y CHANGES.md y mantener la atribución a Qwen, huihui-ai, youtonghy y mlx-community.
- Producción: ejecutar código generado en entorno aislado; el modelo está pensado para oMLX en macOS y no se garantiza su funcionamiento en otros runtimes.
- Dependencia de configuración: requiere ajustes específicos (PLE residente, chunks de 4.096, caché de prefijo SSD) y desactivar ANE, offload de expertos, compresión KV y DFlash para el rendimiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YCF-AI/Qwen4-35B-A3B-oQ4e-MTP-M1-Ultra
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Referencia de abliteration: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Backbone cuantizado: https://huggingface.co/youtonghy/Huihui-Qwen4-35B-A3B-abliterated-oQ4e-mtp
- Donante MTP: https://huggingface.co/mlx-community/Qwen4-35B-A3B-oQ4e-mtp

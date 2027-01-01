# Paysnatal/Hy-MT3-1.8B-4bit

## Resumen

Hy-MT3-1.8B-4bit es una conversión comunitaria a formato MLX en cuantización de 4 bits del modelo de traducción tencent/Hy-MT3-1.8B, publicada por el usuario Paysnatal. Está pensada para ejecutar traducción automática en local sobre Apple Silicon (Mac), integrada en la aplicación SaidIn. La conversión cuantiza las 225 matrices bidimensionales del checkpoint original a 4 bits con cuantización afín y tamaño de grupo 64, manteniendo los parámetros de normalización en BF16.

El modelo deriva de la arquitectura hunyuan_v1_dense (densa, no MoE) de Tencent, con aproximadamente 1.800 millones de parámetros según el nombre del checkpoint. El repositorio ocupa 1,0 GB, coherente con una representación de 4 bits del modelo original. No se ha realizado ajuste fino ni entrenamiento adicional: es una conversión mecánica sin mejoras de calidad declaradas.

Su relevancia es práctica: permite ejecutar un modelo de traducción de 1,8B en memoria unificada de equipos Mac con la librería MLX, sin depender de servicios en la nube. La licencia Apache 2.0 facilita el uso comercial, aunque el autor advierte de que es una versión independiente no respaldada por Tencent. El recuento de descargas (39) y likes (0) indica una adopción muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | hunyuan_v1_dense (transformer denso) |
| Parametros totales | ~1,8B (según nombre del checkpoint; recuento no verificado) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afín (affine), group size 64; normalización en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia hunyuan_v1_dense de Tencent, una arquitectura transformer densa de aproximadamente 1,8B parámetros orientada a traducción automática. Esta versión concreta no añade entrenamiento: el autor indica explícitamente que no hubo ajuste fino ni entrenamiento adicional.

La conversión se realizó con MLX 0.30.6 aplicando cuantización afín con tamaño de grupo 64 a las 225 matrices bidimensionales del checkpoint BF16 original (revisión 57bf8ed7fc31768b33da091fdfe0bd018d94567e). Se preservaron los parámetros de normalización en BF16, se añadieron los ajustes de cuantización a config.json y se adaptó tokenizer_config.json para el backend tokenizers; el tokenizador, la plantilla de chat y la configuración de generación no se modificaron. No hay más detalles sobre datos de entrenamiento, RLHF o innovaciones técnicas disponibles en la información proporcionada.

## Capacidades

- Traducción automática de texto (pipeline_tag: translation), siguiendo el prompt de traducción Hy-MT3 del modelo original.
- Compatible con el runtime MLX HunYuanDenseV1 usando el tokenizador y la plantilla de chat suministrados.
- Ejecución en local en Apple Silicon mediante la librería MLX.
- El resto de capacidades (tool calling, agentes, razonamiento multi-paso, multilingüismo detallado) no está documentado en la información disponible; se remite a la model card del modelo original tencent/Hy-MT3-1.8B.

## Casos de uso

- Traducción integrada en aplicaciones de escritorio para Mac: el modelo puede embeberse en una app (como SaidIn) para traducir texto en local con MLX, sin enviar datos a servicios externos.
- Traducción privada de documentos sensibles: al ejecutarse íntegramente en el dispositivo, es adecuado para textos con datos personales o confidenciales que no deben salir del equipo.
- Traducción offline en portátiles Apple Silicon: con 1,0 GB de pesos, funciona sin conexión en MacBook con 8 GB o más de memoria unificada.
- Prototipado de pipelines de traducción: como repositorio de referencia para evaluar la cuantización 4 bits de un modelo de 1,8B en MLX antes de adoptar el modelo original.
- Traducción en entornos con restricciones de coste: Apache 2.0 y ejecución local eliminan costes por token de API.
- Evaluación reproducible: el autor proporciona SHA-256 del peso (f97304e9768fff5052717965f787af81f3336beaabd01d731f20761f4cf6968b), útil para validar despliegues internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 1,0 GB en pesos 4 bits; se requiere memoria adicional para overhead de ejecución (no cuantificada en la información disponible). No se infiere tamaño de pesos ni VRAM a partir del recuento de parámetros.
- GPU recomendadas: Apple Silicon (Macs con MLX); no se documentan requisitos para CUDA.
- Cabe en GPU de consumo: sí, está orientado a equipos Mac con memoria unificada; no hay datos sobre GPUs NVIDIA.
- Opciones de despliegue: MLX con runtime HunYuanDenseV1 compatible; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Paysnatal/Hy-MT3-1.8B-4bit | ~1,8B | no disponible | safetensors MLX 4 bits | Apache 2.0 | HF (39 descargas) |
| tencent/Hy-MT3-1.8B (original) | ~1,8B | no disponible | BF16 | no disponible en la ficha | HF |
| netprojects/Hy-MT3-1.8B-MLX-4bit | ~1,8B | no disponible | safetensors MLX 4 bits | no disponible en la ficha | HF |

Nota: el autor indica que el archivo de pesos de esta conversión es byte-idéntico al de netprojects/Hy-MT3-1.8B-MLX-4bit; ambas provienen del mismo checkpoint original. No se dispone de datos de rendimiento comparado.

## Limitaciones y advertencias

- Es una conversión comunitaria independiente: no está respaldada ni publicada por Tencent.
- No se declara mejora de calidad; la cuantización 4 bits puede introducir degradación respecto al modelo BF16 original (no medida en la información disponible).
- Idiomas soportados y contexto no documentados en esta ficha.
- Requiere un runtime MLX HunYuanDenseV1 compatible; no es directamente usable en otros ecosistemas.
- Riesgo de alucinación en traducción no evaluado; no hay benchmarks publicados.
- Alcance del recuento de parámetros sin verificar; no inferir tamaño ni VRAM a partir de él.
- Uso comercial permitido por Apache 2.0, pero sin garantía de autoría ni soporte del conversor comunitario.
- Fijar una revisión concreta del repositorio y verificar el SHA-256 del peso para despliegues reproducibles.

## Enlaces

- Modelo: https://huggingface.co/Paysnatal/Hy-MT3-1.8B-4bit
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Revisión del modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B/tree/57bf8ed7fc31768b33da091fdfe0bd018d94567e
- Conversión comunitaria equivalente: https://huggingface.co/netprojects/Hy-MT3-1.8B-MLX-4bit/tree/a572655f84438b228263a278e4da57e79c3a3806

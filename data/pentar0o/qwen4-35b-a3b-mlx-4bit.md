# Pentar0o/Qwen4-35B-A3B-MLX-4bit

## Resumen

Qwen4-35B-A3B-MLX-4bit es una cuantización a 4 bits en formato MLX del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario Pentar0o. Se trata de una conversión directa pensada para ejecutar el modelo en Apple Silicon (macOS) mediante la librería MLX, sin reentrenamiento ni modificaciones adicionales respecto al modelo original. El modelo base pertenece a la familia Qwen4 de Alibaba Cloud y, por su nomenclatura (35B-A3B), es un modelo de arquitectura Mixture of Experts (MoE) con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de gran tamaño en equipos Mac con memoria unificada de 48 GB o más, algo inviable con los pesos en precisión completa. El repositorio ocupa unos 32,2 GB e incluye los pesos cuantizados, el tokenizador en formato estándar (`tokenizer.json`, `vocab.json`, `merges.txt` y `chat_template.jinja`) y los pesos de visión del modelo original, aunque solo se ha probado la generación de texto.

La licencia es Apache 2.0, la misma que el modelo original, lo que facilita su uso comercial. Existen también variantes cuantizadas a 6 y 8 bits publicadas por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe), transformer; pesos de visión incluidos |
| Parametros totales | ~35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | ~3B (según nomenclatura A3B; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX); variantes 6-bit y 8-bit publicadas aparte |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tokenizer.json + vocab.json + merges.txt + chat_template.jinja |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts (tipo `qwen4_moe`), en la que solo una fracción de los parámetros se activa por token, lo que reduce el coste de inferencia frente a un modelo denso de tamaño equivalente. Esta ficha describe una cuantización: los pesos originales se convirtieron a MLX y se cuantizaron a 4 bits con `mlx_lm convert`, y el tokenizador se exportó a `tokenizer.json`. No hubo fine-tuning ni otras modificaciones.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. Tampoco se detallan innovaciones técnicas del modelo base (decodificación especulativa, atención lineal, etc.).

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, `conversational`).
- Pesos de visión incluidos en el repositorio, aunque solo se ha probado la generación de texto con estos archivos.
- Compatibilidad con plantilla de chat (`chat_template.jinja`).
- Carga directa en Swift mediante `mlx-swift-lm` y `swift-transformers`, sin código Python.
- Servido local mediante Tohru AI Engine con APIs compatibles con OpenAI y Anthropic.
- Soporte de tool calling, agentes, razonamiento matemático o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede servirse en `localhost:8090/v1` con Tohru AI Engine y consumirse desde clientes compatibles con OpenAI/Anthropic, aprovechando la memoria unificada de equipos con 48 GB o más para mantener conversaciones largas.
- Prototipado de aplicaciones de IA en Apple Silicon: al cargarse con `mlx-lm` o `mlx-swift-lm`, permite integrar generación de texto en apps nativas macOS/iOS sin depender de servidores en la nube.
- Evaluación de modelos MoE en local: útil para investigadores que quieran medir el comportamiento de un MoE de ~35B con ~3B activos en hardware de consumo Apple antes de desplegarlo en infraestructura mayor.
- Desarrollo de clientes Swift: el tokenizador en formato estándar y la compatibilidad con `swift-transformers` facilitan la integración en apps Swift sin capa Python.
- Experimentación con cuantización: al existir variantes 4-bit, 6-bit y 8-bit del mismo modelo, permite comparar el compromiso entre calidad y uso de memoria en un mismo entorno.
- Despliegue offline y privado: al ejecutarse íntegramente en local, es adecuado para escenarios con requisitos de privacidad donde no se pueden enviar datos a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el autor indica unos 30 GB en disco para los pesos 4-bit y recomienda 48 GB de memoria unificada en Mac o más.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior (el formato MLX está orientado a chips de Apple); no se indican GPUs NVIDIA.
- Cabe en consumer GPU: sí, en equipos Apple Silicon de gama alta con 48 GB o más de memoria unificada; no hay datos para GPUs de consumo NVIDIA en formato MLX.
- Opciones de despliegue: `mlx-lm` (CLI y Python), `mlx-swift-lm` + `swift-transformers` (Swift), Tohru AI Engine (app macOS con APIs OpenAI/Anthropic en `localhost:8090/v1`).
- Latencia y throughput: no disponible.
- Nota: el autor advierte que el soporte de Qwen 4 en `mlx-lm` y `mlx-swift-lm` es reciente y requiere versiones actualizadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Pentar0o/Qwen4-35B-A3B-MLX-4bit | ~35B totales / ~3B activos (no verificado) | no disponible | MLX 4-bit | Apache 2.0 | Hugging Face |
| Pentar0o/Qwen4-35B-A3B-MLX-6bit | ~35B / ~3B (no verificado) | no disponible | MLX 6-bit | Apache 2.0 | Hugging Face |
| Pentar0o/Qwen4-35B-A3B-MLX-8bit | ~35B / ~3B (no verificado) | no disponible | MLX 8-bit | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~35B / ~3B (no verificado) | no disponible | safetensors originales | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento para establecer comparativas cuantitativas con modelos de otras familias.

## Limitaciones y advertencias

- Solo se ha probado la generación de texto; los pesos de visión están incluidos pero su funcionamiento no está verificado.
- La cuantización a 4 bits puede degradar la calidad respecto al modelo original; se ofrecen variantes 6-bit y 8-bit como alternativa.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- El soporte de Qwen 4 en `mlx-lm` y `mlx-swift-lm` es reciente: versiones desactualizadas pueden fallar al cargar el modelo.
- El formato MLX está orientado a Apple Silicon; no es directamente portable a CUDA ni a llama.cpp sin conversión adicional.
- No hay información sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo `LICENSE` del repositorio.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de validación.

## Enlaces

- Hugging Face: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante 6-bit: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-6bit
- Variante 8-bit: https://huggingface.co/Pentar0o/Qwen4-35B-A3B-MLX-8bit
- MLX: https://github.com/ml-explore/mlx
- mlx-swift-lm: https://github.com/ml-explore/mlx-swift-lm
- Tohru AI Engine: https://r0o.wtf/tohru-engine/

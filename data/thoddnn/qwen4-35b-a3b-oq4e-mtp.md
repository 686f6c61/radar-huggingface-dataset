# thoddnn/Qwen4-35B-A3B-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-oQ4e-mtp es una cuantización mixta en formato MLX del modelo Qwen4-35B-A3B, un modelo de lenguaje y visión con arquitectura de mezcla de expertos (MoE) desarrollado por Alibaba Qwen. El checkpoint original combina 35.000 millones de parámetros en el backbone lingüístico con 3.000 millones activos por token, e incorpora un codificador de visión, un módulo de predicción multi-token (MTP) y una tabla de embeddings n-gram de 20.480 millones de parámetros. La versión aquí descrita ha sido cuantizada por el usuario thoddnn mediante la herramienta oQ de oMLX (v0.8.5) con precisión mixta y redondeo oQe.

El resultado es un checkpoint de 56.823 millones de parámetros lógicos almacenados en 32,8 GiB, con una media efectiva de 4,958 bits por peso en el conjunto completo y 4,797 bits por peso en el backbone lingüístico. La cuantización asigna bits según la sensibilidad medida de cada capa: la mayor parte del backbone queda en 4 bits afín con grupo 64, mientras que capas sensibles reciben 6 u 8 bits, y el codificador de visión y las escalas se mantienen en BF16. La tabla n-gram se cuantiza por su propia política a un mínimo de 4 bits.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal MoE de 35B en hardware Apple Silicon con MLX, algo inviable con los pesos originales en BF16. El autor advierte que el modelo requiere Trust Remote Code porque el tokenizador y el renderizado de chat ejecutan código Python incluido en el repositorio. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con Gated DeltaNet, Qwen Sparse Attention (QSA), Gated Residual streams, vision encoder y modulo MTP; cuantizacion mixta MLX (oQ4e) |
| Parametros totales | 56.823.261.843 (logicos); backbone linguistico 35.038B, n-gram 20.480B, vision encoder 0.447B, MTP head 0.859B |
| Parametros activos | 3B (backbone MoE, segun el modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit afín grupo 64, 6-bit afín grupo 64, 8-bit afín grupo 64 y 128, BF16, n-gram 4-bit afín grupo 32; media efectiva 4,958 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 35,2 GB / 32,8 GiB en repo |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. Su arquitectura combina Gated DeltaNet con Qwen Sparse Attention (QSA) y flujos residuales con compuerta (Gated Residual streams), e integra un codificador de visión para entrada image-text-to-text, un módulo de predicción multi-token (MTP) y una tabla de embeddings n-gram de 20.480 millones de parámetros que actúa como memoria asociativa. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

La cuantización oQ4e, aplicada por thoddnn con oMLX v0.8.5, asigna bits según la sensibilidad medida de cada capa y redondea cada grupo con una matriz de importancia (1024 muestras x 512 tokens) y un reajuste de escala y sesgo por mínimos cuadrados ponderados. Las escalas, sesgos y tensores no cuantizados, incluido el codificador de visión, se almacenan en BF16. La tabla n-gram se cuantiza fuera del presupuesto de bits de los pesos residentes, con un mínimo de 4 bits, y puede mantenerse en SSD mediante la opción SSD N-gram Offload de oMLX, que lee solo las filas necesarias por token y reduce el uso de memoria a 22,4 GB / 20,9 GiB.

## Capacidades

- Generación de texto y razonamiento sobre el backbone MoE de 35B con 3B activos.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de visión de 0,447B parámetros.
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.
- Memoria asociativa n-gram de 20.480B parámetros para recuperación de patrones y secuencias.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint MLX de 32,8 GiB permite ejecutar un MoE multimodal de 35B en equipos con memoria unificada suficiente, usando la opción SSD N-gram Offload para bajar a 20,9 GiB más caché KV y buffers.
- Análisis de documentos con imágenes: el codificador de visión y el pipeline image-text-to-text permiten extraer información de capturas, diagramas o documentos escaneados combinándolos con texto.
- Asistentes conversacionales multimodales: la ventana de contexto y el renderizado de chat incluido en el repo permiten conversaciones multi-turno con entradas de imagen y texto.
- Prototipado de agentes con tool calling: si el modelo base lo soporta, el checkpoint puede integrarse en flujos de llamadas a funciones, aunque esta ficha no confirma dicha capacidad.
- Generación asistida por MTP: el módulo de predicción multi-token acelera la decodificación en escenarios de generación larga, útil en resúmenes o traducción por lotes.
- Recuperación aumentada con memoria n-gram: la tabla de 20.480B parámetros actúa como memoria asociativa para tareas de completado y recuperación de patrones frecuentes.
- Investigación en cuantización: sirve como referencia para estudiar el impacto de la cuantización mixta oQ4e en un MoE multimodal, comparando con el modelo base en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 35,2 GB / 32,8 GiB con la tabla n-gram en memoria; 22,4 GB / 20,9 GiB con SSD N-gram Offload activado. Hay que sumar caché KV y buffers de ejecución.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de al menos 32 GiB para el modo completo y 24 GiB para el modo con offload; no se especifican modelos concretos de Apple.
- GPU NVIDIA: no disponible; el formato es MLX, orientado a Apple Silicon, por lo que no se contempla despliegue en A100, H100 o RTX 4090 sin conversión.
- Opciones de despliegue: oMLX (v0.8.5 o superior) con la librería mlx; requiere Trust Remote Code activado por el tokenizador y el renderizado de chat en Python.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ4e-mtp | 56,8B logicos (35B backbone + 20B n-gram) | no disponible | Apache 2.0 | safetensors MLX | Cuantizacion mixta 4,958 bits/peso, vision + MTP |
| Qwen4-35B-A3B (base) | 35B backbone + n-gram + MTP | no disponible | Apache 2.0 | safetensors BF16 | Modelo original sin cuantizar; mayor huella de memoria |
| Alternativas MLX de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la información proporcionada |

## Limitaciones y advertencias

- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan código Python del repositorio, lo que implica revisar y confiar en el código antes de cargar el modelo.
- Cuantización con pérdida: la media de 4,958 bits/peso introduce degradación respecto al BF16; capas sensibles se han preservado en 6 u 8 bits, pero no hay benchmarks que cuantifiquen la pérdida.
- Memoria elevada: 32,8 GiB en modo completo más caché KV y buffers; en equipos de 32 GiB puede haber presión de memoria.
- Solo MLX: el formato safetensors MLX no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI sin conversión.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingüe.
- Sesgos y alucinaciones: no disponible información específica; se aplican los riesgos habituales del modelo base.
- Contexto: no disponible; no se puede planificar el diseño de prompts largos.
- Uso comercial: permitido bajo Apache 2.0, pero conviene verificar la licencia del modelo base y el cumplimiento del código de Trust Remote Code.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay validación comunitaria del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thoddnn/Qwen4-35B-A3B-oQ4e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oQ / oMLX: https://github.com/jundot/omlx
- Pull request oQe: https://github.com/jundot/omlx/pull/4930
- Pull request refinamiento de redondeo oQe: https://github.com/jundot/omlx/pull/5292

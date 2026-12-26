# Outlier-Ai/QwQ-32B-MLX-4bit

## Resumen

QwQ-32B-MLX-4bit es una conversion cuantizada a 4 bits en formato MLX del modelo de razonamiento QwQ-32B de Qwen, publicada por Outlier-Ai para su ejecucion local en hardware Apple Silicon. El modelo base es un transformer de 32.800 millones de parametros (segun la nomenclatura del modelo original) especializado en razonamiento con cadena de pensamiento, pensado para tareas de matematicas, logica y resolucion de problemas multi-paso.

La relevancia de esta conversion radica en que permite ejecutar un modelo de razonamiento de 32B en Macs con memoria unificada, sin conexion a la nube y con cuantizacion de 4 bits para reducir la huella de memoria. El repositorio pesa 18,4 GB, lo que refleja el coste aproximado en disco de los pesos cuantizados. La licencia Apache 2.0 del modelo original se mantiene, lo que facilita el uso comercial y la modificacion.

Cabe senalar que la model card indica explicitamente que esta conversion no se distribuye dentro de la aplicacion Outlier y que los numeros mencionados provienen de experimentos internos, no de pruebas de lanzamiento. El modelo tiene un uso muy limitado en el momento de la ficha (65 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen2/QwQ) con modo de razonamiento con cadena de pensamiento |
| Parametros totales | 32B (segun el nombre del modelo; no disponible el recuento exacto verificado) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX), con etiqueta 4-bit/4bit |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl |
| Licencia | apache-2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx |

## Arquitectura y entrenamiento

El modelo es una conversion cuantizada del Qwen/QwQ-32B original. La arquitectura corresponde a la familia Qwen2 con un modo de razonamiento que genera cadena de pensamiento antes de responder, tal y como reflejan las etiquetas "chain-of-thought", "reasoning" y "thinking". La cuantizacion a 4 bits en formato MLX reduce el tamaño de los pesos para su ejecucion en Apple Silicon mediante Metal.

Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO, innovaciones tecnicas) no estan disponibles en la informacion proporcionada. La model card de esta conversion solo documenta el proceso de cuantizacion y el uso con mlx-lm, no el entrenamiento del modelo original.

## Capacidades

- Generacion de texto y razonamiento explicito con cadena de pensamiento (etiquetas think).
- Resolucion de problemas matematicos, logicos y de palabras, segun los ejemplos de la model card (problemas de maquinas, cuadriculas logicas, problemas de trenes).
- Conversacion multi-turno en modo chat/conversacional.
- Soporte multilingue en 15 idiomas declarados (incluido espanol, frances, aleman, chino, japones, coreano, arabe, etc.).
- Ejecucion local y offline en hardware Apple Silicon (M1, M2, M3, M4), sin cloud.
- No se documenta soporte de tool calling, function calling, vision, audio ni agentes en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico local: el modelo puede resolver problemas de algebra y aritmetica razonando paso a paso, util para asistencia en estudio o validacion de calculos en un Mac sin conexion.
- Logica y rompecabezas: adecuado para tareas de deduccion como cuadriculas logicas o problemas de asignacion, gracias a su modo de cadena de pensamiento.
- Asistente de programacion offline: para desarrolladores que trabajan en entornos sin red o con requisitos de privacidad, puede generar y revisar codigo de forma local en Apple Silicon.
- Prototipado de aplicaciones de IA privadas: permite integrar un modelo de 32B en aplicaciones de escritorio para Mac sin enviar datos a servidores externos.
- Educacion y tutoria: puede explicar razonamientos intermedios en varios idiomas, util en plataformas de aprendizaje local.
- Investigacion sobre cuantizacion: sirve como referencia para evaluar la perdida de calidad de un modelo de razonamiento al cuantizarlo a 4 bits en MLX.
- Procesamiento de documentos en idiomas multiples: con soporte declarado para 15 idiomas, puede usarse en tareas de resumen o analisis de texto localizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 18,4 GB en pesos cuantizados a 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada mas el margen para la cache KV y el contexto. (Estimacion basada en el tamaño del repo, no en datos de produccion.)
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4) con Metal, segun las etiquetas del modelo. No esta disenado para GPUs NVIDIA.
- Cabe en Mac consumer: si, en Macs con memoria unificada suficiente (los modelos M1/M2/M3/M4 con configuraciones altas de RAM, como Mac Studio o MacBook Pro con 32 GB o mas); no se garantiza en equipos con 16 GB.
- Opciones de despliegue: mlx-lm (libreria declarada para cargar el modelo), ejecucion via `python -m mlx_lm.generate`. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Outlier-Ai/QwQ-32B-MLX-4bit | 32B (4 bits) | No disponible | Apache 2.0 | Hugging Face (MLX) |
| Qwen/QwQ-32B (base) | 32B | No disponible | Apache 2.0 | Hugging Face |
| Outlier-Ai/Outlier-Quick-26B-MLX-4bit | 26B | No disponible | No disponible | Hugging Face (MLX) |
| Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit | 30B (MoE) | No disponible | No disponible | Hugging Face (MLX) |

La comparativa de rendimiento no esta disponible: no hay benchmarks publicados en la informacion proporcionada para esta conversion ni para los modelos citados en la model card.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad del razonamiento respecto al modelo base en tareas complejas, y no se han publicado evaluaciones de esa perdida.
- Riesgo de alucinacion inherente a los modelos de lenguaje y especialmente en tareas matematicas o logicas si la cadena de pensamiento es incorrecta.
- No se dispone de datos sobre la longitud de contexto efectiva ni sobre el rendimiento en los idiomas declarados.
- La model card aclara que no se distribuye dentro de la aplicacion Outlier y que los numeros mencionados son de experimentos internos, no de pruebas de lanzamiento, por lo que no deben tomarse como resultados verificados.
- Uso comercial: la licencia Apache 2.0 del modelo base permite uso comercial, aunque conviene revisar la model card del modelo original para condiciones adicionales.
- Solo es ejecutable en Apple Silicon; no hay soporte documentado para GPU NVIDIA ni para despliegue en servidor con vLLM o TGI.
- El aviso de la model card sobre la aplicacion Outlier y sus ofertas (descuentos, precios) es contenido promocional del autor y no afecta al uso del modelo en si.

## Enlaces

- Hugging Face: https://huggingface.co/Outlier-Ai/QwQ-32B-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/QwQ-32B
- Aplicacion Outlier: https://outlier.host/?utm_source=huggingface&utm_medium=modelcard
- Datos y benchmarks de Outlier: https://outlier.host/data/?utm_source=huggingface&utm_medium=modelcard
- Otras conversiones del autor:
  - https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Qwen2.5-Coder-7B-Instruct-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
  - https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit

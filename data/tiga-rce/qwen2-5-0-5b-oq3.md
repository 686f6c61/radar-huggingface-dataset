# TiGa-RCE/Qwen2.5-0.5B-oQ3

## Resumen
Qwen2.5-0.5B-oQ3 es una cuantizacion mixta del modelo Qwen2.5-0.5B de Alibaba, publicada por el usuario TiGa-RCE en Hugging Face. Se trata de un checkpoint de 494.032.768 parametros (0,494B) almacenado en formato MLX con precision mixta generada mediante la herramienta oQ (oMLX v0.8.6rc1), que combina capas en 3, 4, 5 y 6 bits con un promedio efectivo de 3,802 bits por peso. El resultado ocupa apenas 0,219 GiB en disco.

El modelo hereda la arquitectura Qwen2 del original (transformer decoder-only con atencion por grupos y RoPE), pero no anade capacidades nuevas: es una reempaquetado orientado a inferencia eficiente en hardware Apple Silicon a traves de MLX. Su relevancia es practica: permite ejecutar un modelo de 0,5B con un consumo minimo de memoria en Macs y otros dispositivos compatibles con MLX, algo util para prototipado rapido, pruebas en local y despliegues de baja latencia.

La ficha se basa unicamente en los metadatos y la model card disponibles en el repositorio, que es de creacion reciente y no incluye informacion sobre licencia, idiomas ni benchmarks. Cualquier dato no publicado se marca como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizacion mixta MLX |
| Parametros totales | 494.032.768 (0,494B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3-bit (71,27%), 4-bit (27,56%), 5-bit (1,05%), 6-bit (0,12%), BF16 (0,01%); promedio efectivo 3,802 bits/peso, grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (MLX, cuantizado) |

## Arquitectura y entrenamiento
El checkpoint deriva del Qwen2.5-0.5B original, un transformer decoder-only de la familia Qwen2 con atencion causal estandar y normalizacion RMSNorm. No se ha reentrenado: la model card solo documenta el proceso de cuantizacion. Este se realizo con oQ (oMLX v0.8.6rc1), que aplica cuantizacion de precision mixta por tensor: la mayor parte de los pesos (71,27%) queda en 3 bits, un 27,56% en 4 bits, y una fraccion residual en 5 y 6 bits para preservar capas sensibles. Todos los grupos usan tamano 64.

No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens, ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales mas alla de la propia cuantizacion mixta. El checkpoint se actualizo el 2026-12-09 con una nueva re-cuantizacion, por lo que copias anteriores pueden diferir.

## Capacidades
- Generacion de texto autoregresiva en el estilo del Qwen2.5-0.5B original.
- Razonamiento basico y respuesta a preguntas simples, limitado por el tamano de 0,5B.
- Generacion de codigo y matematicas a nivel introductorio (capacidad heredada del modelo base, no verificada en esta cuantizacion).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (el modelo base Qwen2.5 es multilingue, pero la model card no lo confirma para este checkpoint).
- Capacidades especiales (vision, audio, thinking mode): no disponible.

## Casos de uso
- Prototipado rapido en Mac: ejecutar el modelo con MLX en un MacBook para validar pipelines de generacion de texto sin consumir apenas memoria (0,219 GiB en disco).
- Pruebas de integracion en CI: usar el checkpoint como modelo ligero en tests automatizados de pipelines de NLP, ya que su tamano minimiza el tiempo de carga.
- Generacion de texto en dispositivos con recursos limitados: escenarios donde no cabe un modelo mayor y se necesita una respuesta aceptable con baja latencia.
- Educacion y experimentacion: estudiar el efecto de la cuantizacion mixta comparando este checkpoint con el Qwen2.5-0.5B original en tareas controladas.
- Clasificacion y etiquetado simple: usar el modelo como base para tareas de extraccion o categorizacion de texto corto en local.
- Demos offline: aplicaciones de escritorio o notebooks que requieran un modelo generativo sin conexion y con huella de memoria minima.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 0,22 GiB para los pesos en disco; en memoria, el consumo ronda los 0,5-1 GB incluyendo overhead de runtime MLX.
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) por el soporte nativo de MLX. En GPUs NVIDIA no es directamente compatible sin conversion.
- Cabe en cualquier consumer GPU con al menos 1 GB de memoria libre, aunque el formato MLX esta pensado para Apple Silicon.
- Opciones de despliegue: MLX (libreria oficial), mlx-lm para inferencia; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en este checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen2.5-0.5B-oQ3 (este) | 0,494B | no disponible | Mixta 3,802 bits | no disponible | MLX safetensors |
| Qwen2.5-0.5B original | 0,494B | 32.768 tokens (segun model card oficial) | BF16 | Apache 2.0 (segun model card oficial) | safetensors |
| Qwen2.5-0.5B-Instruct | 0,494B | 32.768 tokens (segun model card oficial) | BF16 | Apache 2.0 (segun model card oficial) | safetensors |

Nota: los datos del modelo original e Instruct provienen de la documentacion publica de Qwen y no de la informacion proporcionada en esta ficha; se incluyen como referencia de categoria. No se dispone de benchmarks comparativos para este checkpoint cuantizado.

## Limitaciones y advertencias
- La licencia no esta declarada en el repositorio, lo que impide confirmar si el uso comercial esta permitido; conviene verificar la licencia del Qwen2.5-0.5B original (Apache 2.0) antes de usarlo en produccion.
- Al ser una cuantizacion a 3,802 bits de media, es esperable una perdida de calidad frente al modelo en BF16, especialmente en tareas de razonamiento y generacion de codigo; no se han publicado evaluaciones que la cuantifiquen.
- El modelo base de 0,5B tiene capacidad limitada para razonamiento complejo y puede alucinar con facilidad en dominios especializados.
- No hay informacion sobre sesgos, idiomas soportados ni contexto maximo en este checkpoint.
- El formato MLX limita su uso a entornos Apple Silicon; no es portable directamente a CUDA sin conversion.
- El repositorio tiene 0 descargas y 0 likes, y fue creado recientemente; no hay evidencia de validacion por la comunidad.
- La model card indica que se re-cuantizo el 2026-12-09; copias anteriores pueden tener pesos distintos.

## Enlaces
- Hugging Face: https://huggingface.co/TiGa-RCE/Qwen2.5-0.5B-oQ3
- Repositorio de oQ/oMLX: https://github.com/jundot/omlx
- Modelo base Qwen2.5-0.5B (referencia): https://huggingface.co/Qwen/Qwen2.5-0.5B
- Documentacion de MLX: https://github.com/ml-explore/mlx

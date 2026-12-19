# ukisai/Swift-Inkling-2-Mini-MLX-4bit

## Resumen

Swift-Inkling-2-Mini-MLX-4bit es la version cuantizada en formato MLX de Swift Inkling 2 Mini, un modelo multimodal de tipo image-text-to-text derivado por UkisAI a partir de Inkling 2 Mini de Thinking Machines. Su propuesta principal es la eficiencia en razonamiento: segun la model card, reduce el numero de tokens de pensamiento en un 58,6% respecto al modelo base manteniendo una perdida inferior al 1% en rendimiento, lo que se traduce en una aceleracion de hasta x2,4 en varias tareas.

Esta variante concreta aplica cuantizacion affine de 4 bits (group size 64) sobre los pesos no expertos, en formato nativo MLX y con pesos safetensors, pensada para ejecucion en hardware Apple Silicon. El modelo base se entrena mediante una metodologia que identifica tokens asociados a "sobrepensamiento patologico" y los penaliza sin recompensar directamente trazas mas cortas, seguida de destilacion on-policy contextual.

Es relevante para desarrolladores que despliegan modelos de razonamiento en Mac o entornos Apple, ya que combina una reduccion sustancial de tokens de thinking con un formato de cuantizacion listo para `mlx-lm`, y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (pipeline image-text-to-text); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine, group size 64 (pesos no expertos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato nativo MLX) |

## Arquitectura y entrenamiento

El modelo es un derivado de Inkling 2 Mini (Thinking Machines) orientado a reducir el coste de razonamiento. Segun la model card, el entrenamiento de Swift Inkling 2 Mini se basa en identificar que tokens estaban vinculados a sobrepensamiento patologico y penalizarlos, sin recompensar directamente la longitud de razonamiento. Con esa premisa se entreno un modelo que despues actuo como profesor en un proceso de destilacion on-policy contextual, lo que produce trazas de razonamiento comprimidas manteniendo la precision.

La model card reporta tambien menos errores de sobrepensamiento, entendidos como bucles de razonamiento sin salida. Esta version MLX-4bit aplica cuantizacion affine de 4 bits con group size 64 a los pesos no expertos del modelo base, preservando el pipeline multimodal image-text-to-text. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento con trazas de pensamiento comprimidas (etiquetas think), con un 58,6% menos de tokens de thinking que el modelo base.
- Procesamiento multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Razonamiento de codigo: la demo de la model card utiliza un prompt de LiveCodeBench v6.
- Conversacion multi-turno (tag conversational).
- Reduccion de bucles de razonamiento sin salida respecto al modelo base.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible.

## Casos de uso

- Asistente de programacion en local sobre Mac: el modelo puede resolver problemas de codigo estilo LiveCodeBench con trazas de razonamiento mas cortas, lo que reduce latencia y coste por consulta en un entorno de desarrollo con Apple Silicon.
- Despliegue de inferencia en portatiles Apple: al estar en formato MLX 4-bit, se puede ejecutar con `mlx-lm` directamente en memoria unificada de un Mac, sin necesidad de GPU dedicada.
- Analisis de imagenes con explicacion razonada: el pipeline image-text-to-text permite describir o interpretar imagenes acompanadas de una cadena de razonamiento, util en herramientas de accesibilidad o revision de capturas.
- Prototipado de agentes con presupuesto de tokens ajustado: la reduccion del 58,6% en tokens de pensamiento abarata pipelines multi-paso donde cada llamada al modelo genera razonamiento intermedio.
- Evaluacion comparativa de tecnicas de compresion de razonamiento: investigadores pueden usar este modelo como referencia para medir el impacto de penalizar tokens de sobrepensamiento frente al modelo base Inkling 2 Mini.
- Chat conversacional multimodal en aplicaciones de escritorio: el tag conversational y el soporte de imagenes permiten integrarlo en asistentes de escritorio para Mac con conversaciones multi-turno.
- Generacion de codigo en entornos con restricciones de latencia: la aceleracion reportada de hasta x2,4 en varias tareas lo hace adecuado para completado de codigo interactivo donde el tiempo de respuesta es critico.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa entre Inkling 2 Mini (base) y Swift Inkling 2 Mini con protocolos de evaluacion guardados en el repositorio `UkisAI/Benchmark_configs`, promediando cinco semillas (0-4) por modelo. Los resultados principales son en BF16 y los cuantizados aparecen en una seccion aparte. Sin embargo, los valores numericos de esa tabla no estan disponibles en la informacion proporcionada (la tabla aparece truncada), por lo que no se pueden reproducir cifras concretas.

Datos cuantitativos si disponibles en la model card:

| Metrica | Valor |
|---|---|
| Reduccion de tokens de thinking | 58,6% menos que Inkling 2 Mini |
| Perdida de rendimiento | inferior al 1% |
| Aceleracion | hasta x2,4 en varias tareas |
| Protocolo de evaluacion | 5 semillas (0-4), BF16 y cuantizado |

## Requisitos de hardware

- VRAM estimada: no disponible. El tamano del repositorio es de 17,3 GB, pero la model card advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: el formato es MLX, orientado a Apple Silicon (chips M-series con memoria unificada). No se indican GPU NVIDIA recomendadas.
- Cabe en consumer GPU: si, en equipos Apple Silicon con memoria unificada suficiente para alojar los pesos 4-bit y el contexto; la cifra exacta no esta disponible.
- Opciones de despliegue: `mlx-lm` (libreria declarada en la model card). Existen variantes del modelo base en safetensors y GGUF publicadas por el mismo autor, utiles para otros runtimes, pero esta version concreta es MLX.
- Latencia y throughput: no disponibles de forma absoluta; la model card solo reporta una aceleracion relativa de hasta x2,4 frente al modelo base en varias tareas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swift-Inkling-2-Mini-MLX-4bit | no disponible | no disponible | Razonamiento comprimido, multimodal, MLX 4-bit | Apache 2.0 | Hugging Face (ukisai) |
| Inkling 2 Mini (base) | no disponible | no disponible | Razonamiento multimodal original | no disponible | Hugging Face (thinkingmachines) |
| Swift-Inkling-2-Mini (safetensors) | no disponible | no disponible | Mismo modelo, pesos sin cuantizar MLX | Apache 2.0 | Hugging Face (ukisai) |
| Swift-Inkling-2-Mini-GGUF | no disponible | no disponible | Misma familia en formato GGUF | no disponible | Hugging Face (ukisai) |

La comparativa se limita a variantes de la misma familia porque no se dispone de datos de modelos externos comparables en la informacion proporcionada. Frente a Inkling 2 Mini, la diferencia clave es la reduccion del 58,6% en tokens de thinking con menos del 1% de perdida; frente a las variantes safetensors y GGUF del mismo autor, cambia el formato de pesos y el runtime objetivo (MLX frente a otros).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no se reportan tasas especificas; al ser un modelo de razonamiento con trazas comprimidas, conviene validar salidas en tareas de alta precision.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles, lo que impide garantizar cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar el archivo LICENSE enlazado en el repositorio y las condiciones del modelo base Inkling 2 Mini.
- La cuantizacion 4-bit affine introduce perdida adicional frente a BF16; la model card separa los resultados cuantizados de los BF16.
- El recuento de parametros no esta verificado y el tamano del repositorio (17,3 GB) no debe usarse para inferir requisitos de memoria.
- El formato MLX limita el despliegue a entornos Apple; para otros runtimes hay que usar las variantes safetensors o GGUF del mismo autor.
- No hay informacion sobre soporte de tool calling ni de agentes, relevante si se planea integrar en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-4bit
- Modelo base (safetensors): https://huggingface.co/ukisai/Swift-Inkling-2-Mini
- Variante GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-GGUF
- Variante GSQ-RCO GGUF: https://huggingface.co/ukisai/Swift-Inkling-2-GSQ-RCO-GGUF
- Modelo original Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Configuraciones de benchmark: https://github.com/UkisAI/Benchmark_configs
- Web del autor: https://ukisai.com
- Pagina de producto Swift: https://ukisai.com/products/swift
- Licencia: https://huggingface.co/ukisai/Swift-Inkling-2-Mini-MLX-4bit/blob/main/LICENSE

# Xylolabs/GLM-4.7-Flash-MLX-8bit

## Resumen

GLM-4.7-Flash-MLX-8bit es una cuantización de 8 bits en formato MLX del modelo zai-org/GLM-4.7-Flash, publicada por Xylolabs para su ejecución nativa en Apple Silicon. El modelo base pertenece a la familia GLM-4.7 de Zhipu AI (zai-org) y emplea una arquitectura de mezcla de expertos identificada en los metadatos como `glm4_moe_lite`. Con 29.943.393.920 parámetros totales y un peso de repositorio de 31,8 GB, esta variante está pensada específicamente para equipos Mac con memoria unificada de 48 GB o superior.

La relevancia de esta ficha reside en que traslada un modelo de escala cercana a los 30.000 millones de parámetros al ecosistema MLX, permitiendo inferencia local en hardware de consumo de Apple sin depender de GPUs dedicadas. La cuantización emplea cuantización afín de 8 bits con grupo de 64 (`g=64`) y mantiene normas, escalas y sesgos en BF16, lo que según la model card reduce la divergencia respecto a la referencia BF16 hasta una KL media de 0,030652 en WikiText-2 y un acuerdo top-1 del 93,69%.

El modelo se distribuye bajo licencia MIT, lo que facilita su uso comercial, y se acompaña de una variante de 4 bits (GLM-4.7-Flash-MLX-4bit) para equipos con menos memoria. No se han publicado en la información disponible detalles sobre el dataset de entrenamiento del modelo base ni sobre sus idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) GLM-4.7, identificada como `glm4_moe_lite` en los tags; transformer con capas MoE |
| Parametros totales | 29.943.393.920 (29,94 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | Contexto de ejecución recomendado por el autor: 32K tokens en todos los perfiles de hardware listados; la longitud de contexto nativa del modelo base no está disponible en la información proporcionada |
| Tipos de cuantizacion | 8 bits afín con grupo 64 (`g=64`), normas/escalas/sesgos en BF16; existe variante de 4 bits con mezcla 4/6/8 bits (OBS) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo base GLM-4.7-Flash es un transformer con arquitectura de mezcla de expertos (MoE), según se deduce del identificador de arquitectura `glm4_moe_lite` incluido en los tags del repositorio. No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineación en el modelo original.

La innovación técnica de esta publicación concreta es el proceso de cuantización: Xylolabs aplica cuantización afín de 8 bits con tamaño de grupo 64, manteniendo en BF16 las normas, escalas y sesgos. La model card indica que la calibración de la variante de 4 bits se realizó con OBS basado en Hessiano, y que ambas variantes se evaluaron frente a la referencia BF16 calculando la divergencia KL media y el acuerdo top-1 en WikiText-2 y en prosa reservada. No se documentan en la información disponible innovaciones adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional y de propósito general, según el pipeline declarado `text-generation` y la etiqueta `conversational`.
- Razonamiento y generación de código: capacidades heredadas del modelo base GLM-4.7-Flash, si bien no se detallan en la información proporcionada.
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponible; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.
- Ejecución local en Apple Silicon mediante la librería MLX, con contexto de 32K tokens según las recomendaciones del autor.

## Casos de uso

- Asistente de desarrollo en local sobre Mac: el modelo puede ejecutarse con `mlx_lm.generate` en un MacBook Pro o Mac Studio con 48 GB o más de memoria unificada, ofreciendo un asistente de código y texto sin enviar datos a servicios externos y con contexto de 32K tokens.
- Procesamiento de documentos largos en estación de trabajo Apple: con 32K tokens de contexto, resulta adecuado para resumir informes, contratos o documentación técnica de decenas de páginas en un flujo local.
- Prototipado de aplicaciones conversacionales: al estar bajo licencia MIT y en formato MLX, permite integrar un chatbot en aplicaciones macOS o iOS de investigación sin restricciones comerciales derivadas de la licencia.
- Evaluación de modelos MoE en hardware de consumo: sirve como banco de pruebas para estudiar el comportamiento de un MoE de ~30.000 millones de parámetros cuantizado a 8 bits en memoria unificada, comparando su fidelidad frente a BF16 mediante las métricas KL y top-1 publicadas.
- Generación de texto por lotes en Mac Studio: con 128 GB o 256 GB de memoria unificada, el modelo cabe holgadamente y puede emplearse para tareas de generación y transformación de texto en pipelines internos.
- Investigación en cuantización: la pareja 8 bits/4 bits del mismo modelo base permite comparar el impacto de la precisión en la calidad de salida dentro de un mismo entorno MLX, usando las métricas de la model card como referencia.
- Despliegue educativo y demos: al no requerir GPU dedicada, facilita talleres y demostraciones de modelos MoE de gran escala en equipos portátiles de gama alta.

## Benchmarks y rendimiento

La model card incluye métricas de fidelidad de cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.), que no están disponibles en la información proporcionada.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afín g=64, BF16 en normas/escalas/sesgos) | 31,82 GB | 0,030652 | 93,69% | 0,051276 | 94,25% |
| MLX 4-bit OBS (mixto 4/6/8 bits, g=64) | 18,38 GB | 0,058462 | 91,48% | 0,062533 | 92,36% |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 31,8 GB; el autor indica que la variante de 8 bits cabe en equipos con 48 GB de memoria unificada.
- Perfiles validados por el autor (todos con contexto de 32K tokens): MacBook Pro o Mac mini con 48 GB, MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB.
- GPU dedicadas (A100, H100, RTX 4090): no aplica; esta variante está empaquetada para MLX y Apple Silicon. No se documenta soporte para CUDA en la información disponible.
- Cabe en GPU de consumo: no aplica en el sentido tradicional; el equivalente es memoria unificada de Apple de 48 GB o más.
- Opciones de despliegue: `mlx_lm` (comando `mlx_lm.generate --model Xylolabs/GLM-4.7-Flash-MLX-8bit`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-4.7-Flash-MLX-8bit (esta ficha) | 29,94 mil millones | 32K (recomendado por el autor) | 8 bits MLX | MIT | Hugging Face, MLX |
| GLM-4.7-Flash-MLX-4bit | no disponible (repo de 18,38 GB) | 32K (recomendado por el autor) | 4/6/8 bits mixto MLX | MIT | Hugging Face, MLX |
| zai-org/GLM-4.7-Flash (base) | no disponible | no disponible | BF16 | no disponible en esta ficha | Hugging Face |

No se dispone en la información proporcionada de datos suficientes para comparar con alternativas de otros fabricantes (por ejemplo, otros MoE de ~30.000 millones de parámetros) en términos de rendimiento o contexto.

## Limitaciones y advertencias

- Modelo cuantizado: la cuantización a 8 bits introduce una divergencia medible frente a BF16 (KL de 0,030652 en WikiText-2 y 0,051276 en prosa reservada); para tareas sensibles a la precisión puede ser preferible el modelo base en BF16.
- Riesgo de alucinación: no se documenta en la información disponible ninguna evaluación específica de veracidad o tasa de alucinación.
- Sesgos conocidos: no disponibles; la model card no incluye análisis de sesgos.
- Idiomas: el repositorio no declara idiomas soportados, por lo que no puede confirmarse el rendimiento multilingüe.
- Contexto: el límite de 32K tokens es una recomendación de ejecución del autor para los perfiles de hardware listados; no se confirma si coincide con el contexto nativo del modelo base.
- Licencia: MIT, lo que permite uso comercial, pero conviene verificar la licencia del modelo base zai-org/GLM-4.7-Flash, que no se detalla en esta información.
- Compatibilidad: al ser un formato MLX, no es directamente utilizable en GPUs NVIDIA ni en los runners habituales de vLLM, llama.cpp u Ollama sin conversión adicional.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-8bit
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Variante de 4 bits: https://huggingface.co/Xylolabs/GLM-4.7-Flash-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq

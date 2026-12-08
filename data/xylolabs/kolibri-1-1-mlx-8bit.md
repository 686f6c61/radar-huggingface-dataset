# Xylolabs/Kolibri-1.1-MLX-8bit

## Resumen

Kolibri-1.1-MLX-8bit es una conversión cuantizada a 8 bits del modelo Aleph-Alpha/Kolibri-1.1, realizada por Xylolabs para su ejecución sobre MLX, el framework de Apple para silicio unificado. El modelo es de tipo mezcla de expertos (MoE) y cuenta con 75.112.646.912 parámetros totales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos de gran escala orientados a generación de texto y conversación.

La relevancia de esta ficha radica en que permite ejecutar un modelo de más de 75.000 millones de parámetros en hardware de Apple con memoria unificada, algo imposible con los pesos originales en BF16 en la mayoría de equipos de consumo. La cuantización a 8 bits reduce el repositorio a 79,9 GB, manteniendo una divergencia KL muy baja respecto a los pesos originales (0,037 en WikiText-2 y 0,030 en el conjunto de chat), con una concordancia top-1 superior al 92% en todos los conjuntos evaluados.

El modelo está pensado para flujos de trabajo en macOS con `mlx-lm`, soporta contextos de hasta 256K tokens según la tabla de hardware del autor y está disponible bajo licencia Apache 2.0. Sus idiomas declarados son alemán e inglés, lo que limita su uso directo en castellano sin evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer |
| Parametros totales | 75.112.646.912 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K (según tabla de hardware del autor) |
| Tipos de cuantizacion | 8 bits (esta versión); existe variante 4 bits del mismo autor |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, cuantizado para MLX |

## Arquitectura y entrenamiento

La información disponible confirma que se trata de un modelo MoE, tal y como indican las etiquetas de la model card y del repositorio. El modelo base es Aleph-Alpha/Kolibri-1.1, del que esta versión es una conversión cuantizada con relación `quantized`. No se dispone de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card de esta conversión no los incluye y no se ha proporcionado la del modelo original.

La innovación técnica principal de esta ficha es el proceso de cuantización a 8 bits realizado por Xylolabs sobre MLX, que preserva la fidelidad respecto a los pesos BF16 originales con una divergencia KL de 0,037 en WikiText-2, 0,030 en chat, 0,035 en held-out y 0,024 en alemán. La concordancia top-1 se mantiene por encima del 92% en todos los casos, lo que indica una degradación muy contenida para una reducción de precisión de 16 a 8 bits. No se documentan en la información disponible otras innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en alemán e inglés, con pipeline declarado `text-generation` y `conversational`.
- Razonamiento multi-turno gracias a la ventana de contexto de hasta 256K tokens indicada por el autor.
- Ejecución nativa en Apple Silicon mediante MLX, con comandos `mlx_lm.generate` y `mlx_lm.chat`.
- Cuantización 8 bits que permite desplegar el modelo en equipos con memoria unificada de 96 GB o superior.
- Soporte de `trust-remote-code` para cargar la implementación específica del repositorio.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Asistente conversacional local en macOS: con `mlx_lm.chat` y un Mac Studio de 96 GB o más, el modelo puede mantener conversaciones multi-turno en alemán e inglés sin conexión a servicios externos, aprovechando la ventana de 256K tokens para conservar historial largo.
- Procesamiento de documentos extensos en alemán: la ventana de contexto de 256K permite resumir o extraer información de contratos, informes técnicos o expedientes completos en una sola pasada, algo útil para despachos y departamentos legales que trabajen en alemán.
- Generación de código y explicaciones técnicas: aunque no se documenta un rendimiento específico en benchmarks de código, el modelo puede emplearse para autocompletar y explicar fragmentos en inglés dentro de entornos de desarrollo, siempre que se valide la calidad con evaluaciones propias.
- Investigación sobre cuantización: este repositorio sirve como referencia para estudiar la fidelidad de la cuantización 8 bits frente a BF16, ya que el autor publica métricas KL y top-1 desglosadas por conjunto (WikiText-2, chat, held-out y alemán).
- Despliegue en estaciones de trabajo Apple para prototipado: equipos con M5 Ultra y 96 GB pueden ejecutar el modelo en local para pruebas de concepto sin depender de GPUs dedicadas, reduciendo costes de infraestructura en fases tempranas.
- Evaluación comparativa de variantes 4 bits y 8 bits: el autor publica ambos repositorios con métricas, lo que permite a un equipo decidir qué compromiso entre tamaño (43,6 GB frente a 79,9 GB) y fidelidad (KL de 0,049 frente a 0,037) se ajusta a su presupuesto de memoria.
- Traducción y adaptación de contenido entre alemán e inglés: el modelo declara ambos idiomas y puede emplearse en pipelines de localización, con revisión humana obligatoria por el riesgo de alucinación inherente a los modelos generativos.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de la cuantización frente a los pesos BF16 originales, no benchmarks de tareas estándar como MMLU o HumanEval.

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Aleman KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 79,85 GB | 0,037269 | 92,94% | 0,030178 | 94,04% | 0,034909 | 92,49% | 0,024459 | 93,47% |
| MLX 4-bit | 43,61 GB | 0,049350 | 91,225% | 0,041060 | 92,373% | 0,047258 | 90,353% | 0,036535 | 91,765% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 79,9 GB para los pesos en 8 bits; se recomienda al menos 96 GB de memoria unificada para dejar margen al contexto y a la caché KV.
- Hardware validado por el autor: Mac Studio M5 Ultra con 96, 256 o 512 GB de memoria unificada; Mac Studio M5 Max con 128 GB; y Mac Studio M5 Max con 64 GB para la variante 4 bits (43,6 GB).
- GPU dedicadas: no se documenta soporte para CUDA ni ROCm en esta conversión, que está orientada exclusivamente a MLX y Apple Silicon.
- Cabe en GPU de consumo: no aplicable en el sentido tradicional; requiere Apple Silicon con memoria unificada alta, no cabe en una RTX 4090 de 24 GB.
- Opciones de despliegue: `mlx-lm` versión 0.32.2 o superior, con `mlx_lm.generate` y `mlx_lm.chat`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Kolibri-1.1-MLX-8bit (esta ficha) | 75,1B totales (MoE) | 256K | MLX safetensors 8 bits | Apache 2.0 | Hugging Face, 293 descargas |
| Kolibri-1.1-MLX-4bit | 75,1B totales (MoE) | 256K | MLX safetensors 4 bits | Apache 2.0 | Hugging Face, mismo autor |
| Aleph-Alpha/Kolibri-1.1 (original) | 75,1B totales (MoE) | no disponible | BF16 | Apache 2.0 | Hugging Face |

No se dispone de información sobre otros modelos comparables de la misma categoría (MoE de ~75B parámetros con contexto de 256K) en la documentación proporcionada, por lo que la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- Idiomas limitados a alemán e inglés: no se declara soporte de castellano, por lo que su uso en español requeriría evaluación empírica y probablemente ajuste fino.
- Riesgo de alucinación inherente a los modelos generativos; especialmente crítico en dominios legales, médicos o financieros sin verificación humana.
- La cuantización 8 bits introduce una divergencia medible (KL de 0,024 a 0,037 según conjunto) que puede afectar a tareas de alta precisión; el autor no documenta degradación por tarea.
- Dependencia exclusiva de MLX y Apple Silicon: no hay soporte documentado para CUDA, ROCm ni otras plataformas, lo que limita su uso en clústeres tradicionales.
- Requiere `trust-remote-code` para cargar la implementación, lo que implica ejecutar código del repositorio y exige revisión de seguridad previa en entornos de producción.
- Licencia Apache 2.0 con los términos de la model card original de Aleph-Alpha; conviene revisar el `NOTICE` y la licencia del modelo base antes de un uso comercial.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- El número de descargas (293) y la ausencia de likes sugieren una adopción todavía baja; conviene validar la calidad con pruebas propias antes de integrarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit
- Variante 4 bits: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Benchmarks completos: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq

# Xylolabs/Kolibri-1.1-MLX-4bit

## Resumen

Kolibri-1.1-MLX-4bit es una conversión cuantizada a 4 bits del modelo Aleph-Alpha/Kolibri-1.1, publicada por Xylolabs para su ejecución sobre MLX, el framework de Apple para inferencia en silicio unificado (chips de la familia M). No se trata de un modelo entrenado desde cero, sino de una distribución de pesos optimizada para hardware Apple, con 75.112.646.912 parámetros totales y una arquitectura de mezcla de expertos (MoE), según las etiquetas de la model card.

El modelo base lo desarrolla Aleph Alpha, y esta versión mantiene su licencia Apache 2.0, lo que permite uso comercial. Su interés práctico reside en que reduce el peso en disco a 43,6 GB (frente a los 79,85 GB de la variante MLX 8-bit) manteniendo una fidelidad alta respecto a los pesos originales en BF16: una divergencia KL de 0,049 y un 91,22 % de coincidencia top-1 en WikiText-2. Es, por tanto, una opción para desplegar un MoE de gran tamano en un Mac Studio de 64 GB de memoria unificada.

La relevancia actual es doble: por un lado, demuestra que la cuantización de 4 bits en MLX puede superar en fidelidad a otras conversiones comunitarias de 4 y 3 bits del mismo modelo base; por otro, ofrece una ventana de contexto de 256K tokens en hardware de sobremesa, algo poco habitual en modelos de este tamano. La model card está en inglés y el modelo declara soporte para alemán e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) según las etiquetas de la model card; detalles de capas y atención no disponibles |
| Parametros totales | 75.112.646.912 |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (según la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (esta versión); el autor publica también una variante de 8 bits |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | Apache 2.0, con los terminos de la model card del modelo original |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo es de tipo MoE y que procede del modelo Aleph-Alpha/Kolibri-1.1, del que esta versión es una conversión cuantizada, no un reentrenamiento. No se detallan en la model card el número de capas, la dimensión oculta, el número de expertos ni el número de parámetros activos por token. Tampoco se especifican los datos de entrenamiento del modelo base: número de tokens, composición del corpus, fases de RLHF o DPO, ni innovaciones como decodificación especulativa o atención lineal. Todos estos datos deben consultarse en la model card del modelo original.

La aportación técnica de Xylolabs se centra en el proceso de conversión y cuantización a MLX. La model card reporta métricas de fidelidad frente a los pesos BF16 originales en cuatro conjuntos de evaluación (WikiText-2, Chat, Held-out y alemán), con divergencia KL y coincidencia top-1. La variante de 4 bits ocupa 43,61 GB y la de 8 bits 79,85 GB. Se incluyen como referencia dos conversiones de terceros: una de 4 bits de tobiasoberrauch (42,32 GB) y una de 3 bits de here-be-dragons-ai (33,91 GB). El proceso exacto de cuantización (grupo de cuantización, calibración) no se detalla en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline declarado text-generation y etiqueta conversational.
- Razonamiento y generación de texto en alemán e inglés, los dos únicos idiomas declarados.
- Contexto largo de hasta 256K tokens, adecuado para documentos extensos y conversaciones con historial amplio.
- Ejecución local en Apple Silicon mediante mlx-lm, con comandos de generación y chat interactivo.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Procesamiento de documentos largos en local: con 256K tokens de contexto, el modelo puede resumir o extraer información de contratos, informes o expedientes completos sin fragmentación, ejecutándose íntegramente en un Mac Studio de 64 GB.
- Asistencia de escritura en alemán: generación y revisión de textos corporativos o técnicos en alemán, aprovechando que el modelo base está orientado a ese idioma y que la variante de 4 bits conserva un 91,77 % de coincidencia top-1 en el conjunto de evaluación alemán.
- Chatbot de atención al cliente bilingüe alemán-inglés: despliegue local con mlx_lm.chat para conversaciones multi-turno donde la privacidad de los datos impide usar APIs en la nube.
- Prototipado e investigación en estaciones de trabajo Apple: evaluación de un MoE de 75B parámetros en un equipo de sobremesa antes de decidir un despliegue en clúster, sin necesidad de GPUs dedicadas.
- Traducción y adaptación de contenido entre alemán e inglés: tareas de traducción asistida y localización dentro de un pipeline que ya corra sobre MLX.
- Generación de código y documentación técnica: el modelo base está pensado para generación de texto general; esta variante permite integrarlo en editores o scripts locales de macOS, aunque la calidad específica en código no está documentada en la información disponible.
- Bases de conocimiento internas: indexación y respuesta sobre corpus privados en alemán e inglés, con el contexto largo reduciendo la necesidad de recuperación externa.

## Benchmarks y rendimiento

La model card no publica resultados de MMLU, HumanEval, GSM8K ni benchmarks de conocimiento. Lo que sí reporta son métricas de fidelidad de la cuantización frente a los pesos BF16 originales:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Chat KL | Chat top-1 | Held-out KL | Held-out top-1 | Aleman KL | Aleman top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 4-bit (este modelo) | 43,61 GB | 0,049350 | 91,22 % | 0,041060 | 92,37 % | 0,047258 | 90,35 % | 0,036535 | 91,77 % |
| MLX 8-bit | 79,85 GB | 0,037269 | 92,94 % | 0,030178 | 94,04 % | 0,034909 | 92,49 % | 0,024459 | 93,47 % |
| tobiasoberrauch 4-bit | 42,32 GB | 0,102405 | 87,35 % | 0,082104 | 87,94 % | 0,090343 | 86,84 % | 0,077975 | 87,78 % |
| here-be-dragons-ai 3-bit | 33,91 GB | 0,088033 | 87,83 % | 0,067178 | 89,76 % | 0,092919 | 87,06 % | 0,071288 | 88,12 % |

La variante de 4 bits de Xylolabs obtiene una divergencia KL aproximadamente la mitad que la conversión de 4 bits de terceros y mejor que la de 3 bits, con un coste de tamano de solo 1,3 GB más respecto a la primera. No hay datos de latencia ni de throughput.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 43,6 GB para los pesos en 4 bits; se necesita margen adicional para el contexto KV, especialmente con ventanas de 256K.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card cita Mac Studio M5 Max con 64 GB para la variante de 4 bits a contexto completo de 256K.
- La variante de 8 bits (79,9 GB) requiere Mac Studio M5 Ultra con 96 GB o Mac Studio M5 Max/Ultra con 128 GB o más.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por esta conversión, que depende de MLX; el formato no es directamente compatible con vLLM, TGI ni llama.cpp.
- Cabe en GPU de consumo: no aplicable; MLX está orientado a silicio Apple, no a GPU discretas.
- Opciones de despliegue: mlx-lm 0.32.2 (comandos mlx_lm.generate y mlx_lm.chat), con --trust-remote-code.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano de pesos | Licencia | Plataforma |
|---|---|---|---|---|---|
| Kolibri-1.1-MLX-4bit (este) | 75,1B (MoE) | 256K | 43,61 GB | Apache 2.0 | MLX (Apple Silicon) |
| Kolibri-1.1-MLX-8bit | 75,1B (MoE) | 256K | 79,85 GB | Apache 2.0 | MLX (Apple Silicon) |
| tobiasoberrauch 4-bit | 75,1B (MoE) | no disponible | 42,32 GB | no disponible | no disponible |
| here-be-dragons-ai 3-bit | 75,1B (MoE) | no disponible | 33,91 GB | no disponible | no disponible |

Las tres alternativas son conversiones del mismo modelo base, por lo que la comparación relevante es de fidelidad y tamano, no de capacidades. No se dispone de información sobre modelos de otros autores con los que comparar en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Solo soporta alemán e inglés; no hay soporte declarado de castellano ni de otros idiomas.
- La cuantización a 4 bits introduce pérdida de fidelidad: 91,22 % de coincidencia top-1 en WikiText-2 frente a los pesos BF16, con divergencia KL de 0,049. Para tareas sensibles a la precisión puede ser preferible la variante de 8 bits.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan medidas específicas de mitigación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada; deben evaluarse en la model card del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se aplican además los términos de la model card del modelo original, que deben revisarse antes de un despliegue en producción.
- Dependencia de hardware Apple: no es ejecutable en GPUs NVIDIA ni en entornos x86 convencionales con las herramientas habituales (vLLM, llama.cpp, TGI).
- El contexto de 256K con 4 bits requiere hardware de 64 GB o más; en configuraciones menores habrá que reducir la ventana.
- No hay datos publicados de rendimiento en benchmarks de conocimiento o razonamiento, solo métricas de fidelidad de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Kolibri-1.1-MLX-4bit
- Modelo base: https://huggingface.co/Aleph-Alpha/Kolibri-1.1
- Repositorio de herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: no disponible enlace directo en la información proporcionada
- Paper, blog o demo: no disponibles en la información proporcionada

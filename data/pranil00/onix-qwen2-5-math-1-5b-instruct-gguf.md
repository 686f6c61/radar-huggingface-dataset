# pranil00/ONIX-Qwen2.5-Math-1.5B-Instruct-GGUF

## Resumen

ONIX-Qwen2.5-Math-1.5B-Instruct-GGUF es una cuantización en formato GGUF (concretamente Q5_K_M) del modelo Qwen2.5-Math-1.5B-Instruct, publicado por el usuario pranil00 bajo la etiqueta "ONIX Community". No se trata de un modelo entrenado desde cero, sino de una conversión de pesos del modelo base de Alibaba Qwen, especializado en razonamiento matemático y con instrucciones afinadas. El objetivo de esta publicación es ofrecer una versión ligera y ejecutable en hardware modesto, incluyendo Apple Silicon, mediante llama.cpp y Ollama.

El modelo base Qwen2.5-Math-1.5B-Instruct pertenece a la familia Qwen2.5-Math, diseñada para tareas de matemáticas, razonamiento simbólico y resolución de problemas paso a paso. Con aproximadamente 1.540 millones de parámetros, está pensado para despliegues en entornos con recursos limitados, donde un modelo mayor no sería viable. La cuantización Q5_K_M reduce el peso a unos 1,05 GB, manteniendo una calidad razonable respecto al original en fp16.

La relevancia de esta ficha radica en que permite evaluar rápidamente una opción práctica para integrar un modelo matemático pequeño en pipelines locales, sin depender de infraestructura en la nube. Sin embargo, la información publicada por el autor es mínima: no se detallan idiomas, benchmarks ni composición del dataset, por lo que muchas especificaciones quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen2.5-Math-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 (1,54 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF); el repo contiene únicamente esta cuantización |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo Qwen2.5-Math-1.5B-Instruct-Q5_K_M.gguf, ~1,05 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen2.5-Math-1.5B-Instruct, un transformer decoder-only con atención causal estándar, perteneciente a la familia Qwen2.5. El modelo base fue entrenado por Alibaba Qwen con un enfoque en razonamiento matemático, incluyendo ajuste de instrucciones (instruction tuning) y probablemente datos de cadena de pensamiento matemático, aunque la model card del repositorio no proporciona detalles sobre el número de tokens, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La contribución de esta publicación es exclusivamente la cuantización a Q5_K_M mediante llama.cpp, realizada según el autor en Apple Silicon Metal. No se documentan innovaciones técnicas adicionales, ni cambios en la arquitectura, ni procesos de entrenamiento propios. La conversión de tensores fue verificada con llama.cpp según la model card, pero no se aportan métricas de perplejidad ni comparaciones con el modelo original en fp16.

## Capacidades

- Generación de texto y razonamiento matemático: hereda las capacidades del modelo base Qwen2.5-Math-1.5B-Instruct, orientado a resolución de problemas aritméticos, algebraicos y de razonamiento paso a paso.
- Generación de código y matemáticas: el modelo base está especializado en matemáticas, por lo que se espera un rendimiento superior al de un modelo generalista del mismo tamaño en tareas cuantitativas, aunque no se aportan benchmarks que lo confirmen.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; la model card no especifica idiomas.
- Capacidades especiales (thinking mode, visión, audio): no disponible; no se mencionan en la documentación.

## Casos de uso

- Resolución de problemas matemáticos en local: el modelo puede emplearse para resolver ejercicios de álgebra, cálculo y aritmética en entornos sin conexión, gracias a su tamaño reducido y formato GGUF ejecutable con llama.cpp.
- Asistente educativo de matemáticas: integrado en una aplicación de escritorio o web local, puede guiar a estudiantes paso a paso en la resolución de problemas, siempre que se validen las respuestas por la tendencia a la alucinación de modelos pequeños.
- Generación de explicaciones matemáticas en documentación técnica: útil para redactar pasos intermedios en tutoriales o apuntes, con revisión humana posterior.
- Prototipado rápido en Apple Silicon: al haberse cuantizado en Metal, es adecuado para pruebas de concepto en Mac con Ollama, sin necesidad de GPU dedicada.
- Preprocesamiento de expresiones matemáticas en pipelines de datos: puede emplearse para normalizar o reescribir fórmulas en texto antes de un procesamiento posterior, con verificación.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad de Q5_K_M frente al modelo base en tareas matemáticas, aunque el autor no publica dichas métricas.
- Despliegue en entornos con restricciones de memoria: con ~1,05 GB de pesos, cabe en dispositivos con 2-4 GB de RAM disponible, lo que permite su uso en Raspberry Pi o portátiles antiguos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2,5 GB con la cuantización Q5_K_M, dependiendo de la longitud de contexto y del backend.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en Apple Silicon (Metal), GPU NVIDIA (CUDA) y CPU.
- Cabe en GPU consumer: sí, en tarjetas como GTX 1650, RTX 3050, RTX 4060 y superiores; también en Mac con chip M1 o posterior.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (ollama run pranil00/ONIX-Qwen2.5-Math-1.5B-Instruct-GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles; no se aportan mediciones en la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-Qwen2.5-Math-1.5B-Instruct-GGUF (este) | 1,54 B | no disponible | Apache 2.0 | GGUF Q5_K_M | Cuantización comunitaria del base Qwen2.5-Math |
| Qwen2.5-Math-1.5B-Instruct (original) | 1,54 B | no disponible | Apache 2.0 | safetensors | Modelo base oficial de Alibaba Qwen |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (según documentación pública de Qwen2.5) | Apache 2.0 | safetensors, GGUF | Modelo generalista de la misma familia, no especializado en matemáticas |
| DeepSeek-Math-1.3B | ~1,3 B | no disponible | no disponible | safetensors | Alternativa especializada en matemáticas de menor tamaño |

La comparación con Qwen2.5-1.5B-Instruct es la más directa por tamaño y familia, pero este último es generalista; el modelo aquí descrito está especializado en matemáticas. No se dispone de benchmarks del ONIX para comparar rendimiento real.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al heredar del modelo base, puede presentar sesgos presentes en los datos de entrenamiento de Qwen, no especificados.
- Riesgo de alucinación: elevado en modelos pequeños de 1,5 B, especialmente en problemas matemáticos complejos o de varios pasos; se recomienda verificación humana.
- Limitaciones de contexto o idioma: no se especifica la longitud de contexto ni los idiomas soportados; el modelo base Qwen2.5 soporta múltiples idiomas, pero no se confirma para esta cuantización.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y atribuir al modelo base Qwen.
- Caveats para producción: la cuantización Q5_K_M introduce pérdida de precisión respecto al modelo en fp16; no se han publicado métricas de degradación. La publicación es de un usuario individual (pranil00) sin verificación oficial de Alibaba Qwen, por lo que la integridad de los pesos depende de la verificación declarada con llama.cpp. No hay garantías de soporte ni actualizaciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Qwen2.5-Math-1.5B-Instruct-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-1.5B-Instruct
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com

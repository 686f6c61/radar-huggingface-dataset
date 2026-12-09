# netprojects/Qwen4-35B-A3B-AtomicChat-Pi-LayerFit-MLX-3bit

## Resumen

Qwen4-35B-A3B-AtomicChat-Pi-LayerFit-MLX-3bit es una cuantización de 3 bits en formato MLX del modelo Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado originalmente por Alibaba Qwen. Esta variante concreta la publica el usuario netprojects y parte del adaptador LoRA de AtomicChat (Qwen4-35B-A3B-Pi-LoRA), fusionado sobre el checkpoint base y posteriormente cuantizado con la asignación LayerFit de serie. El resultado son 30,78 GB de pesos pensados para ejecutarse en Apple Silicon mediante la librería MLX.

El modelo resuelve el problema de desplegar un MoE de gran tamaño (56.823.261.843 parámetros totales según los safetensors) en hardware de consumo de Apple, manteniendo las capacidades multimodales de imagen a texto del modelo base. La cuantización usa búsqueda n-gram de grupo 32 a 4 bits para determinadas proyecciones, mientras que los pesos MTP (multi-token prediction) se conservan en BF16 nativo.

Es relevante ahora porque demuestra un pipeline de cuantización especializado (LayerFit) sobre un adaptador comunitario, con un runner propio (oMLX 0.8.5) y un adaptador de harness. No obstante, la model card es explícita: el modelo falló las comprobaciones estrictas de formato de respuesta corta y la decodificación especulativa está desactivada en el runner incluido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con pesos MTP nativos en BF16 |
| Parámetros totales | 56.823.261.843 |
| Parámetros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 3-bit LayerFit con búsqueda n-gram de grupo 32 a 4 bits; pesos MTP en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4, con 56.823.261.843 parámetros totales. Esta variante parte del adaptador LoRA de AtomicChat (paso 070), fusionado a escala externa 1 sobre el checkpoint Qwen4-35B-A3B con MTP actualizado. Según la model card, las dos proyecciones de atención objetivo en BF16 eran idénticas byte a byte entre la fuente fijada del adaptador y el checkpoint actualizado, por lo que la fusión se realizó antes de la cuantización.

La exportación reutiliza la asignación LayerFit de serie: cuantización a 3 bits con búsqueda n-gram de grupo 32 a 4 bits para las proyecciones seleccionadas, manteniendo los pesos MTP en BF16 nativo. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. El runner incluido (oMLX 0.8.5) usa decodificación simple con búsqueda n-gram mapeada en memoria y carga un procesador local revisado; la decodificación especulativa está desactivada pese a incluir los pesos MTP actualizados.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen4.
- Procesamiento de imagen a texto (pipeline image-text-to-text): el diagnóstico incluido reconoció un círculo azul en una prueba de visión.
- Tool calling estructurado: el diagnóstico exclusivo de herramientas superó la llamada estructurada y la continuación con resultado.
- Razonamiento multimodal combinado (texto e imagen) según el pipeline declarado.
- Capacidades de código y matemáticas: no verificadas en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card.
- Capacidades multilingües: no disponibles.
- Modo thinking: no documentado.

## Casos de uso

- Prototipado local en Apple Silicon: el modelo permite ejecutar un MoE multimodal de 56.800 millones de parámetros en un Mac con MLX, usando el runner `run_qwen4.py` incluido, adecuado para experimentación sin GPU dedicada.
- Integración de tool calling en asistentes: al superar el diagnóstico de llamada estructurada y continuación con resultado, puede emplearse en flujos donde el modelo invoca funciones y procesa la respuesta devuelta.
- Análisis de imágenes en local: el pipeline image-text-to-text permite clasificar o describir imágenes sin enviar datos a la nube, útil en escenarios con requisitos de privacidad.
- Evaluación de pipelines de cuantización: sirve como referencia para comparar LayerFit 3-bit frente a la variante 4-bit del mismo autor en tareas de formato estricto.
- Experimentación con adaptadores comunitarios: permite probar el efecto del LoRA Pi de AtomicChat fusionado sobre Qwen4 en tareas conversacionales.
- Base para investigación en decodificación especulativa: incluye pesos MTP que pueden activarse en runners alternativos, aunque el runner incluido los desactiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo documenta diagnósticos cualitativos: superación del test de tool calling estructurado y fallo en las dos comprobaciones estrictas de formato de respuesta corta (texto y visión), donde el modelo añadió explicaciones a respuestas de una sola palabra. El autor recomienda la variante de 4 bits si el formato de salida estricto es crítico.

## Requisitos de hardware

- VRAM/ memoria unificada estimada: aproximadamente 30,8 GB solo de pesos; con overhead de ejecución conviene disponer de 36-48 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (el tag apple-silicon y la librería MLX lo confirman). No está pensado para GPU NVIDIA.
- ¿Cabe en hardware de consumo? Sí, en Mac con 48 GB o más de memoria unificada (por ejemplo, Mac Studio o MacBook Pro de gama alta); en equipos de 32 GB es ajustado.
- Despliegue: MLX con oMLX 0.8.5 y el script `run_qwen4.py` incluido. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (LayerFit MLX 3-bit) | 56.823.261.843 totales | no disponible | 3-bit MLX | apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-LayerFit-MLX-4bit (mismo autor) | no disponible | no disponible | 4-bit MLX | no disponible | Hugging Face |
| AtomicChat/Qwen4-35B-A3B-Pi-LoRA (base del adaptador) | no disponible | no disponible | BF16/LoRA | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B (checkpoint original) | no disponible | no disponible | BF16 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Fallo en formato estricto: el modelo añadió explicaciones a respuestas que debían ser de una sola palabra, tanto en texto como en visión. No es adecuado para pipelines que exijan salida rígidamente formateada.
- Decodificación especulativa desactivada en el runner incluido, pese a incluir pesos MTP; el rendimiento de especulación no está validado.
- El autor advierte que no es una prueba del cliente Pi, ni una prueba de mejora en rendimiento de código, ni una validación de decodificación especulativa.
- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: no cuantificado; inherente a los modelos generativos.
- Idiomas y longitud de contexto: no disponibles.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y del adaptador por separado.
- Dependencia de un runner específico (oMLX 0.8.5) y de Apple Silicon; no hay soporte documentado para otros backends.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/netprojects/Qwen4-35B-A3B-AtomicChat-Pi-LayerFit-MLX-3bit)
- [Adaptador base AtomicChat/Qwen4-35B-A3B-Pi-LoRA](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA)
- [Revisión fijada del adaptador (paso 070)](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Pi-LoRA/tree/ae51b31112e4eb683e09bea57301e7ea4116f939)
- [Checkpoint base Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/e45bb9529f2e6c3f4c2c91984926a3e1619f296d)
- [Variante 4-bit del mismo autor](https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit)

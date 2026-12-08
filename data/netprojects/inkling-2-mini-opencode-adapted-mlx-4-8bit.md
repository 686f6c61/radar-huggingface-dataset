# netprojects/Inkling-2-Mini-opencode-adapted-MLX-4-8bit

## Resumen

Inkling 2 Mini OpenCode-adapted MLX 4/8-bit es una cuantización en precisión mixta para Apple Silicon de un adaptador de la familia Inkling 2 Mini, orientado a tareas de agente y tool calling en el contexto de OpenCode. El modelo parte de `thinkingmachines/Inkling-2-Mini` y aplica encima el adaptador publicado por Harness Hub (`harness-hub/Inkling-2-Mini-opencode-adapted`, revisión `4e3d1b47c9de6dca6c61583ab0d44fe9a92cce92`), que ajusta el comportamiento del modelo a flujos de trabajo tipo OpenCode con llamadas a funciones. La build la publica el usuario `netprojects` bajo licencia Apache 2.0.

El paquete pesa 20,2 GB y contiene 26.388.641.280 parámetros en formato safetensors, empaquetados con la librería MLX. La pipeline declarada es `image-text-to-text`, de modo que el modelo acepta entradas multimodales de imagen y texto y produce texto. La cuantización es mixta: las 96 proyecciones de atención adaptadas se mantienen en BF16, mientras que el resto de pesos se reparte entre 4 y 8 bits según el tensor, buscando un equilibrio entre calidad y huella de memoria en hardware Apple.

La relevancia de esta ficha es doble. Por un lado, documenta una ruta de despliegue local concreta para un modelo de ~26.000 millones de parámetros en equipos Apple Silicon mediante `mlx-vlm`. Por otro, el autor es explícito sobre el alcance de sus pruebas: un fixture local de generación con visión y un test de API compatible con OpenAI de dos turnos que cubre nombre de función, argumentos y continuación con resultado de herramienta. No hay benchmarks publicados ni validación de compatibilidad con el cliente OpenCode real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 26.388.641.280 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta 4/8 bits; 96 proyecciones de atención adaptadas en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base `thinkingmachines/Inkling-2-Mini` más allá de su naturaleza multimodal (`image-text-to-text`) y su pipeline conversacional. El paquete aquí descrito no es un entrenamiento nuevo, sino una conversión de precisión mixta sobre un adaptador ya existente: se parte del checkpoint base, se aplica el adaptador de Harness Hub orientado a OpenCode y se cuantiza selectivamente para MLX. Las 96 proyecciones de atención que el adaptador modifica se conservan en BF16, presumiblemente para preservar la fidelidad del ajuste fino en esas capas, mientras que el resto de la red se comprime a 4 u 8 bits.

No se especifican en la información proporcionada el volumen de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documenta ninguna innovación técnica más allá de la cuantización mixta y la retención de los pesos de draft originales para decodificación especulativa. Sobre esto último, el autor advierte que la decodificación especulativa no fue probada en esta release, por lo que su funcionamiento no está garantizado aunque los pesos estén presentes.

## Capacidades

- Generación de texto conversacional multi-turno, según la pipeline declarada y el test de API de dos turnos realizado por el autor.
- Procesamiento de imágenes junto con texto (image-text-to-text), validado con un fixture local de generación con visión.
- Tool calling / function calling: el test cubre nombre de función, argumentos y continuación con resultado de herramienta en formato compatible con OpenAI.
- Integración con servidor compatible con OpenAI mediante `mlx_vlm.server`.
- Adaptación específica a flujos OpenCode gracias al adaptador de Harness Hub.
- Decodificación especulativa: pesos de draft incluidos, pero no probados en esta release.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Asistente de programación local en Apple Silicon: el adaptador OpenCode y el soporte de tool calling permiten usar el modelo como backend de un agente de código que invoca funciones (leer ficheros, ejecutar comandos) vía API compatible con OpenAI, sirviendo el snapshot con `mlx_vlm.server`.
- Automatización de tareas con imágenes: al aceptar entradas image-text-to-text, puede emplearse para describir capturas de pantalla, interpretar diagramas o extraer información de imágenes dentro de un pipeline de agentes.
- Prototipado de agentes multi-paso en local: el test de continuación con resultado de herramienta indica que el modelo mantiene el estado de una llamada a función y consume su salida, lo que encaja con bucles de razonamiento de varios pasos.
- Evaluación de adaptadores de harness: investigadores que quieran comparar el comportamiento del adaptador OpenCode frente al modelo base pueden desplegar esta build en un Mac y medir diferencias cualitativas sin infraestructura GPU.
- Servidor de inferencia privado para desarrollo: al ejecutarse offline con `mlx-vlm`, permite montar un endpoint local sin enviar datos a terceros, útil en entornos con requisitos de confidencialidad.
- Integración en herramientas de edición con contexto visual: un editor o IDE podría enviar fragmentos de código e imágenes de referencia al modelo para generar sugerencias o explicaciones, aprovechando la ventana de contexto (no documentada) y la modalidad mixta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que las pruebas realizadas (un fixture de visión y un test de API de dos turnos) no constituyen un benchmark y no establecen compatibilidad con el cliente OpenCode.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repo ocupa 20,2 GB en disco; en ejecución se necesita al menos esa cantidad más overhead del runtime MLX, por lo que se recomienda un Mac con 32 GB de memoria unificada o más. Con 24 GB el margen es ajustado.
- Hardware objetivo: Apple Silicon (series M1/M2/M3/M4 y variantes Pro/Max/Ultra). No está pensado para GPU NVIDIA ni ROCm.
- GPU consumer: sí cabe en equipos Apple con memoria unificada suficiente; no aplica a RTX 4090 u otras GPU discretas por la dependencia de MLX.
- Despliegue: `mlx-vlm==0.8.2` con `python -m mlx_vlm.server --host 127.0.0.1 --port 8000 --model /path/to/snapshot`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling 2 Mini OpenCode-adapted MLX 4/8-bit (este) | 26,4 B | no disponible | Apache 2.0 | safetensors MLX | Cuantización mixta para Apple Silicon; adaptador OpenCode |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | no disponible | Modelo original sin adaptador ni cuantizar |
| harness-hub/Inkling-2-Mini-opencode-adapted | no disponible | no disponible | no disponible | no disponible | Adaptador OpenCode en precisión original |

No se dispone de datos de rendimiento comparativo entre estas variantes ni con modelos de otras familias, por lo que la comparativa se limita a procedencia y formato.

## Limitaciones y advertencias

- Modelo con 0 descargas y 0 likes en el momento de la ficha: no hay validación comunitaria ni reportes de terceros.
- El autor reconoce que las pruebas son mínimas (un fixture de visión y un test de API de dos turnos) y que no constituyen un benchmark.
- No se ha verificado la compatibilidad con el cliente OpenCode real, pese a que el adaptador esté orientado a ese ecosistema.
- La decodificación especulativa no fue probada; los pesos de draft se incluyen pero su comportamiento es incierto.
- No hay información sobre sesgos, tasas de alucinación, idiomas soportados ni longitud de contexto, lo que dificulta evaluar su idoneidad en producción.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de un modelo base cuyos términos no se detallan en la información disponible, conviene verificar la licencia de `thinkingmachines/Inkling-2-Mini` antes de desplegarlo comercialmente.
- Dependencia estricta de MLX y Apple Silicon: no es portable a otros backends sin reconversión.
- Al ser una cuantización mixta 4/8 bits, es esperable cierta degradación de calidad frente al adaptador en precisión completa, aunque no se cuantifica en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Inkling-2-Mini-opencode-adapted-MLX-4-8bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Adaptador OpenCode: https://huggingface.co/harness-hub/Inkling-2-Mini-opencode-adapted
- Revisión del adaptador: `4e3d1b47c9de6dca6c61583ab0d44fe9a92cce92`
- Librería MLX-VLM: https://github.com/Blaizzy/mlx-vlm

# nightmedia/Qwen3.5-9B-BigDude-mxfp8-mlx

## Resumen

Qwen3.5-9B-BigDude-mxfp8-mlx es una fusión experimental de modelos publicado por nightmedia, un laboratorio independiente con sede en Montana (Estados Unidos) que trabaja con un único MacBook Pro de 128 GB de memoria unificada. Se construye mediante mergekit a partir de tres modelos base —nightmedia/Qwen3.5-9B-Amadeus, nightmedia/Qwen3.5-9B-Brainwaves-X y HuggingFaceSwarms/SmolSwarm-9B— y se distribuye en el formato mxfp8 (8 bits) para MLX, lo que permite ejecutarlo en Apple Silicon sin GPU dedicada.

El modelo se orienta a generación de texto, razonamiento con cadena de pensamiento extensa ("long-cot"), código, matemáticas, escritura creativa y roleplay, con etiquetas que declaran soporte para contexto de 256k y 1M de tokens, decodificación especulativa y multi-token prediction. La model card lo describe como una fusión para un caso de uso concreto: ejecutar un ensemble de agentes con personalidad propia sobre una sola máquina, con un perfil de memoria de 16,02 GB en pico y 720 tokens por segundo según las cifras publicadas por el autor.

Su relevancia actual es acotada pero específica: es un ejemplo de destilación y fusión comunitaria de un modelo de 9B orientado a Mac, con cuantización de 8 bits nativa para MLX y un pipeline declarado de image-text-to-text. Los datos de referencia son escasos y la evaluación publicada es muy limitada, por lo que debe tratarse como un artefacto de investigación y no como un modelo de producción sin validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 fusionado con mergekit (fusión de tres modelos) |
| Parametros totales | No disponible (el recuento del hub está sin verificar; el nombre indica 9B) |
| Parametros activos | No disponible (no se declara arquitectura MoE) |
| Longitud de contexto | 256k y 1M según etiquetas del autor; no verificado en la model card |
| Tipos de cuantizacion | mxfp8 (8 bits) para MLX; el repo base declara bf16 |
| Idiomas soportados | en, zh, ja, es |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (variante mxfp8 para MLX) |

## Arquitectura y entrenamiento

El modelo es una fusión (merge) generada con mergekit sobre tres checkpoints: nightmedia/Qwen3.5-9B-Amadeus, nightmedia/Qwen3.5-9B-Brainwaves-X y HuggingFaceSwarms/SmolSwarm-9B. El nombre interno del experimento que aparece en la model card es "Qwen3.5-9B-Brainwaves-X2-Emergent-molmoweb2-Dystopia-OCP-SmolSwarm". No se publica la receta de fusión (método, pesos por tensor, parámetros de interpolación), ni el número de tokens de entrenamiento, ni la composición del dataset.

De las etiquetas y la documentación se deduce que los modelos de origen se entrenaron con SFT y LoRA, con procedimientos de destilación a partir de datos de Claude (etiquetas "claude-distillation", "claude4.6") y un énfasis declarado en razonamiento de cadena larga ("reasoning", "chain-of-thought", "long-cot"). También se mencionan multi-token prediction y decodificación especulativa. La única medición cuantitativa publicada en la model card es un bloque denominado "brainwaves" con perplejidad y rendimiento de inferencia para la variante mxfp8: perplejidad 4,069 ± 0,026, memoria pico 16,02 GB y 720 tokens por segundo. Los valores de la fila "arc arc/e boolq hswag obkqa piqa wino" aparecen truncados (0,701; 0,875; 0,903) sin indicar a qué métrica corresponde cada número ni sobre qué conjunto de evaluación se han medido.

## Capacidades

- Generación de texto en inglés, chino, japonés y español.
- Razonamiento con cadena de pensamiento extensa ("long-cot") y modo de pensamiento declarado en las etiquetas.
- Generación de código y asistencia a tareas de programación (etiquetas "coding", "research").
- Matemáticas y STEM (etiquetas "math", "stem").
- Escritura creativa y narrativa: generación de tramas y subtramas, continuación de escenas, ficción y ciencia ficción, todos los géneros.
- Roleplay con personajes y formato de etiquetas por voz (la model card describe el uso de etiquetas tipo `<Caesar>`, `</Q>` para delimitar intervenciones).
- Conversación multi-turno con instrucciones ("instruction-tuned", "conversational").
- Capacidad declarada de image-text-to-text en el pipeline del hub, aunque la model card no documenta un codificador visual ni ejemplos de entrada de imagen.
- Multi-token prediction y decodificación especulativa declarados como características de la arquitectura.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).

## Casos de uso

- Escritura de ficción asistida en local: el modelo genera tramas, subtramas, continuaciones de escena y diálogo con etiquetas de personaje; encaja en un flujo de escritura por capítulos sobre Mac, aprovechando la cuantización mxfp8 y los 16 GB de memoria pico para mantener sesiones largas en memoria unificada.
- Roleplay y simulación de personajes múltiples: la model card describe explícitamente el uso de etiquetas por voz para separar intervinientes en una escena; sirve para construir diálogos multi-persona o simulaciones de consejo con varios agentes en un mismo hilo.
- Generación de código y automatización de tareas de desarrollo: con etiquetas de "coding" y "research", puede usarse para completar funciones, explicar fragmentos o redactar scripts en un asistente local de línea de comandos sin depender de la nube.
- Razonamiento matemático y STEM con trazas largas: el énfasis declarado en cadena de pensamiento extensa lo hace apropiado para problemas en los que interesa inspeccionar el razonamiento paso a paso, no solo la respuesta final.
- Experimentación en investigación sobre fusiones de modelos: al ser una fusión de tres checkpoints con receta no publicada, es un objeto de estudio para quienes analizan el efecto de mergekit sobre capacidades emergentes o sobre el formato de salida de los modelos.
- Prototipado de asistentes multilingües: cubre inglés, chino, japonés y español con una única ventana de contexto declarada de hasta 256k, suficiente para cargar documentos largos y hacer preguntas sobre ellos.
- Evaluación de despliegue en Apple Silicon: el par mxfp8 + MLX permite medir latencia y consumo de memoria en un MacBook Pro y comparar frente a variantes en bf16 del mismo modelo en un laboratorio con hardware limitado.

## Benchmarks y rendimiento

La única información publicada por el autor es el bloque "brainwaves" de la model card, con estos datos para la variante mxfp8:

| Metrica | Resultado |
|---|---|
| Perplejidad | 4,069 ± 0,026 |
| Memoria pico | 16,02 GB |
| Velocidad | 720 tokens/s |
| ARC / ARC-e / BoolQ (fila truncada) | 0,701 / 0,875 / 0,903 (asociacion no confirmada) |
| HellaSwag / OBQA / PIQA / WinoGrande | No disponible (fila incompleta en la model card) |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con modelos de la misma categoría. El formato de la tabla publicada está incompleto y no permite atribuir las cifras a conjuntos de evaluación concretos, por lo que no debe citarse como benchmark validado.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 16,02 GB en pico según el propio autor para la variante mxfp8; en bf16 el requisito sería mayor (no publicado).
- GPU recomendadas: el formato mxfp8 y la etiqueta "mlx" apuntan a Apple Silicon (MacBook Pro de 128 GB de memoria unificada es la máquina que declara el laboratorio). Para GPUs NVIDIA no se publican pesos GGUF ni cuantizaciones AWQ/GPTQ en esta ficha.
- Encaje en GPU de consumo: no verificado en el caso de RTX 4090 u otras tarjetas NVIDIA; no hay datos para afirmarlo. En Apple Silicon de 24 GB o más, 16 GB de pico dejan margen para contexto adicional, aunque el autor no lo documenta.
- Opciones de despliegue: MLX (librería declarada "mlx") y transformers por la librería del repo. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 720 tokens por segundo declarados en mxfp8 sobre el hardware del autor; no se especifica longitud de secuencia, tamaño de lote ni métrica exacta de medición.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-BigDude-mxfp8-mlx | No disponible (nombre indica 9B) | 256k/1M declarados, no verificados | apache-2.0 | safetensors mxfp8 (MLX) | Fusión experimental de 3 modelos, documentación escasa |
| nightmedia/Qwen3.5-9B-Amadeus | No disponible | No disponible | No disponible | No disponible | Uno de los modelos base |
| nightmedia/Qwen3.5-9B-Brainwaves-X | No disponible | No disponible | No disponible | No disponible | Uno de los modelos base |
| HuggingFaceSwarms/SmolSwarm-9B | No disponible | No disponible | No disponible | No disponible | Modelo base para la fusión |

Comparativa con modelos de 9B líderes (Qwen3, Llama 3.x 8B, Gemma 2 9B): no disponible en la información proporcionada, ya que no hay benchmarks comparables publicados para este modelo.

## Limitaciones y advertencias

- Surrogate de máquina generativa: la articulación del modelo y sus cifras provienen de compilaciones de terceros; conviene tratarlo como material procedente de la etiqueta del hub y no como un 20% de las rúbricas de un regimen oficial sin validación independiente.
- Sesgos: no se publica evaluación de sesgo ni de seguridad; las etiquetas mencionan destilación desde Claude y datos sintéticos comunitarios, con lo que pueden persistir los sesgos de esos modelos de origen.
- Riesgo de alucinación: consecuencia directa de la falta de benchmarks y de datos de entrenamiento; no hay información sobre mitigaciones.
- Los 256k y 1M de contexto son etiquetas del autor y no hay evidencia aislada que los valide; conviene verificar con pruebas propias antes de robóticas dependientes de ventanas largas.
- Latencia de la generación: no documentacion sobre el sensor y se desconoce la calidad adicional de ubicuidad de las cantidades, veritates de comportamiento, imagenes y otras funciones disponibles.
- Licencia Apache 2.0 declarada en el hub y en la model card; no se detallan restricciones adicionales, pero al derivar de datos de destilación de Claude habría que revisar los términos de los modelos base antes de uso comercial.
- Modelo experimental de un laboratorio de una persona: sin soporte ni mantenimiento garantizado; la documentación publicada es errática.
- La model card no publica receta de fusión, datos de entrenamiento ni benchmarks completos. No hay, por tanto, evidencia reproducida de que las capacidades anunciadas (tool calling, agentes) existan.
- No se proporcionan cuantizaciones GGUF ni AWQ/GPTQ: el modelo no se puede ejecutar en el ecosistema llama.cpp out-of-the-box.

## Enlaces

- Hugging Face: https://huggingface.co/nightmedia/Qwen3.5-9B-BigDude-mxfp8-mlx
- Modelo base 1: https://huggingface.co/nightmedia/Qwen3.5-9B-Amadeus
- Modelo base 2: https://huggingface.co/nightmedia/Qwen3.5-9B-Brainwaves-X
- Modelo base 3: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Apoyo al autor: https://buymeacoffee.com/nightmedia
- Paper, blog o demo oficial: no disponible

# occ-ai/Qwen3.5-2B-Unloop

## Resumen

Qwen3.5-2B-Unloop es un ajuste fino (fine-tune) del modelo multimodal Qwen3.5-2B de Alibaba Qwen, desarrollado por occ-ai (Optimal Cognitive Core). El objetivo del modelo es corregir uno de los problemas mas persistentes en modelos de razonamiento pequenos: los bucles degenerativos y el razonamiento ineficiente que consume tokens sin avanzar hacia la respuesta. Para ello, el autor introduce LoopScore, una metrica propia que detecta frases repetidas e identifica el punto exacto donde comienza el bucle, y entrena con Direct Preference Optimization (DPO) para que el modelo prefiera continuaciones que abandonen el bucle y avancen hacia la solucion.

El modelo conserva la naturaleza multimodal de su base (pipeline image-text-to-text) y el modo de razonamiento con etiquetas think, pero reduce las respuestas que entran en bucle un 55,8% y las que agotan el limite de tokens un 48,2% sobre un conjunto de 6.000 prompts reales del dataset Antidoom-mix. Ademas, emplea de media un 30,8% menos de tokens de salida en siete benchmarks, mientras eleva la puntuacion media de 48,5 a 53,3.

Con 2.274.069.824 parametros reales en safetensors y un repositorio de 4,6 GB, es un modelo compacto pensado para despliegue en hardware modesto, con version GGUF disponible y licencia Apache 2.0. Su relevancia actual radica en que aborda la eficiencia de tokens en inferencia de razonamiento, un coste directo en produccion, sin sacrificar calidad y sin depender de presence penalties.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (qwen3_5), pipeline image-text-to-text |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card principal; existe version GGUF en repositorio separado |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de los checkpoints originales de Qwen3.5-2B, un transformer multimodal con capacidad de procesamiento de imagen y texto. Sobre esa base, occ-ai aplica un proceso de ajuste fino con DPO. El metodo consiste en detectar, mediante LoopScore, el punto de la respuesta donde comienza una repeticion de frases (incluyendo repeticiones no consecutivas, con otro texto intercalado) y construir pares de preferencia que empujan al modelo hacia una continuacion que retoma el hilo de la respuesta en lugar de repetir.

El conjunto de evaluacion y deteccion emplea 6.000 prompts reales de Antidoom-mix, una coleccion de LiquidAI seleccionada precisamente porque los modelos tienden a entrar en bucle con ellos. El autor compara su detector LoopScore con el detector find_inner_repetition de Antidoom: LoopScore identifica bucles en el 11,72% de las respuestas del modelo base, frente al 1,03% que detecta la herramienta de LiquidAI, lo que sugiere una cobertura mas amplia de patrones de repeticion. La evaluacion se realiza en BF16 con thinking activado y cada modelo con sus ajustes de muestreo recomendados. No se detalla el numero de tokens de entrenamiento ni la composicion completa del dataset de preferencias.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo thinking (etiquetas think) y menor tendencia a bucles degenerativos.
- Procesamiento de imagen y texto (image-text-to-text), heredado de Qwen3.5-2B.
- Generacion de codigo y matematicas como capacidades propias de la base Qwen3.5.
- Menor sensibilidad a los parametros de muestreo que el modelo base y funcionamiento sin presence penalty.
- Eficiencia de tokens: menos tokens de salida para un mismo nivel de calidad.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Razonamiento en produccion con coste controlado: al reducir un 30,8% los tokens de salida de media, rebaja el coste por peticion en APIs y despliegues propios donde se factura por token generado.
- Agentes conversacionales de atencion al cliente: el modelo mantiene conversaciones multi-turno y evita respuestas que se quedan repitiendo la misma frase, un fallo frecuente en modelos pequenos con prompts ambiguos.
- Generacion de codigo asistida: conserva las capacidades de Qwen3.5-2B para codigo, con la ventaja de que las explicaciones y los bloques de razonamiento no se alargan innecesariamente.
- Procesamiento de documentos con imagenes: al ser image-text-to-text, puede recibir capturas, diagramas o formularios escaneados junto con instrucciones de texto.
- Despliegue en hardware de consumo: con 2.274 millones de parametros y version GGUF, cabe en GPUs de gama media y en equipos con poca VRAM, lo que permite prototipado local sin infraestructura cloud.
- Evaluacion de calidad de razonamiento: util como modelo de referencia para estudiar y mitigar bucles en pipelines de investigacion, ya que el autor publica la metrica LoopScore y la comparacion con el detector de LiquidAI.
- Sistemas de resumen y extraccion con contexto largo: el menor consumo de tokens deja mas margen dentro del limite de contexto para el material de entrada.

## Benchmarks y rendimiento

Los datos publicados comparan Qwen3.5-2B (base) con Qwen3.5-2B-Unloop, ambos en BF16 y con thinking activado.

| Metrica | Base | Unloop | Reduccion relativa |
|---|---|---|---|
| Respuestas en bucle (LoopScore) | 11,72% | no disponible en el extracto | -55,8% |
| Respuestas que agotan el limite de tokens | no disponible | no disponible | -48,2% |
| Tokens de salida (media en 7 benchmarks) | no disponible | no disponible | -30,8% |
| Puntuacion media (7 benchmarks) | 48,5 | 53,3 | +4,8 puntos |

No se detallan en la informacion disponible los resultados por benchmark individual (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 4,5 GB solo para pesos (2,27 mil millones de parametros a 2 bytes), mas overhead de activaciones y cache KV.
- VRAM estimada en cuantizacion de 8 bits: en torno a 2,3-2,5 GB para pesos.
- VRAM estimada en cuantizacion de 4 bits (GGUF): en torno a 1,3-1,5 GB para pesos, con margen para contexto.
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia rapida en local; RTX 4060 Ti de 16 GB o superiores para comodidad con contexto largo.
- Cabe en GPU de consumo: si, incluso en tarjetas de 8 GB en cuantizacion de 4 bits, y en 6-8 GB en BF16 con contexto moderado.
- Opciones de despliegue: transformers (libreria declarada), llama.cpp, Ollama y vLLM a traves de la version GGUF o de los pesos safetensors; TGI no confirmado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-Unloop | 2,27 B | no disponible | Anti-bucle, eficiencia de tokens, multimodal | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.5-2B (base) | 2,27 B | no disponible | Modelo multimodal generalista | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-Unloop | no disponible | no disponible | Anti-bucle, version reducida | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Qwen3.5-4B-Unloop | no disponible | no disponible | Anti-bucle, version ampliada | Apache 2.0 | Hugging Face (safetensors y GGUF) |

La familia Unloop de occ-ai incluye tambien el modelo de 9B, todos ellos ajustados desde los checkpoints originales de Qwen3.5 y con version GGUF. No se dispone de datos de benchmarks de terceros (MMLU, HumanEval, GSM8K) para establecer una comparacion cuantitativa con modelos de otros autores.

## Limitaciones y advertencias

- El ajuste DPO se centra en reducir bucles; no se documenta si el proceso altera otras capacidades de la base (codigo, matematicas, vision) de forma negativa.
- Los benchmarks publicados son internos del autor y comparan solo contra el modelo base, no contra modelos de terceros.
- No se especifican los idiomas soportados; el comportamiento multilingue puede diferir del Qwen3.5-2B original.
- No se detalla la longitud de contexto, dato critico para planificar despliegues con entradas largas.
- Riesgo de alucinacion: inherente a los modelos de 2B; el ajuste no lo elimina, solo reduce la repeticion.
- El detector LoopScore es una metrica propia del autor; su comparacion con detectores de terceros (Antidoom) muestra cobertura distinta, lo que conviene tener en cuenta al interpretar las cifras.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar el archivo LICENSE del repositorio y las condiciones del modelo base Qwen3.5-2B.
- El modelo tiene pocas descargas (107) y likes (5) en el momento de la consulta; es un ajuste reciente y poco validado por la comunidad.
- No hay informacion sobre sesgos especificos ni sobre evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop
- Version GGUF: https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop-GGUF
- Coleccion Qwen3.5-Unloop: https://huggingface.co/collections/occ-ai/qwen35-unloop
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- GitHub de occ-ai: https://github.com/optimal-cognitive-core
- Dataset Antidoom-mix: https://huggingface.co/datasets/LiquidAI/antidoom-mix-v1.0
- Repositorio Antidoom (LiquidAI): https://github.com/Liquid4All/antidoom
- Licencia: https://huggingface.co/occ-ai/Qwen3.5-2B-Unloop/blob/main/LICENSE

# sixf0ur/tiny-lm-8M

## Resumen

Tiny-LM-8M es un modelo de lenguaje de escala nano (8,3 millones de parametros) desarrollado por el usuario sixf0ur y publicado en Hugging Face bajo licencia CC-BY-4.0. Su proposito no es competir con modelos de gran tamano, sino demostrar una hipotesis concreta: que un corpus de entrenamiento pequeno pero de alta densidad informativa y calidad sintetica permite a un modelo diminuto alcanzar una fraccion significativa del rendimiento de GPT-2 (124M) en tareas de razonamiento basico. Concretamente, segun la model card, logra alrededor del 80 % del rendimiento de GPT-2 en ARC-Easy y del 87 % en HellaSwag usando solo el 6,4 % de sus parametros.

El modelo emplea una arquitectura transformer decoder-only basada en Llama-2, con 6 capas, 6 cabezas de atencion, dimension oculta de 288 y un vocabulario de 4096 tokens generado con un tokenizador SentencePiece propio. Incorpora las optimizaciones modernas habituales de la familia Llama: Rotary Positional Embeddings (RoPE), RMSNorm y activacion SwiGLU. La longitud de contexto es muy reducida, de solo 256 tokens, lo que lo situa en el terreno de la experimentacion educativa y de la investigacion sobre eficiencia de datos mas que en el de aplicaciones de produccion.

Su relevancia actual reside en el angulo de investigacion: se enmarca en la estela de BabyLM y de los trabajos sobre destilacion de datos y curricula de entrenamiento. El autor entrena sobre dos datasets sinteticos (una version simplificada de BabyLM reescrita por DeepSeek3 y contenido de Wikipedia reescrito por Gemma-27B en ingles infantil), lo que convierte al modelo en un caso de estudio sobre como la curacion del dato puede sustituir parcialmente al escalado de parametros. Esta pensado exclusivamente para ingles y su uso practico es limitado, pero resulta un artefacto didactico y de investigacion util.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Llama-2 (RoPE, RMSNorm, SwiGLU) |
| Parametros totales | 8.335.008 (8,3 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors |
| Capas | 6 |
| Cabezas de atencion | 6 |
| Dimension oculta | 288 |
| Tamano de vocabulario | 4096 (tokenizador SentencePiece propio) |
| Tamano del repo | 0,0 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas con 6 cabezas de atencion y dimension oculta de 288, siguiendo el diseno de Llama-2 con las modificaciones habituales de la familia: RoPE para codificacion posicional rotatoria, RMSNorm en las normalizaciones y SwiGLU como activacion en el bloque feed-forward. El vocabulario es un tokenizador SentencePiece personalizado de 4096 tokens, muy reducido en comparacion con los 32k o 50k habituales, lo que es coherente con el tamano del modelo y su contexto de 256 tokens.

El entrenamiento se realizo durante 3600 pasos, aproximadamente 18 epocas, con una perdida final de entrenamiento de 2,5206 y una perdida de validacion de 2,7290. La innovacion principal no esta en la arquitectura sino en los datos: se emplean dos corpus sinteticos de alta densidad informativa. El primero es un subconjunto del dataset BabyLM (10M de tokens) reescrito por DeepSeek3 en ingles simplificado y de alta claridad. El segundo es contenido educativo de Wikipedia reescrito por Gemma-27B en ingles apto para ninos. La model card no menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el entrenamiento parece ser un preentrenamiento supervisado convencional sobre estos corpus destilados.

## Capacidades

- Generacion de texto en ingles a partir de prompts cortos, con un estilo simplificado y oraciones directas heredado de sus datos de entrenamiento.
- Razonamiento basico de sentido comun y conocimiento factual elemental, evaluado en ARC-Easy y HellaSwag.
- Completado de texto y continuacion de secuencias dentro de la ventana de 256 tokens.
- Capacidad multilingue: no disponible; el modelo solo declara soporte de ingles.
- Tool calling / function calling: no disponible; no se documenta soporte.
- Soporte de agentes o razonamiento multi-paso: no disponible.
- Modo thinking, vision o audio: no disponible; el modelo es exclusivamente de texto.
- Capacidad de instrucciones: no documentada como modelo instruct; se presenta como modelo base de completado.

## Casos de uso

- Experimentacion educativa sobre eficiencia de datos: permite reproducir en un equipo modesto el efecto de entrenar con corpus sinteticos destilados frente a corpus crudos, comparando curvas de perdida y resultados en tareas de eleccion multiple.
- Prototipado rapido de pipelines de evaluacion: al ser un modelo de 8 M de parametros, se puede cargar y ejecutar en segundos, lo que lo hace util para validar integraciones con `lm-evaluation-harness` o scripts de generacion antes de pasar a modelos mayores.
- Investigacion sobre tokenizadores reducidos: su vocabulario de 4096 tokens permite estudiar el impacto de vocabularios pequenos en la calidad de la generacion y en la longitud efectiva de las secuencias.
- Generacion de texto simplificado en ingles para entornos educativos o de lectura facil, aprovechando que fue entrenado sobre contenido reescrito en lenguaje claro; util para generar ejemplos o material de apoyo de baja complejidad.
- Baseline en estudios de destilacion y curricula: sirve como referencia minima contra la que medir tecnicas de curacion de datos, ya que la model card reporta resultados comparables con GPT-2 en dos tareas concretas.
- Demostraciones y talleres de IA: su tamano minimo permite desplegarlo en portatiles o incluso en entornos sin GPU para ensenar el funcionamiento interno de un transformer sin necesidad de infraestructura.
- Pruebas de concepto de completado de texto muy corto, como autocompletar frases o generar titulares breves en ingles dentro de un contexto de 256 tokens.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card, evaluados con `lm-evaluation-harness` frente a GPT-2 (124M):

| Tarea | Tiny-LM-8M | GPT-2 (124M) | % del rendimiento de GPT-2 |
|---|---|---|---|
| ARC-Easy (acc_norm) | 31,73 % | 39,48 % | 80,4 % |
| HellaSwag (acc_norm) | 27,00 % | 31,14 % | 86,7 % |

No se han publicado resultados de benchmarks adicionales (MMLU, GSM8K, HumanEval u otros) en la informacion disponible. Los datos de entrenamiento reportados son: perdida final de entrenamiento 2,5206, perdida de validacion 2,7290, 3600 pasos y aproximadamente 18 epocas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa, dado que los pesos ocupan unos 33 MB en fp32 (8,3 M de parametros); en fp16 o bf16 el requisito ronda los 17 MB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el modelo cabe holgadamente en una GTX 1650, RTX 3060, RTX 4090 o incluso en CPU. No requiere A100 ni H100.
- Cabe en GPU consumer: si, en practicamente todas, incluidas GPUs integradas y portatiles de gama baja.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (metodo documentado en la model card); al estar en formato safetensors y usar arquitectura Llama, es compatible con frameworks que soporten Llama, aunque no se documenta conversion a GGUF ni integracion con Ollama o llama.cpp. vLLM y TGI no estan documentados para este modelo.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano, la generacion es practicamente instantanea en CPU y GPU, pero no se publican cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento reportado | Disponibilidad |
|---|---|---|---|---|---|
| Tiny-LM-8M | 8,3 M | 256 | CC-BY-4.0 | ARC-Easy 31,73 %; HellaSwag 27,00 % | Hugging Face |
| GPT-2 (124M) | 124 M | 1024 | MIT (segun publicacion original) | ARC-Easy 39,48 %; HellaSwag 31,14 % | Hugging Face |
| BabyLM baselines (varios) | 10 M - 100 M | variable | variable | no disponible en esta ficha | Hugging Face |

La comparacion directa con GPT-2 es la que aporta el propio autor y la unica con datos numericos verificables en la informacion proporcionada. Frente a GPT-2, Tiny-LM-8M ofrece un 6,4 % de los parametros y entre el 80 % y el 87 % del rendimiento en las dos tareas evaluadas, con un contexto cuatro veces menor y un vocabulario mucho mas pequeno. No se dispone de datos de otros modelos de la familia BabyLM para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- Ventana de contexto muy limitada (256 tokens), insuficiente para conversaciones multi-turno, documentos largos o tareas de recuperacion aumentada.
- Solo soporta ingles; no hay evidencia de capacidad multilingue ni de transferencia a otras lenguas.
- Modelo base de completado, no ajustado por instrucciones: no se debe esperar que siga ordenes complejas ni que mantenga un rol de asistente.
- Riesgo elevado de alucinacion y de afirmaciones facturadas incorrectas, dado su tamano y la naturaleza sintetica del corpus de entrenamiento.
- Sesgos potenciales heredados de los datos destilados por DeepSeek3 y Gemma-27B, incluida la simplificacion excesiva y posibles sesgos culturales del contenido de Wikipedia reescrito.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero conviene revisar las condiciones de los datasets de origen (BabyLM y Wikipedia) antes de redistribuir derivados.
- No se documentan cuantizaciones, integraciones con servidores de inferencia ni garantias de estabilidad en produccion; no es adecuado para sistemas en produccion con requisitos de fiabilidad.
- El modelo tiene muy pocas descargas y likes en Hugging Face, por lo que no cuenta con validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sixf0ur/tiny-lm-8M
- Dataset nano_wiki: https://huggingface.co/datasets/sixf0ur/nano_wiki
- Dataset babylm_eng_distilled_1024: https://huggingface.co/datasets/sixf0ur/babylm_eng_distilled_1024
- Proyecto BabyLM: https://babylm.github.io/
- lm-evaluation-harness (herramienta de evaluacion citada): https://github.com/EleutherAI/lm-evaluation-harness
- Repositorio de transformers: https://github.com/huggingface/transformers

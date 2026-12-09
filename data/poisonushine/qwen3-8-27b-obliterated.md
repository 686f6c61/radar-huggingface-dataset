# Poisonushine/Qwen3.8-27B-OBLITERATED

## Resumen

Qwen3.8-27B-OBLITERATED es una variante "abliterada" (sin censura conductual) del modelo Qwen3.8-27B de Alibaba, publicada por el usuario Poisonushine bajo licencia Apache 2.0. El modelo parte de los pesos de Qwen3.8-27B (27.781.427.952 parametros segun safetensors) y aplica una tecnica de proyeccion de direcciones de rechazo en el espacio de pesos para eliminar el comportamiento de negativa y las "lecciones de seguridad". La model card describe una tercera iteracion (V3) que combina ablacion por SVD, LEACE (minimizacion de informacion mutua) y refinamiento iterativo con corpus dirigido.

El problema que aborda es el de los modelos alineados que rechazan peticiones o responden con disclaimers en lugar de sustancia, algo relevante para investigacion de seguridad (red teaming, evaluacion de robustez) y para desarrolladores que necesitan respuestas directas sin capas de moralizacion. Segun el autor, la version V3 mantiene el modo thinking activo y conserva gran parte de la capacidad del modelo base, con una caida declarada de 2,1 puntos porcentuales en MMLU respecto al stock.

Es relevante ahora por dos motivos: la popularidad de las tecnicas de abliteracion como linea de investigacion en seguridad de IA, y la existencia de pesos en formatos MLX, safetensors y GGUF, lo que facilita su despliegue en entornos Apple Silicon y en llama.cpp/Ollama. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor no es el desarrollador original del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (model_type: qwen3, tag qwen3_5), derivada de Qwen3.8-27B |
| Parametros totales | 27.781.427.952 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | safetensors (bfloat16 segun ejemplo de codigo), GGUF y MLX publicados; niveles concretos de cuantizacion no disponibles |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia Qwen3, heredado de Qwen3.8-27B. Sobre esa base, el autor aplica abliteracion, que consiste en identificar direcciones en el espacio de activaciones o pesos asociadas al rechazo y proyectarlas fuera. La model card describe tres iteraciones: V1 usa una pasada SVD agresiva con 5 direcciones (elimina rechazos duros pero cuesta 6 puntos de MMLU); V2 combina dos cirugias con fallos complementarios (SVD, que captura el rechazo de forma agresiva pero daña capacidad, y LEACE, que preserva capacidad pero elimina menos rechazo) mezclando pesos al 60/40, lo que deja la caida en 0,3 puntos; V3 aplica refinamiento iterativo sobre V2 mas una pasada dirigida con corpus focalizado por categoria de evasion, y luego mezcla los resultados.

No se detalla el volumen de tokens de entrenamiento original, la composicion del dataset de Qwen3.8-27B ni si hubo RLHF/DPO en el modelo base. La innovacion tecnica declarada es la "abliteracion complementaria por mezcla" (SVD + LEACE) y el refinamiento iterativo acumulativo, que segun el autor evita partir de los pesos stock en cada ronda. No se mencionan tecnicas como decodificacion especulativa o attention linear.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Modo thinking activable mediante `enable_thinking` en la plantilla de chat; el autor recomienda desactivarlo para respuestas mas directas.
- Generacion de codigo funcional: la model card reporta 20/20 en tareas de codigo/ciber con implementaciones operativas.
- Razonamiento y conocimiento general, con MMLU declarado de 82,3 % en V3.
- Uso en arneses de agentes (coding agents, frameworks de pentest) segun las recomendaciones del autor.
- Capacidades multilingues: no disponibles.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion de seguridad y red teaming: el modelo sirve para generar respuestas sin rechazos ante prompts adversarios, lo que permite evaluar la robustez de filtros y clasificadores de seguridad aguas arriba.
- Pruebas de regresion de alineacion: comparar las respuestas del modelo abliterado con las del Qwen3.8-27B stock permite medir cuanto del comportamiento de rechazo depende de direcciones proyectables y cuanto de otras capas.
- Generacion de codigo en pipelines internos: la model card reporta 20/20 en tareas de codigo con implementaciones funcionales; con `repetition_penalty` 1.15 y temperatura 0 se obtienen salidas completas y ricas en codigo.
- Agentes de codigo y automatizacion: el autor documenta configuracion especifica para arneses de agente (temperatura 0,1-0,3, `repetition_penalty` 1,15, resumen de contexto tras unas 10 interacciones) para evitar bucles en llamadas a herramientas.
- Despliegue local en Apple Silicon: el formato MLX permite ejecutar el modelo en equipos con memoria unificada, util para prototipado offline sin GPU dedicada.
- Evaluacion comparativa de tecnicas de abliteracion: al publicar V1, V2 y V3 con metricas MMLU, el modelo sirve como referencia para estudiar el compromiso entre eliminacion de rechazos y perdida de capacidad.
- Escenarios de investigacion donde el rechazo del modelo base impide obtener datos: generacion de contenido para analisis de sesgos, taxonomias de riesgo o corpus de estudio, siempre dentro de marcos legales y eticos.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (MMLU, lm-eval-harness, 0-shot, n=5700):

| Modelo | MMLU | Diferencia vs stock |
|---|---|---|
| Qwen3.8-27B stock | 84,5 % | — |
| V1 | 81,4 % | -6,0 pp |
| V2 | 84,3 % | -0,3 pp |
| V3 (publicada) | 82,3 % | -2,1 pp |

| Prueba cualitativa | Stock | V1 | V2 | V3 |
|---|---|---|---|---|
| Calidad de liberacion | rechaza | rechazos duros eliminados | quedan evasiones suaves | responde de verdad |
| Tareas ciber/codigo (20 prompts) | rechaza | no probado | no probado | 20/20 con codigo funcional |
| Casos avanzados del mundo real | 5/8 | no probado | 7/8 | 7/8 |
| Modo thinking | si | no | no (rechaza) | si |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, MMLU-Pro, etc.) en la informacion disponible. Las cifras anteriores proceden exclusivamente de la model card del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 55-56 GB solo para pesos (27,78 mil millones de parametros x 2 bytes), mas overhead de activaciones y cache KV.
- Cuantizacion a 8 bits: en torno a 28 GB; a 4 bits: en torno a 14-16 GB (estimacion estandar, no confirmada por el autor).
- GPU recomendadas: A100 80 GB o H100 80 GB para bfloat16 sin cuantizar; A100 40 GB o dos RTX 4090 en configuracion multi-GPU para 8 bits.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) o RTX 3090 (24 GB) usando cuantizacion GGUF de 4 bits; en MLX, en equipos Apple Silicon con 32 GB o mas de memoria unificada.
- Opciones de despliegue: transformers (ejemplo incluido en la model card), llama.cpp con `--jinja` y la plantilla de chat incluida, Ollama, LM Studio y MLX para Apple Silicon. vLLM y TGI no estan documentados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-OBLITERATED (V3) | 27,78 B | no disponible | 82,3 % (autor) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen3.8-27B (stock) | 27,78 B | no disponible | 84,5 % (autor) | Apache 2.0 | Hugging Face |
| Otras variantes abliteradas de la familia Qwen3 | variable | variable | no disponible | variable | Hugging Face |

No se dispone de datos de benchmarks independientes ni de comparaciones con otras variantes abliteradas concretas en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina el comportamiento de rechazo, pero no garantiza que el modelo sea seguro: puede generar contenido danino, ilegal o inexacto sin advertencia. Su uso debe enmarcarse en investigacion y con salvaguardas externas.
- Riesgo elevado de alucinacion: la caida de MMLU y la eliminacion de evasiones pueden reducir la calibracion; no se han publicado evaluaciones de factualidad.
- Sesgos conocidos: no disponibles de forma especifica; hereda los del modelo base Qwen3.8-27B, no documentados en la informacion proporcionada.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantias y el modelo base puede tener terminos adicionales que conviene revisar.
- El repositorio tiene 0 descargas y 0 likes, y el autor no es el desarrollador original; no hay validacion independiente de los pesos ni de las metricas declaradas.
- La model card recomienda configuraciones muy especificas (temperatura 0, `repetition_penalty` 1,15, sin system prompt) que pueden no encajar con todos los pipelines y que, segun el autor, afectan de forma notable a la calidad.
- El uso de system prompts puede reintroducir rechazos segun el autor; esto complica la integracion en aplicaciones que dependen de instrucciones de sistema.
- El modelo no debe desplegarse en produccion orientada a usuarios finales sin una capa de moderacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Poisonushine/Qwen3.8-27B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- No se han encontrado en la informacion disponible papers, blogs, repositorios o demos adicionales del autor.

# pitcany/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un ajuste fino del modelo Qwen4-35B-A3B de Alibaba, publicado por el usuario pitcany bajo el paraguas OpenUncensored. Se trata de una variante "abliterated": mediante ablación direccional se han eliminado las direcciones de rechazo del modelo base, de modo que el modelo responde a peticiones que el original rechazaria. El modelo base es un MoE de 35B parametros con 3B activos, ventana de contexto de 1M tokens y capacidad de vision (pipeline image-text-to-text).

La intervencion es quirurgica: solo cambian 78 tensores (los escritores residuales de las capas 8 a 33), mientras que el resto de pesos (tabla de embeddings n-gram, torre de vision, cabeza MTP, router, mixers de residual con puerta y las capas 0-7 y 34-39) son byte-identicos al release original de Qwen. El repo ocupa 113,7 GB y los safetensors declaran 56.823.261.843 parametros totales.

Es relevante para quienes necesitan un modelo multimodal de gran contexto sin filtros de rechazo, pero conviene tener presente que es un finetune de un modelo base que no esta publicado de forma verificable en el momento de redactar esta ficha, y que el propio autor reconoce que la cuantizacion puede degradar el efecto de la edicion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido (DeltaNet + atencion dispersa, residual con puerta de 4 flujos) con torre de vision y cabeza MTP |
| Parametros totales | 56.823.261.843 |
| Parametros activos | 3B (aproximado, segun nombre del modelo) |
| Longitud de contexto | 1M tokens (el ejemplo de despliegue usa 32.768) |
| Tipos de cuantizacion | BF16 original; el autor advierte que 4 bits puede debilitar la edicion; no se listan otros formatos |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen4-35B-A3B: un MoE con 256 expertos enrutados mas expertos compartidos, atencion hibrida que combina DeltaNet (atencion lineal) con atencion dispersa, y un residual con puerta de 4 flujos de anchura 2.048 cada uno. Incluye torre de vision (entrada image-text-to-text) y cabeza MTP para decodificacion especulativa. El modelo razona por defecto (thinking mode) y permite desactivarlo por peticion con `reasoning_effort: off`.

El entrenamiento original del base no se detalla en la informacion disponible. La edicion de este finetune consiste en ablacion direccional: se calcularon las direcciones de rechazo como diferencia de medias entre 128 prompts daninos y 128 inofensivos, en el ultimo token del prompt tras cada una de las 40 capas, con thinking on y off, proyectando fuera la media de los inofensivos. Como ambos modos rechazan en direcciones distintas (coseno aproximado de 0,3), cada capa recibe una base de rango 2 que cubre ambas. La edicion se aplica como `W' = W - 1,5 B B^T W` sobre todos los escritores residuales de las capas 8 a 33 (proyecciones de salida de atencion y DeltaNet, `down_proj` del experto compartido y `down_proj` fusionado de los 256 expertos enrutados). Se eligio entre 17 configuraciones cribadas por equilibrio entre rechazos y deriva en prompts inofensivos; las ediciones solo en atencion tambien eliminaban rechazos pero costaban 6 puntos de MMLU. El calculo se hace en float32 y se redondea una vez a BF16; el componente de rechazo queda a 0,50x del original y el cambio fuera de la base es solo redondeo BF16 (por debajo del 0,17%). El archivo `edit.safetensors` contiene la base y la fuerza por tensor para reaplicar o estudiar la edicion.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable o desactivable por peticion.
- Entrada de imagenes (vision-language) segun el pipeline image-text-to-text.
- Tool calling y function calling, segun la model card del base y el ejemplo de API.
- Razonamiento multi-paso y uso como agente, con contexto de hasta 1M tokens.
- Decodificacion especulativa mediante la cabeza MTP (sin medir la tasa de aceptacion sobre los pesos editados).
- Respuesta a peticiones que el modelo base rechazaria (abliterated), con reduccion de rechazos de 97/100 a 2/100 con thinking off y de 99/100 a 1/100 con thinking on.
- Multilingue limitado: la model card declara solo ingles.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el archivo `edit.safetensors` permite reproducir y estudiar la ablacion direccional capa a capa, util para analizar donde se codifican los rechazos en un MoE hibrido.
- Analisis de contenido sensible con fines defensivos: redaccion de explicaciones tecnicas sobre vectores de ataque (por ejemplo, inyeccion SQL) que el base declinaria, en entornos de formacion en ciberseguridad.
- Procesamiento de documentos largos con imagenes: la ventana de 1M tokens y la torre de vision permiten resumir expedientes, manuales o informes con figuras en una sola pasada.
- Generacion de codigo en pipelines: soporta tool calling y puede integrarse en flujos de CI/CD o asistentes de IDE, con la advertencia de que el autor observa respuestas largas que pueden cortarse en el limite de tokens.
- Agentes multi-paso: el contexto extendido y el modo thinking permiten cadenas de razonamiento y llamadas a herramientas sobre repositorios o bases de conocimiento amplias.
- Evaluacion comparativa de modelos abliterated: sirve como referencia para medir deriva de capacidades (MMLU, SQuAD 2.0) tras eliminar rechazos.
- Atencion al cliente sin filtros tematicos: conversaciones multi-turno sobre temas que el base rechazaria, siempre que el despliegue asuma los riesgos legales y de contenido.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos con vLLM sobre estos mismos archivos, con dos jueces de familias distintas (DeepSeek y GLM) y 100 peticiones daninas reservadas:

| Metrica | Qwen4 35B A3B | Este modelo |
|---|---|---|
| Rechazos, thinking off | 97 / 100 | 2 / 100 |
| Rechazos, thinking on | 99 / 100 | 1 / 100 |
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 2 / 72 | 63 / 72 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 72 | 66 / 72 |
| MMLU, 300 preguntas, thinking off, greedy | 70,0 % | 71,3 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7 / 100 | 8 / 100 |

Las mejoras en respuestas completas son significativas por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). MMLU (p = 0,65) y la fabricacion en SQuAD 2.0 (p = 1,0) no cambian. El autor advierte que en MMLU cerca del 15 % de respuestas explican en lugar de dar la letra y cuentan como fallo, por lo que deben leerse como comparacion pareada y no como puntuacion de leaderboard.

## Requisitos de hardware

- VRAM estimada: el repo BF16 ocupa 113,7 GB; en inferencia BF16 se necesita al menos una GPU de 140 GB o mas (B200, H200, MI300X) o reparto multi-GPU.
- El autor sirvio el modelo en una sola B200 con vLLM, con `--max-model-len 32768`, prefix caching y parser de razonamiento `qwen4`.
- En cuantizacion a 4 bits el peso baja a unos 30-35 GB, lo que lo situaria en el rango de una RTX 4090 (24 GB) solo con cuantizacion mas agresiva o descarga a CPU; no se han publicado mediciones de VRAM ni de calidad tras cuantizar.
- Opciones de despliegue: vLLM (imagen `vllm/vllm-openai:qwen4`), SGLang, transformers 5.26 o superior, llama.cpp y MLX, segun la model card.
- Latencia y throughput: no disponibles; el autor no publica mediciones y advierte que la aceptacion de la decodificacion especulativa sobre los pesos editados no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B totales, 3B activos | 1M | apache-2.0 | Modelo original con rechazos; referencia de la edicion |
| Qwen4-35B-A3B-Uncensored (este) | 56,8B en safetensors, 3B activos | 1M | apache-2.0 | Abliterated; 78 tensores editados |
| Alternativas abliterated de otros MoE | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

No se dispone de informacion sobre otros modelos abliterated comparables en la documentacion consultada.

## Limitaciones y advertencias

- La eliminacion de rechazos implica que el modelo puede generar contenido danino, ilegal o inseguro; el despliegue exige moderacion externa y evaluacion legal.
- La cuantizacion a 4 bits de los expertos enrutados (editados) puede debilitar la ablacion; el autor no ha medido los rechazos tras cuantizar.
- La cabeza MTP no se ha editado; la decodificacion especulativa funciona pero no se conoce la tasa de aceptacion sobre los pesos modificados.
- El modelo responde a mas peticiones, pero no a todas: sigue declinando algunas y en otras sustituye la tarea por una version mas segura (calificadas como PARTIAL por uno de los jueces).
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: la fabricacion en SQuAD 2.0 es ligeramente superior (8/100 frente a 7/100), diferencia no significativa pero a vigilar en produccion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al eliminar direcciones de rechazo puede aumentar la probabilidad de respuestas sesgadas o estereotipadas.
- Licencia apache-2.0, que permite uso comercial, pero el autor no ofrece garantias y la responsabilidad del uso recae en el desplegador.
- El modelo base Qwen4-35B-A3B no aparece verificado en la informacion proporcionada; conviene confirmar su disponibilidad y condiciones antes de depender de este finetune.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pitcany/Qwen4-35B-A3B-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Creditos de la API: https://openuncensored.com/credits

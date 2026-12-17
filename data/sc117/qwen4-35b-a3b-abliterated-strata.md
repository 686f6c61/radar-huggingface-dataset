# SC117/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una cuantizacion GGUF del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. La publica el usuario SC117 en Hugging Face bajo el formato propietario "Strata" (con variantes v1.2 y v3, y cuantizacion q4-lite), y aplica una tecnica de "abliteration" que elimina las capas de rechazo del modelo original, dando lugar a una variante sin censura orientada a red-teaming.

El modelo conserva la naturaleza multimodal del base (pipeline image-text-to-text), soporta contexto largo, modo de razonamiento y prediccion multi-token (MTP), y esta disponible en ingles y chino. Su relevancia actual radica en que demuestra el ecosistema de cuantizacion comunitaria sobre arquitecturas MoE modernas: reduce el peso del modelo a un tamano manejable para hardware de consumo (repositorio de 122,2 GB con multiples variantes) manteniendo las capacidades del base, aunque con las contrapartidas de seguridad que implica la abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts), multimodal image-text-to-text |
| Parametros totales | 35B (20.480.395.008 segun metadatos de pesos del Hub) |
| Parametros activos | 3B (A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4-lite (formato Strata); variantes UD y GSQ-RCO en repositorios hermanos |
| Idiomas soportados | en, zh |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (formato Strata v1.2 / v3) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del Qwen4-35B-A3B original, un transformer de tipo mixture-of-experts con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia cercano al de un modelo de 3B manteniendo la capacidad representacional de 35B. El pipeline image-text-to-text indica que la arquitectura incorpora un encoder de vision para entrada de imagenes junto al decoder de texto. Los tags del modelo mencionan soporte de contexto largo, modo de razonamiento y MTP (multi-token prediction), una tecnica de decodificacion especulativa integrada en el entrenamiento que acelera la generacion.

La modificacion "abliterated" consiste en una intervencion sobre los pesos (tipicamente ortogonalizacion de las direcciones de rechazo en las activaciones) que suprime el comportamiento de negativa a responder ante peticiones sensibles. El autor etiqueta el proceso como "tensor-transplant", indicando una transferencia selectiva de tensores entre variantes. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el base utilizo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con modo de razonamiento (thinking) segun los tags del modelo.
- Procesamiento de imagenes y texto (image-text-to-text) mediante el encoder de vision del base.
- Generacion de codigo y matematicas (capacidad heredada del base Qwen4, sin datos cuantitativos en la ficha).
- Contexto largo, segun los tags "long-context".
- Prediccion multi-token (MTP) para decodificacion especulativa y mayor throughput.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento sin censura (abliterated), orientado a red-teaming y evaluacion de seguridad.
- No se indica soporte explicito de tool calling ni de agentes en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo permite generar respuestas que el base rechazaria, lo que lo hace util para auditar filtros de contenido y construir conjuntos de pruebas adversarios antes de desplegar sistemas de moderacion.
- Investigacion sobre alineacion y abliteration: comparar las respuestas del modelo abliterated frente al base Qwen4-35B-A3B permite medir el impacto de la supresion de capas de rechazo en calidad, coherencia y sesgo.
- Inferencia local en hardware de consumo: al estar cuantizado en q4-lite con 3B parametros activos, es viable ejecutarlo en GPUs consumer con VRAM limitada mediante llama.cpp u Ollama, algo inviable con el base en precision completa.
- Analisis de imagenes en entornos con recursos restringidos: el pipeline image-text-to-text permite describir, clasificar o extraer informacion de imagenes en estaciones de trabajo sin GPU de datacenter.
- Generacion de contenido en ingles y chino: util para tareas bilingues de redaccion, traduccion asistida o resumen donde se requiera un modelo compacto.
- Experimentacion con decodificacion especulativa: el soporte MTP permite estudiar tecnicas de aceleracion de inferencia en arquitecturas MoE cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con cuantizacion q4-lite sobre 35B parametros totales, el peso ronda los 18-20 GB; el repositorio completo ocupa 122,2 GB por incluir multiples variantes y ficheros.
- GPU recomendadas: A100 40GB, H100 80GB o L40S para despliegue en produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para la variante q4-lite.
- GPU consumer: si cabe en RTX 4090, RTX 3090 y, con cuantizaciones mas agresivas, en GPUs de 16 GB.
- Opciones de despliegue: llama.cpp y Ollama para el formato GGUF; vLLM y TGI no soportan de forma nativa el formato Strata segun la informacion disponible.
- Latencia y throughput: no disponibles; el uso de MTP y 3B parametros activos sugiere throughput alto, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF (Strata) | Abliterated, multimodal, en/zh |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | Apache-2.0 | safetensors | Modelo original con filtros de seguridad |
| Qwen4-35B-A3B-abliterated-Basalt | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Variante hermana del mismo autor |
| Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | no disponible | Apache-2.0 | GGUF | Variante UD del mismo autor |

## Limitaciones y advertencias

- La abliteration elimina las capas de rechazo del modelo: puede generar contenido danino, ilegal o inseguro y no debe desplegarse en produccion orientada a usuarios finales sin moderacion adicional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion q4-lite puede degradar la precision respecto al base en precision completa.
- Idiomas limitados a ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia Apache-2.0 permite uso comercial, pero el responsable del despliegue asume la responsabilidad legal sobre el contenido generado por un modelo sin censura.
- El formato Strata es propietario del autor y no tiene soporte nativo en los principales frameworks de inferencia; requiere llama.cpp u Ollama.
- No hay benchmarks publicados que permitan verificar la calidad tras la cuantizacion y la abliteration.
- La longitud de contexto no esta especificada, lo que dificulta planificar aplicaciones que dependan de ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Model card en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/README.zh-CN.md
- Variante UD GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Basalt: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Variante Swift: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B

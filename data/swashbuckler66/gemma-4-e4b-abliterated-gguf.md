# swashbuckler66/Gemma-4-E4B-Abliterated-GGUF

## Resumen

Gemma-4-E4B-Abliterated-GGUF es una version "abliterada" del modelo google/gemma-4-E4B-it, publicada por el usuario swashbuckler66 (con referencias a DuoNeural en la model card). La abliteracion es una tecnica de post-entrenamiento que elimina los vectores de rechazo del modelo para reducir las negativas a peticiones, manteniendo supuestamente la capacidad cognitiva original. En este caso se aplico un metodo de biproyeccion ortogonal con preservacion de norma sobre las capas 0-41.

El modelo se distribuye unicamente en formato GGUF cuantizado a 4 bits (q4_k_m), lo que lo hace apto para inferencia en CPU y GPU de consumo mediante llama.cpp, Ollama o LM Studio. Segun la model card, el modelo base tiene 8B parametros totales y 4.5B efectivos, orientado a despliegue en dispositivos de borde. La relevancia de esta publicacion reside en su caracter experimental: es un derivado no oficial de un modelo de Google con la alineacion de seguridad modificada, y su uso en produccion conlleva riesgos que deben evaluarse con cuidado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4), segun el modelo base |
| Parametros totales | 8B (segun model card) |
| Parametros activos | 4.5B efectivos (segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit GGUF (q4_k_m) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo deriva de google/gemma-4-E4B-it, un transformer de la familia Gemma 4 con 8B parametros totales y 4.5B efectivos segun la model card. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

La innovacion principal de esta variante es la abliteracion: un proceso de post-entrenamiento que identifica y elimina los vectores de direccion asociados a los rechazos de seguridad mediante biproyeccion ortogonal con preservacion de norma. Segun el autor, se aplico de forma independiente por capa en las capas 0-41, con una tecnica denominada Expert-Granular Abliteration (EGA) mediante una version parcheada de heretic-llm. Los resultados reportados son una tasa de rechazo inicial de aproximadamente 100/100 y una tasa final de 3/100, con una divergencia KL de 0.0671, que el autor interpreta como indicador de baja perdida de capacidades.

## Capacidades

- Generacion de texto en el estilo del modelo base Gemma 4 E4B-it.
- Reduccion significativa de rechazos ante peticiones que el modelo original rechazaria (tasa reportada de 3/100).
- Capacidad de generacion de codigo (la model card incluye la etiqueta "code").
- Compatibilidad con el ecosistema transformers, llama.cpp, Ollama y LM Studio.
- Capacidades de razonamiento, matematicas, vision o tool calling: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el efecto de la abliteracion en la tasa de rechazos y en la calidad de las respuestas, comparando con el modelo base google/gemma-4-E4B-it. El autor reporta una divergencia KL de 0.0671, lo que facilita analisis cuantitativos de la perdida de capacidades.
- Generacion creativa sin restricciones de contenido: escritura de ficcion, guiones o narrativa donde las negativas del modelo alineado resultan limitantes. La cuantizacion q4_k_m permite ejecutarlo en equipos modestos.
- Evaluacion de riesgos en pipelines de IA: uso como caso de prueba para medir como se comportan los sistemas de moderacion y filtrado cuando el modelo subyacente ha perdido sus rechazos.
- Despliegue local con Ollama o LM Studio: la model card incluye instrucciones directas (`ollama run hf.co/DuoNeural/Gemma-4-E4B-Abliterated-GGUF`), lo que facilita prototipado rapido en portatiles o estaciones de trabajo sin GPU dedicada.
- Experimentos de destilacion o fine-tuning: al estar en formato GGUF 4-bit, puede servir como base para experimentos de cuantizacion o comparativas de calidad frente a otras cuantizaciones del mismo modelo base.
- Analisis de sesgos y comportamiento: util para investigadores que necesitan un modelo con baja tasa de rechazo para estudiar respuestas en dominios sensibles bajo condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas internas del proceso de abliteracion (tasa de rechazo 3/100 y divergencia KL 0.0671), sin resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para la cuantizacion q4_k_m de un modelo de 8B parametros (estimacion orientativa; no confirmada en la informacion disponible).
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, cabria en GPUs de consumo como RTX 3060 12GB, RTX 4070 o superiores.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 6 GB o mas de VRAM, y tambien en CPU mediante llama.cpp.
- Opciones de despliegue: Ollama, LM Studio, llama.cpp (formato GGUF). Compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| swashbuckler66/Gemma-4-E4B-Abliterated-GGUF | 8B totales / 4.5B efectivos | no disponible | Apache 2.0 | GGUF 4-bit | Version abliterada, tasa de rechazo 3/100 |
| google/gemma-4-E4B-it | 8B totales / 4.5B efectivos | no disponible | Apache 2.0 | safetensors (original) | Modelo base oficial, alineacion estandar |
| Otras variantes abliteradas de Gemma | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El modelo ha eliminado deliberadamente sus mecanismos de rechazo, por lo que puede generar contenido que el modelo base rechazaria. El autor declara que el usuario es responsable de un uso etico y conforme a la ley.
- Riesgo de alucinacion no cuantificado: no hay benchmarks publicados que verifiquen la preservacion de capacidades mas alla de la divergencia KL reportada por el autor.
- La tasa de rechazo residual (3/100) indica que no es completamente "uncensored", aunque la model card lo etiqueta como tal.
- La informacion sobre contexto, idiomas y capacidades especificas (vision, tool calling) no esta disponible en la ficha; debe consultarse la documentacion del modelo base.
- Es un derivado no oficial: no cuenta con el respaldo de Google y la calidad del proceso de abliteracion no ha sido verificada de forma independiente.
- La model card mezcla referencias a swashbuckler66 y a DuoNeural (incluyendo comandos de Ollama que apuntan a `DuoNeural/Gemma-4-E4B-Abliterated-GGUF`), lo que sugiere posibles discrepancias entre el repositorio y la documentacion; conviene verificar el identificador correcto antes de desplegar.
- La cuantizacion 4-bit puede degradar ligeramente la calidad respecto al modelo en precision completa.
- Uso comercial: la licencia Apache 2.0 lo permite, pero las implicaciones legales y eticas de desplegar un modelo sin salvaguardas en produccion deben evaluarse con cuidado.

## Enlaces

- Hugging Face: https://huggingface.co/swashbuckler66/Gemma-4-E4B-Abliterated-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- DuoNeural en Hugging Face: https://huggingface.co/DuoNeural
- DuoNeural en GitHub: https://github.com/DuoNeural
- DuoNeural en X: https://x.com/DuoNeural
- Newsletter de DuoNeural: https://duoneural.beehiiv.com
- Sitio de DuoNeural: https://duoneural.com
- Publicacion Nano-CTM: https://doi.org/10.5281/zenodo.19775622
- Publicacion Recurrence as World Model: https://doi.org/10.5281/zenodo.19810620
- Publicacion Per-Object Slot Decomposition: https://doi.org/10.5281/zenodo.19846804

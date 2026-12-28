# VoidBee/Qwen4-35B-A3B-EXL3-2.56bpw

## Resumen

VoidBee/Qwen4-35B-A3B-EXL3-2.56bpw es una cuantizacion EXL3 de baja precision del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario VoidBee bajo licencia Apache 2.0. Se trata de un checkpoint derivado, no de un modelo entrenado desde cero: su proposito es reducir la huella de memoria del modelo original para facilitar su despliegue en GPU con recursos limitados.

La cuantizacion se ha realizado con ExLlamaV3 (EXL3) 1.7.1 a 2.56 bits por peso en el decoder, con el LM head y el codificador de vision a 6 bpw y el modulo MTP a 4 bpw, usando el codebook `mul1` y calibracion sobre 128 muestras de 2048 tokens extraidas de Wikipedia en ingles y OpenThoughts3-1.2M. El resultado es un repositorio de 14,2 GB con 7.046.921.856 parametros almacenados en formato safetensors, pensado para consumirse con la libreria exllamav3.

El modelo es relevante para desarrolladores que quieren ejecutar un modelo Qwen4 de arquitectura MoE en GPUs de consumo o en servidores con VRAM ajustada, sacrificando precision del decoder a cambio de una reduccion sustancial del tamano frente al checkpoint original. La ficha se limita a documentar lo disponible en el repositorio y en los metadatos publicados; no hay informacion sobre benchmarks ni sobre capacidades verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE (tag `qwen4_moe`), cuantizada con EXL3 (ExLlamaV3) |
| Parametros totales | 7.046.921.856 parametros almacenados en los pesos; el modelo base se denomina 35B-A3B (35B totales, 3B activos segun la nomenclatura), aunque el dato no se detalla en la ficha del hub |
| Parametros activos | no disponible (el nombre del base indica 3B activos, pero no se confirma en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 2.56 bpw en decoder, 6 bpw en LM head, 6 bpw en codificador de vision, 4 bpw en MTP; codebook `mul1` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen/Qwen4-35B-A3B es una arquitectura MoE (Mixture of Experts) identificada en el repositorio con la etiqueta `qwen4_moe`. El checkpoint cuantizado conserva la estructura del base, incluyendo un codificador de vision y un modulo MTP (multi-token prediction, segun la terminologia habitual de los modelos Qwen), cuyos pesos se cuantizaron a 6 bpw y 4 bpw respectivamente, frente a los 2.56 bpw del decoder. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset de preentrenamiento ni si se aplico RLHF o DPO.

La innovacion tecnica principal de esta distribucion es la propia cuantizacion EXL3: un metodo de cuantizacion por bloques con codebooks aprendidos, orientado a inferencia de alto rendimiento con ExLlamaV3. El proceso de calibracion utilizo 128 muestras de 2048 tokens procedentes de `wikimedia/wikipedia` (subconjunto `20231101.en`) y `open-thoughts/OpenThoughts3-1.2M`, que se tokenizaron unicamente para calcular estadisticas de activacion; no se redistribuye texto de esos datasets. La cuantizacion asimetrica de los pesos por modulo (decoder a 2.56 bpw, modulos criticos a mayor precision) busca preservar la calidad donde mas impacta la perdida. No se han publicado metricas que cuantifiquen esa perdida.

## Capacidades

- Generacion de texto en modo autoregresivo mediante la libreria exllamav3; no consta la lista de capacidades funcionales verificadas en la model card.
- Soporte de vision: el checkpoint incluye un codificador de vision cuantizado a 6 bpw, lo que indica que deriva de un modelo multimodal Qwen4.
- Prediccion multi-token (MTP): se cuantiza un modulo MTP a 4 bpw, lo que sugiere soporte de decodificacion especulativa o entrenamiento/prediccion multi-token, aunque no se documenta su uso.
- Razonamiento y generacion de codigo y matematicas: el base Qwen4 esta orientado a estas tareas, pero en la informacion disponible no se aportan metricas que lo confirmen para este checkpoint cuantizado.
- Tool calling, function calling y uso como agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; los idiomas del checkpoint no estan declarados en el hub.

## Casos de uso

- Servicio de chatbot con presupuesto de VRAM limitado: al ocupar el repo 14,2 GB, el modelo puede cargarse en una sola GPU de 24 GB (por ejemplo, RTX 4090) usando exllamav3, algo imposible con el checkpoint completo a mayor precision; se usaria como backend textual o multimodal de un asistente conversacional.
- Despliegue en entornos de desarrollo con GPUs de consumo: desarrolladores que quieren probar un modelo de la familia Qwen4 MoE en local pueden hacerlo con esta version cuantizada, integrando exllamav3 como motor de inferencia en un servidor personal o workstation.
- Generacion de codigo asistida en IDE y pipelines de CI/CD: el modelo base es un Qwen4 orientado a generacion de codigo y razonamiento; el checkpoint se integraria mediante la API de exllamav3 para completar codigo o revisar diffs en tareas de automatizacion de bajo coste por inferencia.
- Analisis de documentos con imagenes: el codificador de vision cuantizado a 6 bpw permite procesar capturas, diagramas o paginas escaneadas junto con texto, por ejemplo para extraer informacion de informes tecnicos en un pipeline de administracion documental.
- Prototipado de agentes multi-paso con presupuesto ajustado: el checkpoint se emplearia en entornos de evaluacion donde se necesita un modelo de 30B+ parametros con activacion MoE de bajo coste por token, siempre que se valide primero el soporte de tool calling del base.
- Investigacion sobre cuantizacion y replicabilidad: el repositorio documenta la configuracion exacta (EXL3 1.7.1, bpw por modulo, codebook, calibracion), lo que lo convierte en un caso util para estudiar la perdida de calidad de EXL3 a 2.56 bpw en modelos MoE con vision y MTP.
- Entornos educativos y laboratorios con infraestructura compartida: al reducir el tamano a 14,2 GB, varios estudiantes o investigadores pueden ejecutar el modelo en equipos independientes sin acceso a nodos con VRAM grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 14,2 GB en disco en formato safetensors EXL3; la carga en memoria depende de la implementacion de exllamav3 (no documentada en la model card). Como referencia practica, cabe esperar que necesite del orden de 15-18 GB de VRAM incluyendo cache y overhear, cifra orientativa y no confirmada por el autor.
- GPU recomendadas: no disponibles en la informacion; por tamano, encaja en GPUs de 24 GB (RTX 4090, RTX 3090, L4), en A100/H100 de 40/80 GB con holgura, y queda fuera de GPUs de 8-12 GB salvo despliegue parcial en CPU con penalizacion de latencia.
- Caben en GPU de consumo: si, en modelos con 24 GB o mas, siempre que la implementacion EXL3 lo permita; no hay datos de latencia que confirmen el rendimiento.
- Opciones de despliegue: exllamav3 (libreria declarada); no se documenta conversion a GGUF, Ollama, vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros (almacenados) | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoidBee/Qwen4-35B-A3B-EXL3-2.56bpw | 7.046.921.856 (EXL3, 2.56 bpw decoder) | no disponible | safetensors (exllamav3) | Apache 2.0 | 117 descargas, 1 like |
| Qwen/Qwen4-35B-A3B | 35B (segun nombre; activos 3B segun nombre) | no disponible | no disponible | Apache 2.0 (segun la model card del derivado) | no disponible |
| Otros derivados de Qwen4-35B-A3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con el modelo base; no se encontraron en la busqueda datos de otros checkpoints cuantizados de la misma familia que permitan una comparativa numerica.

## Limitaciones y advertencias

- Es una cuantizacion a 2.56 bpw en el decoder, una precision muy agresiva; la perdida de calidad frente al modelo base no esta cuantificada en la model card y debe evaluarse en la tarea objetivo antes de usarlo en produccion.
- No se han publicado benchmarks ni metricas de evaluacion del checkpoint.
- Los idiomas soportados no estan declarados; la calibracion uso exclusivamente texto en ingles, lo que puede perjudicar el rendimiento en castellano u otros idiomas frente al modelo original.
- La longitud de contexto no se especifica; no se puede asumir la del modelo base sin verificar el archivo de configuracion de ExLlamaV3.
- Licencia Apache 2.0 heredada del base: permite uso comercial y modificacion, con obligaciones de atribucion y nota de cambios. La model card atribuye los datos de calibracion a Wikipedia (CC BY-SA 4.0) y OpenThoughts3-1.2M (Apache 2.0), aunque no se redistribuye texto de esos datasets.
- La cuantizacion solo soporta la libreria exllamav3; no hay versiones GGUF ni compatibilidad documentada con otros motores, lo que limita la portabilidad.
- Al ser un derivado no oficial del modelo base, no cuenta con soporte ni validacion del equipo Qwen; el uso en produccion exige validacion propia.
- Riesgo de alucinacion y sesgos: no evaluados para este checkpoint; se heredan los del modelo base, desconocidos en esta informacion.

## Enlaces

- Repositorio del modelo cuantizado: https://huggingface.co/VoidBee/Qwen4-35B-A3B-EXL3-2.56bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Libreria ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Dataset de calibracion (Wikipedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset de calibracion (OpenThoughts3-1.2M): https://huggingface.co/datasets/open-thoughts/OpenThoughts3-1.2M
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

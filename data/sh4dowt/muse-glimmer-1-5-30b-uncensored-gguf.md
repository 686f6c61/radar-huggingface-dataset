# Sh4dowt/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una edicion cuantizada en formato GGUF del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Sh4dowt y generada con la herramienta AtomicChat. El paquete incorpora una edicion "uncensored" basada en una direccion de rechazo eliminada mediante una adaptacion LoRA de rango 1 aplicada con fuerza 1.1, orientada a usos conversacionales sin filtros de negativa. El modelo base pertenece a la familia Muse Glimmer de meta-models y procesa tanto texto como imagenes (pipeline image-text-to-text).

El repositorio pesa 259,4 GB e incluye, ademas de los pesos cuantizados en multiple precision (Q8_0, Q6_K y una familia de cuantizaciones de baja precision GSQ-RCO en el rango de 7,46 a 10,65 GB), un proyector visual en BF16 de 3,85 GB para el procesamiento de imagenes en CUDA. La ficha del autor destaca el uso de matrices de importancia (imatrix), cuantizacion con busqueda de asignacion de bits (GSQ), cuantizacion de reordenacion de rango (RCO) y precision mixta, todo compatible con llama.cpp y con decodificacion especulativa mediante dflash2.

Su relevancia radica en que permite ejecutar un modelo de aproximadamente 27.854 millones de parametros con capacidad multimodal en equipos de gama alta o, en configuraciones de 2 bits optimizadas, en entornos con menos de 10 GB de memoria. La licencia declarada es Apache 2.0, lo que facilita el uso comercial, aunque las pruebas publicadas se limitan a la fidelidad de la cuantizacion frente al BF16 y no incluyen evaluaciones de rendimiento, seguridad ni capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal texto-imagen del base Muse-Glimmer-1.5-30B) |
| Parametros totales | 27.854.794.240 (aproximadamente 27,85 mil millones) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, IQ2_XXS variantes (RXS, S, RM, RL), IQ3_S_RCO; GSQ-RCO; RCO con precision mixta |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual BF16 adicional para imagenes |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (revision 4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa) |
| Metodo de edicion | Direccion de rechazo eliminada con LoRA de rango 1 a fuerza 1.1 (incluida en cada archivo) |
| Tamano del repositorio | 259,4 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: no se especifica si emplea un transformer denso o MoE, ni se indica la composicion del corpus de entrenamiento, el numero de tokens, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documenta el metodo de entrenamiento del proyector visual. Todo lo que se conoce llega a traves de las etiquetas del repositorio: modelo cuantizado derivado de un base multimodal (image-text-to-text) de meta-models.

En el plano tecnico, la publicacion se centra en el proceso de cuantizacion. Se emplean matrices de importancia (imatrix) para ponderar la precision por canal, cuantizacion guiada de asignacion de bits (GSQ) para optimizar la distribucion de los bits entre capas, reordenacion de rango (RCO) para los formatos por debajo de 8 GB y precision mixta para los archivos mas grandes. La edicion uncensored consiste en una LoRA de rango 1 que revierte la direccion de rechazo del modelo, integrada con fuerza 1.1 en todos los archivos principales; se ofrece ademas el adaptador aislado para aplicar al modelo estandar. Esta edicion no modifica la arquitectura ni el contexto, solo la distribucion de respuestas ante solicitudes que el modelo base rechazaria.

## Capacidades

- Generacion de texto conversacional multi-turno con un estilo de asistente.
- Procesamiento de imagenes junto con texto (pipeline image-text-to-text) mediante un proyector visual BF16 de 3,85 GB en CUDA.
- Generacion de codigo, segun la evaluacion de prediccion de siguiente token sobre texto fuente de codigo incluida en la model card.
- Decodificacion especulativa con dflash2, orientada a acelerar la generacion en llama.cpp.
- La edicion uncensored reduce el comportamiento de rechazo heredado del modelo base (sin tasa de rechazo medida en la informacion disponible).
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento con etiquetas think.
- No se documenta capacidad multilingue ni de audio.

## Casos de uso

- Despliegue local de un asistente conversacional multimodal en una workstation con GPU de 24 GB o superior: los archivos Q8_0 (29,61 GB en disco) y Q6_K ofrecen fidelidad respecto al BF16 por encima del 96% de coincidencia en el siguiente token, adecuados para tareas de chat donde se controla el ruido de cuantizacion.
- Asistentes que describen imagenes o responden preguntas sobre capturas y diagramas: el pipeline image-text-to-text con el proyector BF16 permite analizar pantallas de depuracion, diagramas de arquitectura o documentacion escaneada junto a preguntas en texto.
- Escenarios con memoria muy limitada (portatiles con 8-10 GB de VRAM o RAM): las cuantizaciones GSQ-RCO de 7,95 GB y RCO de 9,80 GB ofrecen entre el 80,66% y el 88,53% de coincidencia con el BF16 en texto, una alternativa cuando no cabe un Q6_K o Q8_0.
- Investigacion sobre alineacion y rechazo: la edicion LoRA de rango 1 a fuerza 1.1, acompanada del adaptador aislado, permite comparar respuestas con y sin la edicion sobre el mismo modelo base.
- Generacion de codigo en entornos de desarrollo con restricciones de memoria: las variantes de 2 y 3 bits conservan entre el 79,39% y el 89,97% de coincidencia en prediccion de codigo, suficientes para autocompletado o borradores cuya salida se revisa.
- Experimentacion en pipelines de inferencia con llama.cpp y decodificacion especulativa dflash2: el autor documenta una velocidad de generacion de 53,1 tokens/s con Q8_0 en una A100, cifra util para dimensionar servidores de inferencia internos.
- Analisis de documentos con mezcla de texto e imagenes en entornos on-premise, aprovechando la licencia Apache 2.0 para uso comercial sin restricciones de redistribucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K y similares) en la informacion disponible. El autor indica explicitamente que no probo tasas de rechazo, MMLU, velocidad, vision ni contextos largos en los cinco archivos de baja precision. Las unicas metricas publicadas miden la fidelidad de la cuantizacion frente al modelo BF16:

| Archivo | GB en disco | Texto top-1 | Texto KL | Codigo top-1 | Codigo KL |
| --- | ---: | ---: | ---: | ---: | ---: |
| RCO IQ2_XXS_RXS | 7,46 | 76,882% | 0,463859 | 79,399% | 0,433517 |
| GSQ-RCO IQ2_XXS_S | 7,95 | 80,663% | 0,330077 | 81,953% | 0,326984 |
| RCO IQ2_XXS_RM | 8,70 | 84,806% | 0,197388 | 85,264% | 0,220786 |
| RCO IQ2_XXS_RL | 9,80 | 88,526% | 0,122957 | 88,404% | 0,142820 |
| RCO IQ3_S_RCO | 10,65 | 89,950% | 0,090141 | 89,974% | 0,103758 |

Datos de los archivos mayores publicados parcialmente en la model card:

| GGUF | GB en disco | Top-1 | KL medio | Tokens/s de prompt | Tokens/s de generacion |
| --- | ---: | ---: | ---: | ---: | ---: |
| Q8_0 | 29,61 | 96,896% | 0,00821 | 2648,7 | 53,1 |

Las velocidades se midieron en una A100. No hay datos de Q6_K ni del resto de archivos mayores en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: entre 8 y 10 GB para las cuantizaciones IQ2/IQ3 optimizadas, y entre 20 y 30 GB para Q6_K y Q8_0, anadiendo 3,85 GB si se procesan imagenes con el proyector BF16. El autor advierte de que, ademas del peso en disco, hay que reservar memoria para el contexto, los buffers del runtime y el sistema operativo.
- GPU recomendadas: A100 (configuracion usada por el autor para medir velocidad), H100 y GPU de clase profesional con 24 GB o mas para Q6_K/Q8_0. Para las variantes de 2 y 3 bits basta una GPU de gama consumer con 12-16 GB, o incluso de 8 GB, aunque el autor no ha verificado que los archivos pequenos funcionen en un dispositivo de 8 GB.
- Caben en GPU consumer: las variantes GSQ-RCO y RCO de 7,46 a 10,65 GB entran en tarjetas de 12 GB como la RTX 3060 de 12 GB; las de 20 GB o mas (RTX 3090, RTX 4090) admiten Q5/Q6 con contexto moderado.
- Opciones de despliegue: llama.cpp (formato nativo GGUF, con soporte de decodificacion especulativa dflash2), Atomic Chat, endpoints compatibles con la API de chat.
- Latencia y throughput: para Q8_0 en A100, 2648,7 tokens/s de procesamiento de prompt y 53,1 tokens/s de generacion. Sin datos para el resto de archivos.

## Comparativa con modelos similares

La informacion proporcionada solo permite comparar el propio paquete y su version estandar de GGUF publicada por AtomicChat. No se dispone de datos de modelos de terceros de tamano o categoria equivalentes para una comparativa rigurosa.

| Aspecto | Muse-Glimmer-1.5-30B-Uncensored-GGUF | Standard GGUFs (AtomicChat/Muse-Glimmer-1.5-30B-GGUF) |
| --- | --- | --- |
| Base | meta-models/Muse-Glimmer-1.5-30B | meta-models/Muse-Glimmer-1.5-30B |
| Edicion uncensored | Incluida (LoRA rango 1, fuerza 1.1) | No incluida; requiere adaptador LoRA |
| Licencia | Apache 2.0 | No disponible en la informacion |
| Formatos | Q8_0, Q6_K, GSQ-RCO, RCO, IQ2/IQ3 | GGUF estandar |
| Tamano en disco | 7,46 a 29,61 GB por archivo | No disponible |

Frente a otros modelos multimodal de aproximadamente 30.000 millones de parametros (por ejemplo, familias Qwen-VL o Gemma-3), no hay datos comparativos en la informacion disponible.

## Limitaciones y advertencias

- Sesgos y seguridad: la edicion uncensored elimina la direccion de rechazo, por lo que el modelo puede responder a solicitudes que el base rechazaria. El autor no ha medido la tasa de rechazo ni el riesgo de generar contenido inapropiado tras la edicion.
- Riesgo de alucinacion: sin datos de benchmarks, no se cuantifica el error; las cuantizaciones de 2 bits pierden hasta un 23% de coincidencia con el BF16 en el siguiente token, lo que amplifica la deriva en generaciones largas.
- Limites de verificacion: el autor indica que no probo tasas de rechazo, MMLU, velocidad, vision ni contextos largos en los cinco archivos de baja precision de 7,46 a 10,65 GB.
- Funcionamiento en GPU de 8 GB no verificado: los archivos pequenos se invocan para descargas por debajo de 8 GB, pero su ejecucion en ese hardware no esta comprobada.
- Vision dependiente del proyector: para procesar imagenes en CUDA hay que descargar ademas el proyector BF16 de 3,85 GB, y no hay pruebas publicadas de calidad en tareas visuales.
- Idioma y contexto: no se documentan los idiomas soportados ni la longitud de contexto, por lo que la evaluacion multilingue y de contexto largo queda pendiente.
- Licencia: Apache 2.0 en el repositorio de cuantizacion, pero el modelo base de meta-models debe revisarse por separado antes de produccion.
- Repositorio muy grande (259,4 GB): descargar el conjunto completo no es necesario; conviene seleccionar un unico archivo, y el autor recomienda mantener desactivada la LoRA independiente al cargar los archivos uncensored.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sh4dowt/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- GGUF estandar: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Atomic Chat: https://atomic.chat/
- Repositorio de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord: https://discord.gg/8wGSsvmg4V
- X: https://x.com/atomic_chat_hq
- API no censurada: https://aimlapi.com/uncensored-ai-api

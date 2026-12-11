# tysirai/Qwen2.5-VL-7B-STR

## Resumen
Qwen2.5-VL-7B-STR es un modelo de vision-lenguaje (VLM) especializado en reconocimiento de texto en escenas (STR, scene text recognition), publicado por el usuario tysirai sobre la base de Qwen2.5-VL-7B. El modelo toma una imagen que contiene texto y devuelve la transcripcion del mismo, una tarea distinta de la generacion de texto libre: aqui el objetivo es leer correctamente cadenas de caracteres en condiciones dificiles (perspectiva, desenfoque, iluminacion, tipografias artisticas).

Se distribuye como un modelo "hosted" dentro de la infraestructura tysirai, con licencia Apache-2.0 tanto para codigo como para pesos, pero con los datos de entrenamiento marcados como no divulgados. La model card incluye resultados en el banco de pruebas STR-Leaderboard (version 2026.6), con metricas de word accuracy y 1 - NED sobre diez conjuntos de test clasicos de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom) y tres benchmarks de Union14M-L.

Es relevante para equipos que necesiten un OCR de escenas de alta precision sobre un VLM ya entrenado, con resultados declarados de hasta 95,3 % de word accuracy en IIIT5K, y que quieran evitar entrenar un reconocedor desde cero. El tamano del repositorio aparece como 0.0 GB, lo que sugiere que los pesos no estan alojados en el repositorio de Hugging Face y el modelo se consume a traves del servicio hosted del autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen2.5-VL-7B, VLM transformer con vision encoder) |
| Parametros totales | 7B (por el nombre del modelo base; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | safetensors (tag del repositorio); tamano del repo 0.0 GB, pesos no alojados en HF |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo. Por el nombre y los tags (vlm, image-to-text) se infiere que parte de Qwen2.5-VL-7B, un VLM con encoder visual y decoder de lenguaje, y que ha sido ajustado para la tarea str/recognition. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se documenta ninguna innovacion tecnica propia (decodificacion especulativa, atencion lineal, etc.).

El unico dato de entrenamiento declarado es que los datos usados no se hacen publicos (training_data: undisclosed). El modelo se marca como version v2 y kind: hosted, lo que indica que el autor lo sirve a traves de su propia plataforma y no como un checkpoint descargable convencional.

## Capacidades
- Reconocimiento de texto en imagenes de escena (scene text recognition) como tarea principal: dada una imagen con texto, devuelve la cadena reconocida.
- Manejo de texto en condiciones dificiles: curvo, multi-orientado, artistico, baja resolucion y variaciones de iluminacion, segun los benchmarks de Union14M-L evaluados.
- Reconocimiento sobre texto regular y de escena clasico (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80).
- Evaluacion sobre texto en contextos no controlados (COCO-Text-V2) y texto ampliado (TextZoom).
- Capacidades generales de VLM heredadas del modelo base (descripcion de imagen, respuesta a preguntas visuales): no confirmadas en la model card para esta variante.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.

## Casos de uso
- Digitalizacion de carteles y rotulos en fotografia urbana: el modelo lee texto en escenas con perspectiva y desenfoque, adecuado para inventariar senaletica o rotulacion en imagenes capturadas con movil.
- Extraccion de texto de documentos fotografiados: util para digitalizar tickets, etiquetas o matriculas donde el texto aparece sobre superficies no planas y con iluminacion irregular.
- Lectura de texto artistico o estilizado: con 73,44 % de word accuracy en el benchmark artistic de Union14M-L, sirve para catalogar logotipos y tipografias decorativas donde un OCR clasico falla.
- Procesamiento de texto curvo en envases: el 85,9 % de word accuracy en el benchmark curve lo hace apto para leer texto sobre botellas, latas o superficies cilindricas en control de calidad.
- Preprocesado para pipelines de indexacion: transcribir texto de imagenes antes de pasarlo a un motor de busqueda o a un sistema de archivo documental.
- Analisis de imagenes de trafico y senaletica: reconocimiento de texto multi-orientado (81,23 % en multi-oriented) para leer paneles y senales en fotografias de calle.
- Moderacion y auditoria de contenido visual: detectar y transcribir texto incrustado en imagenes para revision posterior.

## Benchmarks y rendimiento
Resultados declarados por el autor en el banco STR-Leaderboard 2026.6 (no verificados, verified: false):

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 95,30 | 97,77 |
| SVT | 93,51 | 97,92 |
| IC03 | 93,33 | 94,94 |
| IC13 | 92,97 | 95,47 |
| IC15 | 85,70 | 94,18 |
| SVTP | 91,94 | 96,40 |
| CUTE80 | 94,44 | 97,01 |
| SVHN | 43,40 | 45,47 |
| COCO-Text-V2 (valid) | 64,48 | 77,48 |
| TextZoom | 87,33 | 91,82 |
| Union14M-L curve | 85,90 | 95,27 |
| Union14M-L multi-oriented | 81,23 | 91,69 |
| Union14M-L artistic | 73,44 | 90,43 |

El rendimiento cae de forma notable en SVHN (43,40 % de word accuracy y 45,47 % de 1 - NED), lo que sugiere dificultades con digitos de senaletica de numeros de casa, y en COCO-Text-V2 (64,48 %), texto en escenas naturales no controladas. Los mejores resultados se concentran en los conjuntos clasicos de texto de escena recortado.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la model card. Para un VLM de 7B en precision BF16 se necesitan aproximadamente 14-16 GB solo para pesos, mas memoria para el encoder visual y el KV cache; en cuantizacion de 8 bits, entorno a 8-9 GB; en 4 bits, entorno a 5-6 GB. Estas cifras son estimaciones genericas para un modelo de 7B y no estan confirmadas para esta variante.
- GPU recomendadas: no disponibles. Por tamano, un modelo de 7B en BF16 encaja en A100 40 GB, H100 80 GB, L40S 48 GB y RTX 4090 24 GB; en cuantizacion 4/8 bits podria caber en GPUs consumer de 8-12 GB.
- Cabe en GPU consumer: probablemente si en RTX 4090, RTX 3090 y, con cuantizacion, en RTX 4070/4060 Ti de 12-16 GB, segun estimaciones genericas.
- Opciones de despliegue: el modelo se distribuye como hosted a traves de la libreria tysirai, por lo que el despliegue local no esta documentado. Para una variante descargable del modelo base serian aplicables vLLM, TGI, llama.cpp u Ollama, pero no hay confirmacion para esta version.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de modelos alternativos en la informacion proporcionada para establecer una comparativa cuantitativa fiable. Como referencia cualitativa de la misma categoria (VLM orientados a OCR/STR):

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen2.5-VL-7B-STR | 7B (base) | no disponible | Apache-2.0 | hosted (tysirai) |
| Qwen2.5-VL-7B (base) | 7B | no disponible en esta ficha | Apache-2.0 | Hugging Face |
| Alternativas STR especializadas | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados comparables de otros modelos sobre los mismos conjuntos del STR-Leaderboard 2026.6.

## Limitaciones y advertencias
- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (verified: false); deben tratarse con cautela hasta una replicacion independiente.
- Rendimiento bajo en SVHN (43,40 % de word accuracy), lo que desaconseja su uso para reconocimiento de digitos en senaletica de numeros.
- Rendimiento limitado en COCO-Text-V2 (64,48 %), texto en escenas naturales no controladas.
- Los datos de entrenamiento no se divulgan, por lo que no se puede auditar la composicion del dataset ni los posibles sesgos.
- No hay informacion sobre idiomas soportados; no se debe asumir cobertura multilingue.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto.
- Licencia Apache-2.0 para codigo y pesos, lo que permite uso comercial, pero la licencia de los datos de entrenamiento es undisclosed y podria imponer restricciones adicionales no declaradas.
- El modelo es hosted: no hay pesos descargables en el repositorio (tamano 0.0 GB), lo que limita el despliegue local y la reproducibilidad.
- El repositorio tiene muy poca traccion (85 descargas, 0 likes), lo que reduce la evidencia de uso en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen2.5-VL-7B-STR
- Resultados del banco STR-Leaderboard: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia del modelo base (arXiv:2502.13923): https://arxiv.org/abs/2502.13923

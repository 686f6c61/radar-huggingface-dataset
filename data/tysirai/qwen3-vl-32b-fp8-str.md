# tysirai/Qwen3-VL-32B-FP8-STR

## Resumen

Qwen3-VL-32B-FP8-STR es una adaptacion especializada del modelo multimodal Qwen3-VL de 32.000 millones de parametros, publicada por el usuario tysirai bajo el identificador tysirai/Qwen3-VL-32B-FP8-STR. El sufijo STR indica que esta ajustado especificamente para tareas de reconocimiento de texto en escena (scene text recognition), es decir, extraer cadenas de texto a partir de imagenes de escenas naturales, carteles, rotulos o documentos fotografiados. El sufijo FP8 alude a un formato de pesos cuantizado en coma flotante de 8 bits.

El modelo resuelve el problema practico de transcribir texto en imagenes reales con condiciones adversas (perspectiva, desenfoque, iluminacion irregular, texto curvo o multiorientado), un escenario habitual en digitalizacion documental, lectura automatizada de matricula o carteleria y pipelines de OCR industrial. Se distribuye con pesos en safetensors y licencia Apache 2.0, lo que facilita su adopcion tanto en investigacion como en productos comerciales.

Su relevancia actual radica en que combina la capacidad generalista de un VLM de 32B con un ajuste fino orientado a STR, ofreciendo resultados medidos en el leaderboard del propio autor (TysirAI str board 2026.6) sobre doce conjuntos de evaluacion estandar del area. El repositorio registra 1.303 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM basado en Qwen3-VL (familia transformer multimodal); detalles internos no disponibles |
| Parametros totales | 32B (segun el identificador del modelo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | pesos en FP8 (segun el identificador); otras cuantizaciones no disponibles |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: undisclosed |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de la familia Qwen3-VL, un modelo de vision-lenguaje (VLM) de tipo transformer con codificador visual y decodificador de lenguaje. La informacion disponible no detalla la composicion exacta de capas, el mecanismo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa. El identificador indica que los pesos estan en formato FP8, lo que reduce aproximadamente a la mitad el peso en memoria respecto a una version en BF16/FP16.

Respecto al entrenamiento, la model card declara que los datos de entrenamiento no se hacen publicos (training_data: undisclosed). No hay informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El ajuste especifico para STR se infiere del sufijo del nombre y de la evaluacion extensiva sobre benchmarks de reconocimiento de texto en escena, pero los detalles del procedimiento de ajuste no estan disponibles.

## Capacidades

- Reconocimiento de texto en escena (STR): extraccion de cadenas de texto a partir de imagenes, con evaluacion en doce conjuntos de datos del area.
- Procesamiento image-to-text: pipeline declarado como image-to-text en Hugging Face.
- Capacidades generalistas de VLM heredadas de Qwen3-VL (razonamiento visual, descripcion de imagenes): no documentadas en la informacion disponible.
- Idiomas: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.
- Capacidades de audio: no disponibles.

## Casos de uso

- Digitalizacion de carteles y rotulos: el modelo puede transcribir texto presente en fotografias de carteleria comercial o senaletica vial, usando sus resultados medidos sobre SVT (89,95 % de word accuracy) y SVTP (80,93 %).
- Lectura automatizada de matricula y texto en vehiculos: aplicable en sistemas de control de acceso o peaje, aprovechando el rendimiento sobre IIIT5K (96,73 %) para cadenas cortas y bien definidas.
- Procesado de documentos fotografiados con perspectiva: util en apps de escaneo donde el texto aparece inclinado o deformado, gracias al 93,96 % en IC03 y 93,79 % en IC13.
- Pipeline de OCR para texto curvo o artistico: el rendimiento de 89,16 % en curva y 74,56 % en artistico (Union14M-L) lo hace adecuado para rotulos decorativos o logos con texto estilizado.
- Extraccion de texto en imagenes de baja resolucion: el 88,22 % de word accuracy en TextZoom sugiere utilidad en escenarios de zoom o recorte de baja calidad.
- Moderacion y analisis de contenido visual: combinado con su naturaleza VLM, puede emplearse para detectar texto sensible en imagenes subidas por usuarios (si bien el ajuste STR se centra en transcripcion).

## Benchmarks y rendimiento

Resultados declarados por el autor en el TysirAI str board 2026.6 (run 9f26cb5b7c114cbf). Todos los valores son no verificados (verified: false).

| Dataset | Split | Word accuracy (%) | 1 - NED (%) |
|---|---|---|---|
| IIIT5K | test | 96,73 | 99,04 |
| SVT | test | 89,95 | 94,42 |
| IC03 | test | 93,96 | 96,46 |
| IC13 | test | 93,79 | 97,01 |
| IC15 | test | 78,48 | 88,97 |
| SVTP | test | 80,93 | 89,05 |
| CUTE80 | test | 94,44 | 97,19 |
| SVHN | test | 51,60 | 55,42 |
| COCO-Text-V2 | valid | 64,80 | 78,05 |
| TextZoom | test | 88,22 | 91,95 |
| Union14M-L curve | benchmark_curve | 89,16 | 96,74 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 81,59 | 90,89 |
| Union14M-L artistic | benchmark_artistic | 74,56 | no disponible en la informacion |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 32B de parametros en FP8, lo que implica aproximadamente 32 GB de pesos en memoria; con overhead de activaciones y KV cache se recomienda al menos 40 GB de VRAM para una inferencia comoda, aunque la cifra exacta no esta publicada.
- GPU recomendadas: A100 80 GB, H100 80 GB o A100 40 GB (esta ultima con margen ajustado); configuraciones multi-GPU o con quantization adicional para GPUs de menor memoria.
- Consumer GPU: no cabe en GPUs de consumo como RTX 4090 (24 GB) sin cuantizacion adicional o descarga a CPU; no es un modelo "single consumer GPU friendly" en su formato FP8.
- Opciones de despliegue: al usar safetensors, es compatible con frameworks de inferencia habituales para Qwen3-VL (vLLM, Transformers, TGI); el soporte especifico de llama.cpp/Ollama no esta confirmado en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento STR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Qwen3-VL-32B-FP8-STR | 32B | no disponible | Ver tabla de benchmarks | Apache-2.0 | Hugging Face (1.303 descargas) |
| Qwen3-VL base (32B) | 32B | no disponible | no disponible | Apache-2.0 (presumible, no verificado en esta ficha) | Hugging Face |
| Otros STR especializados (p.ej. PARSeq, ABINet) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparativas cuantitativas con modelos similares en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: al ser un VLM, puede generar texto no presente en la imagen; el rendimiento medido en SVHN (51,60 %) y COCO-Text-V2 (64,80 %) indica baja fiabilidad en escenas muy congestionadas o texto de baja calidad.
- Rendimiento desigual: el word accuracy oscila entre 51,60 % (SVHN) y 96,73 % (IIIT5K), por lo que no es recomendable para dominios no representados en los benchmarks evaluados.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no se especifican, por lo que el uso multilingue debe validarse empiricamente.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; no obstante, los datos de entrenamiento no se hacen publicos (undisclosed), lo que puede afectar a auditorias de cumplimiento.
- Caveat para produccion: los benchmarks declarados no estan verificados (verified: false) y provienen del leaderboard del propio autor, lo que introduce posible sesgo de evaluacion. El formato FP8 puede requerir GPUs con soporte nativo (H100, A100) para un rendimiento optimo.
- El repositorio aparece con tamano de 0.0 GB, lo que sugiere que los pesos podrian estar alojados externamente o gestionados por la libreria tysirai (kind: hosted); conviene verificar la disponibilidad efectiva de los ficheros antes de integrarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/Qwen3-VL-32B-FP8-STR
- Leaderboard de resultados STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Paper de referencia (arXiv): https://arxiv.org/abs/2511.21631

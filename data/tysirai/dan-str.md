# tysirai/DAN-STR

## Resumen

DAN-STR es un modelo de reconocimiento de texto en escena (Scene Text Recognition, STR) publicado por el usuario tysirai en Hugging Face. Su tarea es image-to-text: recibe una imagen que contiene texto y devuelve la cadena de caracteres correspondiente. Con 18.231.967 parametros y un repositorio de 0,1 GB, es un modelo compacto orientado a inferencia ligera, no un modelo de lenguaje generativo de proposito general.

El modelo se distribuye bajo licencia MIT (tanto codigo como pesos) y se entrenó con los datasets sinteticos MJSynth y SynthText, el pipeline clasico para STR. La model card lo etiqueta como "hosted" dentro del ecosistema tysirai y referencia el paper arXiv:1912.10205, asociado a arquitecturas de reconocimiento de texto. No declara idiomas soportados de forma explicita.

Su relevancia practica esta en el rendimiento declarado sobre benchmarks estandar de STR: 90,27 % de word accuracy en IIIT5K, 88,72 % en SVT y 89,82 % en IC03, con caidas notables en escenas mas dificiles como IC15 (71,59 %) o SVHN (53,63 %). Es una pieza util para pipelines de OCR de texto recortado, no para OCR de documentos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de reconocimiento de texto en escena, image-to-text) |
| Parametros totales | 18.231.967 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo vision, no autoregresivo de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo, pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de la etiqueta image-to-text y la referencia al paper arXiv:1912.10205. Por el tamano (18,2 M de parametros) y la tarea, se trata de una red convolucional o hibrida CNN-recurrente orientada a reconocimiento de lineas de texto recortadas, no de un transformer generativo. La model card no especifica si emplea attention, CTC o decodificacion autoregresiva.

El entrenamiento se realizo sobre MJSynth y SynthText, ambos datasets sinteticos generados por composicion de texto sobre fondos reales, el estandar de facto para preentrenar modelos STR. No se documenta el numero de tokens ni de imagenes, la composicion exacta del dataset, ni si hubo etapas de fine-tuning supervisado, RLHF o DPO (no aplicables en esta tarea). La model card marca los datos de entrenamiento como "unknown" en cuanto a licencia.

## Capacidades

- Reconocimiento de texto en escena sobre imagenes recortadas de palabras o lineas (image-to-text).
- Salida de cadena de caracteres a partir de una imagen de entrada.
- Buen rendimiento en texto horizontal, limpio y de escenas controladas (IIIT5K, SVT, IC03).
- Capacidad limitada en texto curvo, multi-orientado o artistico (ver benchmarks).
- No dispone de tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No es un modelo multilingue declarado; los idiomas soportados figuran como no disponibles.
- No incorpora vision general, audio ni modo de razonamiento extendido; su unica modalidad de salida es texto reconocido.

## Casos de uso

- Digitalizacion de matriculas y senales: el modelo puede leer texto corto y horizontal en imagenes de camara, adecuado por su tamano reducido y su accuracy superior al 88 % en SVT e IC03.
- Lectura de etiquetas y tickets en comercio: reconocimiento de lineas de texto impresas en fotografias de producto, con la salvedad de que el texto debe estar razonablemente recto.
- Preprocesado en pipelines de OCR documental: uso como segundo paso sobre regiones de texto ya detectadas por un detector, aprovechando su bajo coste computacional (18,2 M de parametros).
- Extraccion de texto en capturas de pantalla y UI: reconocimiento de cadenas cortas en interfaces, donde el texto suele ser horizontal y limpio.
- Automatizacion de inventario y logistica: lectura de codigos alfanumericos impresos en cajas o palets en condiciones de iluminacion controlada.
- Filtrado y anotacion de datasets: generacion automatica de transcripciones preliminares sobre imagenes sinteticas o de dominio similar a MJSynth y SynthText, para revision humana posterior.
- Prototipado rapido en entornos con recursos limitados: al ocupar 0,1 GB, puede desplegarse en CPU o GPU de gama baja para validar un flujo STR antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), sobre el board "TysirAI str board 2026.6", run 4dfb928c9fe138ab.

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 90,27 | 95,25 |
| SVT | 88,72 | 94,88 |
| IC03 | 89,82 | 94,07 |
| IC13 | 88,13 | 92,63 |
| IC15 | 71,59 | 84,94 |
| SVTP | 79,38 | 90,28 |
| CUTE80 | 84,03 | 93,17 |
| SVHN | 53,63 | 54,82 |
| COCO-Text-V2 (valid) | 55,06 | 70,37 |
| TextZoom | 82,48 | 89,05 |
| Union14M-L curve | 33,43 | 65,26 |
| Union14M-L multi-oriented | 3,65 | 19,36 |
| Union14M-L artistic | 38,67 | 72,82 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni cifras de MMLU, HumanEval o GSM8K, que no aplican a esta tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 dado el tamano de 18,2 M de parametros (unos 73 MB de pesos); en fp16 aproximadamente 36 MB.
- GPU recomendadas: cualquier GPU moderna sirve; no requiere A100 ni H100. Una RTX 4090 o incluso una GTX 1650 son mas que suficientes.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el modelo usa la libreria `tysirai`, no estandar; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI. La integracion habitual seria via Transformers o el runtime propio del autor.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; por tamano, se espera del orden de milisegundos por imagen en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa figura como no disponible. A modo orientativo de categoria, los modelos STR clasicos comparables serian CRNN, ASTER, MORAN y SAR, pero no se aportan cifras verificables para contrastar.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/DAN-STR | 18,2 M | no aplica | ver tabla de benchmarks | MIT | Hugging Face |
| Alternativas STR (CRNN, ASTER, MORAN, SAR) | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Rendimiento muy bajo en texto multi-orientado (3,65 % word accuracy en Union14M-L multi-oriented) y en texto curvo (33,43 %), lo que limita su uso en escenas naturales no controladas.
- Caida acusada en SVHN (53,63 %) y COCO-Text-V2 (55,06 %), dominios alejados del entrenamiento sintetico.
- Riesgo de alucinacion de caracteres en imagenes de baja calidad o con ruido, habitual en modelos STR entrenados con datos sinteticos.
- Idiomas soportados no declarados; no se garantiza cobertura multilingue ni alfabetos no latinos.
- Datos de entrenamiento con licencia "unknown", lo que puede ser un riesgo legal en produccion aunque los pesos sean MIT.
- Resultados de benchmarks no verificados por terceros (`verified: false`); deben tratarse como declaraciones del autor.
- No es un modelo de lenguaje: no soporta instrucciones, tool calling ni razonamiento; no debe confundirse con un LLM.
- Dependencia de la libreria `tysirai`, poco extendida, lo que puede complicar el mantenimiento y la portabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DAN-STR
- Paper de referencia: https://arxiv.org/abs/1912.10205
- Resultados del board: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6

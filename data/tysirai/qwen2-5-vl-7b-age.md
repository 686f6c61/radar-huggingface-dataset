# tysirai/Qwen2.5-VL-7B-Age

## Resumen

Qwen2.5-VL-7B-Age es un modelo "hosted" publicado por TysirAI que adapta el modelo de vision-lenguaje Qwen2.5-VL-7B-Instruct para la tarea `face/age/real`, es decir, la estimacion de la edad real de una persona a partir de una imagen de rostro. El modelo expone una interfaz de carga propia de la libreria `tysirai` (no pesos en safetensors descargables en el repositorio local) y devuelve dos salidas: `age:years`, una estimacion numerica de la edad en anos, y `text:clean`, un indicador booleano de calidad del texto o la imagen.

El modelo se apoya en los pesos originales de Qwen2.5-VL-7B-Instruct, publicados por el equipo Qwen (Alibaba) bajo licencia Apache-2.0, a los que TysirAI anade una cabecera o grafo especifico para la tarea de estimacion de edad. La fecha de creacion del repositorio es el 7 de diciembre de 2026 y la ultima actualizacion el 29 de diciembre de 2026, con 1302 descargas registradas y 0 likes.

Su relevancia actual reside en que提供 una alternativa especializada y ligera (7 mil millones de parametros) para pipelines de analisis facial automatizado, respaldada por el benchmark publico "TysirAI age board 2026.4" con resultados declarados en FG-NET, UTKFace, CACD y APPA-REAL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de Qwen2.5-VL-7B-Instruct; transformer multimodal vision-lenguaje) |
| Parametros totales | no disponible (denominacion 7B por herencia de Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no divulgados |
| Formato de pesos | hosted, cargado via libreria `tysirai` desde `hf://tysirai/Qwen2.5-VL-7B-Age@v1`; pesos base externos de `Qwen/Qwen2.5-VL-7B-Instruct` (commit `cc594898137f460bfe9f0759e9844b3ce807cfb5`) |

## Arquitectura y entrenamiento

El modelo se apoya en la arquitectura de Qwen2.5-VL-7B-Instruct, un modelo de vision-lenguaje descrito en el informe tecnico "Qwen2.5-VL Technical Report" (Bai et al., 2025, arXiv:2502.13923). TysirAI proporciona un grafo de inferencia especifico para la tarea `face/age/real` que toma una imagen de rostro (`images`, tipo `face`) y produce una estimacion de edad en anos (`age:years`) y un indicador de texto limpio (`text:clean`).

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO, procedimiento de ajuste fino sobre Qwen2.5-VL-7B-Instruct) no se han divulgado: la model card indica explicitamente `training_data: undisclosed`. El modelo base Qwen2.5-VL-7B-Instruct es multiplataforma y multimodal, pero no hay informacion publica sobre como TysirAI lo adapto a la estimacion de edad.

## Capacidades

- Estimacion de edad real a partir de imagenes de rostro (`face/age/real`), con salida numerica en anos (`age:years`).
- Deteccion de calidad del texto asociado a la imagen mediante el indicador booleano `text:clean`.
- Capacidades heredadas del modelo base Qwen2.5-VL-7B-Instruct: comprension de imagen y texto, generacion de texto, soporte multilingue y tool calling (segun la documentacion del modelo base).
- Interfaz por lotes: la entrada `images` tiene forma `(1, 3, H, W)` y las salidas son tensores por lote.
- No se documenta soporte especifico para agentes, audio ni modos de razonamiento extendido.

## Casos de uso

- Verificacion de edad en procesos de alta o registro: el modelo estima la edad a partir de una selfie o foto de documento para comprobar umbrales legales (por ejemplo, mayores de edad) antes de pasar a revision humana.
- Moderacion de contenido y acceso a servicios: comprobar de forma automatica si una imagen de perfil corresponde a un usuario adulto en plataformas con restricciones por edad.
- Analisis demografico en estudios de investigacion: estimar la distribucion de edades de una muestra de rostros anonimizados para analisis estadistico agregado.
- Enriquecimiento de catalogos y bases de datos de imagenes: anadir metadatos de edad estimada a colecciones de retratos para busqueda y filtrado.
- Pipelines de control de calidad en sistemas de vision: usar `text:clean` para filtrar imagenes o textos con ruido antes de pasarlos a etapas posteriores del proceso.
- Prototipado de experiencias interactivas basadas en imagen: experiencias de ocio o educativas que adaptan su contenido segun la edad estimada del usuario en una fotografia.
- Investigacion academica en estimacion de edad facial: punto de partida para reproducir o comparar resultados contra el leaderboard publico "TysirAI age board 2026.4".

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el leaderboard TysirAI age board 2026.4:

| Dataset | Split | MAE | CS@5 | Epsilon error |
|---|---|---|---|---|
| FG-NET | all | 4.56 | 71.66 | no disponible |
| UTKFace split0 | folder8+folder9 | 5.48 | 62.34 | no disponible |
| UTKFace split1 | folder0+folder1 | 5.49 | 63.69 | no disponible |
| UTKFace split2 | folder2+folder3 | 5.57 | 62.77 | no disponible |
| UTKFace split3 | folder3+folder4 | 5.56 | 62.38 | no disponible |
| UTKFace split4 | folder4+folder5 | 5.52 | 61.92 | no disponible |
| CACD | test | 5.68 | 57.01 | no disponible |
| APPA-REAL | test | 4.35 | 71.44 | 0.33 |
| Media del tablero | 2026.4 | 5.26 | 63.76 | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia basada en la denominacion 7B y la practica habitual de modelos de 7 mil millones de parametros, la inferencia en precision completa suele requerir del orden de 15-16 GB en FP16, aunque estos valores no se recogen en la informacion del modelo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se publica como "hosted" y se carga mediante la libreria `tysirai` con `tysirai.load("hf://tysirai/Qwen2.5-VL-7B-Age@v1")`. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/Qwen2.5-VL-7B-Age | no disponible (hereda 7B de Qwen2.5-VL) | no disponible | Apache-2.0 | Hugging Face, hosted via libreria `tysirai` |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | no disponible en la informacion proporcionada | Apache-2.0 | Hugging Face, pesos abiertos |
| Alternativas especializadas en estimacion de edad | no disponible | no disponible | no disponible | no disponible |

La unica alternativa comparable directamente documentada en la informacion disponible es Qwen2.5-VL-7B-Instruct, del que este modelo es una adaptacion. Para otros modelos de estimacion de edad facial no se aportan datos en la informacion suministrada.

## Limitaciones y advertencias

- Datos de entrenamiento no divulgados (`training_data: undisclosed`): no es posible evaluar sesgos derivados de la composicion del dataset de ajuste.
- Riesgo de alucinacion y de estimaciones erroneas: los resultados publicados (MAE medio de 5.26 anos y CS@5 medio de 63.76) indican errores medios de varios anos, con menor precision en el dataset CACD (MAE 5.68, CS@5 57.01).
- Los resultados de los benchmarks estan declarados por el autor y no han sido verificados (`verified: false`).
- No se documentan sesgos conocidos ni evaluaciones por subgrupos en la informacion disponible.
- Uso sensible: la estimacion de edad a partir de rostros puede entrar en conflicto con la normativa de proteccion de datos (RGPD en la UE); debe usarse con base legal, minimizacion y consentimiento cuando corresponda.
- Licencia Apache-2.0: permite uso comercial con atribucion y preservacion de avisos, tanto en codigo como en pesos; los datos de entrenamiento no se rigen por esa licencia.
- Dependencia de la libreria `tysirai` y de los pesos externos de `Qwen/Qwen2.5-VL-7B-Instruct`: la disponibilidad del modelo depende de repositorios externos y de commits concretos.
- No se documenta comportamiento multilingue ni longitud de contexto maxima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Qwen2.5-VL-7B-Age
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- Paper (Qwen2.5-VL Technical Report): https://arxiv.org/abs/2502.13923
- Resultados del leaderboard: https://huggingface.co/datasets/tysirai/Facial-Age-Estimation-Leaderboard-results/tree/2026.4
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/face/face.png
- Repositorio de ejemplos: https://github.com/tysirai/examples

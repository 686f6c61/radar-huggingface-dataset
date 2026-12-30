# roshbeed/albef

## Resumen
ALBEF (Align before Fuse) es un modelo de vision-lenguaje de codigo abierto publicado por el usuario roshbeed en Hugging Face, con codigo en GitHub y pesos entrenados especificamente para demostrar el funcionamiento de la arquitectura. El modelo asigna dos puntuaciones a un par imagen-texto: una contrastiva (un vector por imagen y otro por texto, al estilo CLIP) y otra de emparejamiento (matching) obtenida de un encoder de fusion donde cada palabra atendio a cada parche de la imagen.

Se distribuye en dos tamanos: `tiny` (17 millones de parametros, encoder de imagen DeiT-tiny y BERT de 4 capas) y `base` (210 millones de parametros, DeiT-base y BERT-base). Su objetivo declarado por el autor es mas didactico que competitivo; el modelo card indica explicitamente que "fue entrenado para ver funcionar la arquitectura, no para obtener buenas puntuaciones". Es relevante por su simplicidad, su licencia MIT, su despliegue en Docker y su reproducibilidad en un equipo de escritorio (Apple M1 Max), lo que lo convierte en una referencia practica para estudiar modelos de vision-lenguaje.

El repositorio ocupa 0,5 GB en total y esta etiquetado para tareas de clasificacion de imagenes zero-shot y recuperacion imagen-texto.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Vision-transformer (DeiT) + encoder de texto (BERT) + encoder de fusion multimodal; aprendizaje contrastivo con modelo momentum |
| Parametros totales | 17 millones (`tiny`) y 210 millones (`base`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (texto con tokenizer de `google-bert/bert-base-uncased` en `base` y `google/bert_uncased_L-4-H-256_A-4` en `tiny`; entrenado con captions de COCO) |
| Licencia | MIT |
| Formato de pesos | safetensors (`base/model.safetensors`, `tiny/model.safetensors`) |

Desglose por tamano segun el model card:

| Variante | Encoder de imagen | Encoder de texto y fusion | Pesos | Entrenamiento (M1 Max) |
|---|---|---|---|---|
| `tiny` | DeiT-tiny | BERT de 4 capas | 17 millones | 8 pasadas, 87 minutos |
| `base` | DeiT-base | BERT-base | 210 millones | 7 pasadas, 12,6 horas |

## Arquitectura y entrenamiento
ALBEF combina un encoder visual basado en DeiT (`facebook/deit-tiny-patch16-224` en `tiny` y `facebook/deit-base-patch16-224` en `base`) con un encoder de texto BERT y un encoder de fusion multimodal. El modelo produce dos senales: una puntuacion contrastiva que compara un vector global de imagen con uno de texto (como en CLIP) y una puntuacion de emparejamiento calculada por el encoder de fusion, donde las palabras atienden a los parches de la imagen. Se protege el aprendizaje mediante un modelo momentum, cuyos pesos no se incluyen en la distribucion porque solo son necesarios durante el entrenamiento.

Ambas variantes se entrenaron sobre las 113.287 imagenes de entrenamiento de COCO. El autor indica que no se realizo un ajuste para maximizar metricas, sino para validar el funcionamiento de la arquitectura. No se especifica en la informacion disponible el numero total de tokens procesados, la composicion detallada del dataset ni si se aplicaron fases de RLHF o DPO. Las configuraciones de entrenamiento y los resultados estan incluidos en los ficheros `config.json` de cada carpeta, y los graficos de entrenamiento se publicaron en Weights & Biases.

## Capacidades
- Generacion de puntuaciones contrastivas imagen-texto para tareas de recuperacion y clasificacion zero-shot.
- Puntuacion de emparejamiento (matching) mediante encoder de fusion para re-ranking de candidatos.
- Recuperacion imagen-a-texto y texto-a-imagen.
- Clasificacion zero-shot de imagenes mediante el uso de prompts de texto.
- Re-ranking de los 32 mejores candidatos usando la puntuacion de matching.
- No dispone de generacion de texto libre ni de decodificacion autoregresiva.

## Casos de uso
- Recuperacion imagen-texto en prototipos: usar la puntuacion contrastiva para ordenar captions o imagenes candidatas y el matching para re-ranking; el tamano `base` alcanza un 66,0 % de acierto en recuperacion de caption a partir de imagen en la prueba del autor, suficiente para demos academicas.
- Clasificacion zero-shot de imagenes: construir prompts textuales por clase y seleccionar la clase con mayor puntuacion contrastiva, sin necesidad de reentrenamiento.
- Filtrado o moderacion de pares imagen-texto: comparar descripciones con imagenes para detectar discrepancias groseras, sabiendo que el modelo prefiere el orden correcto solo un 55 % (`tiny`) o un 51 % (`base`) cuando el reto es distinguir una relacion de sujeto y objeto.
- Docencia y experimentacion en arquitecturas de vision-lenguaje: el modelo `tiny` se entrena en 87 minutos en un Apple M1 Max, lo que permite reproducir el pipeline completo con un coste bajo.
- Despliegue autocontenido con Docker: el contenedor `roshb/albef` expone un servidor en el puerto 8000 y permite seleccionar `tiny` o `base` con la variable de entorno `ALBEF_MODEL`.
- Evaluacion comparativa de tecnicas de fusion multimodal: la pareja de puntuaciones (contrastiva y matching) permite medir en un mismo modelo el efecto del re-ranking con fusion sobre los resultados contrastivos.

## Benchmarks y rendimiento
Resultados publicados por el autor en 1.000 imagenes del split de test de Karpathy (COCO), con sus 5.000 captions:

| Variante | Metrica | Caption correcto primero | Foto correcta primera |
|---|---|---|---|
| `tiny` | Contrastiva | 50,5 % | 31,6 % |
| `tiny` | Matching (re-ranking top 32) | 38,8 % | 32,0 % |
| `base` | Contrastiva | 66,0 % | 53,2 % |
| `base` | Matching (re-ranking top 32) | 65,9 % | 55,4 % |

Prueba adicional del autor: distinguir "un perro persiguiendo ovejas" de "ovejas persiguiendo a un perro" mediante la puntuacion de matching. El acierto es del 55 % en `tiny` y del 51 % en `base`, frente a un 50 % esperado por azar; el autor reconoce que el matching no resuelve de forma fiable el orden de sujeto y objeto.

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K o similares no aplican ni constan).

## Requisitos de hardware
- El autor realizo el entrenamiento en un Apple M1 Max: 8 pasadas en 87 minutos (`tiny`) y 7 pasadas en 12,6 horas (`base`).
- VRAM de inferencia: no disponible en la informacion proporcionada; por tamano (17 M y 210 M de parametros) los pesos ocupan del orden de decenas de MB en `tiny` y unos cientos de MB en `base` en safetensors, pero no se publican cifras de memoria de inferencia medidas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible como dato verificado; el repo ocupa 0,5 GB, pero no se detalla el desglose por fichero.
- Opciones de despliegue: Docker (`docker run --rm -p 8000:8000 roshb/albef`, con `-e ALBEF_MODEL=tiny` para la variante pequena); biblioteca PyTorch. No consta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| ALBEF `base` (roshbeed) | 210 M | No disponible | MIT | Hugging Face + Docker | 66,0 % R@1 imagen-a-texto y 53,2 % texto-a-imagen en 1.000 imagenes |
| ALBEF `tiny` (roshbeed) | 17 M | No disponible | MIT | Hugging Face + Docker | 50,5 % y 31,6 % en la misma prueba |
| CLIP (comparacion conceptual en el model card) | No disponible | No disponible | No disponible | No disponible | No disponible en la informacion |
| Otros modelos comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

El model card menciona CLIP solo como referencia conceptual de la puntuacion contrastiva, sin datos comparativos de parametros, contexto ni rendimiento.

## Limitaciones y advertencias
- El propio autor advierte de que el entrenamiento no busco buenas puntuaciones, sino validar la arquitectura; no es un modelo competitivo en produccion.
- La puntuacion de matching no distingue de forma fiable el orden de sujeto y objeto (55 % en `tiny`, 51 % en `base`, frente al 50 % del azar).
- El re-ranking con matching empeora el recall de imagen-a-texto en `tiny` (50,5 % con puntuacion contrastiva frente a 38,8 % con matching); la mejora solo aparece en texto-a-imagen.
- Entrenado unicamente con las 113.287 imagenes de COCO y sus captions en ingles; el rendimiento fuera de ese dominio y en otros idiomas no esta documentado.
- Los idiomas soportados no constan en los metadatos; el tokenizer de `base` es vocabulario uncased de BERT-base en ingles.
- No hay datos de sesgos, riesgo de alucinacion (no genera texto libre) ni de latencia en produccion.
- No se incluyen los pesos del modelo momentum, necesarios solo para entrenamiento; tampoco se publican recetas de cuantizacion.
- El repositorio tiene 0 descargas y 0 "likes" en la fecha consultada, sin evidencia de uso ni mantenimiento por terceros.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/roshbeed/albef
- Codigo fuente: https://github.com/RoshBeed/albef
- Articulo ALBEF (arXiv:2107.07651): https://arxiv.org/abs/2107.07651
- Informe de entrenamiento en Weights & Biases: https://forge.coreweave.com/wandb/roshbeed/albef/reports/ALBEF-on-COCO:-small-and-full-size--VmlldzoxODQ4NjI0NA==?accessToken=i45mbwneo5ah5dxp0h7l5wt02v344rioh7x7ynq3w3sx5m006fboxi0pnww56dm4
- Imagen Docker: `roshb/albef` (puerto 8000)
- Modelos base: https://huggingface.co/facebook/deit-tiny-patch16-224, https://huggingface.co/facebook/deit-base-patch16-224, https://huggingface.co/google/bert_uncased_L-4_H-256_A-4, https://huggingface.co/google-bert/bert-base-uncased

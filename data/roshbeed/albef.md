# roshbeed/albef

## Resumen

ALBEF (Align Before Fuse) es un modelo multimodal vision-lenguaje que combina un codificador de imagen DeiT-tiny con un codificador de texto BERT de 4 capas y 256 dimensiones ocultas, unidos mediante un fusion encoder que permite la atencion cruzada entre tokens de texto y parches de imagen. Lo desarrolla el usuario de Hugging Face roshbeed sobre el articulo original ALBEF (arXiv:2107.07651), con el objetivo de ofrecer una implementacion practica y reproducible del mecanismo de aprendizaje contrastivo junto con re-ranking por coincidencia.

El repositorio contiene unos 17 millones de parametros entrenados durante 8 pasadas sobre las 113.287 imagenes de entrenamiento de COCO. No es un modelo orientado a produccion ni a maxima precision, sino una referencia pedagogica y funcional para tareas de retrieval imagen-texto y clasificacion zero-shot de imagenes, con licencia MIT y pesos en `safetensors`.

Su relevancia actual radica en que muestra de forma aislada y ligera el esquema de dos puntuaciones que popularizaron los modelos vision-lenguaje modernos: una puntuacion contrastiva tipo CLIP y una puntuacion de coincidencia obtenida por un fusion encoder, todo en un tamaño que cabe en cualquier GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos torres (DeiT-tiny para imagen, BERT-4L para texto) con fusion encoder cruzado |
| Parametros totales | 17 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT de 4 capas, sin dato explicito de longitud maxima) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles (tokenizer BERT uncased, presumiblemente ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (`tiny/model.safetensors`) |

## Arquitectura y entrenamiento

ALBEF separa el procesamiento en dos codificadores independientes: DeiT-tiny (patch16-224) para la imagen y BERT uncased de 4 capas con dimension 256 para el texto. Cada uno produce un vector de embeddings que permite calcular la puntuacion contrastiva, analogamente a CLIP. Sobre esas dos representaciones se aplica un fusion encoder que permite que cada token de texto atienda a todos los parches de la imagen, generando una segunda puntuacion, la de coincidencia, que se usa para reordenar los candidatos devueltos por la puntuacion contrastiva.

El entrenamiento se realizo durante 8 pasadas sobre las 113.287 imagenes de entrenamiento de COCO. No se detalla en la informacion disponible la composicion del dataset ni si se aplico RLHF o DPO. El modelo de momentum, necesario durante el entrenamiento contrastivo, no se incluye en el repositorio.

## Capacidades

- Clasificacion zero-shot de imagenes (pipeline declarado: `zero-shot-image-classification`).
- Recuperacion imagen-texto y texto-imagen mediante puntuacion contrastiva.
- Re-ranking de candidatos mediante la puntuacion de coincidencia del fusion encoder.
- Calculo de dos tipos de puntuacion simultaneos (contrastiva y de coincidencia) entre imagen y texto.
- No se documenta soporte de tool calling, agentes, vision fine-grained adicional ni modo thinking.
- Capacidades multilingues: no documentadas; el tokenizer es BERT uncased, orientado a ingles.

## Casos de uso

- Prototipado de pipelines de retrieval imagen-texto: sirve como base ligera para validar la logica de dos puntuaciones (contrastiva + re-ranking) antes de escalar a modelos mayores.
- Busqueda semantica en catalogos pequenos: con 17 millones de parametros puede indexar y consultar lotes pequenos de imagenes y descripciones en entornos con recursos limitados.
- Clasificacion zero-shot en tareas educativas o de demostracion: permite mostrar en articulos o talleres como funciona la alineacion imagen-texto sin requerir GPUs grandes.
- Re-ranking de resultados de un buscador ligero: la puntuacion de coincidencia del fusion encoder puede usarse para ordenar los 32 primeros candidatos recuperados por un metodo mas rapido.
- Evaluacion de investigacion sobre fusion tardia: util para reproducir ablaciones entre puntuacion contrastiva y fusion cruzada.
- Integracion en demos servidas por Docker: el autor ofrece una imagen `roshb/albef` que expone un servicio en el puerto 8000, adecuada para demostraciones academicas.
- Analisis comparativo visual de orden de palabras: permite estudiar hasta que punto un fusion encoder pequeno distingue permutaciones de sujeto y objeto, aunque con fiabilidad limitada.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 1.000 imagenes del split de test Karpathy de COCO con sus 5.000 captions (porcentaje de aciertos, Right caption first y Right photo first):

| Metrica | Right caption first | Right photo first |
|---|---|---|
| Puntuacion contrastiva | 50,5 % | 31,6 % |
| Puntuacion de coincidencia (re-ranking top 32) | 38,8 % | 32,0 % |

Prueba adicional de sensibilidad al orden de palabras: al comparar "a dog chasing sheep" frente a "sheep chasing a dog", el modelo elige el orden correcto el 55 % de las veces, frente al 50 % de un clasificador aleatorio.

## Requisitos de hardware

- Tamano del repositorio: aproximadamente 0,1 GB, con pesos en `safetensors`.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del modelo (17 millones de parametros) es previsible que quepa en cualquier GPU de consumo actual.
- GPU recomendadas: no disponibles; el modelo es lo bastante pequeno para ejecutarse en CPU y en GPU de gama baja, aunque no se aporta dato oficial.
- Opciones de despliegue: contenedor Docker `roshb/albef` publicado por el autor (puerto 8000) y ejecucion directa con PyTorch. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan en la informacion disponible datos comparables frente a CLIP ni frente a otras implementaciones de ALBEF. Por tamano y esquema de puntuacion doble, el modelo es estructuralmente comparable a variantes pequenas de CLIP o a ALBEF original, pero no existe en la informacion una comparativa con metricas de esos modelos.

## Limitaciones y advertencias

- El autor declara explicitamente que el modelo se entreno "para ver funcionar la arquitectura, no para obtener buenas puntuaciones".
- Riesgo elevado de alucinacion en tareas de retrieval y clasificacion: los porcentajes de acierto del 50,5 % y 31,6 % en caption-first y photo-first estan lejos de un uso de produccion.
- El fusion encoder no distingue de forma fiable permutaciones de palabras: acierta el orden solo el 55 % de las veces frente al 50 % de azar.
- No se han documentado sesgos especificos, pero al entrenarse sobre COCO en ingles se esperan las limitaciones tipicas de ese dataset y de un tokenizer uncased en ingles.
- Restricciones de licencia: MIT, permisiva para uso comercial con obligacion de mantener el aviso de copyright.
- Caveats para produccion: se omite el modelo de momentum del entrenamiento; el repositorio no incluye pipeline de cuantizacion ni integracion con servidores de inferencia estandar; el registro en Hugging Face tiene 0 descargas y 0 likes, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/roshbeed/albef
- Articulo ALBEF: https://arxiv.org/abs/2107.07651
- Repositorio de codigo del autor: https://github.com/RoshBeed/albef
- Imagen Docker: `roshb/albef` (autor roshbeed)

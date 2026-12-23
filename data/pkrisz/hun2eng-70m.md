# pkrisz/hun2eng-70m

## Resumen

`pkrisz/hun2eng-70m` es un modelo de traduccion automatica hungaro-ingles de 70,7 millones de parametros, desarrollado por el usuario pkrisz como proyecto de aprendizaje. Utiliza una arquitectura T5Gemma2 (encoder-decoder) con 9 capas de encoder y 3 de decoder, sin el componente multimodal del modelo original, y un tokenizador BPE propio de 32.000 entradas sensible a mayusculas.

El modelo se entrena desde cero sobre un corpus predominantemente sintetico de 7,28 millones de pares de traduccion (unos 6.200 millones de tokens vistos en 15 epocas), con datos procedentes de generacion programatica, destilacion y del dataset AmazonScience/massive. El entrenamiento final requirio 22 horas en una RTX 4090 alquilada, con un coste aproximado de 16 dolares.

Es relevante como ejemplo de modelo compacto especializado en una tarea acotada (traduccion de frases cortas) y por su enfoque en robustez frente a entrada real (mayusculas, erratas leves, emojis, unicode). El propio autor advierte explicitamente de que no debe usarse para tareas serias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | T5Gemma2 (encoder-decoder, sin componente multimodal) |
| Parametros totales | 70.676.992 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada y 256 tokens de salida |
| Tipos de cuantizacion | no disponible (pesos en fp32; el autor no documenta cuantizaciones publicadas) |
| Idiomas soportados | hungaro (entrada), ingles (salida) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors |

Datos adicionales de arquitectura: dimension oculta 512, dimension feed-forward 1920, atencion GQA con 8 cabezas de query y 4 de key-value, dimension de cabeza 128, embeddings compartidos (tied), vocabulario de 32.000 tokens con BPE personalizado, tamano del repo 0,3 GB (283 MB en fp32).

## Arquitectura y entrenamiento

El modelo emplea una arquitectura T5Gemma2 con la parte multimodal eliminada. La distribucion de capas es asimetrica: 9 capas de encoder frente a 3 de decoder, con el objetivo de asignar mas capacidad a la comprension del hungaro (lengua con morfologia compleja) y acelerar la inferencia. La atencion usa GQA (8 cabezas de query, 4 de key-value) y los embeddings estan compartidos entre entrada y salida.

El entrenamiento se realizo desde cero sobre 7,28 millones de pares de traduccion filtrados, con aproximadamente 6.200 millones de tokens vistos durante 15 epocas. Las fuentes incluyen datasets sinteticos del propio autor (`pkrisz/hun2eng-synthetic-word-formatting`, `pkrisz/hun2eng-synthetic-everyday-sentences`), datos de destilacion, generacion programatica y `AmazonScience/massive`. Se aplicaron heuristicas basadas en reglas para limpiar los pares (desajustes de longitud, eliminacion de boilerplate, reparacion de codificacion, comprobaciones de consistencia) y aumentacion de datos orientada a mayusculas, erratas y caracteres unicode. Se incluyeron frases generadas programaticamente para ensenar convenciones concretas: horas (p. ej. *fel 7* → *half past 6*), parentesco, uso de "singular they" para genero ambiguo y preservacion literal de cantidades, unidades, nombres e identificadores. No se documenta uso de RLHF ni DPO.

## Capacidades

- Traduccion de hungaro a ingles de frases sueltas y parrafos cortos (hasta 256 tokens de entrada).
- Tolerancia parcial a mayusculas, erratas leves, caracteres unicode y emojis gracias a la aumentacion de datos.
- Preservacion de elementos verbatim: cantidades, unidades, nombres propios, identificadores, rutas de fichero.
- Traduccion de fragmentos con marcado HTML y cadenas JSON (segun los ejemplos de la model card).
- Conversiones especificas aprendidas: horas, terminos de parentesco, genero neutro ("they").
- No soporta traduccion inversa (ingles a hungaro).
- No dispone de tool calling, modo de razonamiento, vision ni audio.

## Casos de uso

- Traduccion de frases cortas en prototipos y experimentos academicos: el modelo procesa entradas de hasta 256 tokens y devuelve traducciones de frases simples, adecuado para validar pipelines de traduccion sin coste de API.
- Normalizacion de texto hungaro en pipelines de datos: al tolerar mayusculas, emojis y unicode, puede usarse como paso previo para convertir contenido de usuario en ingles antes de alimentar otros sistemas.
- Traduccion de cadenas de interfaz y mensajes cortos: los ejemplos de HTML y JSON de la model card muestran que puede traducir valores de cadenas preservando la estructura, util en localizacion de menus o notificaciones.
- Extraccion de informacion en documentos hungaros: traduciendo identificadores, nombres de fichero y cantidades de forma literal, sirve como capa intermedia para busquedas o indexacion en ingles.
- Educacion y demostraciones: por su tamano (283 MB en fp32) y su entrenamiento documentado, es un caso de estudio reproducible para ensenar arquitecturas encoder-decoder y entrenamiento desde cero.
- Evaluacion comparativa de modelos pequenos: sirve como linea base en experimentos sobre traduccion de bajo coste (entrenamiento de 22 h en una RTX 4090) frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: muy reducida. Con 70,7 millones de parametros, los pesos en fp32 ocupan unos 283 MB; en fp16 o bf16, unos 141 MB; en cuantizacion de 8 bits, unos 71 MB. La VRAM total dependera de la longitud de secuencia y del batch, pero cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien puede ejecutarse en CPU para inferencia por lotes pequenos.
- Cabe en GPU consumer: si, en practicamente todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: la model card solo verifica PyTorch 2.14.0 y Transformers 5.17.0 con `T5Gemma2ForConditionalGeneration`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El autor proporciona una subclase `TextOnlyT5Gemma2` que elimina el vision tower y el proyector multimodal para reducir memoria.
- Latencia y throughput: no disponible. El autor indica que la arquitectura asimetrica (9 encoder / 3 decoder) acelera la inferencia, pero no publica cifras.

## Comparativa con modelos similares

No se han publicado comparativas en la informacion disponible. Como referencia de categoria, los modelos de traduccion compactos de tipo encoder-decoder (p. ej. variantes pequenas de MarianMT o NLLB-200 distilled) operan en rangos de 60-300 millones de parametros, pero no se dispone de datos verificados para establecer una comparacion numerica con este modelo.

## Limitaciones y advertencias

- El autor advierte explicitamente de que es un proyecto de aprendizaje y que "no debe usarse para tareas serias"; generara texto sin sentido en muchos casos.
- Los modismos suelen traducirse de forma literal.
- Pueden desaparecer palabras, calificadores y negaciones durante la traduccion.
- Las traducciones de erratas y texto sin acentos pueden ser peores.
- Sesgo estereotipado de genero (he/she) pese al uso de "singular they" en algunos casos.
- No soporta traduccion de ingles a hungaro.
- Ventana de contexto muy limitada: 256 tokens de entrada y 256 de salida; no apto para documentos largos.
- Entrenado sobre datos mayoritariamente sinteticos, lo que puede introducir artefactos y distribuciones poco realistas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribucion y compartir las obras derivadas bajo la misma licencia, lo que puede ser restrictivo en productos propietarios.
- No apto para tareas donde la correccion sea critica (traduccion juridica, medica, contractual, etc.).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pkrisz/hun2eng-70m
- Dataset `pkrisz/hun2eng-synthetic-word-formatting`: https://huggingface.co/datasets/pkrisz/hun2eng-synthetic-word-formatting
- Dataset `pkrisz/hun2eng-synthetic-everyday-sentences`: https://huggingface.co/datasets/pkrisz/hun2eng-synthetic-everyday-sentences
- Dataset `AmazonScience/massive`: https://huggingface.co/datasets/AmazonScience/massive
- Paper arXiv 2010.06354: https://arxiv.org/abs/2010.06354
- Paper arXiv 2204.08582: https://arxiv.org/abs/2204.08582
- Paper arXiv 2512.14856: https://arxiv.org/abs/2512.14856

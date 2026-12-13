# Volkopat/gemmartist-gemma-4-26b-a4b

## Resumen

Gemmartist es un ajuste fino de `google/gemma-4-26B-A4B-it` orientado a la generacion de graficos vectoriales SVG. Lo desarrolla el usuario Volkopat en el contexto de la competicion White Circle Halo (pista `ft-gemma`) y se entrena con el framework Halo. El modelo no genera SVG directamente en formato estandar, sino un codigo compacto de letras que se expande uno a uno en instrucciones SVG, lo que reduce la longitud de la secuencia y facilita el entrenamiento.

El problema que resuelve es la conversion de una imagen raster en un dibujo vectorial editable: el modelo observa un recorte objetivo, el lienzo actual y un mapa de error, y emite trazos que un script pintor aplica de grueso a fino sobre cientos de teselas en paralelo. El resultado es un SVG de unos 4,5 MB y unas 20.000 formas para una imagen de 1024 px. Ademas, el mismo modelo puede editar pinturas existentes repintando solo las teselas afectadas por un cambio.

La relevancia actual esta en que demuestra que un modelo de vision-lenguaje de ~26.000 millones de parametros puede post-entrenarse para una tarea de salida estructurada muy especifica (codigo de trazos vectoriales) sin perder capacidades generales: mantiene el rendimiento del modelo base en instrucciones, uso de herramientas y GSM8K, y mejora en MMStar. Los pesos se publican fusionados en bfloat16 y se sirven con vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (vision-lenguaje) derivado de Gemma 4; mezcla de expertos segun el sufijo A4B del modelo base |
| Parametros totales | 25.805.933.872 (dato real de safetensors) |
| Parametros activos | no disponible (el modelo base se denomina A4B, pero no se detalla el numero exacto de parametros activos) |
| Longitud de contexto | 8192 tokens en la configuracion de servicio recomendada con vLLM |
| Tipos de cuantizacion | no disponible (los pesos publicados son bfloat16; no se documentan otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Gemma (terminos de uso de Gemma 4) |
| Formato de pesos | safetensors (pesos fusionados en bfloat16) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un transformer multimodal de tipo vision-lenguaje con mezcla de expertos, y se post-entrena para una tarea concreta: emitir un codigo de letras que se expande en trazos SVG. La innovacion principal no esta en la arquitectura, que se mantiene igual que la del base, sino en la representacion de salida y en el bucle de pintado: el modelo recibe un recorte objetivo, el estado del lienzo y un mapa de error, y escribe trazos en un codigo compacto; un script externo aplica los trazos, renderiza el resultado y conserva solo aquellos que acercan el lienzo a la imagen original.

El entrenamiento consistio en quince ejecuciones de Halo (SFT de vision, DPO de vision y texto, y GRPO offline), cada una como un LoRA de rango 64 fusionado en los pesos, con nueve fusiones de pesos intermedias. Casi todas las filas de entrenamiento son muestras generadas por el propio modelo y puntuadas por un renderizador, es decir, un esquema de aprendizaje a partir de la evaluacion automatica de la salida renderizada. El checkpoint publicado corresponde al ultimo paso de la secuencia de entrenamiento, denominado `r25c_rd_alpha50`.

## Capacidades

- Generacion de graficos vectoriales: produce trazos en un codigo de letras que se expande en SVG, pensado para pintar imagenes raster como formas vectoriales.
- Pintado guiado por referencia: necesita una imagen objetivo; el script pintor recorre el lienzo de grueso a fino en cientos de teselas en paralelo.
- Edicion de pinturas existentes: repinta solo las teselas afectadas por un cambio (recolorear, pegar, eliminar, mover, escribir una palabra, dibujar una linea fina) sin tocar el resto del SVG.
- Razonamiento visual general: mantiene capacidades de comprension de imagen y texto del modelo base, con mejora reportada en MMStar.
- Generacion de texto y matematicas: conserva el rendimiento del base en GSM8K (92,5 % frente a 91,2 %).
- Seguimiento de instrucciones: mantiene el nivel del base en la prueba de instrucciones con comprobacion por reglas (133 de 138).
- Uso de herramientas: mantiene el nivel del base en la prueba de tool use con comprobacion por reglas (24 de 24).
- Conversacion: el modelo responde preguntas ordinarias como el base.
- Capacidades multilingues: no disponible.

## Casos de uso

- Conversion de ilustraciones a SVG editable: se introduce una imagen de referencia y el script pintor genera un SVG de unos 20.000 formas que puede abrirse en un editor vectorial y modificarse a mano. Es adecuado porque el modelo esta entrenado especificamente para aproximar la imagen con trazos y el bucle de renderizado filtra los que empeoran el resultado.
- Vectorizacion de arte plano y emojis: en el conjunto de evaluacion, el modelo alcanza 39,38 dB de PSNR en arte vectorial plano y 39,59 dB en emojis, los dominios donde mejor rinde. Util para preparar assets de interfaz o iconografia a partir de bocetos raster.
- Edicion incremental de ilustraciones: cuando cambia una parte de la imagen, `edit_painting.py` repinta solo las teselas afectadas sobre el SVG existente, con un coste de aproximadamente una decima parte de los tokens de una pintura nueva. Adecuado para flujos de trabajo iterativos de diseno.
- Generacion de graficos para documentacion tecnica: a partir de una captura o diagrama de referencia, el modelo puede producir una version vectorial escalable para manuales y presentaciones.
- Prototipado de arte vectorial en competiciones o demos: el modelo esta pensado para la pista `ft-gemma` de la White Circle Halo Competition y su visor esta publicado en un Space de Hugging Face, lo que permite evaluar el resultado visual de forma interactiva.
- Repintado de regiones tras cambios de color o texto: en las 80 ediciones guionizadas del autor, la region editada pasa de 13,6 a 32,9 dB de PSNR, frente a 26,9 dB de un control sin modelo y 19,4 dB del modelo base. Util para actualizar variantes de un mismo grafico.
- Asistencia conversacional general: al conservar las capacidades del base, puede usarse como modelo de proposito general con entrada de imagen, aunque su ventaja diferencial esta en la salida vectorial.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. PSNR en dB contra la imagen original, mas alto es mejor. Tres semillas, imagenes reservadas.

| Prueba | Gemma 4 base | Gemmartist |
|---|---|---|
| Pinturas (12) | 21,93 | 30,97 |
| Fotografias (6) | 16,99 | 21,70 |
| Arte vectorial plano (6) | 28,28 | 39,38 |
| Mona Lisa, con referencia | 21,22 | 26,68 |
| MMStar (300) | 41,8 % | 48,7 % |
| GSM8K (200) | 91,2 % | 92,5 % |
| Seguimiento de instrucciones (138, comprobado por reglas) | 133 | 133 |
| Uso de herramientas (24, comprobado por reglas) | 24 | 24 |

Resultados adicionales en imagenes reservadas fuera del conjunto de evaluacion (una semilla): pinturas de 22,31 a 30,48 dB, fotografias de 17,79 a 22,52 dB y emojis de 26,44 a 39,59 dB. En edicion de pinturas, sobre 80 ediciones guionizadas, la region editada pasa de 13,6 a 32,9 dB, frente a 26,9 dB de un control sin modelo y 19,4 dB del modelo base. Al pintar la Mona Lisa de memoria, sin imagen de referencia, el resultado es inferior al del modelo base (13,1 dB frente a 14,5 dB).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos publicados son bfloat16 y suman unos 51,6 GB en el repositorio, por lo que la inferencia en precision completa requiere del orden de 52 GB o mas, mas el espacio para cache KV y las imagenes de entrada.
- GPU recomendadas: A100 de 80 GB, H100 o GPUs con 80 GB o mas para servir el modelo completo en bfloat16 con vLLM.
- GPU de consumo: no cabe en GPUs de consumo de 24 GB en bfloat16 sin cuantizacion; no se documentan versiones cuantizadas.
- Opciones de despliegue: vLLM es el metodo documentado por el autor, con `--max-model-len 8192` y `--limit-mm-per-prompt '{"image": 3}'`. No se documentan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El autor indica que una pintura de 1024 px en el presupuesto de evaluacion genera unos 555.000 tokens y produce un SVG de 4,5 MB con unas 20.000 formas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemmartist | 25.805.933.872 | 8192 tokens (config. vLLM) | Salida de codigo de trazos SVG guiada por referencia | Gemma | Pesos en Hugging Face |
| google/gemma-4-26B-A4B-it | mismo tamano | no disponible | Modelo base multimodal de proposito general | Gemma | Pesos en Hugging Face |
| Otros modelos de vectorizacion o generacion SVG | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados de otros modelos comparables de vectorizacion con los que contrastar parametros, contexto y rendimiento en las mismas pruebas.

## Limitaciones y advertencias

- Las pinturas se ven construidas a partir de formas, y las fotografias son el dominio mas debil (21,70 dB frente a 30,97 dB en pinturas).
- El pintado necesita una imagen de referencia; dibujar solo a partir de un prompt queda al nivel del modelo base.
- Los colores propios del modelo en el codigo de letras son debiles; es el solucionador del script pintor el que los fija.
- El conjunto de evaluacion es pequeno: 12 pinturas, 6 fotografias y 6 emojis, por lo que las cifras de PSNR tienen alta varianza.
- La edicion funciona por ejemplo: necesita la imagen editada, no una instruccion en lenguaje natural.
- Riesgo de alucinacion: no evaluado en la informacion disponible; el modelo conserva el comportamiento del base en preguntas generales.
- Sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponible.
- Licencia: los pesos son un derivado de Gemma 4 y siguen los terminos de uso de Gemma; conviene revisar las restricciones de uso comercial de dichos terminos antes de desplegar en produccion.
- El modelo esta pensado para un pipeline concreto (vLLM mas el script pintor); usarlo sin el script limita la salida a trazos de una tesela cada vez.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Volkopat/gemmartist-gemma-4-26b-a4b
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Writeup y visor (Space): https://huggingface.co/spaces/Volkopat/gemmartist
- Codigo: https://github.com/Volkopat/halo/tree/work/gemmartist
- Framework Halo: https://github.com/whitecircle/halo
- Datos de entrenamiento: https://huggingface.co/datasets/Volkopat/gemmartist-train
- Conjunto de evaluacion: https://huggingface.co/datasets/Volkopat/gemmartist-eval

# olaverse/YellowMIST-Encoder-15M-WA

## Resumen

YellowMIST-Encoder-15M-WA es un encoder de caracteres de pequeno tamano (15,0 M de parametros) desarrollado por olaverse, disenado como modelo base para fine-tuning en tareas de texto sobre dispositivo. Cubre 25 lenguas de Africa Occidental escritas en alfabeto latino, entre ellas yoruba, hausa, ibo, ewe, wolof y criollo, y emplea una arquitectura hibrida propietaria denominada Dew que combina capas bidireccionales de Gated DeltaNet con capas de atencion clasica.

El modelo no genera texto: lee caracteres (puntos de codigo NFC) en ambas direcciones y produce una representacion vectorial por caracter, pensada para tareas de etiquetado y correccion como deteccion de code-switching, segmentacion de palabras, autocorreccion, restauracion de tonos, puntuacion, mayusculas o NER ligero. Al operar a nivel de caracter prescinde de tokenizador, lo que le permite manejar cualquier ortografia o marca tonal de su script.

Su relevancia actual reside en el nicho: modelos de este tamano (60 MB en fp32, unos 15 MB en int8) orientados a lenguas africanas de bajos recursos son escasos, y la propuesta de ejecucion en dispositivo con licencia Apache 2.0 lo hace directamente desplegable en moviles y entornos embebidos sin dependencias de infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dew hybrid encoder: 6 capas (4 Gated DeltaNet bidireccional + 2 de atencion), FFN SwiGLU densa, hidden size 320 |
| Parametros totales | 15.017.168 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 caracteres en entrenamiento (funciona con texto mas largo) |
| Tipos de cuantizacion | int8 mencionada en la model card (archivo no exportado aun); fp32 disponible |
| Idiomas soportados | 25 lenguas de Africa Occidental en script latino (bam, ber, dag, dyu, eng, ewe, fon, fuf, fuv, hau, ibo, kab, kbp, kea, kri, mos, nzi, pcm, shi, sus, tiv, twi, wol, yal, yor) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); exportacion ONNX disponible via la libreria yellowmist |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Dew, un encoder hibrido de 6 capas con patron `GGAGGA`: cuatro capas de Gated DeltaNet (memoria de tamano fijo leida en ambas direcciones) y dos capas de atencion, cada una con un bloque feed-forward SwiGLU denso. El tamano oculto es 320. El primer token del texto es siempre una etiqueta de idioma con formato `lang:xxx_Xxxx`, lo que permite condicionar la inferencia por lengua. El objetivo de entrenamiento es masked characters: se ocultan spans de 3 caracteres en el 15 % de las posiciones y el modelo los rellena.

Los datos provienen del corpus YellowMIST (texto web y de chat con filtrado de licencia), con 2.210 millones de caracteres unicos en este grupo. El entrenamiento consumio 8.000 millones de caracteres en 122.070 pasos de 128 x 512. Las lenguas pequenas se repiten como maximo 4 veces y el ingles queda limitado a un cuarto del texto de entrenamiento. En un piloto de 3 semillas sobre los datos de Africa Occidental, esta arquitectura supero a un encoder transformer del mismo tamano en todas las pruebas, con margen superior a la varianza entre semillas (por ejemplo, 65,89 frente a 64,43 en caracteres enmascarados).

## Capacidades

- Relleno de caracteres enmascarados (tarea fill-mask) con representacion contextual por caracter.
- Restauracion de marcas tonales y diacriticos (hasta 99,6 % de palabras correctas en hausa).
- Restauracion de puntuacion y mayusculas (puntuacion F1 de hasta 84,0 en bereber, mayusculas F1 de hasta 96,4).
- Deteccion de code-switching y etiquetado de idioma por palabra (via fine-tuning).
- Segmentacion de palabras y correccion ortografica (autocorrect) mediante cabezas de fine-tuning.
- NER ligero a nivel de caracter o palabra.
- Soporte multilingue nativo para 25 lenguas de Africa Occidental con etiqueta de idioma explicita.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un encoder.

## Casos de uso

- Restauracion de tonos en yoruba y otras lenguas tonales: se fine-tunea una cabeza sobre las representaciones por caracter para reponer diacriticos en texto plano; el modelo alcanza un 77,0 % de palabras correctas en yoruba, adecuado para normalizar corpus antes de indexarlos.
- Puntuacion y mayusculas automaticas en transcripciones de chat: util para limpiar texto de mensajeria (pcm, twi) antes de alimentar pipelines de NLP; F1 de puntuacion de 48,0 en pcm.
- Deteccion de code-switching en redes sociales: el etiquetado por caracter permite identificar cambios de lengua dentro de una frase en entornos multilingues de Africa Occidental, con la etiqueta de idioma como contexto.
- Segmentacion de palabras en lenguas sin separacion estandar: fine-tuning de una cabeza de fronteras de palabra para preprocesar corpus de lenguas de bajos recursos antes de entrenar modelos mayores.
- Autocorreccion en teclados moviles: con 15 MB en int8 y contexto de 512 caracteres, se integra en aplicaciones Android o iOS para correccion en tiempo real sin conexion.
- NER ligero en dispositivo para extraccion de entidades en aplicaciones de mensajeria o formularios, evitando enviar texto sensible a servidores.
- Normalizacion de corpus para investigacion linguistica: preprocesar texto web de 25 lenguas antes de construir datasets de entrenamiento para modelos mayores.

## Benchmarks y rendimiento

Resultados sobre documentos no vistos en entrenamiento (held-out), segun la model card:

| Metrica | Resultado global |
|---|---|
| Caracteres enmascarados correctos | 68,5 % |
| Restauracion de marcas (media 11 lenguas) | 83,3 % palabras correctas |
| Puntuacion F1 | 40,4 |
| Mayusculas F1 | 60,2 |

Resultados por lengua destacados:

| Lengua | Caracteres enmascarados % | Restauracion marcas % | Puntuacion F1 | Mayusculas F1 |
|---|---|---|---|---|
| eng_Latn | 85,5 | – | 55,8 | 84,8 |
| hau_Latn | 82,7 | 99,6 | 43,8 | 81,6 |
| yor_Latn | 76,9 | 77,0 | 56,3 | 54,4 |
| ibo_Latn | 81,7 | 95,7 | 42,5 | 71,8 |
| kab_Latn | 82,1 | 94,5 | 81,9 | 93,9 |
| ber_Latn | 88,9 | – | 84,0 | 96,4 |
| wol_Latn | 58,8 | 91,8 | 30,7 | 43,6 |
| ewe_Latn | 64,3 | 89,6 | 42,7 | 21,0 |

Comparacion de arquitectura en piloto de 3 semillas (mismos datos y pasos):

| Modelo (15M, 3 semillas) | Caracteres enmascarados | Restauracion marcas | Puntuacion F1 | Mayusculas F1 |
|---|---|---|---|---|
| Dew hybrid (este modelo) | 65,89 ± 0,13 | 82,89 ± 0,04 | 36,67 ± 0,35 | 59,07 ± 0,59 |
| Transformer encoder | 64,43 ± 0,19 | 82,44 ± 0,02 | 34,33 ± 1,10 | 57,07 ± 1,44 |

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (60 MB de pesos mas activaciones); unos 15 MB en int8.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es mas que suficiente; tambien corre en CPU sin problema.
- Cabe en cualquier GPU consumer e incluso en dispositivos moviles con cuantizacion int8.
- Opciones de despliegue: transformers (con la libreria `dew-lm[hf]`), libreria `yellowmist` (recomendada, con exportacion ONNX), y potencialmente llama.cpp u Ollama si se convierte el formato, aunque no se documenta soporte oficial.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| YellowMIST-Encoder-15M-WA | 15M | 512 caracteres | 25 lenguas Africa Occidental | Apache 2.0 | Encoder de caracteres, fine-tuning |
| AfroXLMR-base (ejemplo) | ~278M | 512 tokens | 17 lenguas africanas | MIT | Encoder de subpalabras |
| XLM-RoBERTa-base | ~278M | 512 tokens | 100 idiomas | MIT | Encoder de subpalabras |
| mBERT | ~178M | 512 tokens | 104 idiomas | Apache 2.0 | Encoder de subpalabras |

No se han publicado comparaciones directas con estos modelos en la informacion disponible. La ventaja principal de YellowMIST es su tamano (15M frente a 178-278M) y su enfoque a nivel de caracter, que evita problemas de tokenizacion en lenguas con ortografias no estandarizadas; la desventaja es su menor cobertura linguistica y la ausencia de benchmarks comparativos directos.

## Limitaciones y advertencias

- Es un modelo base para fine-tuning, no un modelo listo para produccion sin entrenamiento adicional.
- No genera texto: cualquier caso de uso generativo queda fuera de su alcance.
- Contexto limitado a 512 caracteres en entrenamiento; textos mas largos pueden degradar la calidad.
- Rendimiento desigual entre lenguas: lenguas con menos de 1M de caracteres (tiv, fon, nzi, kri, dag, kbp) no tienen metricas estables y su calidad es incierta.
- Riesgo de sesgo derivado del corpus web y de chat utilizado, con posible sobrerrepresentacion del ingles (limitado a un cuarto del texto).
- Riesgo de alucinacion en el sentido de rellenar caracteres incorrectamente en textos fuera de dominio.
- La cuantizacion int8 esta mencionada pero el archivo no esta exportado aun; requiere conversion manual.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en dominios no evaluados.
- La dependencia de la libreria `dew-lm` para cargar el modelo en transformers anade una dependencia externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olaverse/YellowMIST-Encoder-15M-WA
- Documentacion de la libreria yellowmist: https://olaverse-labs.github.io/yellowmist/
- Repositorio GitHub de yellowmist: https://github.com/Olaverse-Labs/yellowmist
- Notebook de fine-tuning: https://github.com/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb
- Notebook en Colab: https://colab.research.google.com/github/Olaverse-Labs/yellowmist/blob/main/notebooks/finetune_yellowmist.ipynb

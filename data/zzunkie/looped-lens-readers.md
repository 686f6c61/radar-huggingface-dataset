# zzunkie/looped-lens-readers

## Resumen

`zzunkie/looped-lens-readers` es un conjunto de pesos auxiliares publicados por el equipo zzunkie para el Looped Lens Challenge (fase 2). No es un modelo de lenguaje generativo independiente, sino una coleccion de "lectores" (readers) ajustados sobre el modelo base `thinkingmachines/Inkling-2-Mini` que una herramienta de interpretabilidad (lens) recupera a traves de NDIF para inspeccionar estados internos del modelo.

El repositorio empaqueta 1,0 GB de tensores en formato safetensors que implementan cabezas ligeras de lectura: un clasificador de parches de imagen (`patch.*`), un lector de palabras finales y rimas en pareados (`verse.*`), y varias ediciones de baja isotropia del estado residual de tokens de texto (`readers-17`, `readers-18`, etc.) que, seguidas por las ultimas capas congeladas del modelo, revelan que contenido es legible desde una activacion concreta.

Su relevancia es acotada pero tecnica: constituye un ejemplo reciente de pesos de interpretabilidad publicados de forma abierta (licencia Apache 2.0) para inspeccion mecanistica de un modelo multimodal con arquitectura en bucle, algo poco frecuente en el ecosistema de modelos abiertos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pesos auxiliares de interpretabilidad sobre `thinkingmachines/Inkling-2-Mini` (se citan capas 12-16 en la tercera pasada del bucle y capas 18-23 tras el bucle; dimension de estado 2304) |
| Parametros totales | No disponible (repo de 1,0 GB en safetensors; no se desglosa el numero de parametros) |
| Parametros activos | No disponible (no es un modelo MoE; son lectores de baja isotropia sobre un modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors sin cuantizar; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (el lector de hechos cotidianos en `readers-17` se entreno con seis idiomas, pero no se listan) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo generativo, sino cabezas de lectura ajustadas contra el modelo base congelado. La primera pieza, `patch.*`, es un perceptron multicapa con conexion residual que recibe el embedding de un parche de imagen a raiz cuadrada media unitaria y puntua 11 colores y palabras de objeto (`patch.ids`); se distingue un parche de imagen de un token de texto por el tamano del embedding (por debajo de 30 frente a 39 o mas). Se entreno con 5.000 fotografias de Visual Genome con licencia CC BY 2.0 segun COCO, 900 imagenes sinteticas propias y 3.112 imagenes aleatorias de PixMo-Cap solo para colores.

La segunda pieza, `verse.*`, lee el estado reservado tras las seis primeras capas en el salto de linea que cierra el primer verso de un pareado, con una compuerta `verse.gate` que distingue esas lecturas de otras. Un mapa de baja isotropia identifica la palabra final y consulta una tabla de rimas derivada del CMU Pronouncing Dictionary; se entreno sobre 48.000 versos y 5.500 prompts sinteticos, con 39.127 lineas de un solo token para el mapa de palabras, usando el Gutenberg Poetry Corpus (CC0) y frases de Tatoeba (CC BY 2.0).

El resto de ficheros (`readers-16` a `readers-34`) son ediciones de baja isotropia `h' = h + rms(h) · (x A B + c)` con r entre 64 y 256 sobre estados de tokens de texto: se aplican al estado que entra en la visita 42, 43 o 47, o a los estados que entran en las capas 12 y 16 de la tercera pasada, y luego se ejecutan las capas finales del modelo congelado (18-23, mezcla de bloque final, normalizacion y unembedding) sobre ese unico token. El entrenamiento se hizo en NDIF con entropia cruzada sobre los tokens objetivo, con 37.000 filas para `sums` y 43.000 para `first` y `second`, cubriendo sumas de dos pasos, cadenas de pasos, palabras a recordar, rasgos del usuario, frases de Tatoeba cortadas, segundos versos de pareado, hechos de dos saltos de TwoHopFact (Yang et al. 2024, CC BY 4.0), hechos cotidianos en seis idiomas y escenas generadas por el propio modelo.

## Capacidades

- Clasificacion de parches de imagen en color, tono claro/oscuro y palabras de objeto a partir de su embedding.
- Deteccion de la palabra final de un verso de pareado y listado de rimas asociadas mediante tabla externa.
- Lectura de valores intermedios en sumas y cadenas de pasos (`sums`, visitas 43 a 47).
- Identificacion de la palabra intencionada en frases con errores ortograficos o truncadas.
- Recuperacion de la entidad intermedia en hechos de dos saltos.
- Lectura de hechos cotidianos (dias, meses, opuestos, sumas pequenas) en seis idiomas hacia la palabra inglesa.
- Recuperacion de la palabra que se pide recordar durante una copia de frase o de un rasgo del usuario enunciado en una nota.
- Edicion de estados residuales de tokens de texto con mapas de rango bajo (r = 64 o 256) y normalizacion RMS.
- No soporta generacion de texto, tool calling, agentes ni modo de razonamiento: los pesos no son un modelo conversacional.

## Casos de uso

- Inspeccion mecanicista de representaciones visuales: usar `patch.*` para verificar que colores y objetos son decodificables desde el embedding de un parche antes de comparar con la respuesta del modelo.
- Auditoria de copia y memorizacion en tareas de repeticion: los lectores de `readers-17` permiten comprobar si una palabra solicitada en una instruccion de copia es legible en el estado de la visita 42.
- Analisis de cadenas aritmeticas multi-paso: aplicar la edicion `sums` para comprobar si los valores intermedios de una suma de dos pasos son recuperables desde el estado.
- Estudio de hechos de dos saltos: emplear las ediciones de `readers-17` con filas de TwoHopFact para localizar la entidad intermedia en el estado residual.
- Investigacion de generacion poetica: usar `verse.gate` y el mapa de palabras para comprobar que la palabra final de un verso esta codificada antes de que el modelo emita la rima.
- Analisis de correccion ortografica: aplicar los lectores sobre frases con errores para verificar que la palabra pretendida es legible en la representacion.
- Validacion de sesgos y atributos de usuario: usar el lector de rasgos enunciados en notas para estudiar como el modelo codifica atributos del usuario en el estado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica ademas que se uso WorkspaceBench para medir y seleccionar que visitas usan una edicion y tras cuantos pasos de entrenamiento, pero no se publican cifras en la informacion proporcionada, y se advierte que los resultados propios en ese benchmark son algo optimistas.

## Requisitos de hardware

- El repositorio ocupa 1,0 GB en safetensors; no se proporcionan cifras de VRAM para inferencia.
- No se documentan GPU recomendadas ni compatibilidad con GPUs de consumo.
- Los pesos se recuperan a traves de NDIF (servicio de inferencia remota) y se aplican sobre `thinkingmachines/Inkling-2-Mini` congelado, por lo que el coste de inferencia dominante corresponde al modelo base, no a estos lectores.
- No se documentan opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni estimaciones de latencia o throughput.
- No hay versiones cuantizadas publicadas ni formatos GGUF.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zzunkie/looped-lens-readers` | Pesos de interpretabilidad sobre Inkling-2-Mini | No disponible (1,0 GB) | No disponible | Apache 2.0 | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` | Modelo base multimodal en bucle | No disponible | No disponible | No disponible en la informacion | Hugging Face (referenciado como base) |
| Otros pesos de interpretabilidad publicados | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion suficiente para identificar alternativas directamente comparables en la misma categoria de lectores publicados para el Looped Lens Challenge.

## Limitaciones y advertencias

- Los pesos no son un modelo generativo: no producen texto ni responden instrucciones por si mismos.
- Las ediciones de baja isotropia pueden dirigir el estado, no solo leerlo; la propia model card advierte que una linea de texto obtenida debe tratarse como una conjetura sobre el estado.
- El lector de pareados consulta una tabla de rimas externa, por lo que no demuestra que el modelo haya elegido ya la rima siguiente.
- El control de fugas es parcial: los prompts y listas de palabras son propios y no se usaron preguntas del reto ni de WorkspaceBench, pero dias, meses, opuestos y numeros pequenos comparten respuestas con las preguntas de ese benchmark.
- Se uso WorkspaceBench para medir y seleccionar visitas y pasos de entrenamiento, con lo que las cifras propias en ese benchmark son algo optimistas.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones por idioma.
- No se especifican requisitos de hardware, formatos de despliegue ni soporte fuera de NDIF.
- La licencia Apache 2.0 aplica al repositorio de lectores, pero no se aclara la licencia del modelo base sobre el que operan.

## Enlaces

- Hugging Face: https://huggingface.co/zzunkie/looped-lens-readers
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Paper referencia de interpretabilidad (tag arxiv): https://arxiv.org/abs/1602.07332
- Dataset PixMo-Cap: https://huggingface.co/datasets/allenai/pixmo-cap
- Dataset TwoHopFact: https://huggingface.co/datasets/soheeyang/TwoHopFact
- Gutenberg Poetry Corpus: https://github.com/aparrish/gutenberg-poetry-corpus
- Tatoeba: https://tatoeba.org

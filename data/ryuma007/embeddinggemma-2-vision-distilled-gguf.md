# ryuma007/embeddinggemma-2-vision-distilled-GGUF

## Resumen

EmbeddingGemma 2 vision distilled GGUF es una coleccion de proyectores multimodales (ficheros `mmproj`) para el modelo de embeddings EmbeddingGemma 2 de Google, empaquetados en formato GGUF para su uso con llama.cpp. El autor, ryuma007, no publica un modelo de lenguaje nuevo, sino seis proyectores de vision alternativos que sustituyen al proyector completo original (555 MB) con variantes mas ligeras: una version de 16 capas sin el codificador de audio y dos versiones destiladas de 8 y 6 capas, cada una en cuantizacion Q8_0 y Q4_0. El objetivo declarado es el despliegue en telefonos moviles, donde el tamano y el coste computacional del codificador visual son criticos.

El modelo base es google/embeddinggemma-2, un modelo de embeddings de aproximadamente 168,5 millones de parametros segun los pesos safetensors del repo. Estos proyectores no modifican el modelo de texto ni el tokenizador: solo reemplazan la torre de vision, de modo que las consultas de texto y el modelo de lenguaje permanecen intactos. La relevancia actual radica en la demanda de pipelines de vision-embeddings y deteccion de objetos en el borde (edge computing), donde reducir el coste del codificador visual de 2,48 s a 0,88 s por imagen en CPU de escritorio puede habilitar casos de uso en tiempo real que antes eran inviables.

La licencia es Apache 2.0, heredada de EmbeddingGemma 2, y los pesos se distribuyen exclusivamente en GGUF. El repo tiene 0,9 GB y fue creado y actualizado el 3 de diciembre de 2026, sin descargas ni likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (vision encoder + connector) para EmbeddingGemma 2; variantes de 16, 8 y 6 capas transformer |
| Parametros totales | 168.544.256 (modelo base completo segun safetensors); los proyectores individuales no desglosan su conteo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 y Q4_0 (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

Tamano de los ficheros publicados:

| Fichero | Capas de vision | Tamano | Descripcion |
|---|---:|---:|---|
| `mmproj-embeddinggemma-2-vision-16L-Q8_0.gguf` | 16 | 217 MB | Codificador original sin audio, mismos numeros que el fichero completo |
| `mmproj-embeddinggemma-2-vision-16L-Q4_0.gguf` | 16 | 144 MB | El mismo, pesos recuantizados a 4 bits |
| `mmproj-embeddinggemma-2-vision-8L-Q8_0.gguf` | 8 | 140 MB | Destilado: 8 capas entrenadas para reproducir la salida del de 16 |
| `mmproj-embeddinggemma-2-vision-8L-Q4_0.gguf` | 8 | 104 MB | El mismo, 4 bits |
| `mmproj-embeddinggemma-2-vision-6L-Q8_0.gguf` | 6 | 121 MB | Destilado, 6 capas |
| `mmproj-embeddinggemma-2-vision-6L-Q4_0.gguf` | 6 | 94 MB | El mismo, 4 bits |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer multimodal de embeddings: un codificador de vision que produce tokens de imagen y un connector que los alinea con el espacio de embeddings de texto de EmbeddingGemma 2. Los ficheros de 16 capas se obtuvieron copiando byte a byte los tensores de vision del `mmproj-Q8_0.gguf` de unsloth, eliminando el codificador de audio mediante `scripts/strip_projector.py`; la variante Q4_0 se genero recuantizando con `--type q4_0`. Los proyectores destilados de 8 y 6 capas parten de una copia de capas equiespaciadas del codificador de 16 y se entrenan para reproducir los tokens de salida del profesor y, en profundidades coincidentes, sus estados ocultos. El patch embedding, las tablas de posicion y el connector son los originales.

El entrenamiento de destilacion uso fotos de COCO train2017 sin etiquetas, con 70 a 280 tokens de imagen, sobre una unica A100: 10.000 pasos de 16 fotos para el modelo de 8 capas y 5.000 pasos para el de 6 capas. El profesor fue el fichero Q8_0, no los pesos originales de 16 bits. Los scripts de entrenamiento y escritura son `experiments/locate/modal_distill_vision.py` y `scripts/prune_projector.py`. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de COCO train2017.

## Capacidades

- Generacion de embeddings de imagen para tareas de recuperacion y similitud visual, usando el modelo de texto EmbeddingGemma 2 sin cambios.
- Deteccion de objetos mediante `kiln_locate`: devuelve cajas delimitadoras alrededor de los objetos nombrados en una consulta, usando la cabeza de cajas de ryuma007/kiln-locator-embeddinggemma-2-GGUF.
- Consultas en lenguaje natural para localizar objetos ("a bottle,a person") sobre imagenes.
- Destilacion funcional: las variantes de 8 y 6 capas aproximan la salida del codificador de 16 capas con menor coste computacional.
- Compatibilidad con cualquier build de llama.cpp que ejecute el proyector original; el numero de capas se lee del propio fichero.
- Sin capacidades de audio: estos proyectores eliminan el codificador de audio y requieren el proyector completo para tareas de audio.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingues mas alla de las heredadas del modelo base.

## Casos de uso

- Deteccion de objetos en el borde: el proyector de 6 capas en Q8_0 (121 MB) procesa una imagen en 0,88 s en CPU de escritorio con 6 hilos, lo que permite ejecutar `kiln_locate` en telefonos y dispositivos de baja potencia donde el proyector original de 555 MB no cabria en memoria.
- Busqueda visual en galerias moviles: los embeddings de imagen generados por el proyector de 8 capas permiten indexar y recuperar fotos por similitud semantica en el propio dispositivo, sin enviar imagenes a la nube.
- Moderacion de contenido asistida por consultas: localizar objetos o elementos concretos en imagenes subidas por usuarios mediante consultas de texto, con latencia inferior a 1 s por imagen en hardware consumer.
- Automatizacion de inventario y logistica: detectar cajas, botellas u otros productos en fotos de almacen con `kiln_locate`, usando el proyector de 16 capas Q8_0 cuando la precision AP50 (49,8) sea prioritaria sobre la velocidad.
- Prototipado rapido en llama.cpp: cualquier pipeline existente que ya cargue EmbeddingGemma 2 puede sustituir el `mmproj` por una variante destilada sin cambiar el modelo de texto ni el codigo, lo que facilita experimentar con el equilibrio precision/velocidad.
- Investigacion en destilacion de codificadores visuales: los scripts y resultados publicados (`RESULTS.md`) sirven como referencia reproducible para destilar torres de vision en modelos multimodales de embeddings.
- Asistentes de accesibilidad: describir o localizar objetos en el entorno capturado por la camara del telefono, con el modelo de 6 capas Q4_0 (94 MB) como opcion de menor huella de memoria.

## Benchmarks y rendimiento

Resultados de `kiln_locate` sobre 300 fotos de COCO val2017 (AP50, 0 a 100; una caja cuenta si solapa el objeto al menos al 50 %). Tiempo del codificador por foto en CPU de escritorio (Ryzen 5 8500G, 6 hilos); no se han medido telefonos.

| Codificador | Tokens de imagen | AP50 | Tiempo del codificador |
|---|---:|---:|---:|
| 16 capas (original) | 280 | 49,8 | 2,48 s |
| 8 capas | 280 | 47,3 | 1,18 s |
| 16 capas | 140 | 41,4 | 0,87 s |
| 6 capas | 280 | 41,8 | 0,88 s |
| 8 capas | 140 | 38,8 | 0,45 s |
| 16 capas | 70 | 29,1 | 0,36 s |

Los ficheros de 4 bits puntuan dentro de 2 puntos de los de 8 bits y no son mas rapidos en esa CPU; su ventaja es el ahorro de memoria. No se midieron los embeddings de imagen ni las decisiones con los codificadores destilados. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los ficheros van de 94 MB (6L Q4_0) a 217 MB (16L Q8_0), a lo que hay que sumar el modelo de texto EmbeddingGemma 2 y la cabeza de cajas del localizador.
- GPU recomendadas: no se especifican; el entrenamiento de destilacion se hizo en una A100.
- Cabe en GPU consumer: si, dado el reducido tamano de los proyectores; cualquier GPU con unos pocos GB de VRAM puede alojar el conjunto completo.
- Despliegue: llama.cpp (cualquier build que ejecute el proyector original) y `kiln-cli` para `kiln_locate`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 2,48 s por foto con 16 capas y 280 tokens; 1,18 s con 8 capas; 0,88 s con 6 capas; 0,45 s con 8 capas y 140 tokens, en Ryzen 5 8500G con 6 hilos. Sin mediciones en moviles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | AP50 (kiln_locate, 300 COCO val2017) | Licencia | Formato |
|---|---|---|---|---|---|
| EmbeddingGemma 2 vision 16L (este repo) | No desglosado (base 168,5 M) | No disponible | 49,8 (280 tokens) | Apache 2.0 | GGUF |
| EmbeddingGemma 2 vision 8L destilado (este repo) | No desglosado | No disponible | 47,3 (280 tokens) | Apache 2.0 | GGUF |
| EmbeddingGemma 2 vision 6L destilado (este repo) | No desglosado | No disponible | 41,8 (280 tokens) | Apache 2.0 | GGUF |
| Proyector completo unsloth `mmproj-Q8_0.gguf` | No disponible | No disponible | No disponible (incluye audio) | Apache 2.0 | GGUF |

No se dispone de datos de otros modelos comparables de deteccion o embeddings visuales en la informacion proporcionada.

## Limitaciones y advertencias

- No incluyen codificador de audio: para tareas de audio hay que usar el proyector completo original.
- Los benchmarks solo cubren `kiln_locate` con cajas; no se midieron los embeddings de imagen ni las decisiones con los codificadores destilados, por lo que su calidad en recuperacion visual es desconocida.
- Las mediciones de latencia son en CPU de escritorio (Ryzen 5 8500G); no hay datos en telefonos, que es el objetivo declarado.
- Los ficheros Q4_0 no son mas rapidos que los Q8_0 en la CPU medida y pueden degradar la precision hasta 2 puntos de AP50.
- El profesor de destilacion fue el fichero Q8_0, no los pesos originales de 16 bits, lo que puede introducir un sesgo acumulado respecto al modelo original.
- El entrenamiento de destilacion uso COCO train2017 sin etiquetas; el dominio y la distribucion de imagenes fuera de COCO no estan evaluados.
- No se documentan sesgos conocidos, tasas de alucinacion ni limitaciones de idioma mas alla de las del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/embeddinggemma-2 y del proyector de unsloth del que derivan.
- Repo con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad ni soporte documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ryuma007/embeddinggemma-2-vision-distilled-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Proyector completo de referencia: https://huggingface.co/unsloth/embeddinggemma-2-GGUF
- Cabeza de cajas del localizador: https://huggingface.co/ryuma007/kiln-locator-embeddinggemma-2-GGUF
- Repositorio kiln: https://github.com/RaihanulHaque/kiln
- Resultados completos y metodologia: https://github.com/RaihanulHaque/kiln/blob/feat/locate-edge/experiments/locate/RESULTS.md

# piumalnipun/SmolDAM

## Resumen

SmolDAM (Smol Describe Anything Model) es un modelo de generacion de texto a partir de imagen desarrollado por el usuario piumalnipun, orientado a una tarea muy concreta: dada una imagen y la mascara binaria de un unico objeto, devolver una frase corta que lo describa (por ejemplo, "red ceramic mug" o "brown leather wallet"). Se presenta como una implementacion ligera, en la linea del paper Describe Anything (DAM, arXiv:2504.16072), pensada para nombrar los nodos de un grafo de escena.

El modelo parte de SmolVLM-256M-Instruct de HuggingFaceTB como backbone y anade modulos de fusion de mascara y atencion cruzada entrenados especificamente para esta tarea. El repositorio distribuye siete variantes de entrenamiento (de A_late a H_dam_v3) que exploran distintas formas de inyectar la mascara y el fotograma completo; la recomendada es H_dam_v3, con 160,2 M de parametros entrenados, y F_xattn_v3 como alternativa mas ligera de 26,9 M de parametros entrenados con el codificador visual congelado.

Su relevancia radica en que resuelve un cuello de botella practico en pipelines de vision por computador: la generacion automatica de etiquetas descriptivas para segmentaciones producidas por detectores como YOLOE y SAM 2.1, con un coste computacional muy bajo (entrenado y probado en fp16 sobre GPU de 16 GB) y con una estimacion de confianza por token que permite filtrar predicciones poco fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLM-256M-Instruct (transformer vision-lenguaje) con modulos de inyeccion de mascara y atencion cruzada; LoRA r=32 en el decodificador |
| Parametros totales | No disponible (solo se publican los parametros entrenados por variante: 160,2 M en H_dam_v3; 26,9 M en F_xattn_v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenado y probado en fp16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (solo parametros entrenados; los pesos base de SmolVLM-256M se descargan al construir el modelo) |

## Arquitectura y entrenamiento

SmolDAM se construye sobre SmolVLM-256M-Instruct y recibe dos vistas de 512 x 512 por objeto: un recorte focal alrededor de la mascara con un 30 % de contexto y el fotograma completo, cada una acompanada de su mascara correspondiente. En la variante H_dam_v3 la mascara entra en la entrada del codificador (tanto para el recorte como para el fotograma completo) y se aplica atencion cruzada despues de cada capa del codificador, siguiendo el diseno de DAM; el codificador visual se ajusta finamente. En F_xattn_v3 la mascara entra despues del codificador, la atencion cruzada se aplica tras el codificador y el codificador visual permanece congelado. El decodificador incorpora LoRA con r=32 en todas las variantes.

El entrenamiento se realizo sobre el dataset piumalnipun/smoldam-captions, con dos versiones de anotaciones: v1 (frases de 4-5 palabras que pueden citar texto) y v3 (color + nombre, 2-3 palabras, citando texto solo cuando el modelo puede leerlo). Las variantes A a E son experimentos previos con 20.000 pasos y codificador visual congelado que exploran la posicion de la mascara y del fotograma completo; F y H incorporan las conclusiones de esos experimentos. La validacion separa objetos por imagen respecto al entrenamiento y se ejecuto un unico entrenamiento por configuracion, sin semillas repetidas.

## Capacidades

- Generacion de descripciones cortas de un objeto a partir de una imagen y su mascara binaria.
- Etiquetado de nodos para grafos de escena, con frases del tipo "red ceramic mug" o "green sign reading \"EXIT\"".
- Deteccion de texto legible en el objeto y citado en la descripcion (solo en casos donde el modelo puede leerlo).
- Estimacion de confianza por token: la confianza de la frase es la media geometrica de las probabilidades de sus tokens, lo que permite filtrar predicciones.
- Integracion con pipelines de deteccion y segmentacion (YOLOE para cajas, SAM 2.1 para mascaras) mediante el script scripts/infer_images.py.
- Capacidad multilingue: limitada al ingles.
- No se documentan capacidades de tool calling, razonamiento multi-paso ni agentes.

## Casos de uso

- Etiquetado automatico de grafos de escena: el modelo recibe las mascaras generadas por SAM 2.1 sobre las cajas de YOLOE y devuelve una etiqueta corta por objeto, que se usa directamente como nombre de nodo en el grafo; es adecuado porque su salida esta disenada para ese formato y su coste es minimo.
- Anotacion asistida de datasets de vision: en lugar de etiquetar manualmente cada objeto segmentado, se ejecuta SmolDAM sobre las mascaras existentes y se revisan solo las predicciones con baja confianza, aprovechando que el modelo expone probabilidades por token.
- Indexacion y busqueda de imagenes por contenido: las descripciones por objeto permiten construir indices textuales de los objetos presentes en un catalogo de imagenes y recuperarlas mediante consultas en lenguaje natural.
- Control de calidad en pipelines de deteccion: comparar la etiqueta generada por SmolDAM con la clase predicha por el detector permite detectar discrepancias y marcar imagenes para revision humana.
- Accesibilidad y descripcion de escenas: generar descripciones breves de objetos concretos para sistemas de asistencia visual que necesitan nombrar elementos individuales de una imagen.
- Analisis de inventario o retail: aplicar el pipeline sobre fotografias de estanterias o productos para obtener nombres descriptivos de cada articulo segmentado, con la opcion de filtrar por confianza.
- Prototipado de investigacion en captioning regional: al publicarse siete variantes con codigo y dataset, sirve como base reproducible para estudiar el efecto de distintas estrategias de fusion de mascara.

## Benchmarks y rendimiento

Resultados de H y F frente a E sobre 2.102 objetos de validacion (1.500 sin texto citado y 602 con texto citado):

| Metrica | E | F | H |
|---|---|---|---|
| Mismo nombre de objeto que la referencia (ultima palabra) | 61,2 % | 64,8 % | 71,7 % |
| Solapamiento de palabras con la referencia (F1) | 0,482 | 0,601 | 0,673 |
| Sin ninguna palabra en comun con la referencia | 11,1 % | 11,7 % | 6,7 % |
| Texto citado encontrado en la descripcion fuente | 168 | 56 | 62 |
| Texto citado no encontrado en la fuente (inventado o mal leido) | 281 | 17 | 14 |

H sobre F: +6,9 puntos de acuerdo en el nombre del objeto (intervalo del 95 %: 4,7 a 8,9) y +0,071 de F1 de palabras (0,058 a 0,085). Nota: E se entreno con las descripciones v1 mas largas, por lo que sus puntuaciones de palabras no son comparables con F y H.

Resultados de A a E sobre 512 objetos de validacion con descripciones v1 tras 20.000 pasos:

| Metrica | A | B | C | D | E |
|---|---|---|---|---|---|
| Perdida de validacion | 1,404 | 1,458 | 1,400 | 1,440 | 1,399 |
| Solapamiento de palabras (F1) | 0,494 | 0,469 | 0,508 | 0,482 | 0,510 |
| Coincidencia exacta | 7,6 % | 6,4 % | 8,4 % | 7,0 % | 9,2 % |

La mascara aporta mejoria (A y C frente a B) y el fotograma completo tambien (E frente a D); C y E quedan empatados.

Calibracion de confianza en H: el nombre del objeto coincide con la referencia el 88 % de las veces en el quintil mas confiante de descripciones y el 53 % en el menos confiante. Para texto citado, filtrar por probabilidad minima de token >= 0,7 dejo 50 de las 76 piezas citadas, y 48 de esas 50 estaban respaldadas por la descripcion fuente (96 %, muestra pequena).

## Requisitos de hardware

- VRAM estimada: no se publica una cifra explicita; el modelo fue entrenado y probado en fp16 sobre GPU de 16 GB, y el repositorio ocupa 1,1 GB (solo parametros entrenados, sin los pesos base de SmolVLM-256M).
- GPU recomendadas: cualquier GPU NVIDIA con al menos 16 GB para reproducir el entorno de entrenamiento y pruebas; por el tamano del backbone (256 M) es previsible que la inferencia quepa en GPU de consumo, aunque no se documenta una cifra concreta.
- Cabe en GPU de consumo: si, previsiblemente, dado el tamano del modelo base, aunque no hay mediciones publicadas.
- Opciones de despliegue: el modelo no se usa con librerias de inferencia genericas (vLLM, llama.cpp, Ollama, TGI); requiere el codigo del repositorio de GitHub (paquetes torch, transformers, peft, safetensors, huggingface_hub, pycocotools, pillow, numpy) y, para el pipeline completo de deteccion y segmentacion, ultralytics.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolDAM (H_dam_v3) | 160,2 M entrenados sobre SmolVLM-256M | No disponible | Captioning de un objeto a partir de imagen + mascara | MIT | Hugging Face + GitHub |
| Describe Anything (DAM, arXiv:2504.16072) | No disponible | No disponible | Captioning regional con mascara | No disponible | Paper |
| SmolVLM-256M-Instruct | 256 M (backbone) | No disponible | VLM generalista imagen-texto | No disponible | Hugging Face |

No se dispone de datos comparativos de rendimiento frente a DAM ni frente a SmolVLM-256M-Instruct en la informacion proporcionada.

## Limitaciones y advertencias

- Las descripciones son cortas y no estan revisadas por personas; los nombres de objeto fallan en una proporcion notable de casos (en H, el 28 % difieren del sustantivo de referencia; por ejemplo, llamo "white jersey" a una toalla blanca).
- Riesgo de alucinacion en texto citado: en H se registraron 14 piezas de texto citado no encontradas en la descripcion fuente (inventadas o mal leidas); se recomienda filtrar por probabilidad minima de token.
- Las referencias de validacion estan escritas por un LLM, por lo que parte de las diferencias restantes son sinonimos validos.
- El modelo solo soporta ingles.
- La licencia MIT permite uso comercial, pero el modelo depende de los pesos base de SmolVLM-256M-Instruct, cuyos terminos no se detallan en la informacion disponible.
- Requiere codigo externo del repositorio de GitHub para construir el modelo y generar las vistas; no es un checkpoint autonomo.
- Los resultados dependen del detector y del segmentador utilizados: con otro checkpoint de YOLOE pueden aparecer objetos adicionales (por ejemplo, el asa de una taza) y las confidencias varian.
- Se documento un unico entrenamiento por configuracion, sin semillas repetidas, lo que limita la robustez estadistica de las comparaciones.
- Uso previsto en GPU NVIDIA; no se documenta soporte para CPU ni para aceleradores alternativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/piumalnipun/SmolDAM
- Dataset de descripciones: https://huggingface.co/datasets/piumalnipun/smoldam-captions
- Codigo en GitHub: https://github.com/piumalnipun9/SmolDAM
- Paper Describe Anything (DAM): https://arxiv.org/abs/2504.16072
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolVLM-256M-Instruct

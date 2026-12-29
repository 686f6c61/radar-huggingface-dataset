# tysirai/CRNN-STR

## Resumen
CRNN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) desarrollado por tysirai y publicado en Hugging Face. Toma una imagen de recorte que contiene texto y la convierte en la cadena de caracteres correspondiente (pipeline `image-to-text`), resolviendo el problema clasico de lectura automatica de palabras en fotografias, senales, pantallas y documentos.

El modelo es una red convolucional recurrente (CRNN) con un total de 8.333.861 parametros y pesos en formato safetensors, segun los metadatos del Hub. Se entrenó o evaluo sobre el dataset MJSynth, y la model card declara resultados de evaluacion en un conjunto amplio de benchmarks estandar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y varios subconjuntos de Union14M-L).

Es relevante ahora porque su tamano reducido (poco mas de 8 millones de parametros) lo hace apto para inferencia en CPU o en GPUs de consumo, con licencia MIT, y porque publica resultados detallados en un tablero de STR que permite comparar su rendimiento real frente a otros modelos de la misma tarea. Su identificador refleja una version `v1` alojada en el ecosistema tysirai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN (red convolucional recurrente, segun nombre y referencia arXiv 1507.05717) |
| Parametros totales | 8.333.861 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT (codigo MIT, pesos MIT, datos de entrenamiento con licencia desconocida) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El nombre del modelo, `CRNN-STR`, y la etiqueta `arxiv:1507.05717` remiten al articulo clasico de Convolutional Recurrent Neural Network para reconocimiento de texto en escena: una columna de capas convolucionales extrae caracteristicas de la imagen de entrada, una red recurrente modela la secuencia de caracteres y la salida se decodifica mediante CTC. El tamano total de pesos (8,33 millones de parametros) es coherente con un CRNN ligero.

La model card solo declara el dataset MJSynth como datos de entrenamiento, sin detallar numero de tokens ejemplos, composicion del corpus, pesos de inicializacion ni si se aplicaron tecnicas de aumento de datos. No se menciona RLHF, DPO ni ninguna innovacion adicional como decodificacion especulativa o atencion lineal. Dado que la arquitectura CRNN usa una etapa recurrente sobre las caracteristicas convolucionales, el modelo procesa la imagen como una secuencia y no emplea un mecanismo de atencion tipo transformer segun la informacion disponible.

## Capacidades

- Reconocimiento de texto en imagenes de recorte (palabra o linea corta): genera la cadena de caracteres a partir de la imagen, tarea `str/recognition`.
- Pipeline `image-to-text`: integrable en librerias que soportan ese pipeline en Hugging Face.
- Lectura de texto en escenas con orientacion mayoritariamente horizontal, segun los resultados en SVT, IC03, IC13 y IIIT5K.
- Manejo de texto en ingles/alphabeto latino segun los benchmarks (idiomas exactos no disponibles).
- No se documentan capacidades de vision general, razonamiento multistep, tool calling, agentes, audio ni modo de "thinking".
- Soporta entradas de imagen recortada de una palabra o linea; no hay evidencia de soporte para texto en parrafos largos ni de deteccion de cajas dentro de una imagen completa.

## Casos de uso

- Reconocimiento de matricula o codigo en imagenes de camara: el modelo lee el recorte de la placa o etiqueta y devuelve la cadena; su bajo numero de parametros permite ejecutarlo en dispositivos con recursos limitados.
- Digitalizacion de tickets, recibos o etiquetas de producto: util para extraer nombres de productos o codigos cuando se dispone ya de un recorte identificado por un detector upstream.
- Indexado y extraccion de texto en archivos y capturas: en pipelines de gestion documental, el CRNN actua como etapa OCR ligera para palabras sueltas o lineas de texto.
- Lectura de senales y rotulos en imagenes de calle: los resultados en SVT, IC03 e IC13 (entre 81 y 84 % de exactitud de palabra) son adecuados para aplicaciones de asistencia visual o analisis urbano con texto horizontal.
- Preprocesado en sistemas de OCR de dos etapas (deteccion + reconocimiento): el modelo sirve como reconocedor rapido, economico en memoria, dentro de un pipeline mas grande.
- Evaluacion y benchmarking interno de sistemas STR: al publicar resultados en el tablero TysirAI, el modelo puede usarse como referencia base en pruebas comparativas de nuevos modelos o datasets.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados; `"verified": false`) en el tablero TysirAI str board 2026.6, run de10a1000714cec6:

| Dataset (split) | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K (test) | 80,20 | 92,46 |
| SVT (test) | 82,07 | 93,51 |
| IC03 (test) | 83,60 | 91,04 |
| IC13 (test) | 81,83 | 90,81 |
| IC15 (test) | 59,85 | 81,84 |
| SVTP (test) | 66,67 | 85,61 |
| CUTE80 (test) | 59,38 | 79,35 |
| SVHN (test) | 30,69 | 31,44 |
| COCO-Text-V2 (valid) | 41,51 | 62,22 |
| TextZoom (test) | 72,16 | 85,18 |
| Union14M-L curve (benchmark_curve) | 3,83 | 33,97 |
| Union14M-L multi-oriented (benchmark_multi_oriented) | 0,51 | 6,33 |
| Union14M-L artistic (benchmark_artistic) | 19,11 | 63,77 |

Estos resultados son datos del autor y no han sido verificados por un tercero. No se han publicado otros benchmarks en la informacion disponible.

## Requisitos de hardware

- Con 8.333.861 parametros, el modelo es muy pequeno: en fp32 ocupa en torno a 33 MB de pesos y en fp16 aproximadamente 17 MB, por lo que cabe sobradamente en cualquier GPU de consumo e incluso puede ejecutarse en CPU.
- GPU recomendadas: no se especifican en la model card; por tamano, cualquier GPU consumer (por ejemplo, una RTX 3060 o superior) es mas que suficiente, y tambien GPUs de servidor como A100 o H100 sin aprovechamiento pleno de la misma.
- Cabe en GPU consumer y en entornos sin GPU (CPU), aunque no se han publicado cifras de latencia ni throughput.
- Opciones de despliegue: compatible con el pipeline `image-to-text` de Transformers por uso de safetensors; no se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI.
- No hay datos de cuantizacion ni de formatos GGUF/ONNX publicados en la informacion disponible.

## Comparativa con modelos similares

No se dispone de datos de otros modelos STR concretos en la informacion proporcionada para establecer una comparativa cuantitativa fiable. Se puede indicar que, frente a los reconocedores STR basados en transformer de ultima generacion (que manejan miles de millones de parametros y contexto visual mas largo), CRNN-STR destaca por su tamano de 8,33 millones de parametros y licencia MIT, a costa de una menor precision en escenarios difíciles: exactitud de palabra del 80-84 % en IIIT5K/SVT/IC03/IC13 y caidas severas en subconjuntos como multi-oriented (0,51 %) o curve (3,83 %) de Union14M-L.

## Limitaciones y advertencias

- Los resultados de benchmarks estan marcados como `verified: false`; son datos autoinformados por el autor y deben tratarse como orientativos.
- El rendimiento cae drasticamente en texto multi-orientado (0,51 % word accuracy), curvo (3,83 %) y artistico (19,11 %), y en conjuntos con dominios visuales diferentes como SVHN (30,69 %) y COCO-Text-V2 (41,51 %); el modelo es viable principalmente para texto horizontal limpio o moderadamente natural.
- La licencia de los datos de entrenamiento (MJSynth) se declara como `unknown` en la model card; el codigo y los pesos son MIT, pero el uso comercial de un modelo entrenado con datos de licencia incierta requiere revision legal.
- Los idiomas e idioma(s) exactos no estan documentados en la informacion disponible; los benchmarks estandar de STR sugieren texto en alfabeto latino, pero no hay declaracion explicita.
- No se documentan sesgos, tasas de alucinacion ni comportamiento en texto no latino; al ser un modelo de reconocimiento (no generativo en lenguaje natural), el principal riesgo es leer mal caracteres o sustituir palabras en imagenes degradadas, especialmente en dominios visuales alejados de los datos de entrenamiento.
- El repositorio ocupa 0.0 GB segun el Hub y la libreria es `tysirai`, propietaria; la disponibilidad de integraciones con ecosistemas estandar (Transformers, vLLM, etc.) no esta documentada.
- Al no publicarse cuantizaciones, el despliegue en CPU o edge dependera de exportar los safetensors a formatos como ONNX o de ejecutar el modelo en PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/CRNN-STR
- Tablero de resultados STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Articulo de referencia CRNN (arXiv 1507.05717): https://arxiv.org/abs/1507.05717
- Datasets de evaluacion referenciados (tipos `tysirai/*-STR`): IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom, Union14M-L (disponibles bajo el espacio de tysirai en Hugging Face)
- Dataset de entrenamiento MJSynth: referencia en la model card (no se incluye URL directa en la informacion disponible)

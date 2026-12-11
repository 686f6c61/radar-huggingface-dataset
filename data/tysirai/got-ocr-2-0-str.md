# tysirai/GOT-OCR-2.0-STR

## Resumen

GOT-OCR-2.0-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) derivado del modelo multimodal GOT-OCR 2.0 (arxiv:2409.01704). Lo publica el usuario tysirai en Hugging Face como un modelo alojado ("hosted") bajo la etiqueta `str/recognition`, con licencia Apache-2.0 tanto para el codigo como para los pesos. El modelo resuelve la tarea de image-to-text aplicada a la transcripcion de texto presente en imagenes: letreros, senalizacion, documentos fotografiados y texto en escenas naturales.

La relevancia del modelo radica en su especializacion: frente a un OCR de documento clasico, un VLM de reconocimiento de escena debe manejar variaciones de perspectiva, iluminacion, orientacion y tipografias. GOT-OCR-2.0-STR se evalua en el banco de pruebas propio del autor (TysirAI STR board 2026.6) sobre conjuntos estandar de STR como IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los benchmarks de Union14M-L.

La informacion publica disponible es limitada: el repositorio ocupa 0.0 GB, no se declaran idiomas soportados, no se detalla la composicion del dataset de entrenamiento y no se publican especificaciones de arquitectura mas alla de la referencia al paper de GOT-OCR 2.0. Los pesos se distribuyen en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de GOT-OCR 2.0, VLM image-to-text) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no revelados |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se detalla en la model card la arquitectura concreta del modelo mas alla de su naturaleza de VLM para image-to-text y su vinculacion con GOT-OCR 2.0 (paper arXiv:2409.01704). GOT-OCR 2.0 es un modelo multimodal orientado a OCR general que combina un codificador visual con un decodificador de lenguaje; la variante STR aqui presentada parece estar ajustada especificamente para reconocimiento de texto en escena.

Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card declara explicitamente `training_data: undisclosed`, por lo que no es posible verificar que datos se usaron para el ajuste. La unica innovacion documentada de forma indirecta es su evaluacion estandarizada en el banco TysirAI STR board 2026.6, que aplica metricas homogeneas de word accuracy y 1 - NED sobre multiples conjuntos de test.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de texto presente en imagenes de escenas naturales a texto plano.
- Tarea image-to-text: el modelo recibe una imagen y devuelve la cadena de texto reconocida.
- Evaluado sobre texto regular (IIIT5K, SVT, IC03, IC13), texto irregular (IC15, SVTP, CUTE80), texto en escenas urbanas (SVHN, COCO-Text-V2) y texto con zoom (TextZoom).
- Evaluado sobre los benchmarks de dificultad de Union14M-L: curve, multi-oriented y artistic.
- No se documentan capacidades de tool calling, function calling ni razonamiento multi-paso.
- No se documentan capacidades multilingues explicitas; el campo de idiomas no esta disponible.
- No se documentan modos especiales (thinking, vision adicional, audio).

## Casos de uso

- Digitalizacion de letreros y senalizacion: el modelo transcribe texto en fotografias de carteles y senales, adecuado por su evaluacion especifica en SVT y SVTP.
- Extraccion de texto en documentos fotografiados: util para capturar texto de facturas, tickets o formularios capturados con movil, apoyandose en su rendimiento en IC13 e IIIT5K.
- Lectura de matriculas y texto en escenas urbanas: su evaluacion en SVHN y COCO-Text-V2 lo hace candidato para pipelines de lectura de texto en imagenes de calle.
- Procesamiento de texto curvo o artistico: los benchmarks curve y artistic de Union14M-L permiten estimar su comportamiento en logotipos y rotulacion estilizada.
- Indexacion y busqueda de imagenes: extraer el texto de un corpus de imagenes para alimentar un motor de busqueda o un sistema de catalogacion.
- Preprocesado para pipelines de documentos: usar el modelo como primer paso de OCR en escenas antes de un modelo de comprension de documentos.
- Moderacion y analisis de contenido visual: detectar y transcribir texto incrustado en imagenes de redes sociales para revision de contenido.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el banco TysirAI STR board 2026.6:

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 96.73 | 98.71 |
| SVT | 93.20 | 97.71 |
| IC03 | 94.95 | 97.31 |
| IC13 | 95.62 | 98.13 |
| IC15 | 84.40 | 93.30 |
| SVTP | 87.44 | 94.32 |
| CUTE80 | 92.71 | 96.72 |
| SVHN | 80.00 | 80.42 |
| COCO-Text-V2 (valid) | 72.28 | 84.27 |
| TextZoom | 91.40 | 95.11 |
| Union14M-L curve | 72.84 | 89.67 |
| Union14M-L multi-oriented | 40.69 | 60.89 |
| Union14M-L artistic | 60.78 | 84.03 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo es de reconocimiento de texto y no de lenguaje general.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se declaran parametros del modelo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; el modelo usa la libreria `tysirai` y se distribuye como modelo alojado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos STR en la informacion proporcionada. Como referencia de categoria, el modelo se situa en la familia de OCR multimodal derivada de GOT-OCR 2.0, pero no se han publicado en esta ficha resultados de alternativas como PaddleOCR, TrOCR o los OCR integrados en VLMs generales, por lo que la comparativa cuantitativa no esta disponible.

| Modelo | Parametros | Contexto | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GOT-OCR-2.0-STR | no disponible | no disponible | 96.73 | Apache-2.0 | Hugging Face |
| Alternativas STR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y estan marcados como no verificados (`verified: false`); deben tomarse con cautela.
- El rendimiento cae de forma notable en texto multi-orientado (40.69 de word accuracy) y en texto artistico (60.78), lo que limita su uso en escenas muy rotadas o tipografias decorativas.
- El rendimiento en SVHN (80.00) y COCO-Text-V2 (72.28) es claramente inferior al de conjuntos de texto regular, lo que sugiere dificultades con texto en escenas no controladas.
- No se declaran idiomas soportados, por lo que no hay garantia de cobertura multilingue.
- El dataset de entrenamiento no esta revelado (`undisclosed`), lo que impide evaluar sesgos y procedencia de los datos.
- El repositorio ocupa 0.0 GB y no se detallan los pesos mas alla del formato safetensors; conviene verificar la integridad de los ficheros antes de desplegar.
- Aunque la licencia es Apache-2.0, la opacidad sobre los datos de entrenamiento puede plantear dudas en entornos con requisitos estrictos de trazabilidad.
- Riesgo de alucinacion en la transcripcion: como modelo generativo image-to-text, puede producir texto plausible no presente en la imagen, especialmente en regiones de bajo contraste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/GOT-OCR-2.0-STR
- Paper de referencia GOT-OCR 2.0: https://arxiv.org/abs/2409.01704
- Resultados del banco TysirAI STR board 2026.6: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6

# tysirai/ResNet-CTC-STR

## Resumen

ResNet-CTC-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Resuelve la tarea image-to-text: dada una imagen recortada que contiene una palabra o linea de texto, devuelve la transcripcion correspondiente. Combina un backbone convolucional de tipo ResNet con una cabeza de decodificacion CTC, lo que permite alinear secuencias de caracteres sin necesidad de segmentacion previa ni de un decodificador autorregresivo.

El modelo tiene 44.307.653 parametros y un repositorio de 0,2 GB en formato safetensors, lo que lo situa en el rango de modelos ligeros aptos para inferencia en GPU de consumo. Se distribuye bajo licencia Apache-2.0 y esta etiquetado con los datasets sinteticos MJSynth y SynthText, habituales en el preentrenamiento de reconocedores de texto.

Su relevancia practica radica en que ofrece un punto de partida funcional y de codigo abierto para pipelines de OCR de palabras aisladas, con resultados declarados por el autor en conjuntos de referencia como IIIT5K, SVT, IC03 o IC13. No obstante, el autor no ha publicado detalles de arquitectura ni de entrenamiento en la model card, y las metricas declaradas no estan verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet con decodificacion CTC (detalles internos no disponibles) |
| Parametros totales | 44.307.653 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el autor no declara idiomas; los benchmarks son de alfabeto latino) |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La nomenclatura del modelo indica un backbone convolucional ResNet acoplado a una funcion de perdida CTC (Connectionist Temporal Classification). Este diseno es el estandar en reconocimiento de texto en escena: las caracteristicas visuales extraidas por la CNN se proyectan en una secuencia de logits por posicion temporal y CTC resuelve la alineacion con la etiqueta de texto sin requerir segmentacion a nivel de caracter. No se proporcionan en la informacion disponible el numero de capas del ResNet, el ancho del canal, la resolucion de entrada ni la arquitectura concreta del cabezal.

Los unicos datos de entrenamiento declarados en la model card son los datasets MJSynth y SynthText, ambos corpus sinteticos de texto renderizado sobre fondos naturales, muy utilizados para preentrenar reconocedores de texto. Se desconoce el numero de tokens o imagenes procesadas, si hubo ajuste fino posterior sobre datos reales, y si se aplico alguna tecnica de regularizacion o data augmentation. La model card enlaza el paper arXiv:1904.01906, correspondiente a un trabajo de reconocimiento de texto en escena, aunque no se especifica en la informacion disponible en que medida este modelo sigue esa arquitectura.

## Capacidades

- Reconocimiento de texto en imagen (image-to-text) sobre recortes de palabras o lineas de texto en escena.
- Transcripcion de texto de alfabeto latino, segun los conjuntos de evaluacion declarados (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom, Union14M-L).
- Decodificacion CTC, que permite salida de longitud variable sin segmentacion previa.
- No dispone de soporte declarado de tool calling, agentes, razonamiento multi-paso ni capacidades conversacionales: es un modelo discriminativo puro de vision a texto.
- No se declara soporte multilingue ni capacidades de vision general (VQA, captioning, grounding).

## Casos de uso

- Digitalizacion de carteles y rotulos: el modelo transcribe el texto de recortes de senalizacion o carteleria detectados por un detector previo (por ejemplo, EAST o DBNet), integrinandose en un pipeline clasico de deteccion + reconocimiento para digitalizar inventarios de rotulos.
- Lectura de matricula y numeracion en imagenes de vehiculos o productos: con 44 millones de parametros y salida CTC, es adecuado para recortes cortos de caracteres alfanumericos en tareas de control de acceso o trazabilidad industrial.
- Indexado de archivo fotografico: extraer texto visible en imagenes historicas o de prensa para poblar indices de busqueda, aprovechando la ligereza del modelo para procesar lotes grandes en una sola GPU.
- Verificacion en pipelines de documentos escaneados: validar campos impresos de formularios o etiquetas recortados automaticamente, usando el modelo como segunda opinion frente a un OCR de documento completo.
- Automatizacion de inventario en retail: leer etiquetas de precios y codigos en estanterias a partir de recortes capturados por camaras fijas, donde el bajo coste de inferencia permite ejecucion continua en el borde.
- Extraccion de texto en imagenes de redes sociales o publicaciones: reconocer nombres de usuario, hashtags y pies de foto renderizados para moderacion o analisis de contenido.
- Modulo de reconocimiento en sistemas de asistencia a la accesibilidad: leer en voz alta texto de carteles o etiquetas capturados por camara en dispositivos con recursos limitados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Dataset | Split | Word accuracy | 1 - NED |
|---|---|---|---|
| IIIT5K | test | 84,2 | 94,7 |
| SVT | test | 84,23 | 94,68 |
| IC03 | test | 88,11 | 93,79 |
| IC13 | test | 84,93 | 92,91 |
| IC15 | test | 65,91 | 84,8 |
| SVTP | test | 73,8 | 89,54 |
| CUTE80 | test | 68,75 | 86,22 |
| SVHN | test | 51,64 | 52,72 |
| COCO-Text-V2 | valid | 52,5 | 70,62 |
| TextZoom | test | 79,52 | 89,87 |
| Union14M-L curve | benchmark_curve | 6,43 | 39,68 |
| Union14M-L multi-oriented | benchmark_multi_oriented | 0,66 | 8,98 |
| Union14M-L artistic | benchmark_artistic | 30,78 | (valor no disponible en la informacion proporcionada) |

El origen de estas cifras es el panel "TysirAI str board 2026.6" (run a67d4802ae5ea8e0). No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 44,3 millones de parametros, los pesos en fp32 ocupan aproximadamente 177 MB y en fp16 unos 89 MB; la VRAM total dependera del tamano de lote y de la resolucion de entrada, que no se especifica.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente en la practica; modelos como RTX 3060, RTX 4090, A100 o H100 pueden ejecutarlo, aunque las GPU de gama alta estaran infrautilizadas salvo con lotes muy grandes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: no se indica en la informacion disponible ningun framework de servido soportado (vLLM, TGI, Ollama, llama.cpp); el repositorio usa `library_name: tysirai` y pesos safetensors, por lo que la integracion dependera del codigo del autor.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de otros modelos de reconocimiento de texto en escena para comparar parametros, contexto, rendimiento, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ResNet-CTC-STR | 44.307.653 | No disponible | Word accuracy 84,2 en IIIT5K (declarado) | Apache-2.0 | Hugging Face |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las metricas del model-index estan declaradas por el autor con `verified: false`; no han sido auditadas externamente.
- El rendimiento cae drasticamente en texto curvo (6,43 de word accuracy en Union14M-L curve), multi-orientado (0,66) y artistico (30,78), lo que indica que el modelo esta pensado para texto horizontal y relativamente limpio.
- En dominios no controlados como SVHN (51,64) o COCO-Text-V2 (52,5) la precision es baja, por lo que no es adecuado como OCR generalista sin preprocesado.
- La model card no documenta sesgos, composicion del dataset real de entrenamiento ni evaluacion multilingue; los unicos datos declarados son MJSynth y SynthText.
- Riesgo de alucinacion de caracteres: como todo modelo CTC, puede producir transcripciones plausibles pero incorrectas en imagenes degradadas o con caracteres ambiguos; se recomienda umbral de confianza por token.
- Aunque la licencia es Apache-2.0 para codigo y pesos, la model card indica que la licencia de los datos de entrenamiento es "unknown", lo que puede afectar a la seguridad juridica en despliegues comerciales.
- No hay informacion sobre resolucion de entrada, normalizacion ni vocabulario, lo que dificulta reproducir los resultados y limita la integracion directa en produccion sin revisar el codigo del autor.
- El repositorio tiene 502 descargas y 0 likes, y la libreria `tysirai` no es un framework estandar; el soporte y mantenimiento no estan garantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ResNet-CTC-STR
- Paper enlazado en las etiquetas: https://arxiv.org/abs/1904.01906
- Resultados del panel TysirAI STR, run 2026.6: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Datasets de evaluacion: https://huggingface.co/datasets/tysirai/IIIT5K-STR, https://huggingface.co/datasets/tysirai/SVT-STR, https://huggingface.co/datasets/tysirai/IC03-STR, https://huggingface.co/datasets/tysirai/IC13-STR, https://huggingface.co/datasets/tysirai/IC15-STR, https://huggingface.co/datasets/tysirai/SVTP-STR, https://huggingface.co/datasets/tysirai/CUTE80-STR, https://huggingface.co/datasets/tysirai/SVHN-STR, https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR, https://huggingface.co/datasets/tysirai/TextZoom-STR, https://huggingface.co/datasets/tysirai/Union14M-L-STR
- Datasets de entrenamiento declarados: MJSynth y SynthText (sin enlace directo en la informacion proporcionada)

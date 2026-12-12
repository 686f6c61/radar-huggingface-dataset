# tysirai/MGP-STR-Base-Union14M-STR

## Resumen

MGP-STR-Base-Union14M-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Convierte imagenes que contienen texto en la cadena de caracteres correspondiente, resolviendo el problema de lectura automatica de rotulos, senalizacion, matricula, documentos escaneados y texto presente en fotografias del mundo real. Se distribuye como un modelo de 147.952.305 parametros en formato safetensors, con un repositorio de 0,6 GB, bajo licencia Apache-2.0.

El modelo se presenta como un artefacto "hosted" dentro del ecosistema tysirai, con la etiqueta de tarea str/recognition y pipeline image-to-text. Su interes actual radica en que combina un backbone de reconocimiento de texto con un entrenamiento sobre el conjunto Union14M-L, un corpus de gran escala disenado especificamente para cubrir casos dificiles (texto curvo, multi-orientado, artistico), lo que se traduce en una precision alta en benchmarks clasicos y en los subconjuntos de Union14M-L.

No se dispone de informacion sobre la longitud de contexto, los idiomas soportados ni detalles de arquitectura mas alla de lo inferible del nombre (MGP-STR, Multi-Granularity Prediction for Scene Text Recognition) y del paper referenciado en las etiquetas (arXiv:2209.03592). La ficha se completa con los datos disponibles y marca explicitamente como "no disponible" todo aquello que la model card no declara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MGP-STR (Multi-Granularity Prediction for Scene Text Recognition); transformer con prediccion multi-granularidad, segun el nombre y el paper arXiv:2209.03592 |
| Parametros totales | 147.952.305 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vision-lenguaje para STR; no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | no disponible (solo se declara safetensors; no se listan GGUF, AWQ, GPTQ ni otras) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: desconocido |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,6 GB |
| Tarea / pipeline | image-to-text, str/recognition |
| Datasets de entrenamiento | MJSynth, SynthText, Real, Union14M-L |

## Arquitectura y entrenamiento

El nombre del modelo apunta a la familia MGP-STR (Multi-Granularity Prediction for Scene Text Recognition), descrita en el paper arXiv:2209.03592. Esta arquitectura combina un codificador visual con un decodificador transformer que predice simultaneamente representaciones a multiples granularidades (caracter, subpalabra y palabra), lo que permite manejar vocabularios abiertos y texto fuera de diccionario sin depender de un lexico cerrado. El modelo tiene 147.952.305 parametros, un tamano coherente con una variante "Base" de esta familia.

El entrenamiento declarado emplea cuatro fuentes: MJSynth y SynthText (corpus sinteticos clasicos de STR), un conjunto "Real" no especificado y Union14M-L, un corpus de gran escala con anotaciones a nivel de linea pensado para cubrir texto curvo, multi-orientado y artistico. La model card no detalla el numero de tokens ni de imagenes, la composicion exacta del dataset, ni si hubo etapas de ajuste fino supervisado adicionales, RLHF o DPO. Tampoco se documentan innovaciones de decodificacion (por ejemplo, decodificacion especulativa) ni tecnicas de atencion lineal. Toda esta informacion debe considerarse no disponible.

## Capacidades

- Reconocimiento de texto en escena (STR): convierte una imagen recortada de texto en la cadena de caracteres correspondiente, tarea principal del modelo.
- Lectura de texto en condiciones dificiles: los resultados en los subconjuntos de Union14M-L (curvo, multi-orientado, artistico) indican robustez ante deformaciones geometricas y estilos tipograficos no estandar.
- Texto fuera de diccionario: la prediccion multi-granularidad de MGP-STR esta disenada para vocabulario abierto, sin lexico cerrado.
- Manejo de texto irregular: los benchmarks SVTP, CUTE80 y TextZoom sugieren capacidad sobre texto perspective-distorted y de baja resolucion.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking; no aplica a un modelo de reconocimiento de texto.
- Capacidades multilingues: no disponibles; la model card no especifica alfabetos ni idiomas cubiertos.
- No se declaran capacidades de vision general (deteccion, segmentacion, VQA) mas alla del reconocimiento de texto.

## Casos de uso

- Digitalizacion de documentos escaneados: el modelo puede leer lineas de texto recortadas de facturas, formularios y contratos para alimentar pipelines de OCR, gracias a su precision superior al 98 % en word accuracy en benchmarks limpios como IIIT5K y SVT.
- Lectura de rotulos y senalizacion en movilidad: integrado en sistemas de asistencia a la conduccion o navegacion, reconoce texto en carteles y paneles con orientaciones y curvaturas variables, como reflejan los resultados en SVTP y en el subconjunto multi-oriented de Union14M-L.
- Procesamiento de matriculas y texto en vehiculos: la robustez ante perspectiva y baja resolucion (TextZoom, SVTP) lo hace adecuado para leer identificadores en imagenes capturadas por camaras en movimiento.
- Moderacion y extraccion de texto en imagenes de redes sociales: el subconjunto artistic de Union14M-L (87,67 % word accuracy) respalda su uso para leer memes, carteles promocionales y texto estilizado.
- Automatizacion de archivo y catalogacion: lectura de texto en fotografias de archivo historico o bibliotecas digitalizadas, donde el texto aparece curvo o degradado.
- Preprocesado para pipelines de RAG multimodal: el modelo actua como extractor de texto de imagenes antes de indexar el contenido en un sistema de busqueda o de preguntas y respuestas.
- Control de calidad en lineas de produccion: lectura de etiquetas, codigos y numeros de serie impresos en piezas, donde la variabilidad de orientacion y la distorsion optica son habituales.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`), sobre el banco TysirAI str board 2026.6, run c08322643a56f299:

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 98,07 | 99,52 |
| SVT | 98,30 | 99,62 |
| IC03 | 98,11 | 98,85 |
| IC13 | 98,26 | 99,21 |
| IC15 | 89,99 | 96,25 |
| SVTP | 95,50 | 98,56 |
| CUTE80 | 97,92 | 99,00 |
| SVHN | 87,18 | 87,62 |
| COCO-Text-V2 (valid) | 86,90 | 93,39 |
| TextZoom | 95,15 | 97,32 |
| Union14M-L curve | 95,30 | 98,65 |
| Union14M-L multi-oriented | 92,91 | 97,14 |
| Union14M-L artistic | 87,67 | no disponible en el extracto |

Los mejores resultados se concentran en benchmarks de texto regular (IIIT5K, SVT, IC03, IC13, todos por encima del 98 %), mientras que los conjuntos mas dificiles (IC15, SVHN, COCO-Text-V2, artistic) muestran caidas coherentes con la dificultad del texto en escena real. No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 147,9 M de parametros, el modelo en precision FP32 ocupa aproximadamente 0,6 GB de pesos; en FP16 alrededor de 0,3 GB. La VRAM total depende del tamano de imagen de entrada y del batch, pero en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. Para lotes grandes o servicio de alta concurrencia, una A100 o L4 resulta mas eficiente.
- Cabe en GPU consumer: si, en practicamente todas las GPU dedicadas modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: el repositorio solo publica safetensors, por lo que el despliegue requiere cargar los pesos con la libreria `tysirai` declarada o con PyTorch/Hugging Face Transformers si la arquitectura es compatible. No se declaran pesos GGUF, por lo que llama.cpp u Ollama no estan soportados de forma nativa; vLLM y TGI no aplican a un modelo de reconocimiento de texto de este tamano.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para establecer una comparacion cuantitativa fiable. A continuacion se comparan caracteristicas estructurales con alternativas conocidas de la misma categoria (reconocimiento de texto en escena), marcando como "no disponible" los datos que no se han podido contrastar:

| Modelo | Parametros | Contexto / entrada | Word accuracy (IIIT5K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MGP-STR-Base-Union14M-STR (este modelo) | 147,9 M | imagen de texto recortada | 98,07 (declarado) | Apache-2.0 | Hugging Face, safetensors |
| PARSeq | no disponible | imagen de texto recortada | no disponible | no disponible | repositorios publicos |
| TrOCR | no disponible | imagen de texto recortada | no disponible | no disponible | Hugging Face |
| ABINet | no disponible | imagen de texto recortada | no disponible | no disponible | repositorios publicos |

La comparacion cuantitativa de rendimiento, contexto y disponibilidad con estas alternativas queda como no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre MJSynth, SynthText, Real y Union14M-L, puede heredar los sesgos de esos corpus (predominio de ciertos alfabetos, estilos tipograficos y condiciones de captura).
- Riesgo de alucinacion: en STR, el modelo puede producir caracteres plausibles pero incorrectos cuando la imagen es ambigua, de baja resolucion o muy ruidosa; los resultados en SVHN (87,18 %) y COCO-Text-V2 (86,90 %) indican que en escenas reales la tasa de error es apreciable.
- Limitaciones de contexto e idioma: no se declaran idiomas ni alfabetos soportados, por lo que no debe asumirse cobertura multilingue sin validacion previa.
- Restricciones de licencia: pesos y codigo se publican bajo Apache-2.0, lo que permite uso comercial; sin embargo, la licencia de los datos de entrenamiento figura como "unknown", lo que puede suponer un riesgo legal en despliegues comerciales que requieran trazabilidad del dataset.
- Caveat de verificacion: los benchmarks de la model card estan marcados como no verificados (`verified: false`) y proceden de un banco propio del autor (TysirAI str board 2026.6), no de una evaluacion independiente.
- Caveat de despliegue: la libreria `tysirai` declarada no es una libreria estandar de Hugging Face; la integracion en produccion puede requerir trabajo adicional de adaptacion.
- El modelo esta pensado para imagenes de texto recortadas (nivel de linea o palabra); no realiza deteccion de texto en escenas completas por si mismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/MGP-STR-Base-Union14M-STR
- Paper de referencia (MGP-STR): https://arxiv.org/abs/2209.03592
- Resultados del banco de pruebas del autor: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset Union14M-L (referencia): no disponible como enlace directo en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
- Demo: no disponible en la informacion proporcionada

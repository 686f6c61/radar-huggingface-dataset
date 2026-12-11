# tysirai/ResNet-TEncoder-SRN-STR

## Resumen

ResNet-TEncoder-SRN-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Resuelve la tarea de image-to-text aplicada a la transcripción de texto presente en imágenes naturales, como fotografías de carteles, señales o rótulos. El modelo combina un extractor de características basado en ResNet con un codificador Transformer (TEncoder) y un decodificador de red de secuencia recurrente (SRN), una arquitectura clásica dentro del reconocimiento de texto en escena.

Con 57.301.994 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia eficiente. Se ha entrenado con los datasets sintéticos MJSynth y SynthText, habituales en esta tarea, y declara resultados en un conjunto amplio de benchmarks estándar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los benchmarks de Union14M-L).

Es relevante para quienes necesitan un modelo ligero de OCR de escena con licencia por determinar y pesos en safetensors, aunque su adopción es todavía muy limitada (79 descargas, 0 likes) y la licencia figura como desconocida, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet (extractor visual) + TEncoder (codificador Transformer) + SRN (decodificador de secuencia recurrente) |
| Parametros totales | 57.301.994 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | unknown (desconocida) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema ResNet-TEncoder-SRN: una red ResNet extrae un mapa de características visuales de la imagen de entrada, un codificador Transformer (TEncoder) modela las dependencias espaciales y un decodificador SRN (sequence recognition network, basado en capas recurrentes) genera la secuencia de caracteres transcrita. Es una arquitectura específica para reconocimiento de texto en escena, no un modelo de lenguaje general, por lo que no dispone de ventana de contexto textual ni de capacidades generativas más allá de la transcripción.

El entrenamiento se realizó sobre los datasets sintéticos MJSynth y SynthText, según declara la model card. No se especifica el número de tokens, la composición exacta del dataset, ni si hubo etapas de ajuste fino supervisado adicional, RLHF o DPO. La model card referencia el paper arXiv:2003.12294, asociado a la familia de arquitecturas de reconocimiento de texto en escena, aunque no se detalla en la información disponible qué innovaciones concretas incorpora respecto a ese trabajo.

## Capacidades

- Reconocimiento de texto en escena: transcribe texto contenido en imágenes naturales (fotos de carteles, señales, rótulos, documentos fotografiados).
- Tarea image-to-text específica de STR, sin capacidades de generación de lenguaje general.
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- Capacidades multilingües: no disponible; la información no especifica los idiomas cubiertos.
- No incluye modo de pensamiento, visión general, audio ni otras capacidades especiales más allá del OCR de escena.

## Casos de uso

- Digitalización de rótulos y carteles: el modelo puede transcribir texto presente en fotografías de señalética urbana, aprovechando su entrenamiento en datasets de escena como SVT e IC03.
- Lectura de matrículas y placas: útil en pipelines de visión para extraer texto de imágenes de vehículos, aunque requiere validación por su rendimiento limitado en escenas complejas.
- Procesamiento de documentos fotografiados: extracción de texto de capturas de documentos con perspectiva o iluminación variable, apoyándose en su robustez en TextZoom.
- Automatización de inventario visual: lectura de etiquetas y códigos en almacenes a partir de imágenes capturadas con cámara.
- Preprocesado en sistemas de accesibilidad: transcripción de texto en imágenes para lectores de pantalla o aplicaciones de asistencia.
- Filtrado y moderación de contenido visual: detección y extracción de texto en imágenes subidas por usuarios para revisión automática.
- Análisis de imágenes de redes sociales: extracción de texto superpuesto en memes o publicaciones, con la cautela de su bajo rendimiento en SVHN y COCO-Text-V2.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados; `verified: false`) en el leaderboard TysirAI STR board 2026.6:

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K | 84,6 | 94,78 |
| SVT | 83,93 | 94,22 |
| IC03 | 88,2 | 93,91 |
| IC13 | 84,02 | 92,47 |
| IC15 | 65,05 | 84,49 |
| SVTP | 71,63 | 88,68 |
| CUTE80 | 68,4 | 84,99 |
| SVHN | 40,74 | 41,37 |
| COCO-Text-V2 (valid) | 51,46 | 69,4 |
| TextZoom | 78,88 | 89,02 |
| Union14M-L curve | 6,76 | 39,94 |
| Union14M-L multi-oriented | 0,51 | 9,78 |
| Union14M-L artistic | 28,67 | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 57,3 M de parámetros y pesos en safetensors de 0,2 GB, la huella en memoria es reducida (del orden de cientos de MB en FP32/FP16), aunque no se publican cifras oficiales.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (RTX 3060 o superior) debería poder ejecutarlo, pero no hay datos oficiales.
- Cabe en GPU consumer: probablemente sí, dado el reducido número de parámetros, aunque no se confirma en la información disponible.
- Opciones de despliegue: la librería declarada es `tysirai` (no estándar); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, que además están orientados a modelos de lenguaje y no a este tipo de modelo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada; los benchmarks publicados son del propio autor y no incluyen referencias a alternativas. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia desconocida: tanto el código como los pesos y los datos de entrenamiento figuran como "unknown", lo que impide garantizar el uso comercial.
- Resultados de benchmarks no verificados (`verified: false`); deben tomarse como declaraciones del autor.
- Rendimiento muy bajo en escenas difíciles: Union14M-L multi-oriented (0,51 de word accuracy) y curve (6,76), lo que indica escasa robustez ante orientaciones y curvaturas.
- Bajo rendimiento en SVHN (40,74) y COCO-Text-V2 (51,46), típicos de texto en escenas no controladas.
- Riesgo de alucinación de caracteres: como todo modelo de OCR, puede generar transcripciones plausibles pero incorrectas, especialmente con texto borroso o de baja resolución.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe.
- Adopción muy limitada (79 descargas, 0 likes) y librería no estándar (`tysirai`), lo que complica la integración y el soporte.
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; su uso está restringido a transcripción de imágenes.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ResNet-TEncoder-SRN-STR
- Paper de referencia: https://arxiv.org/abs/2003.12294
- Leaderboard de resultados: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset MJSynth: https://huggingface.co/datasets/MJSynth (referenciado en la model card)
- Dataset SynthText: https://huggingface.co/datasets/SynthText (referenciado en la model card)

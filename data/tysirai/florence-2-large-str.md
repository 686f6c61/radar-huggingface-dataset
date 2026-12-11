# tysirai/Florence-2-large-STR

## Resumen

Florence-2-large-STR es un ajuste fino del modelo vision-language Florence-2-large de Microsoft, publicado por el usuario tysirai en Hugging Face. El sufijo STR hace referencia a Scene Text Recognition (reconocimiento de texto en escena), y el modelo esta especializado en transcribir texto presente en imagenes: rotulos, senalizacion, matriculas, carteles, texto en fotografias o capturas. Se distribuye como un modelo hosted dentro de la libreria tysirai, con pesos en formato safetensors y licencia MIT.

El modelo parte de la arquitectura Florence-2-large, un transformer encoder-decoder con componente visual (DaViT) y decoder autorregresivo basado en BART, entrenado originalmente por Microsoft con un enfoque multitarea unificado (captioning, deteccion, OCR, grounding, etc.). Este ajuste concreto reorienta el modelo hacia la tarea STR y publica resultados en un leaderboard propio de reconocimiento de texto en escena, evaluado sobre los conjuntos clasicos del area (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los benchmarks de Union14M-L).

Es relevante porque ofrece una via sencilla de obtener un reconocedor de texto en escena basado en un VLM grande, con licencia permisiva y pesos abiertos, algo poco habitual en un nicho dominado por modelos especializados mas pequenos (CRNN, SVTR, PARSeq). El repositorio tiene un tamano declarado de 0.0 GB, lo que sugiere que los pesos podrian no estar alojados directamente o que la informacion esta incompleta; conviene verificarlo antes de usarlo en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder vision-language (base Florence-2-large de Microsoft: vision encoder DaViT + decoder tipo BART) |
| Parametros totales | no disponible (Florence-2-large declara aproximadamente 0.77B en su model card original, no confirmado para este ajuste) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas; el entrenamiento STR suele centrarse en texto latino) |
| Licencia | MIT (pesos); codigo Apache-2.0; datos de entrenamiento no divulgados |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Florence-2-large: un encoder visual DaViT que procesa la imagen y un decoder transformer autorregresivo que genera secuencias de texto a partir de prompts de tarea. Florence-2 se entreno originalmente con un esquema multitarea unificado en el que cada tarea se expresa como un prompt textual, lo que permite reutilizar el mismo modelo para captioning, deteccion, OCR o grounding. Este ajuste concreto (STR) reorienta ese comportamiento hacia la transcripcion de texto en escena.

No se dispone de informacion sobre el volumen de tokens, la composicion del dataset de ajuste ni si se aplicaron tecnicas de RLHF o DPO. La model card declara explicitamente que los datos de entrenamiento son "undisclosed" (no divulgados). Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las propias de Florence-2. El identificador arxiv:2311.06242 corresponde al paper original de Florence-2 de Microsoft.

## Capacidades

- Reconocimiento de texto en escena (STR): transcripcion de palabras y lineas de texto presentes en imagenes, incluyendo texto impreso y, en menor medida, texto curvado o artistico.
- Generacion image-to-text: el pipeline declarado es image-to-text, por lo que el modelo produce texto a partir de una imagen de entrada.
- Base VLM multitarea: al derivar de Florence-2, conserva potencialmente capacidades de captioning, deteccion y grounding, aunque el ajuste puede haber degradado el rendimiento en tareas distintas de STR.
- Soporte de tool calling / function calling: no disponible; no es una capacidad documentada de este modelo.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no documentadas; los benchmarks publicados son de texto latino (conjuntos clasicos de STR en ingles).
- Capacidades especiales: no se documentan modos de razonamiento (thinking), vision adicional ni audio.

## Casos de uso

- Digitalizacion de rotulos y senalizacion: procesar fotografias de carteles o senaletica urbana y extraer el texto para inventarios o mapas de accesibilidad; el modelo esta ajustado especificamente para esta tarea.
- Lectura de matriculas y placas en imagenes controladas: aunque los benchmarks en escenas no controladas son bajos (IC15 30.67% de word accuracy), en imagenes con texto frontal y bien iluminado el rendimiento es mas solido (IIIT5K 71.33%).
- Extraccion de texto en capturas de pantalla y documentos escaneados: util para pipelines de digitalizacion donde el texto esta limpio y horizontal, aprovechando la capacidad image-to-text del modelo.
- Preprocesado para pipelines OCR hibridos: usar el modelo como segundo paso o verificador sobre regiones de texto detectadas por un detector externo, combinando deteccion clasica con reconocimiento basado en VLM.
- Investigacion en STR: el modelo publica resultados en un leaderboard propio (TysirAI str board 2026.6), por lo que sirve como linea base reproducible para comparar metodos de reconocimiento de texto en escena.
- Prototipado rapido de aplicaciones de lectura de texto: al tener licencia MIT y pesos safetensors, se puede integrar en demos y pruebas de concepto sin friccion legal.
- Analisis de imagenes de redes sociales o catalogos: extraer texto de imagenes subidas por usuarios para moderacion o indexacion, aceptando las limitaciones en escenas complejas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, marcados como `verified: false`):

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 71.33 | 85.61 |
| SVT | 54.40 | 74.54 |
| IC03 | 56.94 | 74.87 |
| IC13 | 62.19 | 79.13 |
| IC15 | 30.67 | 53.59 |
| SVTP | 29.77 | 52.82 |
| CUTE80 | 50.35 | 72.34 |
| SVHN | 31.15 | 31.19 |
| COCO-Text-V2 (valid) | 17.71 | 37.62 |
| TextZoom | 43.40 | 63.65 |
| Union14M-L curve | 29.35 | 64.64 |
| Union14M-L multi-oriented | 11.61 | 33.63 |
| Union14M-L artistic | 23.89 | 58.85 |

Los resultados son notablemente mejores en conjuntos con texto limpio y horizontal (IIIT5K, IC13) y caen drasticamente en escenas no controladas, multi-orientadas o artisticas (IC15, SVTP, Union14M-L multi-oriented). No se han publicado comparaciones directas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Para un modelo de la familia Florence-2-large (aproximadamente 0.77B parametros), la inferencia en fp16 requiere del orden de 2-3 GB de VRAM, pero este dato no esta confirmado para este ajuste concreto.
- GPU recomendadas: no documentadas. Por tamano, cabria en GPUs consumer modernas (RTX 3060 12 GB, RTX 4070, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en consumer GPU: probablemente si, segun el tamano de la familia base, aunque no hay confirmacion oficial.
- Opciones de despliegue: no documentadas. Al ser safetensors y usar la libreria `tysirai`, el despliegue habitual seria via `transformers` con `trust_remote_code=True` o mediante el runtime propietario de tysirai. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia cualitativa del nicho:

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/Florence-2-large-STR | VLM ajustado para STR | no disponible (base ~0.77B) | no disponible | MIT | Hugging Face |
| Florence-2-large (Microsoft) | VLM multitarea | ~0.77B | no disponible | MIT | Hugging Face |
| Reconocedores STR clasicos (PARSeq, SVTR) | Especializados | decenas de millones | no aplica | variable | Repos abiertos |

La comparacion cuantitativa de rendimiento entre estos modelos no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Rendimiento bajo en escenas no controladas: word accuracy de 30.67% en IC15, 29.77% en SVTP y 11.61% en Union14M-L multi-oriented, lo que lo hace poco fiable para texto curvado, rotado o en escenas complejas.
- Sesgos conocidos: no documentados, pero al entrenarse sobre conjuntos STR clasicos en ingles, probablemente tenga sesgo hacia texto latino y fallos en alfabetos no latinos.
- Riesgo de alucinacion: como VLM generativo, puede producir texto plausible que no aparece en la imagen; no hay mecanismo de confianza documentado.
- Limitaciones de contexto e idioma: no se declara lista de idiomas ni longitud de contexto; el soporte multilingue no esta garantizado.
- Restricciones de licencia: pesos bajo MIT y codigo bajo Apache-2.0, permisivos para uso comercial; sin embargo, los datos de entrenamiento son "undisclosed", lo que impide verificar su procedencia y puede implicar riesgos legales en algunos contextos.
- Caveat de produccion: el repositorio declara 0.0 GB de tamano, lo que sugiere que los pesos podrian no estar alojados o que la informacion esta incompleta; verificar la integridad de los archivos antes de desplegar.
- Resultados no verificados: todos los benchmarks estan marcados como `verified: false` y provienen de un leaderboard propio del autor, por lo que deben tomarse con cautela.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/Florence-2-large-STR
- Paper original de Florence-2: https://arxiv.org/abs/2311.06242
- Leaderboard de resultados STR: https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6
- Dataset IIIT5K-STR: https://huggingface.co/datasets/tysirai/IIIT5K-STR
- Dataset SVT-STR: https://huggingface.co/datasets/tysirai/SVT-STR
- Dataset IC03-STR: https://huggingface.co/datasets/tysirai/IC03-STR
- Dataset IC13-STR: https://huggingface.co/datasets/tysirai/IC13-STR
- Dataset IC15-STR: https://huggingface.co/datasets/tysirai/IC15-STR
- Dataset SVTP-STR: https://huggingface.co/datasets/tysirai/SVTP-STR
- Dataset CUTE80-STR: https://huggingface.co/datasets/tysirai/CUTE80-STR
- Dataset SVHN-STR: https://huggingface.co/datasets/tysirai/SVHN-STR
- Dataset COCO-Text-V2-STR: https://huggingface.co/datasets/tysirai/COCO-Text-V2-STR
- Dataset TextZoom-STR: https://huggingface.co/datasets/tysirai/TextZoom-STR
- Dataset Union14M-L-STR: https://huggingface.co/datasets/tysirai/Union14M-L-STR

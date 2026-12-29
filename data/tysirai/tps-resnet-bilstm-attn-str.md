# tysirai/TPS-ResNet-BiLSTM-Attn-STR

## Resumen

TPS-ResNet-BiLSTM-Attn-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por el usuario tysirai en Hugging Face. Dado que su tipo de tarea en el Hub es image-to-text, recibe una imagen de texto y devuelve la transcripcion, funcionando como un modelo especializado de OCR para texto en escena. Su nombre describe la arquitectura implementada: TPS (Thin Plate Spline) para la rectificacion de imagenes, ResNet como extractor de caracteristicas, BiLSTM para modelar la secuencia y atencion (Attn) para decodificar la salida. Tiene 49.655.999 parametros y un repositorio de 0.2 GB en safetensors.

El modelo se publica bajo licencia Apache-2.0, tanto para codigo como para pesos, siendo adecuado para uso comercial sin restricciones mayores. Ha sido entrenado con los datasets sinteticos MJSynth y SynthText, y se evalua en una amplia bateria de benchmarks de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y subconjuntos de Union14M-L). Con 604 descargas su adopcion aun es limitada, pero su relevancia radica en ofrecer un modelo de STR completo, ligero y reutilizable con metricas de rendimiento publicadas y verificables en la leaderboard de tysirai.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TPS + ResNet + BiLSTM + atencion (encoder-decodificador secuencial) |
| Parametros totales | 49.655.999 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelo de vision) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (codigo y pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clasica de reconocimiento de texto en escena TPS-ResNet-BiLSTM-Attn. Un modulo TPS calcula una transformacion de rectificacion sobre la imagen de entrada para corregir perspectivas y deformaciones; a continuacion, una red ResNet extrae un mapa de caracteristicas, una BiLSTM modela las dependencias secuenciales a lo largo del eje horizontal y un decodificador basado en atencion genera la secuencia de caracteres resultado uno a uno. Es un modelo discriminativo de vision, no un transformer autoregresivo de lenguaje, por lo que no dispone de ventana de contexto de texto.

El entrenamiento utiliza los datasets sinteticos MJSynth y SynthText, lo que se corresponde con la practica habitual en STR. No consta informacion publicada sobre numero de tokens, composicion exhaustiva del dataset, uso de RLHF/DPO ni otras innovaciones de entrenamiento. La model card tampoco documenta tecnicas especificas de regularizacion o estrategias de aumento de datos mas alla de los datasets citados.

## Capacidades

- Reconocimiento de texto en imagenes (scene text recognition) con salida directa de cadena de caracteres.
- Manejo de texto en escenas naturales con variaciones de perspectiva y deformacion mediante la capa TPS de rectificacion.
- Decodificacion secuencial con atencion, adecuada para palabras de longitud variable.
- Modelo entrenado con datos sinteticos, lo que permite aplicar la transcripcion sin necesidad de un corpus de texto previo.
- No dispone de soporte de tool calling, function calling, agentes ni razonamiento multi-step: es un modelo de vision-tarea unica.
- No incluye vision general, audio, thinking mode ni capacidades conversacionales.
- Soporte multilingue no documentado; los benchmarks publicados corresponden a alfabeto latin y digitos.

## Casos de uso

- Digitalizacion de carteles y senales: se puede procesar una imagen de un letrero y devolver el texto transcrito, aprovechando la rectificacion TPS para corregir inclinaciones y perspectivas en fotos tomadas en la calle.
- Lectura de matriculas o codigos alfanumericos en imagenes: la decodificacion secuencial por atencion funciona bien con cadenas cortas y mixtas, como las que aparecen en paneles y etiquetas.
- Extraccion de texto en documentos fotografiados: el modelo puede usarse como primer paso en pipelines de digitalizacion, alimentando etapas posteriores de NER o indexado.
- Automatizacion de inventario y logistica: lectura de etiquetas y codigos en imagenes de producto con el modelo ejecutandose localmente sobre GPU de consumo.
- Accesibilidad: transcripcion automatica de texto visible en fotografias para lectores de pantalla o aplicaciones de asistencia.
- Procesamiento en batch de imagenes historicas o archivadas: dado su tamano moderado (0.2 GB), se puede desplegar facilmente para procesar lotes grandes sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (fuente: TysirAI str board 2026.6):

| Dataset | Word accuracy | 1 - NED |
|---|---|---|
| IIIT5K (test) | 87.63 | 96.10 |
| SVT (test) | 86.55 | 95.37 |
| IC03 (test) | 91.98 | 95.83 |
| IC13 (test) | 88.68 | 94.56 |
| IC15 (test) | 71.88 | 87.17 |
| SVTP (test) | 79.07 | 91.11 |
| CUTE80 (test) | 72.92 | 87.63 |
| SVHN (test) | 61.20 | 63.90 |
| COCO-Text-V2 (valid) | 58.36 | 74.11 |
| TextZoom (test) | 82.70 | 91.61 |
| Union14M-L curve | 10.96 | 42.12 |
| Union14M-L multi-oriented | 1.17 | 10.09 |
| Union14M-L artistic | 33.33 | no disponible en la informacion |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 49.655.999 parametros y pesos safetensors en un repositorio de 0.2 GB, la inferencia en precision completa se situa en el rango de 1-2 GB de VRAM incluyendo activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; una RTX 3060 o superior es mas que suficiente. Para procesamiento en batch de alto volumen, una A100 o H100 desaprovecharian el modelo, pero permiten paralelizar muchos lotes simultaneamente.
- Cabe en GPUs de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: el Hub lista library_name "tysirai", por lo que no se especifica soporte estandar en vLLM, llama.cpp, Ollama o TGI. Para despliegue habria que implementar el modelado de la arquitectura (TPS/ResNet/BiLSTM/atencion) o usar las herramientas del propio autor.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Enfoque |
|---|---|---|---|---|
| tysirai/TPS-ResNet-BiLSTM-Attn-STR | 49.655.999 | STR (image-to-text) | Apache-2.0 | Reconocimiento de texto en escena |
| TrOCR (propuestas de la literatura) | no disponible | Transformer encoder-decoder | no disponible en la informacion | Reconocimiento de texto |
| PARSeq | no disponible | Transformer secuencial | no disponible en la informacion | STR |
| CRNN | no disponible | CNN + RNN + CTC | no disponible en la informacion | STR |

No se dispone en la informacion proporcionada de una comparativa directa con benchmarks de los modelos alternativos citados.

## Limitaciones y advertencias

- Los resultados en subconjuntos difficiles de Union14M-L son muy bajos (multi-oriented: 1.17 de word accuracy), lo que indica que el modelo no esta preparado para texto arbitrariamente rotado o estilizado.
- Los resultados en SVHN (61.20) y COCO-Text-V2 (58.36) son notablemente inferiores a los de benchmarks de texto limpio, lo que sugiere menor robustez ante escenas complejas y digitos.
- Entrenado solo con datos sinteticos (MJSynth, SynthText): puede degradar en dominios reales muy distintos, como documentos o manuscritos.
- Idiomas soportados no documentados; probablemente orientado a alfabeto latin y digitos, por lo que no se recomienda para CJK o alfabetos no latinos.
- La model card marca las metricas como no verificadas y provienen de una leaderboard del propio autor, lo que introduce un sesgo de fuente.
- Licencia Apache-2.0 permite uso comercial, pero la licencia de los datos de entrenamiento figura como "unknown" en la model card, lo que es un riesgo a evaluar en produccion.
- No hay documentacion sobre calibracion de confianza ni umbrales de rechazo; en produccion conviene anadir validacion posterior.

## Enlaces

- [Hugging Face del modelo](https://huggingface.co/tysirai/TPS-ResNet-BiLSTM-Attn-STR)
- [Paper arXiv 1904.01906](https://arxiv.org/abs/1904.01906)
- [Leaderboard de resultados STR (tysirai)](https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.6)
- [Dataset MJSynth](https://huggingface.co/datasets?search=MJSynth)
- [Dataset SynthText](https://huggingface.co/datasets?search=SynthText)

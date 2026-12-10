# tysirai/PBBN-BiLSTM-MJST-STR

## Resumen

PBBN-BiLSTM-MJST-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado por TysirAI bajo el identificador `tysirai/PBBN-BiLSTM-MJST-STR`. Se trata de un modelo alojado (hosted) que se carga a través de la librería propia `tysirai` y que recibe imágenes como entrada para devolver etiquetas de texto. El modelo combina un backbone convolucional espacio-temporal con bloques de cuello de botella piramidales (Pyramid Bottleneck Blocks, PBBN), tomado del trabajo de Bekhouche et al. sobre detección de parpadeo ocular, con una capa BiLSTM para la secuencia de caracteres.

Con solo 5.023.589 parámetros, es un modelo muy compacto orientado a inferencia ligera. Se entrenó desde cero durante 300.000 pasos con batch de 192 sobre una única GPU NVIDIA L4, usando los datasets sintéticos MJSynth-STR y SynthText-STR. Su relevancia radica en ser un ejemplo de modelo de reconocimiento de texto de bajo coste computacional, con licencia Apache-2.0 en pesos y código, aunque con la advertencia de que los datos de entrenamiento de SynthText son solo para investigación.

La arquitectura concreta (PBBN + BiLSTM) y el pipeline image-to-text lo sitúan en la categoría de reconocedores de texto ligeros, adecuados para integrarse en pipelines de OCR donde el coste por imagen sea un factor crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone CNN espacio-temporal con Pyramid Bottleneck Blocks (PBBN) + BiLSTM |
| Parametros totales | 5.023.589 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (entrenado con datasets sintéticos de palabras en inglés, presumiblemente) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento con restricciones |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea un backbone convolucional espacio-temporal con Pyramid Bottleneck Blocks, una arquitectura originalmente propuesta por Bekhouche et al. para la detección de parpadeo ocular (Neural Networks, vol. 152, 2022). Sobre esta base se añade una capa BiLSTM que modela la secuencia de caracteres para producir las etiquetas de texto. La combinación PBBN + BiLSTM para reconocimiento de texto es una aplicación nueva según la model card.

El entrenamiento se realizó desde cero con la receta `pbbn-bilstm-mjst-v1.yaml` del repositorio de TysirAI, durante 300.000 pasos con batch de 192 sobre una NVIDIA L4, usando MJSynth-STR y SynthText-STR como datos de entrenamiento. No se documenta el número total de tokens ni la composición exacta del dataset más allá de las fuentes sintéticas. No se menciona RLHF, DPO ni ninguna técnica de alineación.

## Capacidades

- Reconocimiento de texto en escena (STR) a partir de imágenes: recibe una imagen y devuelve las etiquetas de texto correspondientes.
- Salida de texto por lotes: el slot de salida `text:labels` es de tipo `Text(B)`, lo que permite procesar lotes de imágenes.
- Integración con la librería `tysirai` mediante `tysirai.load("hf://tysirai/PBBN-BiLSTM-MJST-STR@v1")`.
- Capacidad de verificación de fidelidad: incluye un conjunto de fidelidad con 16 palabras renderizadas (8 limpias, 8 dificultadas) para comprobar que futuras versiones cargan y ejecutan los pesos sin cambios.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión general, audio ni modo thinking.

## Casos de uso

- Reconocimiento de texto en imágenes de documentos escaneados: el modelo puede extraer las etiquetas de texto de recortes de imagen, adecuado por su tamaño reducido (5M de parámetros) para procesar grandes volúmenes con bajo coste.
- Digitalización de matrículas o señalización: al ser un reconocedor STR ligero, puede integrarse en pipelines de lectura de texto en escenas controladas donde la latencia importa.
- Preprocesado en pipelines de OCR más amplios: se puede usar como primera etapa para localizar y transcribir texto antes de un modelo lingüístico de corrección.
- Procesamiento por lotes en CPU o GPU de gama baja: sus 5M de parámetros permiten desplegarlo en hardware modesto, útil para tareas de etiquetado masivo de imágenes.
- Investigación en reconocimiento de texto sintético: sirve como baseline reproducible (receta y commit documentados) para comparar arquitecturas PBBN frente a CNN-RNN clásicas.
- Verificación de integridad de modelos: el conjunto de fidelidad permite a equipos de MLOps comprobar que las actualizaciones de la librería `tysirai` no alteran las salidas del modelo.
- Prototipado rápido de aplicaciones image-to-text: la API de carga de una línea facilita pruebas de concepto en entornos de investigación.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| str/benchmark@v1 (clásico, media) | 75.0 |
| str/benchmark@v1 (difícil, media) | 60.9 |
| Union14M-Benchmark (media) | 23.5 |

Los resultados corresponden al conjunto de evaluación `str/benchmark@v1` documentado por el autor. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de decenas o pocos cientos de MB, dado que el modelo tiene 5M de parámetros (los pesos en fp32 ocuparían aproximadamente 20 MB).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el entrenamiento se realizó en una NVIDIA L4, lo que indica que la inferencia cabe holgadamente en GPUs de gama baja.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: la vía documentada es la librería `tysirai` (carga vía `hf://`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks comparativos con otros modelos en la información proporcionada. Como referencia categórica, los reconocedores STR ligeros tipo CRNN o CNN-BiLSTM suelen tener entre 5 y 10 millones de parámetros, pero no se aportan cifras de rendimiento de alternativas para una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PBBN-BiLSTM-MJST-STR | 5.023.589 | No aplica | Apache-2.0 (pesos) | Hugging Face |
| Alternativas STR comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los datos de entrenamiento incluyen SynthText, cuya licencia (VGG Terms of Access, grupo 2) es solo para investigación y prohíbe el uso comercial. Aunque los pesos se publican como Apache-2.0, el uso comercial debe revisarse contra los términos de los datos.
- La licencia de MJSynth figura como "unknown" en la model card, lo que añade incertidumbre sobre el uso comercial.
- El rendimiento en el benchmark difícil (60.9) y en Union14M (23.5) es notablemente inferior al clásico (75.0), lo que indica degradación en condiciones de texto complejo.
- No se documentan los idiomas soportados; al entrenarse con datasets sintéticos mayoritariamente en inglés, es probable que el rendimiento en otros alfabetos sea limitado.
- Riesgo de alucinación en la transcripción: como todo modelo generativo de secuencias, puede producir etiquetas incorrectas en imágenes con ruido, fuentes atípicas u oclusiones.
- No se documentan sesgos específicos, pero al entrenarse con datos sintéticos puede no generalizar bien a dominios reales.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no hay validación comunitaria independiente.
- La API depende de la librería propietaria `tysirai`, lo que limita la portabilidad a otros frameworks.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/PBBN-BiLSTM-MJST-STR
- Paper del backbone: Bekhouche et al., "Spatiotemporal CNN with Pyramid Bottleneck Blocks: Application to eye blinking detection", Neural Networks 152, 2022, doi:10.1016/j.neunet.2022.04.010
- Código original: https://github.com/tysirai/tysirai
- Dataset MJSynth-STR: https://huggingface.co/datasets/tysirai/MJSynth-STR
- Dataset SynthText-STR: https://huggingface.co/datasets/tysirai/SynthText-STR

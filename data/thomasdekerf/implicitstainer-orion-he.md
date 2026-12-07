# thomasdekerf/implicitstainer-orion-he

## Resumen

ImplicitStainer ORION H&E es un modelo de visión por computador para tinción virtual (*virtual staining*): transforma imágenes de fluorescencia multiplex de tejido de cáncer colorrectal (CRC) en imágenes equivalentes de hematoxilina-eosina (H&E). Lo publica Thomas De Kerf como adaptación de benchmark del método ImplicitStainer descrito en el artículo arXiv:2505.09831, no como checkpoint oficial de los autores del paper.

Se trata de una CNN de regresión de coordenadas con codificador de 16 bloques y anchura 64, acompañada de dos MLP aprendidas (coordenadas y color). Con 1.674.251 parámetros totales, es un modelo muy pequeño pensado para inferencia en FP32 sin cuantización, en CPU o GPU compatible con PyTorch. El repositorio no incluye pesos preentrenados de un modelo fundacional: la inferencia es autocontenida.

Su relevancia es acotada y de investigación: sirve como referencia reproducible para comparar variantes de tinción virtual sobre el conjunto ORION, con métricas publicadas en validación y test. No está validado para uso clínico ni para configuraciones de adquisición no vistas, y su licencia BSD-3-Clause permite uso comercial con atribución, aunque la validez científica del checkpoint queda limitada a su protocolo de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de regresión de coordenadas con codificador de 16 bloques y anchura 64, más dos MLP aprendidas (coordenadas y color) |
| Parametros totales | 1.674.251 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen a imagen) |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en FP32 sin cuantización |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors y PyTorch (librería pytorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN de regresión de coordenadas: un codificador convolucional de 16 bloques con anchura 64 extrae características de las 17 canales de fluorescencia multiplex y dos perceptrones multicapa aprendidos predicen coordenadas y color para reconstruir la imagen H&E. El autor indica explícitamente que esta variante no es la Swin/híbrida del artículo ni una reproducción exacta de la receta de entrenamiento original. No se requiere ningún modelo fundacional preentrenado para la inferencia.

El entrenamiento se realizó sobre el conjunto ORION (liberación emparejada ORION/HEMIT, con términos declarados MIT) y el checkpoint seleccionado corresponde al paso 62.000, con un paso terminal observado de 78.000; la selección se hizo únicamente por LPIPS de validación completa. El autor califica la evaluación como *legacy full evaluation* y advierte que la adecuación al horizonte nativo no está establecida de forma independiente para esa ejecución. Los detalles de entrenamiento y las huellas de las fuentes están en `training_summary.json`.

## Capacidades

- Traducción de imágenes de fluorescencia multiplex de 17 canales a imágenes H&E equivalentes (image-to-image).
- Procesamiento de entrada numérica de fluorescencia, no RGB, preservando los 17 canales y su orden exacto según `config.json`.
- Salida en formato HWC float32 recortada a [0,1] para visualización de benchmark, además de la predicción sin modificar (`prediction.raw.npy`) y un registro JSON de geometría y canales.
- Inferencia en CPU y en GPUs compatibles con PyTorch.
- Uso por línea de comandos (`predict.py`) y por API de tensores (`load_model`, `prepare_file`, `predict_tensor`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No incluye modo de razonamiento ni etiquetas think.

## Casos de uso

- Benchmark de tinción virtual: comparar variantes de ImplicitStainer y otros métodos sobre el mismo conjunto ORION con métricas LPIPS, SSIM y PSNR bajo un protocolo fijo.
- Investigación en patología computacional: generar imágenes H&E sintéticas a partir de fluorescencia multiplex para estudiar la correspondencia entre marcadores y morfología tisular.
- Validación de pipelines de exportación: el release incluye comprobaciones de ida y vuelta FP32 de 96 tensores y pruebas bit a bit entre predicción nativa y exportada, útiles para verificar la fidelidad de un despliegue propio.
- Docencia y prototipado: su tamaño reducido (1,67 M de parámetros) permite ejecutarlo en CPU y experimentar con la API de tensores sin infraestructura GPU.
- Preprocesado de datasets de investigación: transformar lotes de imágenes de fluorescencia registradas en representaciones H&E para análisis morfológico posterior, siempre dentro de un entorno de laboratorio.
- Reproducibilidad de publicaciones: servir como referencia concreta y con pesos publicados para replicar o contrastar resultados del método ImplicitStainer en el conjunto ORION.

## Benchmarks y rendimiento

| Split | Campos | LPIPS ↓ | SSIM ↑ | PSNR dB ↑ |
|---|---:|---:|---:|---:|
| VAL | 12.402 | 0.2471 | 0.5820 | 23.12 |
| TEST | 10.952 | 0.2348 | 0.5755 | 22.87 |

El autor advierte que estas métricas solo son comparables dentro del mismo conjunto de datos, marcador y protocolo de evaluación. Las métricas agregadas completas y los recuentos de muestras están en `evaluation.json`.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 1,67 M de parámetros en FP32, los pesos ocupan aproximadamente 6,7 MB, por lo que el modelo cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; cualquier GPU compatible con PyTorch es suficiente. No se requiere A100 ni H100.
- Cabe en GPU consumer: sí, en cualquier modelo con soporte PyTorch, incluida una RTX 4090 y GPUs de gama baja.
- Opciones de despliegue: inferencia directa con PyTorch mediante `predict.py` o la API de `inference.py`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ImplicitStainer ORION H&E (este modelo) | 1.674.251 | no aplica | Fluorescencia 17 canales a H&E | BSD-3-Clause | Pesos públicos en Hugging Face |
| ImplicitStainer (variante Swin/híbrida del paper) | no disponible | no aplica | Tinción virtual | no disponible en esta ficha | Código en GitHub del autor original; checkpoint no incluido aquí |
| Otras variantes de ImplicitStainer del mismo release | no disponible | no aplica | Tinción virtual | BSD-3-Clause | no disponible |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que no es posible comparar rendimiento numérico entre ellos.

## Limitaciones y advertencias

- Modelo de investigación no validado para diagnóstico, decisiones clínicas ni configuraciones de adquisición no vistas.
- No es una reproducción exacta de la receta de entrenamiento del paper ni la variante Swin/híbrida; los resultados no son directamente extrapolables al método original.
- La evaluación se etiqueta como *legacy full evaluation* y la adecuación al horizonte nativo no está establecida de forma independiente.
- Las comprobaciones de fidelidad de exportación no implican validez clínica.
- Requiere exactamente 17 canales de fluorescencia en el orden definido en `config.json`; no aplica normalización percentil por imagen ni entrada RGB.
- El checkpoint seleccionado (paso 62.000) precede al paso terminal (78.000), de modo que no representa el estado final del entrenamiento.
- Un especialista perceptual puede obtener puntuaciones distintas en métricas estructurales y de píxel; conviene inspeccionar predicciones representativas antes de usar el modelo en una aplicación concreta.
- El repositorio no incluye imágenes del conjunto de datos ni manifiestos de casos o portaobjetos.
- La descarga pública no ofrece inferencia alojada gratuita.
- Sesgos conocidos y riesgo de alucinación visual: no disponibles en la información proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomasdekerf/implicitstainer-orion-he
- Artículo ImplicitStainer: https://arxiv.org/abs/2505.09831
- Código fuente del autor original: https://github.com/tushaarkataria/ImplicitStainer
- Conjunto de datos ORION: https://zenodo.org/records/15340874

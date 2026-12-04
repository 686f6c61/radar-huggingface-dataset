# thomasdekerf/implicitstainer-hemit

## Resumen

ImplicitStainer HEMIT es una adaptación de pesos de un modelo de virtual staining (tinción virtual) desarrollada por thomasdekerf para el benchmark abierto Virtual Staining Benchmark. El modelo transforma imágenes de tejido histopatológico teñidas con hematoxilina-eosina (H&E) en tres canales de intensidad de fluorescencia correspondientes a los marcadores DAPI, CD3 y panCK. Se trata de la variante CNN de la arquitectura ImplicitStainer, publicada originalmente en el paper arXiv:2505.09831, y no de la variante Swin/híbrida.

El modelo resuelve un problema concreto de patología computacional: evitar la tinción física de muestras para obtener imágenes de fluorescencia multiplexada, generando numéricamente los canales a partir de una única imagen H&E. Con 1.666.187 parámetros, es un modelo muy compacto que no requiere una red foundation preentrenada para inferencia, lo que reduce la barrera de despliegue.

Es relevante ahora porque forma parte de un benchmark reproducible con evidencia de entrenamiento publicada, y porque su licencia BSD-3-Clause permite uso comercial del código. No obstante, el propio autor advierte que es una adaptación de benchmark declarada, no un checkpoint del autor original ni una reproducción de los resultados del paper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo EDSR con 16 bloques residuales y MLP de coordenadas aprendidas (variante CNN de ImplicitStainer) |
| Parametros totales | 1.666.187 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen) |
| Tipos de cuantizacion | no disponible; pesos publicados en FP32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | safetensors (PyTorch) |

## Arquitectura y entrenamiento

La arquitectura es una CNN de tipo EDSR con anchura 64 y 16 bloques residuales, complementada con MLP de coordenadas aprendidas que aportan información posicional continua, siguiendo el enfoque de funciones implícitas neuronales del paper original. La entrada es una imagen RGB H&E de la que se toma un recorte central fijo de 256×256 píxeles, normalizado dividiendo por 255, sin redimensionado ni ajuste de normalización de tinción. La salida son tres canales de intensidad de fluorescencia en orden canónico DAPI/CD3/panCK.

El entrenamiento se realizó con semilla 42 sobre el dataset HEMIT: 3.717 campos de entrenamiento, 630 de validación y 945 de test, con recortes aleatorios nativos de 256 píxeles en entrenamiento y recortes centrales fijos en evaluación. Se alcanzaron 96.000 actualizaciones del optimizador, protegiendo el horizonte de referencia de 80.000 actualizaciones del benchmark y observando 8 comprobaciones completas de validación sin mejora. El checkpoint seleccionado corresponde a la actualización 38.000, elegido por LPIPS mínimo en validación completa; el conjunto de test no participó en la selección de pesos. Los splits son disjuntos por identidad de campo de autor, aunque el autor reconoce que no dispone de mapeos paciente/lámina completa, por lo que la disjunción a nivel de paciente no está certificada.

## Capacidades

- Traducción imagen a imagen de H&E a fluorescencia multiplexada en tres canales (DAPI, CD3, panCK).
- Inferencia autocontenida sin red foundation preentrenada.
- Salida numérica en float32 en orden HWC, con versión recortada a [0, 1] y versión raw sin recortar.
- Generación opcional de previsualización en tres paneles de intensidad en escala de grises.
- Ejecución en CPU por defecto y en GPU con el flag `--device cuda`.
- Registro de metadatos de canales y coordenadas de recorte en JSON.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Investigación en patología computacional: generación de canales de fluorescencia virtual a partir de imágenes H&E para estudiar correlaciones entre morfología y marcadores sin tinción física.
- Aumento de datasets histológicos: producir stacks de fluorescencia sintéticos para entrenar otros modelos cuando no se dispone de muestras teñidas multiplexadas.
- Validación de pipelines de virtual staining: servir como referencia CNN compacta dentro del Virtual Staining Benchmark para comparar arquitecturas más complejas.
- Prototipado en laboratorio con hardware limitado: sus 1,6 millones de parámetros permiten ejecución en CPU o en GPU de consumo, facilitando pruebas rápidas antes de invertir en modelos mayores.
- Docencia y divulgación: ejemplo reproducible de traducción imagen a imagen con funciones implícitas y evidencia de entrenamiento publicada.
- Análisis exploratorio de marcadores CD3 y panCK: obtener intensidades numéricas aproximadas para priorizar regiones de interés antes de una tinción real.
- Integración en flujos de control de calidad: comparar predicciones frente a imágenes reales para detectar deriva en la preparación de muestras.

## Benchmarks y rendimiento

Resultados sobre el split de test completo (945 campos), según la evaluación del checkpoint seleccionado:

| Metrica | Valor |
|---|---:|
| PSNR mIF numérico | 27,523707 |
| SSIM caja 11×11 mIF numérico | 0,699224 |
| LPIPS sobre stack de intensidad normalizado | 0,209927 |
| MAE mIF numérico | 0,024497 |

No se han publicado comparaciones con otros modelos en la información disponible. El autor advierte que LPIPS es una distancia operativa de características de imagen, no una métrica biológica o clínica validada.

## Requisitos de hardware

- VRAM estimada: muy inferior a 1 GB en FP32 para 1,67 millones de parámetros; cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: cualquier GPU con soporte CUDA, incluidas GTX 1060, RTX 3060, RTX 4090, A100 o H100; el modelo no aprovecha las GPU de gama alta por su tamaño.
- CPU: viable para inferencia puntual, ya que el modelo es pequeño y procesa recortes de 256×256.
- Opciones de despliegue: script `predict.py` incluido, carga mediante `inference.load_model`, o integración directa en PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otras arquitecturas de virtual staining ni con la variante Swin/híbrida del mismo paper.

## Limitaciones y advertencias

- Es una adaptación de benchmark declarada, no un checkpoint del autor original ni una reproducción de los resultados del paper.
- No tiene uso diagnóstico ni de gradación clínica establecido; está destinada exclusivamente a investigación en traducción de imágenes.
- La entrada debe ser uint8 RGB de al menos 256×256 píxeles nativos; el modelo toma un recorte central fijo y no redimensiona, por lo que predicciones fuera del dataset liberado requieren validación separada.
- Las intensidades usan el códec uint8/255 sin calibración física de fluorescencia.
- La disjunción a nivel de paciente no está certificada por falta de mapeos completos.
- Riesgo de alucinación visual: puede generar patrones de intensidad plausibles pero biológicamente incorrectos en tejidos o condiciones no representadas en HEMIT.
- Sesgos potenciales derivados de la composición del dataset HEMIT, no cuantificados en la información disponible.
- La licencia BSD-3-Clause cubre el código; los términos del dataset HEMIT (CC BY 4.0) y las atribuciones de terceros se recogen en `THIRD_PARTY_NOTICES.md` y deben respetarse.
- El repositorio no incluye imágenes de tejido originales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thomasdekerf/implicitstainer-hemit
- Benchmark de virtual staining: https://thomasdekerf.github.io/virtual-staining-benchmark/
- Paper original (arXiv:2505.09831): https://arxiv.org/abs/2505.09831
- Dataset HEMIT (Mendeley Data, DOI 10.17632/3gx53zm49d.1): https://data.mendeley.com/datasets/3gx53zm49d/1

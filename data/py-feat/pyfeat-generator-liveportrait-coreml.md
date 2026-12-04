# py-feat/pyfeat-generator-liveportrait-coreml

## Resumen

`pyfeat-generator-liveportrait-coreml` es un repositorio de conversión de formato de las redes 2D de LivePortrait (Guo et al., 2024) a Core ML (`mlprogram`) para su ejecución en Apple Silicon. Lo publica el proyecto py-feat y no introduce pesos nuevos: los parámetros son idénticos a los de `KlingTeam/LivePortrait` (revisión `82a4fa67`, subdirectorio `liveportrait/base_models`), bajo licencia MIT. El objetivo es permitir la animación de retratos en el renderizador de LivePortrait dentro de `pyfeat-generator` y en la pestaña Generate de `pyfeat-live`.

No se trata, por tanto, de un modelo generativo de texto ni de un LLM, sino de un conjunto de redes neuronales convolucionales para animación facial (face reenactment): un extractor de apariencia, un extractor de movimiento y un decodificador SPADE que reconstruye el fotograma animado. El repositorio pesa 0,3 GB y está pensado para inferencia local en Macs con chip Apple Silicon mediante el framework Core ML.

La relevancia actual radica en la portabilidad: convertir estas redes a Core ML permite ejecutar animación de retratos en hardware de consumo Apple sin depender de CUDA ni de PyTorch en el camino crítico, manteniendo precisiones mixtas (fp16 en la mayoría de redes, fp32 en el extractor de movimiento) para preservar la estabilidad del renderizado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales 2D de LivePortrait (extractor de apariencia, extractor de movimiento y decodificador SPADE), convertidas a Core ML `mlprogram` |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 (appearance, spade_head, spade_tail_u8, spade) y fp32 (motion); sin cuantización entera más allá de la salida u8 del tail |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MIT |
| Formato de pesos | Core ML `mlprogram` (coremltools 9.0, deployment target macOS 15) |

## Arquitectura y entrenamiento

El repositorio contiene cinco artefactos Core ML que reproducen las redes 2D de LivePortrait. El extractor de apariencia (`appearance_fp16`) recibe una imagen de 1×3×256×256 en rango 0–1 y produce un vector de características de 1×32×16×64×64. El extractor de movimiento (`motion_fp32`) recibe la misma imagen y devuelve un vector de 1×328 dimensiones que codifica pitch, yaw y roll (66 cada uno), traslación (3), expresión (63), escala (1) y keypoints (63). El decodificador SPADE se ofrece en tres variantes: `spade_head_fp16` (de características 1×256×64×64 a tronco 1×512×64×64), `spade_tail_u8_fp16` (que junto con la característica produce una imagen 512×512×3 en 0–255) y `spade_fp16` (que combina ambas etapas y devuelve 1×3×512×512 en 0–1).

La división head/tail permite ejecutar las dos mitades en procesos separados. El módulo de warping no está incluido en el repositorio y se ejecuta en PyTorch sobre MPS. No se ha reentrenado nada: la conversión es puramente de formato y los pesos proceden del modelo original de LivePortrait. Una decisión técnica destacable es mantener el extractor de movimiento en fp32, ya que en fp16 las salidas de pose y expresión no son suficientemente precisas para un renderizado estable. La conversión se realizó con coremltools 9.0 y es reproducible mediante `tools/export_liveportrait_coreml.py` en el repositorio de pyfeat-generator.

## Capacidades

- Extracción de apariencia facial a partir de una imagen de entrada de 256×256.
- Estimación de movimiento facial: pose (pitch, yaw, roll), traslación, expresión, escala y keypoints.
- Decodificación SPADE para reconstruir el fotograma animado a 512×512.
- Animación de retratos (portrait animation) y face reenactment en el pipeline de LivePortrait.
- Ejecución en Apple Silicon mediante Core ML, con precisión mixta fp16/fp32.
- Separación head/tail del decodificador para despliegue en procesos independientes.
- No incluye el módulo de warping (se ejecuta en PyTorch/MPS) ni los modelos de recorte basados en InsightFace.
- No soporta tool calling, agentes, texto, visión general ni audio: es un componente específico de animación facial.

## Casos de uso

- Animación de retratos en aplicaciones de escritorio para macOS: integrar estas redes Core ML en `pyfeat-generator` permite generar vídeo animado a partir de una foto fija en Macs con Apple Silicon sin GPU dedicada.
- Investigación en percepción facial y análisis de expresiones: el vector de movimiento de 328 dimensiones (pose, expresión, keypoints) puede reutilizarse como señal estructurada para estudiar dinámica facial.
- Herramientas de creación de contenido para avatares: la decodificación SPADE a 512×512 permite producir fotogramas animados de calidad suficiente para prototipos de avatares en redes sociales o demos interactivas.
- Pipelines de captura de movimiento facial en tiempo real: al ejecutarse en Core ML sobre Apple Silicon, el extractor de movimiento fp32 puede alimentar aplicaciones interactivas de seguimiento facial con latencia baja en hardware de consumo.
- Desarrollo de efectos de reemplazo facial en postproducción: la separación head/tail permite distribuir la carga entre procesos y encadenar la animación con el módulo de warping en PyTorch/MPS.
- Evaluación y benchmarking de portabilidad de modelos de visión a Core ML: sirve como referencia reproducible (script de exportación incluido) para medir el impacto de fp16 frente a fp32 en redes de animación facial.
- Docencia y prototipado en el ecosistema Apple: al ser MIT y de tamaño reducido (0,3 GB), es adecuado para experimentar con Core ML en entornos académicos sin infraestructura CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo está orientado a memoria unificada de Apple Silicon. El repositorio ocupa 0,3 GB en disco y la huella en memoria es reducida al tratarse de redes convolucionales de 256×256 y 512×512.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con macOS 15 o superior como deployment target de Core ML.
- GPU NVIDIA/AMD: no soportadas por esta conversión; para CUDA habría que usar los pesos originales de `KlingTeam/LivePortrait` en PyTorch.
- Cabe en hardware de consumo: sí, en cualquier Mac con Apple Silicon; no requiere GPU dedicada.
- Opciones de despliegue: Core ML (`mlprogram`) vía coremltools 9.0; el módulo de warping complementario se ejecuta en PyTorch sobre MPS.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pyfeat-generator-liveportrait-coreml | Redes CNN de animación facial en Core ML | no disponible | no aplica | MIT | Hugging Face (py-feat) |
| KlingTeam/LivePortrait (original) | Redes CNN de animación facial en PyTorch | no disponible | no aplica | MIT | Hugging Face (KlingTeam) |
| LivePortrait oficial (KwaiVGI) | Implementación de referencia con warping y recorte InsightFace | no disponible | no aplica | MIT | GitHub (KwaiVGI) |

La diferencia principal frente al original es el formato (Core ML frente a PyTorch) y la ausencia del módulo de warping y de los modelos de recorte InsightFace, que deben aportarse por separado. No se dispone de datos de rendimiento comparativo entre ambas versiones en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Solo incluye las redes 2D; el módulo de warping se ejecuta en PyTorch/MPS y los modelos de recorte basados en InsightFace no forman parte del repositorio, por lo que el pipeline completo requiere componentes adicionales.
- El extractor de movimiento debe permanecer en fp32; su uso en fp16 degrada la precisión de pose y expresión y compromete la estabilidad del renderizado.
- Requiere macOS 15 o superior y coremltools 9.0; no es portable a Linux ni a Windows sin reconversión.
- Riesgo de artefactos y alucinaciones visuales inherente a los modelos de animación facial (identidad, oclusiones, poses extremas), no cuantificado en la información disponible.
- Posibles sesgos en los datos de entrenamiento originales de LivePortrait (demografía, iluminación, tipos de rostro); no documentados en esta conversión.
- Licencia MIT: permite uso comercial, pero conviene conservar la atribución a los autores de LivePortrait y revisar la licencia del modelo base y de los componentes externos (InsightFace tiene sus propias condiciones).
- Descargas muy bajas (21) y sin likes: ecosistema pequeño, menor soporte comunitario y menor validación externa.
- No se han publicado benchmarks ni métricas de latencia o throughput en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/py-feat/pyfeat-generator-liveportrait-coreml
- Modelo base: https://huggingface.co/KlingTeam/LivePortrait
- Repositorio LivePortrait oficial: https://github.com/KwaiVGI/LivePortrait
- pyfeat-generator: https://github.com/cosanlab/pyfeat-generator
- pyfeat-live: https://github.com/cosanlab/pyfeat-live
- Paper LivePortrait: https://arxiv.org/abs/2407.03168

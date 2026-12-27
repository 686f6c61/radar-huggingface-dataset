# razvicosma/OCT-Volume-Reconstruction

## Resumen
OCT-Volume-Reconstruction es un modelo de reconstrucción de volúmenes de tomografía de coherencia óptica (OCT) retiniana desarrollado por razvicosma. Su función es interpolar las rodajas faltantes en un escaneo OCT disperso ("sparse") capturado por un mismo ojo, convirtiendo hasta 25 cortes adquiridos en un volumen denso de 512 rodajas. Resuelve un problema clínico concreto: los protocolos de exploración rápida reducen la densidad de corte para evitar fatiga del paciente y artefactos de movimiento, pero la reconstrucción posterior por interpolación lineal introduce pérdida de detalle estructural y textural.

El modelo es una red ResUNet de tipo image-to-image, entrenada sobre el conjunto de datos DUKE y pensada para alimentar una segmentación posterior de capas retinianas y el seguimiento de la evolución de drusas 3D. Se publica como código de investigación y no como dispositivo médico.

La relevancia actual radica en que la reconstrucción densa a partir de adquisiciones dispersas reduce el tiempo de exploración sin sacrificar capacidad diagnóstica estructural: en DUKE mejora SSIM de 0,493 a 0,653 y PSNR de 20,59 dB a 25,86 dB respecto a la interpolación lineal. El estado es aún incipiente: 0 descargas y un único like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResUNet (red convolucional encoder-decoder con skip connections) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen/vídeo 3D, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`oct_volume_reconstruction.pth`) |

## Arquitectura y entrenamiento
La arquitectura declarada es ResUNet, un esquema de tipo encoder-decoder con bloques residuales y conexiones de salto, orientado a tareas de regresión de imagen (image-to-image). Toma como entrada un conjunto de hasta 25 cortes OCT de un ojo y produce un volumen denso de 512 cortes en la misma geometría. La intervención está por tanto en el eje axial (entre cortes), no en el espacial. Es un modelo de tipo Predicción 3D, sin componentes generativos ni textuales.

Los datos de entrenamiento son el conjunto DUKE, según las métricas declaradas en la model card. No se indica tamaño del dataset, número de tokens (no aplica), composición ni si hubo entrenamiento adversarial, perceptual u otras pérdidas auxiliares. La información del pipeline asociado (OCT-3D-Drusen-Evolution-Tracking) sugiere que se usa junto con un modelo de segmentación de capas (OCT-Layer-Segmentation) para construir una pipeline de reconstrucción y segmentación en 3D, pero no se detallan detalles de preentrenamiento, inicialización ni pesos de las pérdidas. La única abstracción técnica reportada es la propia reconstrucción de rodajas intermedias por regresión directa de la intensidad frente a la interpolación lineal, con el caveat explícito de que la textura más fina solo se recupera parcialmente.

## Capacidades
- Reconstrucción densa de volúmenes OCT: genera hasta 512 slices a partir de 25 cortes adquisidos de un mismo ojo.
- Regresión de intensidad entre cortes adyacentes (interpolación aprendida) mediante ResUNet.
- Pipeline image-to-image compatible con tareas de segmentación posterior y seguimiento de drusas (3D drusen evolution tracking).
- Integración con un modelo de segmentación de capas retininas complementario (OCT-Layer-Segmentation, publicado por el mismo autor).
- Capacidad multilingüe y de tool calling: no aplica; no es un modelo de texto.

## Casos de uso
- Reducción del tiempo de exploración en OCT clínico: adquirir 25 cortes en lugar de una adquisición densa y reconstruir el volumen, útil en pacientes con baja capacidad de fijación o riesgo de artefacto de movimiento.
- Segmentación asistida de capas retinianas: usar el volumen reconstruido como entrada a un modelo de segmentación (OCT-Layer-Segmentation) para medir espesores de capa con mayor continuidad axial.
- Seguimiento longitudinal de drusas: comparar volúmenes reconstruidos de un mismo ojo a lo largo del tiempo mediante el pipeline OCT-3D-Drusen-Evolution-Tracking.
- Investigación en reconstrucción de imagen médica: banco de pruebas para evaluar arquitecturas de superresolución axial/interpolación aprendida frente a interpolación lineal u otras estrategias.
- Prototipado y docencia: el modelo y su demo en Hugging Face Spaces permiten experimentar con una pipeline completa de reconstrucción 3D retiniana sin disponer de datos clínicos propios.
- Preprocesado en pipelines de análisis de retina (research): normalizar la densidad de corte entre estudios adquiridos con distintos protocolos antes de alimentar modelos de detección o clasificación.

## Benchmarks y rendimiento

Resultados declarados en la model card sobre el conjunto DUKE:

| Metrica | Interpolacion lineal | OCT-Volume-Reconstruction | Mejora |
|---|---|---|---|
| SSIM | 0,493 | 0,653 | +0,160 |
| PSNR | 20,59 dB | 25,86 dB | +5,27 dB |
| FLIP (menor es mejor) | 0,154 | 0,106 | -0,048 |
| L1 (menor es mejor) | 0,0509 | 0,0312 | -0,0197 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible; no son aplicables a un modelo de imagen.

## Requisitos de hardware
- VRAM para inferencia: no se proporciona. Por el tipo de red (ResUNet sobre volúmenes 3D de hasta 512 slices) y la ausencia de tamaño en parámetros, no se pueden ofrecer cifras fiables. El repositorio pesa 0,0 GB según la ficha de Hugging Face, lo que sugiere un checkpoint pequeño, pero esto no debe interpretarse como requisito de VRAM.
- GPU recomendadas: no disponible. Un modelo de tipo CNN 3D sin detalles de tamaño no permite seleccionar entre A100, H100 o RTX 4090.
- Cabe en GPU de consumo: no se puede confirmar ni descartar con los datos disponibles.
- Opciones de despliegue: PyTorch (carga directa del checkpoint `oct_volume_reconstruction.pth`); no se documenta soporte para vLLM, llama.cpp, Ollama, TGI ni ONNX.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No se han encontrado modelos comparables publicados en la información disponible. El modelo pertenece a una categoría muy específica (reconstrucción de volumen OCT retiniano a partir de cortes dispersos) para la que no se han localizado referencias alternativas en la búsqueda realizada.

## Limitaciones y advertencias
- Licencia no disponible: no se puede confirmar si se permite uso comercial ni bajo qué condiciones. Adoptar cautela antes de cualquier uso en producción.
- Modelo de investigación, no dispositivo médico: la propia model card lo declara. No debe usarse para diagnóstico, triaje ni decisiones clínicas.
- Fidelidad de textura limitada: la textura más fina solo se recupera parcialmente, según el propio autor; las métricas (SSIM 0,653) indican que persisten diferencias relevantes respecto al volumen de referencia.
- Riesgo de alucinación estructural: al tratarse de una reconstrucción por regresión directa, el modelo puede generar continuidades plausibles pero no reales entre cortes, especialmente en patología atípica o protocolos muy dispersos.
- Generalización limitada por datos: el entrenamiento declarado es sobre DUKE; no se informa de validación en otros conjuntos ni en cohortes externas.
- Sin información de sesgos, rendimiento por idioma ni contexto: no aplica como modelo de lenguaje, pero tampoco se reportan análisis de sesgo demográfico o por dispositivos (fabricantes de OCT).
- No se reporta el preprocesado ni el rango de 25 a 512 slices: no se especifica cómo se emparejan cortes dispersos con rodajas densas.

## Enlaces
- Hugging Face: https://huggingface.co/razvicosma/OCT-Volume-Reconstruction
- Codigo: https://github.com/razvicosma/OCT-3D-Drusen-Evolution-Tracking
- Demo: https://huggingface.co/spaces/razvicosma/OCT-3D
- Modelo de segmentacion complementario: https://huggingface.co/razvicosma/OCT-Layer-Segmentation
- Web del autor: https://razvicosma.github.io/
- Todos los proyectos: https://huggingface.co/spaces/razvicosma/about
- Paper: https://doi.org/10.1109/ICASC71360.2026.11815716
- Resumen del paper: https://razvicosma.github.io/research/sparse-is-all-you-need/

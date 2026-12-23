# Sajidla/WaveSMFA-DyVSR

## Resumen

WaveSMFA-DyVSR (Wave v1) es un modelo de superresolución de vídeo e imagen orientado a animación SDR, desarrollado por Sajid Latreche (usuario Sajidla en Hugging Face). Se trata de un upscaler RGB causal y recurrente con 901.326 parámetros desplegados repartidos entre sus cabezas de 2× y 4×, diseñado para reescalar fotogramas de animación manteniendo coherencia temporal mediante un estado recurrente que se propaga entre fotogramas consecutivos.

El modelo se distribuye en dos formatos: grafos ONNX independientes (`wave2.onnx` y `wave4.onnx`) para inferencia en CPU sin dependencias de PyTorch, y un checkpoint compartido en SafeTensors para uso con PyTorch. No es un modelo de lenguaje ni un transformer de propósito general: es una red de restauración de imagen/vídeo de tipo image-to-image, por lo que su relevancia radica en pipelines de postproducción y restauración de animación, no en tareas de texto o razonamiento.

Su interés práctico está en el tamaño extremadamente reducido (menos de un millón de parámetros) y en la licencia permisiva BSD-3-Clause, que permite integrarlo en herramientas de escritorio o servidores sin requisitos de GPU dedicada. La evaluación publicada por el autor es limitada (once extractos de cuatro películas animadas) y no establece preferencia humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional causal y recurrente (upscaler RGB con estado recurrente); no es un transformer |
| Parametros totales | 901.326 (desplegados entre las cabezas 2× y 4×); metadatos del Hub: 908.526 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el estado recurrente tiene forma `(1, 96, H/2, W/2)` en float32) |
| Tipos de cuantizacion | No disponible (se distribuye en ONNX y SafeTensors en precisión de entrenamiento) |
| Idiomas soportados | No aplica (modelo de imagen); la model card declara `en` como idioma de la documentación |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX (`wave2.onnx`, `wave4.onnx`) y SafeTensors (`model.safetensors`) |

## Arquitectura y entrenamiento

Wave v1 es un upscaler RGB causal y recurrente. Procesa fotogramas en orden y mantiene un estado recurrente de 96 canales a resolución mitad (`(1, 96, (H+1)//2, (W+1)//2)`), que se pasa explícitamente entre llamadas para garantizar coherencia temporal en secuencias de vídeo. El modelo expone dos cabezas de escala (2× y 4×) que comparten el checkpoint de PyTorch, y un método `switch_to_deploy()` para pasar a modo de despliegue. La entrada esperada en PyTorch es NCHW float RGB en el rango [0,1]; en ONNX, la entrada es un tensor `x` con el fotograma normalizado, más el estado `h` y un flag `first` que indica si es el primer fotograma de la secuencia.

El entrenamiento se realizó sobre 2.000 secuencias de cinco fotogramas extraídas de animación comercial. La colección de entrenamiento permanece privada y los registros históricos de adquisición están incompletos, por lo que el autor indica explícitamente que el reentrenamiento independiente no es reproducible a partir de esta release. No se documentan en la información disponible detalles sobre funciones de pérdida, optimizador, número de pasos ni uso de RLHF/DPO (no aplica a un modelo de restauración). El checkpoint PyTorch v1 se convirtió a ONNX sin reentrenamiento: los 342 tensores coincidieron exactamente y se verificó la salida recurrente en CPU a lo largo de seis fotogramas.

## Capacidades

- Superresolución de imagen con factores de escala 2× y 4× sobre contenido RGB en rango SDR.
- Superresolución de vídeo con coherencia temporal mediante estado recurrente explícito entre fotogramas.
- Procesamiento causal: cada fotograma se reconstruye usando solo información del propio fotograma y de los anteriores.
- Ejecución en CPU mediante ONNX Runtime sin necesidad de GPU ni de código remoto.
- Ejecución en PyTorch con el checkpoint SafeTensors y la configuración específica del repositorio.
- Orientado específicamente a animación (líneas finas, texto y colores planos característicos del medio).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No incluye modo de pensamiento, visión por comprensión, audio ni generación de texto.

## Casos de uso

- Restauración de anime antiguo a 2× o 4×: el modelo está entrenado sobre animación comercial y su estado recurrente mantiene la coherencia entre fotogramas consecutivos, lo que reduce el parpadeo típico de upscalers por fotograma independiente.
- Postproducción de cortos animados en herramientas de escritorio: la distribución incluye una aplicación de escritorio y grafos ONNX que se ejecutan en CPU, por lo que puede integrarse en un flujo de trabajo local sin GPU dedicada.
- Reescalado de catálogos de animación para streaming: con menos de un millón de parámetros, el coste computacional por fotograma es bajo y permite procesar bibliotecas completas en servidores sin aceleradores.
- Mejora previa a compresión en pipelines de vídeo: el informe del autor evalúa el efecto de dos pasadas 2× frente a una pasada 4× directa sobre perfiles H.264, HEVC y AV1, lo que permite usar el modelo como preprocesado antes de codificar.
- Restauración de fotogramas individuales en lotes de imágenes: el grafo ONNX acepta una imagen RGB de al menos 8×8 píxeles y devuelve la versión reescalada, útil para digitalizar ilustraciones o capturas de animación.
- Integración en pipelines de datos para entrenamiento de otros modelos: al ser un upscaler ligero y con licencia BSD-3-Clause, puede usarse para aumentar resolución de datasets de animación antes de entrenar modelos de visión.
- Prototipado e investigación en restauración de vídeo: el checkpoint PyTorch con estado recurrente explícito sirve como base para experimentar con arquitecturas recurrentes de bajo coste en vídeo.

## Benchmarks y rendimiento

El autor publica una evaluación sobre once extractos cortos de cuatro películas animadas, comparando Wave v1 con interpolación bicúbica y Real-ESRGAN Anime 6B en dos condiciones (limpia y con desenfoque sintético más JPEG). Los resultados disponibles en la información proporcionada son:

| Metrica | Resultado |
|---|---|
| CIEDE2000 medio por título, condición blur+JPEG, escala 2× | Wave v1 con el menor error entre cuatro métodos |
| CIEDE2000 medio por título, condición blur+JPEG, escala 4× | Wave v1 con el menor error entre cuatro métodos |
| CIEDE2000 medio por título, condición limpia | Bicúbica con el menor error |
| PSNR, dos pasadas 2× frente a 4× directo sobre reducciones RGB | +0,216 dB a favor de dos pasadas 2× |
| PSNR, dos pasadas 2× frente a 4× directo en seis perfiles H.264/HEVC/AV1 | −0,125 dB de media en contra de dos pasadas 2× |

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K, etc.) porque no aplican a un modelo de superresolución. El autor advierte que estas métricas no establecen preferencia humana ni recuperación fiel de detalles originales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 901.326 parámetros, el modelo cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se especifican; el ejemplo oficial usa `CPUExecutionProvider` de ONNX Runtime, por lo que no requiere GPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, etc.) y en CPU; el cuello de botella es la memoria RAM para fotogramas grandes, no la VRAM.
- Opciones de despliegue: ONNX Runtime (CPU o GPU), PyTorch con el checkpoint SafeTensors y la configuración del repositorio, y la aplicación de escritorio distribuida por el autor.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor advierte que entradas grandes pueden requerir bastante memoria de CPU y recomienda empezar con clips cortos o recortes pequeños.
- El estado recurrente ocupa `(1, 96, (H+1)//2, (W+1)//2)` en float32, por lo que su huella crece con la resolución del fotograma.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / escala | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveSMFA-DyVSR (Wave v1) | 901.326 | 2× y 4×, estado recurrente entre fotogramas | Menor CIEDE2000 en blur+JPEG en el estudio del autor; bicúbica gana en condición limpia | BSD-3-Clause | Hugging Face, GitHub, app de escritorio |
| Real-ESRGAN Anime 6B | No disponible en la información | 4× (upscaler por fotograma) | Comparado en el estudio del autor; Wave v1 obtiene menor CIEDE2000 en blur+JPEG | No disponible en la información | Público (referenciado en el informe) |
| Interpolación bicúbica | 0 (no aprendida) | Cualquier escala | Menor CIEDE2000 en condición limpia según el estudio del autor | No aplica | Estándar en librerías de imagen |

La comparativa se limita a los métodos incluidos en el informe del autor; no se dispone de datos de otros upscalers de vídeo recurrentes en la información proporcionada.

## Limitaciones y advertencias

- Las salidas pueden alterar líneas finas, texto y colores; el autor recomienda usar el original para cualquier tarea que requiera evidencia fiel.
- Riesgo de alucinación visual: el modelo reconstruye detalles que pueden no corresponder al contenido original, especialmente en texto y trazos finos.
- La evaluación se basa en once extractos de cuatro películas y no establece preferencia humana ni recuperación fiel de detalles.
- El entrenamiento usó animación comercial con registros de adquisición incompletos y colección privada; el reentrenamiento independiente no es reproducible.
- La licencia BSD-3-Clause cubre código y pesos, pero no otorga derechos sobre medios de terceros; no se distribuye material de entrenamiento ni de evaluación.
- El estado recurrente debe reiniciarse (`None`) al inicio de cada plano, cuando cambia la resolución y entre imágenes no relacionadas; no hacerlo degrada la coherencia temporal.
- Entradas grandes pueden consumir mucha memoria de CPU; se recomienda procesar clips cortos o recortes.
- El modelo está orientado a animación SDR; no hay evidencia de su comportamiento en vídeo real, HDR u otros dominios.
- No es un checkpoint de Transformers AutoModel: requiere la configuración y el código específicos del repositorio para la ruta PyTorch.
- El informe técnico asociado no ha sido revisado por pares.

## Enlaces

- Hugging Face: https://huggingface.co/Sajidla/WaveSMFA-DyVSR
- GitHub: https://github.com/meylim/WaveSMFA-DyVSR
- Comparador de fotogramas: https://meylim.github.io/WaveSMFA-DyVSR/
- Aplicación de escritorio: https://meylim.github.io/WaveSMFA-DyVSR/download.html
- Informe técnico (Zenodo, DOI): https://doi.org/10.5281/zenodo.25453803
- Benchmarks iniciales: https://github.com/meylim/WaveSMFA-DyVSR/blob/main/docs/REPORT.md
- Documentación de entrenamiento y procedencia: https://github.com/meylim/WaveSMFA-DyVSR/blob/main/docs/RESEARCH.md
- BibTeX: https://meylim.github.io/WaveSMFA-DyVSR/wave.bib

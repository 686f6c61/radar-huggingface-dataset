# zhaoshouzhi/Auto-6DPose

## Resumen

Auto-6DPose es un modelo de visión por computador orientado a la estimación de pose 6D de objetos a partir de un modelo CAD, los parámetros intrínsecos de la cámara, una máscara de instancia visible y un identificador candidato de objeto. Lo desarrollan conjuntamente Dexmal y la Guanghua School of Management de la Universidad de Pekín, y se publica en Hugging Face como un checkpoint de PyTorch de 853.505.529 parámetros (paso de entrenamiento 70.200).

Su propuesta diferencial es que un único conjunto de pesos sirve para observaciones RGB, en escala de grises y RGB-D, con una o varias cámaras, lo que simplifica el despliegue en pipelines robóticos reales donde los sensores pueden variar. Además, el modelo está planteado como zero-shot sobre objetos nuevos descritos mediante CAD, de modo que no requiere entrenamiento específico por instancia.

La relevancia actual reside en que las tareas de manipulación robótica necesitan poses precisas y generalizables sin reentrenar por objeto. Auto-6DPose se apoya en el backbone DINOv3 ViT-L/16 de Meta, lo que hereda sus representaciones visuales de propósito general y condiciona también la licencia de los pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone DINOv3 ViT-L/16 (transformer de visión) con solucionador de pose compartido |
| Parametros totales | 853.505.529 (checkpoint, paso de entrenamiento 70.200) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo checkpoint FP32/estándar de PyTorch mencionado) |
| Idiomas soportados | No disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Other, con nombre "dinov3" (DINOv3 License); LICENSE.md incluido |
| Formato de pesos | PyTorch (model.pt); tamaño de repositorio 3,4 GB |

## Arquitectura y entrenamiento

El modelo combina un backbone DINOv3 ViT-L/16 con un solucionador de pose compartido, denominado "shared pose solver" en la model card. El mismo checkpoint admite entradas RGB, escala de grises y RGB-D, y está pensado para operar con una o varias cámaras. El proceso de inferencia requiere que el usuario aporte de forma separada la máscara de instancia visible y el ID candidato de objeto, junto con el modelo CAD y las intrínsecas de la cámara.

La model card indica que existen modos de inferencia "standard" y "high-precision" que comparten exactamente los mismos pesos. En el refinamiento conjunto (joint refinement) se asume que los objetos permanecen fijos entre vistas. La estimación de cámara automática requiere múltiples puntos de referencia consistentes. No se detallan en la información disponible la composición del dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas como RLHF o DPO (poco habituales en visión), ni innovaciones concretas de decodificación. El checkpoint corresponde al paso de entrenamiento 70.200.

## Capacidades

- Estimación de pose 6D de objetos a partir de un modelo CAD, intrínsecas de cámara, máscara de instancia visible e ID de objeto candidato.
- Procesamiento de observaciones RGB, escala de grises y RGB-D con el mismo checkpoint.
- Fusión de múltiples cámaras y vistas, con refinamiento conjunto bajo la hipótesis de objetos estacionarios.
- Funcionamiento zero-shot sobre objetos descritos por CAD, sin entrenamiento específico por instancia (según la etiqueta "zero-shot" del repositorio).
- Modos de inferencia estándar y de alta precisión con los mismos pesos.
- Registro automático de cámara cuando se dispone de múltiples puntos de referencia consistentes.
- No soporta generación de texto, razonamiento lingüístico, matemáticas ni tool calling, al no ser un modelo de lenguaje.

## Casos de uso

- Manipulación robótica con brazo y pinza: dado el CAD de la pieza a agarre y su máscara segmentada, el modelo estima la pose 6D para planificar el agarre; es adecuado porque funciona zero-shot con objetos nuevos y acepta profundidad (RGB-D), lo que mejora la precisión de la pose.
- Localización de piezas en línea de montaje con cámara fija RGB: usando un único checkpoint RGB se estiman poses de piezas cadistas a partir de una máscara de segmentación externa, sin necesidad de reentrenar por referencia.
- Sistemas multi-cámara (célula de trabajo o estantería): el modelo admite observaciones de varias cámaras y su refinamiento conjunto, útil cuando una sola vista sufre oclusiones.
- Registro inicial de escenas con objetos rígidos estacionarios: el refinamiento conjunto asume objetos fijos entre vistas, escenario típico en Bin Picking estático o inspección de bandejas.
- Benchmarking y evaluación BOP: el modelo se puede emplear como componente de un pipeline de evaluación 6D pose, aunque requiere detectores y pasos de refinamiento adicionales para reproducir los resultados completos del leaderboard.
- Investigación en visión por computador: la integración de DINOv3 ViT-L/16 con un solucionador de pose compartido permite estudiar transferencia de representaciones hacia tareas geométricas.
- Pipeline de robótica móvil o percepción industrial que necesite soportar sensores heterogéneos (grayscale, RGB, RGB-D) sin cambiar de modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card advierte explícitamente que los pipelines completos de evaluación BOP emplean detectores adicionales y pasos de refinamiento, y que el checkpoint por sí solo no reproduce los resultados completos del leaderboard.

## Requisitos de hardware

- Checkpoint de 853.505.529 parámetros con repositorio de 3,4 GB en PyTorch (pesos en FP32). En GPU, se recomienda al menos 8-12 GB de VRAM para cargar el modelo; con activaciones y procesado de imagen, se sugiere 16 GB para inferencia cómoda, como valor orientativo dado que no se indican requisitos oficiales.
- GPU recomendadas: tarjetas con CUDA y al menos 16 GB de VRAM tipo RTX 4090, RTX A5000 o superiores (A100, H100) para procesar múltiples vistas o el modo de alta precisión.
- En GPU de consumo: cabe en tarjetas de 16 GB o más (RTX 4080/4090, RTX 3090); no se garantiza disponibilidad en tarjetas con menos VRAM para el modo de alta precisión o multi-vista.
- Opciones de despliegue: PyTorch con el loader propio de Auto-6DPose según el repositorio de inferencia; no se mencionan soportes nativos para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. La model card solo indica que existen modos estándar y de alta precisión con los mismos pesos, sin cifras de latencia.

## Comparativa con modelos similares

No disponible en la informacion proporcionada. No se mencionan modelos competidores directos ni resultados comparables en la model card.

## Limitaciones y advertencias

- La máscara de instancia visible y el ID candidato de objeto deben proporcionarse externamente; el modelo no los infiere.
- El refinamiento conjunto asume que los objetos permanecen fijos entre vistas; violaciones de esta hipótesis introducen error.
- El registro automático de cámara necesita múltiples puntos de referencia consistentes.
- El checkpoint por sí solo no reproduce los resultados completos de los pipelines BOP; estos requieren detectores y refinamiento adicionales.
- Licencia "other" con nombre "dinov3": el uso está sujeto a la DINOv3 License (LICENSE.md). Revisar restricciones de uso comercial antes de desplegar en producción.
- Modelo de visión sin capacidades de texto ni de razonamiento; no aplicable a tareas de lenguaje, código o matemáticas.
- No se han publicados sesgos conocidos ni estudios de robustez en la información disponible; en aplicaciones reales conviene evaluar el comportamiento con objetos simétricos, oclusiones y cambios de iluminación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; validación comunitaria muy limitada.
- Tamaño del repo (3,4 GB) exige conexión y almacenamiento considerables para la descarga del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhaoshouzhi/Auto-6DPose
- Repositorio de inferencia (GitHub): https://github.com/ShouzhiZhao/Auto-6DPose
- Quick start (sección del repositorio): https://github.com/ShouzhiZhao/Auto-6DPose#quick-start
- Licencia DINOv3 (LICENSE.md en el repositorio del modelo): https://huggingface.co/zhaoshouzhi/Auto-6DPose/blob/main/LICENSE.md
- Metadatos del checkpoint (MODEL.json): https://huggingface.co/zhaoshouzhi/Auto-6DPose/blob/main/MODEL.json

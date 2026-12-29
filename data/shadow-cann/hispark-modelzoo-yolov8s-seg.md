# shadow-cann/hispark-modelzoo-yolov8s-seg

## Resumen

YOLOv8s-seg es un modelo ligero de segmentación de instancias en una sola etapa (one-stage), distribuido en el repositorio `shadow-cann/hispark-modelzoo-yolov8s-seg`. El repositorio es un espejo del catálogo de modelos del portal de desarrolladores de HiSilicon (HiSpark ModelZoo) y está orientado a la inferencia en NPU de HiSilicon y en distribuciones OpenHarmony y Linux. No es un modelo de lenguaje: es un modelo de visión por computador empaquetado con los artefactos necesarios para su despliegue en hardware de HiSilicon.

El modelo emplea un backbone C2f y un cuello PAFPN, con una cabeza de segmentación basada en prototipos de máscara y coeficientes de máscara. Con 11,853 millones de parámetros y 44,864 GFLOPs a una entrada de 640x640, está pensado para segmentación a nivel de píxel en tiempo real en dispositivos de borde. El repositorio incluye el modelo ONNX de origen y dos variantes compiladas (`.om`) para los núcleos Hi3403V100 SVP_NNN y Hi3403V100 NNN, en precisión FP16 y A16W8.

Su relevancia radica en que ofrece una ruta de despliegue de segmentación de instancias lista para el ecosistema HiSilicon/OpenHarmony, un nicho poco cubierto por los repositorios habituales de Hugging Face. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamaño aproximado de 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s-seg: backbone C2f, cuello PAFPN, cabeza de segmentacion con prototipos de mascara y coeficientes de mascara |
| Parametros totales | 11,853 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de 640x640) |
| Tipos de cuantizacion | FP16 y A16W8 en los modelos compilados `.om`; modelo ONNX de origen |
| Idiomas soportados | zh (etiqueta declarada; el modelo no procesa lenguaje) |
| Licencia | No disponible en la `model card`; se enlaza como referencia la licencia de Ultralytics (AGPL-3.0 en el enlace indicado) |
| Formato de pesos | ONNX (modelo fuente) y `.om` (modelos compilados para NPU HiSilicon) |
| Entrada | 640x640 |
| Computo | 44,864 GFLOPs |
| Plataformas soportadas | OpenHarmony, Linux |
| Aceleradores soportados | Hi3403V100 SVP_NNN, Hi3403V100 NNN |
| Framework de origen | PyTorch |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

YOLOv8s-seg es un modelo de segmentación de instancias en una sola etapa. El backbone basado en C2f extrae características multiescala; el cuello PAFPN fusiona esas escalas; y la cabeza de segmentación combina máscaras prototipo con coeficientes de máscara para producir máscaras por instancia. La `model card` indica que este diseño mantiene velocidad de inferencia en tiempo real mientras logra segmentación a nivel de píxel, lo que lo hace apto para despliegue ligero en el borde.

El repositorio no documenta el conjunto de datos de entrenamiento, el número de tokens o imágenes, ni si hubo ajuste fino con refuerzo o preferencias; tampoco detalla innovaciones adicionales más allá de la propia arquitectura YOLOv8s-seg. Se incluyen tres artefactos: `yolov8s-seg.onnx` como modelo fuente, `yolov8s-seg_dlite_fp16.om` compilado en FP16 y `yolov8s-seg_dpico.om` compilado en A16W8.

## Capacidades

- Segmentación de instancias a nivel de píxel en imágenes de 640x640, con salida de máscaras por objeto.
- Detección de objetos y clasificación de categorías asociada a cada instancia segmentada (cabeza estándar de YOLOv8-seg).
- Inferencia en tiempo real en dispositivos de borde con NPU HiSilicon (Hi3403V100 SVP_NNN y Hi3403V100 NNN).
- Ejecución en OpenHarmony y Linux mediante los modelos `.om` compilados.
- Exportación e integración a partir del modelo ONNX de origen.
- No dispone de tool calling, razonamiento multi-paso ni capacidades de agentes: no es un modelo de lenguaje.
- Capacidades multilingües: no aplica; el campo de idioma `zh` es una etiqueta de catálogo, no una capacidad del modelo.

## Casos de uso

- Segmentación de objetos en dispositivos OpenHarmony: el modelo se carga como `.om` en la NPU Hi3403V100 y produce máscaras por instancia en tiempo real, lo que permite aplicaciones de cámara inteligente sin depender de la nube.
- Control de calidad industrial en línea de producción: con 44,864 GFLOPs y una entrada de 640x640, se puede inspeccionar cada pieza sobre cinta transportadora y segmentar defectos a nivel de píxel en un SoC de borde.
- Robótica y automatización: la segmentación de instancias permite delimitar objetos para tareas de agarre o evitación de obstáculos en plataformas con NPU HiSilicon.
- Análisis de escenas en cámaras de vigilancia: detección y segmentación simultáneas de personas, vehículos y objetos, ejecutadas localmente en Linux embebido.
- Segmentación de cultivos o vegetación en agricultura de precisión: el modelo se despliega en equipos de campo con OpenHarmony para delimitar parcelas y plantas individuales.
- Prototipado rápido en escritorio: el `yolov8s-seg.onnx` se puede ejecutar con ONNX Runtime en un PC para validar el pipeline antes de compilar y desplegar en la NPU.
- Segmentación asistida para anotación de datasets: el modelo preetiqueta máscaras a nivel de instancia y acelera la creación de conjuntos de datos supervisados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia de referencia: NPU Hi3403V100 en modo SVP_NNN o NNN, con los binarios `yolov8s-seg_dlite_fp16.om` (FP16) y `yolov8s-seg_dpico.om` (A16W8).
- VRAM estimada: no disponible. El modelo está pensado para memoria de sistema compartida en SoC de borde; no se indican cifras de memoria.
- GPU recomendadas: no hay datos específicos. El `yolov8s-seg.onnx` puede ejecutarse en GPU de consumo mediante ONNX Runtime o TensorRT, pero no se ha publicado ninguna medición.
- ¿Cabe en GPU de consumo? Previsiblemente sí para el ONNX de 11,853 M de parámetros, aunque no se ha confirmado con datos del repositorio.
- Opciones de despliegue: modelos `.om` para NPU HiSilicon; ONNX Runtime o TensorRT para el artefacto ONNX; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Despliegue objetivo |
|---|---|---|---|---|---|
| YOLOv8s-seg (este repositorio) | 11,853 M | 640x640 | ONNX, OM | No disponible (referencia AGPL-3.0 de Ultralytics) | NPU HiSilicon, OpenHarmony, Linux |
| YOLOv8m-seg | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |
| YOLOv8n-seg | No disponible en la informacion | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada; los nombres de la tabla son variantes de la misma familia y no se han verificado sus cifras en este contexto.

## Limitaciones y advertencias

- La `model card` no especifica la licencia del repositorio; el enlace de referencia apunta a la licencia de Ultralytics, que es AGPL-3.0, con implicaciones para uso comercial y distribución. Conviene verificar la licencia aplicable antes de desplegar en producción.
- El repositorio es un espejo automático del portal de HiSilicon; la información sobre entrenamiento, datos y evaluación es escasa.
- No se documentan sesgos ni análisis de robustez del modelo.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos y máscaras imprecisas en condiciones de baja iluminación, oclusión o categorías no representadas en el entrenamiento.
- El campo de idioma `zh` no implica soporte multilingüe; el modelo no procesa texto.
- Las variantes `.om` están atadas a los núcleos Hi3403V100 SVP_NNN y Hi3403V100 NNN; no son portables a otras NPU sin recompilación.
- No se han publicado métricas de precisión (mAP, máscara AP) ni de latencia en el repositorio, por lo que no se puede evaluar el rendimiento real sin medirlo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso o mantenimiento por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-yolov8s-seg
- Ficha del portal HiSilicon (espejo): https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=i9iei09pec00
- Repositorio upstream en Gitee: https://gitee.com/HiSpark/modelzoo/tree/master/samples/samples_GPL/built-in/yolov8s-seg
- Licencia de referencia (Ultralytics): https://github.com/ultralytics/ultralytics/blob/main/LICENSE

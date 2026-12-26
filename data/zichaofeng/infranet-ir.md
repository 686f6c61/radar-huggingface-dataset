# ZichaoFeng/InfraNet-IR

## Resumen

InfraNet-IR es un checkpoint de deteccion de objetos especializado en peatones sobre imagenes termicas infrarrojas, publicado por el autor ZichaoFeng en Hugging Face. Forma parte del proyecto InfraNet, asociado a un articulo en arXiv (2607.03795), y se ha entrenado sobre el conjunto de datos LLVIP, que proporciona pares de imagenes infrarrojas y visibles en entornos de vigilancia nocturna. El modelo resuelve un unico problema: localizar y delimitar peatones (clase `person`, ID 0) en imagenes infrarrojas, sin requerir la imagen RGB correspondiente en el momento de la inferencia.

El checkpoint contiene 28.306.963 parametros en FP32 y emplea una arquitectura basada en C2f, concretamente `models/detect/gelanv8-c.yaml`, con una rama principal de deteccion. Se distribuye como un fichero `.pt` de PyTorch de aproximadamente 0,1 GB, ya convertido para inferencia solo con infrarrojo: el cargador lee cada imagen IR como tres canales y se elimina la rama auxiliar RGB, la cabeza de entrenamiento y el estado del optimizador.

Es relevante sobre todo para desarrolladores que trabajan en vision por computador aplicada a seguridad, vigilancia nocturna o conduccion asistida, donde la deteccion de personas en imagenes termicas es un caso recurrente. El propio autor advierte de que la configuracion de entrenamiento no coincide con la receta de referencia del articulo y de que las metricas mAP del paper no se han verificado para este fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos basado en C2f (`models/detect/gelanv8-c.yaml`), con cabecera principal de deteccion |
| Parametros totales | 28.306.963 (FP32) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en FP32) |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`.pt`), serializacion con clases personalizadas del repositorio |

## Arquitectura y entrenamiento

El checkpoint exportado utiliza la arquitectura C2f de `models/detect/gelanv8-c.yaml` y contiene 28.306.963 parametros en FP32. La exportacion omite la rama auxiliar RGB, la cabeza de entrenamiento y el estado del optimizador, de modo que el fichero resultante es un detector infrarrojo puro.

El entrenamiento se realizo sobre LLVIP, un conjunto de pares de imagenes infrarrojas y visibles. Segun el autor, los 631 estados del modelo coincidieron con los del checkpoint original tras la recarga, y en tres ejemplos de entrenamiento de LLVIP a 640x640 las predicciones antes de NMS coincidieron exactamente con las de la cabeza principal original en CPU. El autor indica que la ejecucion de origen uso una configuracion de entrenamiento distinta a la receta de referencia del articulo, por lo que las metricas mAP publicadas en el paper no estan verificadas para este fichero. No se dispone de informacion sobre el numero de tokens (no aplicable), composicion del dataset mas alla de LLVIP, ni sobre tecnicas de RLHF/DPO.

## Capacidades

- Deteccion de peatones en imagenes infrarrojas, con una unica clase: `person` (ID 0).
- Inferencia directa sobre infrarrojo: el cargador lee la imagen IR como tres canales y no necesita la imagen RGB pareada.
- Exportacion optimizada para produccion: sin rama RGB, sin cabeza de entrenamiento y sin estado del optimizador.
- Evaluacion integrada mediante `val.py` sobre splits LLVIP en formato YOLO.
- Inferencia por imagen o directorio con `detect.py` a resolucion de 640 píxeles (`--img 640`).
- Soporte de ejecucion en GPU (`--device 0`) o CPU (`--device cpu`).
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo de vision especializado.

## Casos de uso

- Vigilancia nocturna perimetral: el modelo puede desplegarse en camaras termicas para detectar intrusiones de personas sin luz ambiental, al operar directamente sobre la imagen infrarroja sin requerir visibilidad.
- Deteccion de peatones en conduccion asistida nocturna: integrar el detector en pipelines de ADAS que combinan camaras IR y visibles, aprovechando que el checkpoint no necesita el par RGB en inferencia.
- Analisis de grabaciones termicas retrospectivas: procesar directorios de imagenes infrarrojas con `detect.py --source` para cuantificar trafico peatonal en entornos con baja visibilidad.
- Evaluacion comparativa de detectores en LLVIP: emplear `val.py --data data/llvip.yaml --batch-size 16` para obtener metricas propias sobre el split elegido y comparar con baselines.
- Alerta temprana en infraestructuras criticas: detectar personas en zonas restringidas (vias de tren, subestaciones) mediante camaras IR conectadas a un sistema de alarmas que consume las detecciones de la clase `person`.
- Control de aforo en espacios exteriores de noche: estimar la ocupacion de vias o plazas a partir de imagenes termicas, reduciendo la dependencia de iluminacion artificial.
- Automatizacion en robotica movil con sensores termicos: embarcar el detector en plataformas que navegan de noche y necesitan localizar personas como obstaculos prioritarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que las metricas mAP del articulo no se han verificado para este fichero y recomienda reportar las metricas medidas sobre el split elegido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 28,3 M de parametros en FP32 (unos 113 MB de pesos) y resolucion de entrada 640x640, el uso de memoria es moderado.
- GPU recomendadas: no disponible; la documentacion usa GPU 0 (`--device 0`) como configuracion por defecto.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible, aunque el tamano del modelo es compatible con tarjetas de gama media en principio.
- Opciones de despliegue: inferencia en PyTorch via `detect.py` y `val.py` del repositorio InfraNet, con soporte de CPU (`--device cpu`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables o no disponibles para este modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye resultados de benchmarks ni modelos comparables de deteccion de peatones en infrarrojo.

## Limitaciones y advertencias

- El checkpoint esta especializado exclusivamente en imagenes infrarrojas; no se debe asumir funcionamiento en imagenes visibles.
- Detecta una unica clase (`person`, ID 0); no cubre otros objetos como vehiculos o animales.
- Las metricas mAP del articulo no estan verificadas para este fichero; la configuracion de entrenamiento difiere de la receta de referencia.
- La licencia no esta especificada, lo que bloquea la evaluacion para uso comercial hasta aclaracion.
- El fichero `.pt` es una serializacion de PyTorch con clases personalizadas del repositorio; solo debe cargarse de fuentes de confianza.
- No se dispone de datos sobre sesgos, riesgo de alucinacion (no aplicable en deteccion) ni rendimiento en condiciones fuera del dominio LLVIP.
- Requiere el entorno del repositorio InfraNet (`environment.yml`, `conda activate infranet-repro`) para cargar los modulos personalizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZichaoFeng/InfraNet-IR
- Checkpoint directo: https://huggingface.co/ZichaoFeng/InfraNet-IR/resolve/main/infranet_ir_llvip.pt
- Codigo: https://github.com/fengzichao/InfraNet
- Articulo: https://arxiv.org/abs/2607.03795
- Dataset LLVIP: https://bupt-ai-cz.github.io/LLVIP/
- Instalacion del entorno: https://github.com/fengzichao/InfraNet#installation

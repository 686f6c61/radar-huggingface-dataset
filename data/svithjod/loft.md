# Svithjod/LoFT

## Resumen

LoFT (Looped Foundation Transformer for Video Geometry) es un modelo fundacional preentrenado para reconstruir geometría 3D a partir de vídeo RGB ordenado. Lo desarrolla Svithjod, con código y página de proyecto asociados a Horizon Robotics, y se publica bajo licencia Apache 2.0 en Hugging Face. El repositorio ocupa 2,1 GB y distribuye un único archivo de pesos, `checkpoint.pt`, en formato PyTorch.

El modelo resuelve el problema de estimar estructura tridimensional (geometría de escena, profundidad y movimiento de cámara de forma conjunta) desde secuencias de vídeo, una tarea relevante para robótica, conducción autónoma y reconstrucción 3D. Su interés técnico reside en la arquitectura "looped": un transformer con bloques compartidos que se aplican de forma iterativa, lo que reduce el número de parámetros manteniendo capacidad de cómputo efectiva.

No es un modelo de lenguaje: no genera texto ni código, no tiene ventana de contexto en tokens y no soporta tool calling. La información pública disponible es mínima (model card breve, sin ficha de parámetros ni resultados de benchmarks), por lo que varios campos de esta ficha quedan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bloques compartidos aplicados en bucle ("looped"), orientado a geometría de vídeo |
| Parametros totales | no disponible (el repo de pesos ocupa 2,1 GB, lo que sugiere del orden de cientos de millones de parámetros en fp32, pero no se confirma) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada de vídeo RGB ordenado; número de fotogramas no especificado) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo visual, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`checkpoint.pt`) |

## Arquitectura y entrenamiento

La model card describe LoFT como un "Looped Foundation Transformer for Video Geometry": un transformer fundacional en el que los bloques se reutilizan de forma iterativa (looping) para procesar secuencias de vídeo RGB ordenadas y producir una representación geométrica 3D. El detalle exacto de capas, dimensión de los embeddings, número de iteraciones del bucle y mecanismo de atención no está disponible en la información proporcionada; habría que consultar el paper (arXiv:2612.12494) y el repositorio de código.

Tampoco se especifican en la información disponible el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste como RLHF o DPO (poco habituales en modelos de geometría). La única referencia técnica concreta es la existencia de un paper asociado y de un repositorio de código con instrucciones de instalación e inferencia.

## Capacidades

- Reconstrucción de geometría 3D a partir de vídeo RGB ordenado (secuencias de fotogramas).
- Estimación conjunta de estructura de escena y movimiento de cámara, según la descripción del modelo.
- Procesamiento de vídeo como entrada; no es un modelo de texto ni multimodal de lenguaje.
- No dispone de generación de texto, razonamiento lingüístico, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso en el sentido de un LLM.
- Capacidades multilingües: no aplica (modelo visual).
- No se documentan modos especiales como thinking mode, visión-lenguaje, audio o decodificación especulativa.

## Casos de uso

- Robótica: estimar la geometría del entorno a partir del vídeo de una cámara montada en el robot para planificación de movimiento y evitación de obstáculos; el modelo está orientado explícitamente a vídeo RGB ordenado, que es la entrada natural de una cámara a bordo.
- Conducción autónoma y percepción vehicular: reconstruir estructura 3D de la escena a partir de secuencias de vídeo para tareas de percepción y localización, aprovechando que el modelo procesa vídeo ordenado en lugar de fotogramas aislados.
- Reconstrucción 3D de interiores y escenas: generar geometría 3D a partir de vídeos grabados con un móvil o cámara, útil en inmobiliaria, arquitectura o gemelos digitales.
- Realidad aumentada y mixta: obtener la geometría de la escena en tiempo de ejecución para anclar objetos virtuales sobre superficies reales.
- Inspección industrial: reconstruir la geometría de piezas o instalaciones a partir de vídeo para detectar deformaciones o medir dimensiones.
- Investigación en visión por computador: servir como backbone fundacional preentrenado para tareas downstream de geometría (profundidad, flujo óptico, pose de cámara), fine-tuning sobre datasets específicos.
- Simulación y entrenamiento sintético: generar mallas o representaciones 3D a partir de vídeo real para poblar entornos de simulación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio de pesos ocupa 2,1 GB, por lo que en fp32 la carga en memoria sería del orden de 2-3 GB más el coste de activaciones; no se confirma el número de parámetros ni el pico de memoria durante la inferencia sobre vídeo.
- GPU recomendadas: no disponible. Al ser un transformer sobre secuencias de vídeo, el consumo de memoria crece con el número de fotogramas procesados.
- Compatibilidad con GPU de consumo: probable en tarjetas con 8-16 GB de VRAM si se procesan secuencias cortas, pero no está confirmado por el autor.
- Opciones de despliegue: inferencia mediante PyTorch con el código del repositorio `HorizonRobotics/LoFT`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de geometría).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni benchmarks de LoFT que permitan una comparación cuantitativa fiable con alternativas como modelos de profundidad monocular (p. ej. Depth Anything, MiDaS) o modelos de reconstrucción 3D desde vídeo (p. ej. DUSt3R, VGGT). Cualitativamente:

| Modelo | Tipo | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| LoFT | Transformer looped para geometría de vídeo | Vídeo RGB ordenado | Apache 2.0 | Hugging Face + GitHub |
| Alternativas de profundidad monocular | Modelos de profundidad por fotograma | Imagen única | Variable | Hugging Face |
| Alternativas de reconstrucción 3D desde vídeo | Modelos de geometría multi-vista | Vídeo o conjunto de imágenes | Variable | Hugging Face / GitHub |

Los datos concretos de parámetros, contexto y rendimiento de las alternativas no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Información pública muy escasa: la model card no incluye número de parámetros, longitud de secuencia soportada, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad antes de desplegarlo.
- Modelo de nicho y recién publicado (creado en diciembre de 2026, con 0 descargas y 1 like en el momento de la consulta): no hay evidencia comunitaria de robustez en producción.
- Riesgo de errores geométricos en escenas con poca textura, oclusiones severas, movimiento rápido de cámara o condiciones de iluminación adversas; no se documentan evaluaciones al respecto.
- Dependencia del código externo del repositorio de GitHub para la instalación e inferencia; la model card no describe la API de uso.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar el archivo LICENSE del repositorio.
- No es un modelo de lenguaje: no debe emplearse para tareas de texto, código o razonamiento lingüístico.
- Alucinación geométrica: como cualquier modelo generativo de geometría, puede producir reconstrucciones plausibles pero incorrectas; se recomienda validación con ground truth en aplicaciones críticas.

## Enlaces

- Hugging Face: https://huggingface.co/Svithjod/LoFT
- Paper (arXiv): https://arxiv.org/abs/2612.12494
- Código (GitHub): https://github.com/HorizonRobotics/LoFT
- Página de proyecto: https://horizonrobotics.github.io/robot_lab/loft/

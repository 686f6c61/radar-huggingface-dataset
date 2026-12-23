# simorgh-lm/simorgh-volunteer

## Resumen

Simorgh volunteer es un modelo de lenguaje en persa (farsi) desarrollado por el proyecto simorgh-lm, un esfuerzo comunitario y distribuido en el que voluntarios entrenan el modelo con sus propias GPU. La versión 0 parte del modelo base de 100 millones de parámetros de Simorgh, entrenado desde cero en un único portátil sin pesos preentrenados, y se distribuye como punto de partida para el entrenamiento federado o colaborativo.

El repositorio publica los pesos actuales en fp16 (`global.pt`), junto con ficheros de estado (`state.json`, `status.json`) que las aplicaciones de los voluntarios leen para sincronizar versión, ficheros de datos y un interruptor de pausa. Su relevancia radica en el enfoque metodológico: un experimento de entrenamiento comunitario de un LLM en persa, con licencia MIT y un tamaño de repositorio de 1,1 GB.

No se dispone de información sobre arquitectura detallada, longitud de contexto ni datos de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de 100M parámetros) |
| Parametros totales | aproximadamente 100 millones |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en fp16) |
| Idiomas soportados | persa (fa) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`global.pt`, fp16) |

## Arquitectura y entrenamiento

La información disponible indica que el modelo parte de la versión 0 del modelo de 100 millones de parámetros de Simorgh, entrenado desde cero en un portátil sin pesos preentrenados. El entrenamiento se plantea de forma distribuida: voluntarios entrenan el modelo compartido en sus propias GPU, y sus aplicaciones leen `state.json` para conocer la versión, los ficheros de datos y el interruptor de pausa, mientras que `status.json` alimenta las cifras en vivo mostradas en el sitio del proyecto.

No se especifican en la información proporcionada la arquitectura concreta (tipo de transformer, número de capas, dimensión del modelo), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de texto en persa (farsi).
- Entrenamiento colaborativo y distribuido: el modelo está diseñado para ser actualizado por voluntarios en sus propias GPU.
- Sincronización de estado mediante ficheros JSON (`state.json`, `status.json`) para aplicaciones de voluntarios.
- No se documentan capacidades de razonamiento avanzado, código, matemáticas, visión, tool calling ni agentes en la información disponible.
- No se documenta modo de pensamiento ni etiquetas think.

## Casos de uso

- Investigación sobre entrenamiento comunitario de LLM: el modelo sirve como banco de pruebas para estudiar protocolos de entrenamiento distribuido entre voluntarios con hardware heterogéneo, usando los ficheros de estado para coordinar versiones y datos.
- Experimentos académicos en procesamiento de lenguaje natural en persa: al ser un modelo de 100M entrenado desde cero, es adecuado para estudiar el comportamiento de modelos pequeños en un idioma de recursos medios.
- Punto de partida para fine-tuning en persa: con licencia MIT y pesos fp16, un investigador puede adaptarlo a tareas concretas (clasificación, resumen, generación) sin restricciones comerciales.
- Integración en aplicaciones de voluntarios: las apps leen `state.json` para saber qué versión del modelo usar y si el entrenamiento está en pausa, lo que facilita despliegues coordinados.
- Docencia y formación: el tamaño reducido (100M) permite ejecutar el modelo en hardware modesto y mostrar el ciclo completo de entrenamiento desde cero.
- Reproducibilidad de experimentos: al publicarse los pesos y el código del proyecto, se puede replicar el pipeline de entrenamiento en portátil y comparar resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño de 100M parámetros en fp16 (aproximadamente 200 MB de pesos), cabría en GPU de consumo, aunque no se confirma en la documentación.
- GPU recomendadas: no disponible.
- Cabe en consumer GPU: previsiblemente sí por el tamaño del modelo, pero no se documenta.
- Opciones de despliegue: no se documentan (vLLM, llama.cpp, Ollama, TGI); el formato publicado es PyTorch (`global.pt`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia de categoría, existen modelos pequeños multilingües de ~100M parámetros (por ejemplo, la familia GPT-2 small o modelos tipo TinyLlama), pero no se han encontrado datos de comparación en la información disponible.

## Limitaciones y advertencias

- Modelo de 100 millones de parámetros entrenado desde cero: su capacidad de razonamiento y conocimiento factual será limitada en comparación con modelos de mayor tamaño.
- Entrenado únicamente en persa; no se documenta soporte multilingüe.
- No se documentan datos de entrenamiento, composición del dataset ni técnicas de alineación, lo que dificulta evaluar sesgos y riesgo de alucinación.
- Licencia MIT: permite uso comercial, pero no se documentan condiciones adicionales del proyecto.
- El entrenamiento depende de voluntarios con hardware heterogéneo; la calidad y estabilidad de las versiones publicadas puede variar.
- No se documenta longitud de contexto; no debe asumirse una ventana larga.
- Versión 0: se trata de un modelo en fase inicial, no validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/simorgh-lm/simorgh-volunteer
- Sitio del proyecto: https://persian-gpt.github.io/simorgh/
- Código: https://github.com/Persian-GPT/simorgh/tree/main/volunteer
- Buzón de resultados: https://huggingface.co/datasets/simorgh-lm/simorgh-inbox/discussions
- Telegram: https://t.me/SimorghGPT

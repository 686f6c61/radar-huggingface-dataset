# Redtricks/RedtricksVersionTwo

## Resumen
RedtricksVersionTwo es un ajuste fino (fine-tune) del modelo gpt-oss-20b de OpenAI, desarrollado por Redtricks Studios. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con 21.000 millones de parametros totales y 3.600 millones de parametros activos por token, disenado para despliegue local o en una sola GPU con un presupuesto de memoria en torno a 16 GB. Hereda del modelo base la ventana de contexto de 131.072 tokens (128K) y el formato de chat Harmony.

El modelo esta orientado a tareas de razonamiento y uso agentico: admite un nivel de esfuerzo de razonamiento configurable (bajo, medio, alto), procesamiento de cadena de pensamiento, function calling y salidas estructuradas. Su proposito es ofrecer razonamiento de calidad en entornos de baja latencia sin depender de infraestructura en la nube, manteniendo la licencia Apache 2.0 del modelo original.

La relevancia de este lanzamiento es limitada por el momento: el repositorio no registra descargas ni interacciones y la model card es escueta, por lo que la mayor parte de las capacidades y especificaciones tecnicas deben atribuirse al modelo base gpt-oss-20b y no a mejoras documentadas del fine-tune. No se han publicado detalles sobre el dataset de ajuste ni sobre los resultados obtenidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 24 capas, 32 expertos, 4 activos por token |
| Parametros totales | 21.000 millones (21B) |
| Parametros activos | 3.600 millones (3,6B) por token |
| Longitud de contexto | 131.072 tokens (128K) |
| Tipos de cuantizacion | mxfp4 (etiqueta del repositorio); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0, sujeta a la politica de uso de gpt-oss |
| Formato de pesos | safetensors; tamano del repositorio 9,0 GB |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de gpt-oss-20b: un transformer MoE de 24 capas con 32 expertos y 4 expertos activos por token, lo que resulta en 3,6B de parametros activos sobre un total de 21B. Emplea el tokenizador `o200k_harmony` y el formato de respuesta Harmony de OpenAI para estructurar conversaciones, llamadas a herramientas y bloques de razonamiento mediante etiquetas think.

El modelo es un fine-tune del checkpoint openai/gpt-oss-20b. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset de ajuste, ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones propias del ajuste mas alla de las heredadas del modelo base (razonamiento configurable, function calling y salidas estructuradas).

## Capacidades
- Generacion de texto y razonamiento con esfuerzo configurable (bajo, medio, alto) mediante cadena de pensamiento y etiquetas think.
- Soporte de function calling y tool calling segun el formato Harmony.
- Generacion de salidas estructuradas.
- Ejecucion de codigo Python como parte de flujos agenticos (capacidad heredada del modelo base).
- Razonamiento multi-paso orientado a agentes.
- Procesamiento de contexto largo de hasta 128K tokens.
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso
- Asistente de razonamiento local: el modelo puede ejecutarse en una sola GPU con unos 16 GB de memoria, lo que permite desplegar un asistente con cadena de pensamiento en estaciones de trabajo sin conexion a la nube.
- Automatizacion de tool calling: gracias al formato Harmony y al soporte de function calling, puede integrarse en pipelines que invocan APIs externas y devuelven resultados estructurados.
- Generacion de codigo y ejecucion de Python: adecuado para entornos de analisis de datos donde el modelo propone y ejecuta scripts dentro de un bucle agentico.
- Extraccion de informacion con contexto largo: la ventana de 128K tokens permite procesar documentos extensos o historiales de conversacion completos en una sola pasada.
- Prototipado de agentes multi-paso: su esfuerzo de razonamiento configurable permite ajustar el equilibrio entre latencia y profundidad de razonamiento segun la tarea.
- Salidas estructuradas para integracion: util para generar JSON u otros formatos validables en sistemas de backend que requieren respuestas parseables.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: en torno a 16 GB para el despliegue en una sola GPU segun la model card, coherente con la cuantizacion mxfp4 y los 3,6B de parametros activos.
- GPU recomendadas: el modelo esta pensado para una unica GPU; no se especifican modelos concretos. Por presupuesto de memoria, encaja en GPU de 16 GB o superiores (por ejemplo, RTX 4090, A100, H100), aunque esta asignacion no la confirma el autor.
- Cabe en GPU de consumo: si, segun la model card, dentro de 16 GB de memoria; no se detalla que tarjetas concretas.
- Opciones de despliegue: no disponibles en la informacion proporcionada. El formato safetensors y la arquitectura gpt-oss son compatibles con runtimes habituales, pero el autor no documenta ninguno.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| RedtricksVersionTwo | 21B / 3,6B | 128K | Apache 2.0 | Hugging Face (0 descargas) |
| openai/gpt-oss-20b (modelo base) | 21B / 3,6B | 128K | Apache 2.0 | Hugging Face (ampliamente distribuido) |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible |

El unico comparable directo identificable en la informacion es el modelo base openai/gpt-oss-20b, del que RedtricksVersionTwo hereda arquitectura, contexto y licencia. No se dispone de datos de rendimiento que permitan establecer diferencias cuantitativas frente a el.

## Limitaciones y advertencias
- No se documentan sesgos conocidos especificos del fine-tune; los sesgos heredados del modelo base no estan descritos en la model card.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se aportan evaluaciones de fiabilidad del ajuste.
- Uso fuera de alcance segun el autor: tareas multimodales (imagen, audio, video), aplicaciones que eviten el formato Harmony y decisiones automatizadas de alto riesgo sin supervision humana.
- Idioma limitado al ingles, lo que restringe su uso en castellano u otros idiomas.
- Licencia Apache 2.0 sujeta a la politica de uso upstream de gpt-oss; conviene revisar dicha politica antes de un uso comercial.
- El repositorio no registra descargas ni interacciones y la model card carece de detalles sobre el dataset de ajuste y los resultados, por lo que su calidad no esta validada publicamente.
- No hay informacion sobre cuantizaciones alternativas ni sobre el soporte de runtimes de despliegue.

## Enlaces
- Hugging Face: https://huggingface.co/Redtricks/RedtricksVersionTwo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b

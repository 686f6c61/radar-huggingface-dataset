# Tom09S/ChartMind-5M

## Resumen

ChartMind-5M es un modelo minúsculo (5,1 millones de parámetros) desarrollado por el usuario Tom09S que genera especificaciones de gráficos a partir del perfil estadístico de una tabla de datos, sin recibir nunca los valores brutos. La salida es una especificación estructurada de 12 campos (tipo de gráfico, columnas x/y/grupo, agregación, ordenación, paleta, tema, rejilla, leyenda, tamaño y opacidad) que un intérprete externo utiliza para renderizar la imagen con los datos reales, garantizando que las cifras mostradas sean exactas.

El modelo combina un codificador de conjuntos de columnas con sesgo de atención relacional, un decodificador de punteros y decodificación restringida por gramática, lo que asegura el 100 % de especificaciones válidas según la gramática. Se distribuye en formato ONNX (float32 e int8), lo que permite ejecutarlo en CPU o directamente en el navegador. Está entrenado exclusivamente con tablas sintéticas (series temporales, categorías, relaciones y distribuciones) anotadas por un experto basado en reglas, y soporta francés e inglés bajo licencia Apache 2.0.

Su relevancia radica en el enfoque: en lugar de pedir a un LLM que "dibuje" o invente cifras, separa la decisión de visualización (qué gráfico y cómo configurarlo) de la representación de los datos, eliminando el riesgo de alucinación numérica en la generación de visualizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de conjuntos de columnas con sesgo de atención relacional + decodificador de punteros + decodificación restringida por gramática |
| Parametros totales | 5,1 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float32 e int8 (exportación ONNX) |
| Idiomas soportados | francés, inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (float32 e int8) |

## Arquitectura y entrenamiento

El modelo procesa el perfil estadístico de cada columna de una tabla (no los valores individuales) mediante un codificador de conjuntos de columnas con sesgo de atención relacional, que captura las relaciones entre columnas. La salida se genera con un decodificador de punteros que selecciona campos de la especificación, y el proceso de decodificación está restringido por gramática, lo que garantiza que el 100 % de las especificaciones producidas sean sintácticamente válidas.

El entrenamiento se realizó sobre tablas sintéticas que cubren series temporales, variables categóricas, relaciones y distribuciones, anotadas automáticamente por un experto basado en reglas. No se especifica en la información disponible el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable es la separación entre la especificación del gráfico (generada por el modelo) y el renderizado con datos reales (realizado por un intérprete externo), junto con la decodificación restringida por gramática y la exportación ligera a ONNX para ejecución en CPU o navegador.

## Capacidades

- Generación de especificaciones de gráficos a partir de perfiles estadísticos de tablas, en 12 campos estructurados.
- Selección automática del tipo de gráfico, columnas para los ejes x e y, columna de agrupación, agregación, ordenación, paleta, tema, rejilla, leyenda, tamaño y opacidad.
- Decodificación restringida por gramática que asegura el 100 % de especificaciones válidas.
- Ejecución en CPU y en navegador gracias a la exportación ONNX (float32 e int8).
- Soporte de dos idiomas: francés e inglés.
- No dispone de generación de texto libre, razonamiento, código, matemáticas, visión, audio, tool calling ni capacidades de agente; su alcance se limita a la tarea de especificación de gráficos.

## Casos de uso

- Generación automática de paneles de visualización en aplicaciones web: el modelo recibe el perfil estadístico de una tabla y devuelve la especificación del gráfico; un intérprete en el navegador renderiza la imagen con los datos reales, garantizando cifras exactas y una latencia muy baja al ejecutarse en ONNX.
- Herramientas de análisis exploratorio de datos (EDA) en notebooks: el modelo sugiere el gráfico adecuado para cada tabla sin que el analista tenga que elegir manualmente tipo, ejes y agregación, acelerando la inspección de datasets.
- Asistentes de business intelligence integrados en aplicaciones de escritorio: al ejecutarse en CPU, el modelo puede incrustarse en herramientas locales que generan visualizaciones a partir de tablas sin depender de servicios en la nube.
- Generación de informes automatizados: en pipelines que producen informes periódicos, el modelo decide la configuración visual de cada tabla y el intérprete inserta los gráficos con los datos exactos, evitando errores numéricos de un LLM.
- Prototipado de interfaces de visualización: desarrolladores que necesitan probar configuraciones de gráficos sobre datos sintéticos pueden usar el modelo para obtener especificaciones válidas de forma rápida y reproducible.
- Enseñanza y demostración de técnicas de decodificación restringida por gramática y decodificadores de punteros: el modelo sirve como ejemplo compacto y ejecutable en navegador de estas técnicas en un caso real de visualización.
- Filtrado y validación de configuraciones de gráficos: en un sistema que recibe propuestas de visualización, el modelo puede actuar como referencia para comprobar que una especificación es semánticamente razonable para un perfil de tabla dado.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre un conjunto de validación sintético:

| Metrica | Valor |
|---|---|
| Especificaciones semánticamente válidas (modelo) | 1,000 |
| Especificaciones semánticamente válidas (especificación aleatoria válida según la gramática) | 0,240 |
| Especificaciones semánticamente válidas (experto) | 0,966 |
| Acuerdo con el experto: tipo de gráfico | 0,58 |
| Acuerdo con el experto: columna x | 0,72 |
| Acuerdo con el experto: columna y | 0,55 |
| Acuerdo con el experto: columna de grupo | 0,80 |
| Renderizados exitosos | 0,96 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no cubre esas tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en float32 (5,1 M de parámetros) y aproximadamente 5-10 MB en int8; el modelo cabe holgadamente en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier tarjeta consumer (por ejemplo, RTX 3060 o superior) ejecuta el modelo sin problemas, aunque no es necesario.
- Cabe en GPU consumer: sí, en todas, y también en CPU y en navegador.
- Opciones de despliegue: ONNX Runtime (CPU, GPU o WebAssembly/WebGPU en navegador), integración en aplicaciones web mediante ONNX.js o similar; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato y tamaño.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo (5,1 M de parámetros) y la ejecución en ONNX, se espera una latencia muy baja en CPU, pero no se publican cifras concretas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (especificación de gráficos a partir de perfiles de tablas) en la información proporcionada. Los modelos de generación de código para visualización (por ejemplo, LLM generalistas que escriben código de matplotlib o Vega-Lite) difieren en enfoque, tamaño y garantías de validez, pero no se dispone de datos comparativos publicados para este modelo concreto.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChartMind-5M | 5,1 M | no disponible | Especificación de gráficos con decodificación restringida por gramática | Apache 2.0 | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente con datos sintéticos; el techo de calidad está limitado por el experto basado en reglas que generó las anotaciones.
- Varios gráficos pueden ser válidos para una misma tabla, por lo que el acuerdo exacto con el experto (0,58 en tipo de gráfico, 0,55 en columna y) es una cota inferior de la calidad y no refleja necesariamente errores.
- El acuerdo con el experto en la columna y (0,55) es el más bajo de los cuatro campos evaluados, lo que indica mayor incertidumbre en la selección del eje y.
- Solo soporta francés e inglés; no hay soporte documentado de otros idiomas.
- El modelo no genera texto libre ni código, y no debe usarse para tareas fuera de la especificación de gráficos.
- No se especifican sesgos conocidos ni riesgos de alucinación numérica, ya que el modelo nunca recibe los valores brutos y el renderizado se hace con datos reales; el riesgo se limita a especificaciones de visualización poco adecuadas.
- La licencia Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de cambios.
- No se publican datos de latencia, throughput ni tamaño de contexto, lo que dificulta estimar el rendimiento en producción sin pruebas propias.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los pesos pueden no estar disponibles o que la información de metadatos está incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/Tom09S/ChartMind-5M

# sahiljangra12/sahil-lab-data-ai-1.5b

## Resumen

Sahil Lab Data AI 1.5B es un modelo de lenguaje de 1.500 millones de parámetros desarrollado por Sahil Lab, obtenido mediante ajuste fino con LoRA de Qwen/Qwen2.5-1.5B-Instruct (licencia Apache 2.0). Su propósito es responder preguntas sobre tablas de datos aportadas por el usuario directamente en el navegador, sin enviar el fichero a ningún servidor, gracias a su integración con WebLLM sobre WebGPU.

El modelo está especializado en análisis de datos tabulares y utiliza un esquema de tool calling con cuatro herramientas (`aggregate`, `get_rows`, `run_test` y `show_chart`) para obtener cifras y copiarlas en la respuesta; la aplicación verifica cada cifra contra lo devuelto por las herramientas. Se entrenó únicamente con ejemplos generados por código cuyas respuestas están calculadas, lo que garantiza etiquetas correctas y evita el uso de datos de visitantes o salidas de otros modelos.

Su relevancia radica en que demuestra que un modelo de 1.5B cuantizado a 4 bits puede ejecutarse en el navegador del usuario con WebGPU y resolver tareas analíticas estructuradas con alta fiabilidad en el conjunto de evaluación del propio autor, aunque carece de validación independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.500 millones (1.5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits (q4f16_1) para WebGPU |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC-LLM (compatible con WebLLM / WebGPU) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only de 1.5B parámetros. Sobre esa base se aplicó un ajuste fino con LoRA y posteriormente se cuantizó a 4 bits en el formato `q4f16_1` para su ejecución en WebGPU mediante MLC-LLM y WebLLM. La versión publicada es `v202612170212`, entrenada el 17 de diciembre de 2026.

El entrenamiento se realizó exclusivamente con 5.488 conversaciones sintéticas generadas por código, cuyas respuestas están calculadas programáticamente, de modo que todas las etiquetas son correctas. No se menciona el uso de RLHF, DPO ni datos de terceros. La innovación principal es el esquema de tool calling: el modelo solicita cifras a las herramientas del estudio (`aggregate`, `get_rows`, `run_test`, `show_chart`) y copia los resultados, con verificación posterior por parte de la aplicación. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición detallada del dataset.

## Capacidades

- Generación de texto orientada a preguntas y respuestas sobre tablas de datos.
- Tool calling / function calling con cuatro herramientas: `aggregate`, `get_rows`, `run_test` y `show_chart`.
- Análisis estadístico básico: comparación de grupos mediante t-test y ANOVA.
- Cálculo de figuras agregadas: total, media, mediana, mínimo, máximo.
- Conteo de filas, selección de filas destacadas (top y bottom), detección de tendencias temporales y relación entre columnas.
- Preguntas de dos pasos (razonamiento multi-paso dentro del dominio tabular).
- Detección de columnas inexistentes y respuesta explícita cuando una columna no está presente.
- Generación de gráficos a través de la herramienta `show_chart`.
- Ejecución local en navegador mediante WebLLM y WebGPU, sin envío de datos al servidor.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento explícito, visión o audio: no disponibles.

## Casos de uso

- Análisis exploratorio en el navegador: el usuario carga un CSV y pregunta por totales, medias o medianas; el modelo invoca `aggregate` y devuelve cifras verificadas, manteniendo el fichero en el dispositivo.
- Comparación de grupos en estudios pequeños: preguntas del tipo "¿difieren estos dos grupos?" se resuelven con `run_test` (t-test o ANOVA) y el modelo interpreta el resultado.
- Generación de gráficos bajo demanda: el modelo llama a `show_chart` para producir visualizaciones a partir de columnas seleccionadas, útil en cuadros de mando ligeros sin backend.
- Detección de tendencias temporales: análisis de series con preguntas sobre evolución por fecha, adecuado para informes rápidos sobre datos de ventas o métricas internas.
- Preguntas de dos pasos sobre tablas: por ejemplo, filtrar filas y luego agregar, lo que el modelo resuelve encadenando `get_rows` y `aggregate`.
- Asistente de datos embebido en aplicaciones web: integración vía WebLLM para ofrecer un chat analítico sin coste de servidor ni exposición de datos personales.
- Validación de columnas en formularios de carga: el modelo indica cuándo una columna solicitada no existe, útil para guiar al usuario antes de ejecutar análisis.

## Benchmarks y rendimiento

El autor publica un examen propio de 900 preguntas sobre tablas y formulaciones no vistas en entrenamiento, con un tercio sobre tipos de tabla no vistos. No se trata de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que los resultados no son comparables con evaluaciones externas.

| Habilidad | Pruebas | Aprobadas | Modelo base | En uso en el estudio |
|---|---|---|---|---|
| Gráficos | 107 | 100% | 3% | Sí |
| Diferencia entre grupos (t-test, ANOVA) | 98 | 99% | 0% | Sí |
| Conteo de filas | 68 | 100% | 0% | Sí |
| Figuras por grupo | 149 | 99% | 0% | Sí |
| Columna inexistente | 49 | 100% | 6% | No aún |
| Relación entre columnas | 89 | 100% | 0% | Sí |
| Figuras simples (total, media, mediana, mínimo, máximo) | 120 | 100% | 0% | Sí |
| Filas top y bottom | 81 | 99% | 7% | Sí |
| Tendencias temporales | 55 | 100% | 0% | Sí |
| Preguntas de dos pasos | 84 | 99% | 0% | Sí |

Resultado global: 100% de aprobado frente al 1% del modelo base sin entrenar. Una habilidad se considera graduada cuando supera el 90% en al menos 20 preguntas de prueba y mejora al modelo base; solo las habilidades graduadas se responden con este modelo, y el resto se deriva a un modelo alojado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con cuantización de 4 bits y 1.5B parámetros, el peso ocupa aproximadamente 0,9 GB (tamaño del repositorio), por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con soporte WebGPU para el despliegue en navegador (integrada o dedicada); para servidor, A100, H100 o RTX 4090 son sobredimensionadas para este tamaño.
- Cabe en GPU de consumo: sí, en cualquier GPU moderna con WebGPU; también en GPUs integradas recientes.
- Opciones de despliegue: WebLLM (navegador, WebGPU), MLC-LLM; no se indica soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sahil Lab Data AI 1.5B | 1.5B | No disponible | 100% en examen propio (900 preguntas) | Apache 2.0 | Hugging Face, MLC-LLM |
| Qwen2.5-1.5B-Instruct | 1.5B | No disponible en esta ficha | 1% en el examen propio del autor | Apache 2.0 | Hugging Face |
| Otros modelos de análisis tabular de 1-2B | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa publicada es frente al modelo base Qwen2.5-1.5B-Instruct, donde el ajuste fino eleva la tasa de acierto del 1% al 100% en el examen propio. No se dispone de comparativas con otros modelos especializados en análisis de datos.

## Limitaciones y advertencias

- El rendimiento se ha medido únicamente con el examen propio del autor; no hay evaluación independiente ni benchmarks estándar.
- El entrenamiento usa exclusivamente ejemplos sintéticos generados por código; el comportamiento ante tablas reales sucias, con valores faltantes o formatos heterogéneos, no está documentado.
- Solo responde habilidades "graduadas"; el resto de consultas se derivan a un modelo alojado, por lo que la cobertura funcional es limitada.
- La longitud de contexto no está especificada, lo que impide garantizar el manejo de tablas grandes.
- Los idiomas soportados no están documentados; se desconoce si mantiene el multilingüismo de Qwen2.5.
- Riesgo de alucinación mitigado por la verificación de cifras contra las herramientas, pero no se describe el comportamiento cuando el modelo no invoca correctamente una herramienta.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base Qwen2.5-1.5B-Instruct impone sus propios términos que conviene revisar.
- El modelo está pensado para ejecutarse en navegador con WebGPU; el soporte en otros entornos de inferencia no está documentado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/sahiljangra12/sahil-lab-data-ai-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- WebLLM: https://github.com/mlc-ai/web-llm
- Sitio de Sahil Lab: https://sahiljangra12.github.io/
- Data AI Studio: https://sahiljangra12.github.io/data-ai-studio/
- Código y generador de datos: https://github.com/sahiljangra12/sahiljangra12.github.io/tree/main/tools/sahil-lab-data-ai

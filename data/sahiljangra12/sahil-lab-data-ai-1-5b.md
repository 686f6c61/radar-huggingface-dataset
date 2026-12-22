# sahiljangra12/sahil-lab-data-ai-1.5b

## Resumen

Sahil Lab Data AI 1.5B es un ajuste fino (fine-tuning con LoRA) del modelo Qwen/Qwen2.5-1.5B-Instruct, desarrollado por Sahil Lab para su producto Data AI Studio. El modelo responde preguntas sobre tablas de datos introducidas por el visitante, ejecutándose íntegramente en el navegador mediante WebLLM y MLC-LLM, de modo que los ficheros del usuario nunca abandonan su dispositivo. Está orientado a análisis de datos conversacional (agregaciones, comparaciones entre grupos, tendencias, conteo de filas y generación de gráficos) y funciona como capa de enrutamiento hacia herramientas internas del estudio.

La arquitectura subyacente es un transformer denso de 1.543.714.304 parámetros (aproximadamente 1.5B), con cuantización de 4 bits en formato q4f16_1 para WebGPU. El modelo fue entrenado sobre 5.488 conversaciones sintéticas generadas por código, con respuestas calculadas programáticamente, lo que garantiza etiquetas correctas. Su relevancia actual radica en ser un ejemplo de modelo pequeño, cuantizado y desplegable en cliente, con soporte de tool calling y un protocolo de verificación de cifras frente a los resultados devueltos por las herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen2.5-1.5B-Instruct), ajuste fino con LoRA |
| Parametros totales | 1.543.714.304 (~1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | q4f16_1 (4 bits, WebGPU); repositorio con formatos GGUF y MLC-LLM |
| Idiomas soportados | No disponibles en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | MLC-LLM (q4f16_1) y GGUF |
| Tamano del repositorio | 2.6 GB |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Version | v202612201348 (entrenado el 2026-12-21) |
| Libreria | mlc-llm |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer denso de 1.5B parámetros con licencia Apache 2.0, y se ajusta mediante LoRA sobre 5.488 conversaciones sintéticas elaboradas por código. Las respuestas de entrenamiento se calculan programáticamente sobre tablas inventadas y tablas públicas reales (documentadas en real/SOURCES.md), de modo que todas las etiquetas son correctas y no provienen de salidas de otro modelo comercial ni de datos de visitantes. Posteriormente el modelo se cuantiza a 4 bits en formato q4f16_1 para su ejecución en WebGPU a través de WebLLM.

El flujo de inferencia está diseñado para el uso de herramientas: el modelo pide cifras al estudio mediante llamadas a `aggregate`, `get_rows`, `run_test` y `show_chart`, y copia los resultados. El propio estudio verifica cada cifra de la respuesta contra lo devuelto por las herramientas, lo que reduce el riesgo de alucinación numérica. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional orientada a preguntas sobre tablas de datos.
- Tool calling / function calling para invocar herramientas del estudio (`aggregate`, `get_rows`, `run_test`, `show_chart`).
- Razonamiento multi-paso (preguntas de dos pasos: 97% de acierto en el examen del autor).
- Análisis estadístico básico: comparación de grupos mediante t-test y ANOVA.
- Conteo de filas, agregaciones (total, media, mediana, mínimo, máximo), figuras por grupo, tendencias temporales y detección de relación entre columnas.
- Generación de gráficos mediante la herramienta `show_chart`.
- Detección de columnas inexistentes ("saying when a column is not there": 99%).
- Ejecución en navegador mediante WebLLM/WebGPU, sin envío de datos a servidores.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis exploratorio de datos en el navegador: el visitante sube un CSV y el modelo responde preguntas como "¿cuál es la media de ventas por región?" invocando `aggregate` y copiando el resultado, sin que el fichero salga del dispositivo.
- Comparación estadística entre grupos: el modelo llama a `run_test` para ejecutar t-test o ANOVA y devuelve la interpretación; adecuado para usuarios no técnicos que necesitan contrastar hipótesis sobre sus tablas.
- Generación de gráficos bajo demanda: mediante `show_chart`, el modelo produce visualizaciones a partir de columnas seleccionadas, integrándose en el flujo de Data AI Studio.
- Detección de tendencias temporales: con un 99% de acierto en el examen del autor, responde a preguntas del tipo "¿cómo ha evolucionado X a lo largo del tiempo?" sobre series con fecha.
- Asistente de preguntas de dos pasos: resuelve consultas compuestas (por ejemplo, filtrar y luego agregar) con un 97% de acierto, útil en interfaces conversacionales de análisis.
- Enrutamiento y verificación de respuestas: integrado en un pipeline donde el estudio valida cada cifra frente a la salida de las herramientas, sirve como capa de control de calidad antes de mostrar respuestas al usuario.
- Aplicaciones web sin backend: gracias a la cuantización q4f16_1 y a WebLLM, puede desplegarse como asistente de análisis en páginas estáticas o entornos con requisitos de privacidad estrictos.

## Benchmarks y rendimiento

El autor publica un examen de 1.300 preguntas sobre tablas y formulaciones no vistas en entrenamiento, un tercio sobre tipos de tabla también no vistos. Resultado global: 96% de acierto frente al 2% del modelo base sin entrenar.

| Habilidad | Tests | Acierto | Modelo base | En uso en el estudio |
|---|---|---|---|---|
| Graficos | 138 | 98% | 1% | Si |
| Comparacion de grupos (t-test, ANOVA) | 101 | 98% | 0% | Si |
| Conteo de filas | 135 | 100% | 0% | Si |
| Cifras por grupo | 142 | 94% | 0% | Si |
| Deteccion de columna inexistente | 153 | 99% | 8% | Si |
| Relacion entre columnas | 138 | 100% | 0% | Si |
| Cifras simples (total, media, mediana, minimo, maximo) | 134 | 87% | 0% | No aun |
| Filas superiores e inferiores | 142 | 94% | 9% | No aun |
| Tendencias temporales | 103 | 99% | 0% | Si |
| Preguntas de dos pasos | 114 | 97% | 0% | Si |

Criterio de graduación del autor: una habilidad se considera apta si supera el 90% en al menos 20 preguntas no vistas, el 85% en al menos 10 preguntas sobre tablas públicas reales no entrenadas, y mejora al modelo base. Solo las habilidades graduadas se responden con este modelo; el resto se delega a IA alojada o al lector integrado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con pesos cuantizados a 4 bits (q4f16_1) y ~1.5B parámetros, la huella ronda los 0.8-1.0 GB, más overhead de contexto y KV cache.
- GPU recomendadas: no disponibles en la información proporcionada. Al ejecutarse vía WebGPU, requiere un navegador con WebGPU habilitado y una GPU compatible (integrada o dedicada).
- Cabe en GPU consumer: sí, por tamaño; la ejecución en navegador depende de la disponibilidad de WebGPU en el dispositivo.
- Opciones de despliegue: WebLLM (navegador, WebGPU), MLC-LLM, llama.cpp/Ollama mediante los pesos GGUF del repositorio. vLLM y TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Sahil Lab Data AI 1.5B | ~1.5B (denso) | No disponible | Apache 2.0 | Hugging Face, MLC-LLM/GGUF | Fine-tuning de Qwen2.5-1.5B-Instruct para análisis de datos y tool calling en navegador |
| Qwen/Qwen2.5-1.5B-Instruct | ~1.5B (denso) | No disponible en la informacion | Apache 2.0 | Hugging Face | Modelo base; 2% en el examen del autor frente al 96% del ajustado |
| Qwen2.5-3B-Instruct | ~3B (denso) | No disponible en la informacion | Apache 2.0 | Hugging Face | Alternativa de mayor tamaño de la misma familia; no evaluada en el examen del autor |
| Modelos de análisis tabular especializados | No disponible | No disponible | No disponible | No disponible | No se dispone de comparativas publicadas en la información proporcionada |

## Limitaciones y advertencias

- El examen del autor es propio y no ha sido replicado de forma independiente; los porcentajes deben interpretarse con cautela.
- Las habilidades de "cifras simples" (87%) y "filas superiores e inferiores" (94%) no están aún en uso en el estudio, lo que indica que el autor no las considera suficientemente fiables para producción.
- Riesgo de alucinación numérica: mitigado parcialmente por la verificación de cifras contra las herramientas, pero depende de que el pipeline de verificación esté correctamente implementado.
- El modelo está entrenado específicamente para el protocolo de herramientas del estudio (`aggregate`, `get_rows`, `run_test`, `show_chart`); fuera de ese entorno, su comportamiento en tool calling puede degradarse.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre conversaciones sintéticas en un idioma no especificado.
- Longitud de contexto no disponible; el rendimiento en tablas grandes o conversaciones largas no está caracterizado.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct impone sus propios términos (también Apache 2.0).
- Solo 243 descargas y 0 likes en el momento de la consulta; validación comunitaria muy limitada.
- La fecha de creación (2026-12-17) y de entrenamiento (2026-12-21) son posteriores a la fecha de la consulta, lo que sugiere metadatos inconsistentes o futuros; conviene verificarlos antes de usar el artefacto en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahiljangra12/sahil-lab-data-ai-1.5b
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- WebLLM: https://github.com/mlc-ai/web-llm
- Sahil Lab: https://sahiljangra12.github.io/
- Data AI Studio: https://sahiljangra12.github.io/data-ai-studio/
- Codigo y generador de datos: https://github.com/sahiljangra12/sahiljangra12.github.io/tree/main/tools/sahil-lab-data-ai

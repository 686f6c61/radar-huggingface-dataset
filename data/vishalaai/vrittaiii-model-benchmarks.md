# vishalaai/vrittaiii-model-benchmarks

## Resumen

El repositorio `vishalaai/vrittaiii-model-benchmarks` no es un modelo de lenguaje, sino un conjunto de datos y utilidades de evaluación: una batería de 30 preguntas repartidas en 8 categorías diseñada para puntuar modelos pequeños (por debajo de 1.200 millones de parámetros). El autor, `vishalaai`, lo publica en Hugging Face junto con un archivo `scores.csv` y dos scripts de arnés de evaluación (`_bench-server.mjs` basado en llama.cpp y `_kiwi-test.mjs` con un motor WASM propio).

La relevancia del recurso es metodológica: propone una rúbrica de puntuación explícita (0 = incorrecto o ininteligible, 1 = parcial o vago, 2 = correcto) y advierte de que la procedencia del archivo GGUF importa, recomendando verificar el tokenizador antes de ejecutar cualquier comparativa. Esto responde a un problema real en la evaluación de modelos pequeños: las diferencias de tokenizador y de cuantización pueden alterar los resultados más que el propio modelo.

No se dispone de información sobre arquitectura, tamaño, contexto, licencia ni idiomas, ya que el repositorio no describe un modelo concreto sino un protocolo de benchmark. La información disponible es muy escasa y se limita a la model card citada y a los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio de benchmark, no de modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el benchmark está pensado para evaluar modelos GGUF de distinta cuantización) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (incluye scripts `.mjs` y `scores.csv`) |

## Arquitectura y entrenamiento

No aplica en el sentido habitual: el repositorio no contiene pesos ni un proceso de entrenamiento. Lo que contiene es un protocolo de evaluación compuesto por 30 preguntas en 8 categorías, con una escala de puntuación discreta de tres niveles (0, 1, 2) y un archivo `scores.csv` con los resultados obtenidos por distintos modelos candidatos.

El arnés de evaluación se apoya en dos implementaciones: `_bench-server.mjs`, que invoca el endpoint `/completion` de llama.cpp con prompts en formato ChatML, y `_kiwi-test.mjs`, que ejecuta las pruebas mediante un motor WASM propio denominado «blazingkiwi». La model card incide en que la procedencia del GGUF condiciona el resultado y recomienda verificar el tokenizador antes de comparar, lo que sugiere que el autor ha detectado discrepancias atribuibles a tokenizadores mal etiquetados en repositorios de terceros.

## Capacidades

- Evaluación comparativa de modelos con menos de 1.200 millones de parámetros.
- Clasificación de respuestas en tres niveles de calidad (incorrecto/ininteligible, parcial/vago, correcto).
- Cobertura de 8 categorías de preguntas (las categorías concretas no están detalladas en la información disponible).
- Ejecución mediante llama.cpp con prompts ChatML.
- Ejecución mediante un motor WASM propio («blazingkiwi»).
- Registro de resultados en formato CSV (`scores.csv`).
- Verificación de tokenizadores en archivos GGUF antes de la evaluación.
- No dispone de capacidades de generación, razonamiento, visión, tool calling ni agentes, al no ser un modelo.

## Casos de uso

- Selección de modelos pequeños para despliegue en dispositivo: el benchmark permite comparar candidatos por debajo de 1.200 millones de parámetros con una rúbrica homogénea antes de elegir cuál integrar en una aplicación móvil o de escritorio.
- Auditoría de repositorios GGUF de terceros: la advertencia sobre la procedencia del GGUF y la verificación del tokenizador sirven para detectar conversiones defectuosas que degradan la calidad de las respuestas.
- Evaluación reproducible en CI: los scripts `.mjs` pueden integrarse en un pipeline que ejecute la batería de 30 preguntas tras cada nueva conversión o cuantización y compare el `scores.csv` resultante.
- Comparativa entre motores de inferencia: al ofrecer dos arneses (llama.cpp y el motor WASM propio), permite medir si las diferencias de puntuación provienen del modelo o del runtime.
- Investigación sobre evaluación de modelos diminutos: la rúbrica de tres niveles y las 8 categorías sirven como base para estudios sobre fiabilidad de benchmarks en el rango sub-1.2B, donde las métricas automáticas suelen ser ruidosas.
- Validación de cuantizaciones: al puntuar modelos GGUF de distinta precisión con las mismas 30 preguntas, se puede cuantificar la pérdida de calidad asociada a cada nivel de cuantización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio referencia un archivo `scores.csv` con las puntuaciones, pero su contenido no se ha incluido en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al evaluar modelos de menos de 1.200 millones de parámetros, cabría esperar requisitos moderados, pero no se especifican cifras.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: llama.cpp (endpoint `/completion` con prompts ChatML) y el motor WASM propio del autor («blazingkiwi»).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros repositorios de benchmarks comparables para modelos sub-1.2B.

## Limitaciones y advertencias

- El repositorio no contiene un modelo: no debe interpretarse como una ficha de pesos descargables.
- La batería de evaluación es muy reducida (30 preguntas), lo que limita la significación estadística de las diferencias entre modelos.
- La puntuación es subjetiva en el nivel intermedio (1 = parcial/vago), lo que introduce variabilidad entre evaluadores.
- La model card advierte explícitamente de que la procedencia del GGUF importa y de que hay que verificar el tokenizador; ignorar esta advertencia invalida las comparativas.
- No se especifica la licencia, por lo que el uso comercial del benchmark y de los scripts no está claro.
- No se detallan las 8 categorías de preguntas ni el contenido de `scores.csv` en la información disponible.
- El repositorio registra 0 descargas y 0 «likes» en el momento de la consulta, sin evidencia de validación por parte de la comunidad.
- Las fechas de creación y actualización (diciembre de 2026) son posteriores a la fecha habitual de consulta, lo que conviene verificar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vishalaai/vrittaiii-model-benchmarks
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

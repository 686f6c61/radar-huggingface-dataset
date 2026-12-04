# OmniJev/OneJev1.7g-31B-GGUF

## Resumen

OneJev1.7g-31B es un modelo de decisión de "sistema uno" desarrollado por OmniJev, construido sobre google/gemma-4-31B-it. A diferencia de un modelo generativo conversacional, recibe un texto de estado junto con un conjunto de preguntas tipadas y devuelve, en un único forward pass, una probabilidad calibrada para cada opción de respuesta. El repositorio documentado aquí contiene exclusivamente los pesos en formato GGUF para su uso con llama.cpp.

El modelo resuelve el problema de la clasificación y puntuación estructurada con incertidumbre calibrada, evitando el bucle de generación autoregresiva. Soporta tres tipos de pregunta: binaria sí/no (noul), elección entre opciones (choice) y puntuación ordinal (score). Esta aproximación es relevante para pipelines de enrutamiento, triaje y toma de decisiones donde la latencia y la calibración importan más que la generación libre de texto.

Con 30.697.345.596 parámetros totales (aproximadamente 30,7 mil millones) y un contexto servido de 32.768 tokens en los ejemplos de despliegue, el modelo se distribuye bajo licencia Apache 2.0. La cuantización Q4_K_M obtiene una puntuación de 71,50 en Decision Index 0.3 frente a 71,82 de los pesos originales, lo que indica una degradación mínima por cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-31B-it); modelo de decisión con cabeza de clasificación calibrada |
| Parametros totales | 30.697.345.596 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de llama-server; máximo no confirmado) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, IQ3_M (Q4_K_M e IQ3_M con importance matrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo base en safetensors) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it y se adapta como modelo de decisión de sistema uno: en lugar de generar tokens de forma autoregresiva, procesa el estado y las preguntas en un solo forward pass y emite probabilidades por opción. El repositorio no detalla la composición del dataset de entrenamiento, el número de tokens ni si se emplearon técnicas de RLHF o DPO; esa información no está disponible en la documentación proporcionada.

La innovación principal es la interfaz de decisión tipada (noul, choice, score) con calibración explícita, servida mediante un endpoint `/v1/systemone` en llama-server. La conversión a GGUF se realizó con un commit concreto de llama.cpp (436d7e8) y un parche incluido en `patches/omnijev-onejev.patch`, necesario para que llama.cpp interprete el tipo de decisión del modelo. Las cuantizaciones Q4_K_M e IQ3_M emplean una importance matrix calculada sobre los prompts de entrenamiento de OneJev.

## Capacidades

- Clasificación binaria calibrada (tipo noul): devuelve la probabilidad de "sí" para una afirmación dada.
- Elección entre opciones (tipo choice): devuelve una distribución de probabilidad sobre un conjunto de criterios definidos.
- Puntuación ordinal (tipo score): devuelve el nivel esperado sobre una escala de criterios ordenados.
- Decisión en un único forward pass, sin generación autoregresiva de texto.
- Procesamiento de estado textual junto con múltiples preguntas tipadas en una misma petición.
- Servicio mediante API compatible con el endpoint `/v1/systemone` de llama-server.
- Integración desde Python o cualquier cliente HTTP mediante JSON.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Triaje de tickets de soporte: enviar el texto del ticket como estado y preguntas de tipo choice para asignar equipo (facturación, técnico, envío, ventas) y de tipo score para estimar urgencia, obteniendo probabilidades directamente utilizables para enrutamiento.
- Detección de fraude o abuso: usar preguntas noul sobre afirmaciones concretas ("el pedido parece fraudulento") para obtener una probabilidad calibrada que alimente reglas de negocio con umbrales ajustables.
- Moderación de contenido: clasificar textos con preguntas de tipo choice sobre categorías de riesgo y score sobre severidad, aprovechando la calibración para priorizar revisiones humanas.
- Enrutamiento de consultas en atención al cliente: decidir en un solo paso si una consulta requiere agente humano, bot o derivación a otro departamento, con latencia baja al evitar generación de texto.
- Puntuación de leads o riesgo crediticio simplificado: aplicar preguntas de tipo score sobre criterios ordinales para obtener un nivel esperado por caso.
- Evaluación automática de respuestas: puntuar la calidad, relevancia o toxicidad de un texto mediante preguntas tipadas, útil en pipelines de control de calidad.
- Clasificación por lotes de documentos: procesar grandes volúmenes de texto con el modelo cuantizado IQ3_M (14,4 GB) en hardware modesto, manteniendo un 97,0% de coincidencia en la respuesta principal frente a los pesos originales.

## Benchmarks y rendimiento

| Metrica | OneJev1.7g-31B (original) | Q4_K_M (GGUF) |
|---|---|---|
| Decision Index 0.3 (37 benchmarks, 140.178 peticiones) | 71,82 | 71,50 |

| Cuantizacion | Tamano | Coincidencia con la respuesta principal del original |
|---|---|---|
| Q8_0 | 32,6 GB | 99,2% |
| Q4_K_M | 18,7 GB | 97,5% |
| IQ3_M | 14,4 GB | 97,0% |

La comparación de coincidencia se realizó sobre 2.197 preguntas de 1.002 peticiones muestreadas de la parte pública de Decision Index 0.3, comparando llama-server con los pesos originales. No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 33 GB para Q8_0, 19 GB para Q4_K_M y 15 GB para IQ3_M, más overhead de contexto y del servidor.
- GPU recomendadas: A100 40/80 GB o H100 para Q8_0 con contexto completo; RTX 4090 (24 GB) para Q4_K_M; GPUs de 16 GB o superiores para IQ3_M.
- Cabe en GPU de consumo: Q4_K_M e IQ3_M en RTX 4090 y modelos con 16-24 GB de VRAM; Q8_0 requiere GPUs profesionales o múltiples GPU.
- Opciones de despliegue: llama.cpp (llama-server) con el parche `patches/omnijev-onejev.patch` sobre el commit 436d7e8; compilación con `-DGGML_CUDA=ON` para GPU o sin esa opción en Mac.
- Latencia y throughput: no disponibles en la información proporcionada; el diseño de un solo forward pass sugiere latencia inferior a la generación autoregresiva, pero no se aportan cifras.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (modelos de decisión calibrada de sistema uno) en la documentación proporcionada. Como referencia de su modelo base:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| OneJev1.7g-31B | 30,7 B | 32.768 (servido) | Apache 2.0 | Decisión calibrada en un forward pass |
| google/gemma-4-31B-it | no disponible | no disponible | no disponible en esta ficha | Generación conversacional instruct |

No disponible para el resto de alternativas de la categoría.

## Limitaciones y advertencias

- Modelo especializado en decisión y clasificación; no está diseñado para generación libre de texto conversacional.
- Requiere un parche específico de llama.cpp (commit 436d7e8) para interpretar el tipo de decisión; no funciona con versiones estándar sin aplicar el parche.
- La calibración de probabilidades puede degradarse fuera de la distribución de los prompts de entrenamiento; no se documentan evaluaciones de robustez.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de clasificaciones erróneas o mal calibradas en entradas ambiguas.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- La longitud máxima de contexto no está confirmada más allá de los 32.768 tokens del ejemplo de despliegue.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones heredadas del modelo base gemma-4-31B-it, no detalladas en esta ficha.
- No se documentan sesgos conocidos; la evaluación se limita a Decision Index 0.3.

## Enlaces

- Repositorio GGUF: https://huggingface.co/OmniJev/OneJev1.7g-31B-GGUF
- Pesos originales: https://huggingface.co/OmniJev/OneJev1.7g-31B
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Organización en Hugging Face: https://huggingface.co/OmniJev
- Repositorio GitHub: https://github.com/OmniJev/OneJev
- Sitio web: https://omnijev.github.io/OneJev/
- Licencia: https://github.com/OmniJev/OneJev/blob/main/LICENSE
- Decision Index 0.3: https://huggingface.co/spaces/multimodalart/jev-decision-index
- llama.cpp: https://github.com/ggml-org/llama.cpp

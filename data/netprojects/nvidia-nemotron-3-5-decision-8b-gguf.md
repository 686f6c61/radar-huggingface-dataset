# netprojects/NVIDIA-Nemotron-3.5-Decision-8B-GGUF

## Resumen

NVIDIA Nemotron 3.5 Decision 8B es un modelo de decisión de NVIDIA, exportado a GGUF por el usuario netprojects. A diferencia de un modelo conversacional, su función es responder preguntas estructuradas sobre un estado suministrado: devuelve decisiones de enrutamiento, probabilidades sí/no y puntuaciones acotadas de severidad. El checkpoint base es `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` y esta variante ofrece siete cuantizaciones listas para llama.cpp.

El modelo tiene 8.489.553.920 parámetros (aproximadamente 8,5 mil millones) y se ejecuta mediante un endpoint específico `/v1/systemone` en llama.cpp, que requiere una versión con soporte nativo para Nemotron Decision. La arquitectura, longitud de contexto y datos de entrenamiento no se detallan en la información disponible; la model card indica que se trata de un modelo de clasificación de texto y no de generación de chat.

Su relevancia práctica radica en que permite desplegar decisiones deterministas y con salida estructurada en local, con cuantizaciones desde 3,99 GB (Q2_K) hasta 16,99 GB (BF16), manteniendo la cabeza de salida en BF16 para preservar la fidelidad de las probabilidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 8.489.553.920 (aproximadamente 8,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 |
| Formato de pesos | GGUF (y BF16 de referencia) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna (transformer, MoE, SSM o híbrida), el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO. La model card no documenta detalles de entrenamiento ni innovaciones técnicas del checkpoint base.

El único detalle técnico relevante en la exportación es que las siete cuantizaciones conservan la cabeza de salida (output head) en BF16, lo que limita la deriva de las probabilidades de decisión respecto a la referencia. Según la verificación del autor, la mayor desviación absoluta de probabilidad sí/no frente al BF16 fue de 0,00001 en Q8_0, 0,00005 en Q6_K, 0,00013 en Q5_K_M, 0,0002 en Q4_K_M, 0,00058 en Q3_K_M y 0,00141 en Q2_K. La mayor desviación esperada de severidad fue de 0,0002 en una escala de 0 a 2 para Q4_K_M.

## Capacidades

- Responde preguntas estructuradas sobre un estado proporcionado (por ejemplo, un ticket de incidencia).
- Devuelve decisiones de enrutamiento (routing choices).
- Devuelve probabilidades sí/no para preguntas binarias.
- Devuelve puntuaciones acotadas de severidad (escala 0-2 en los ejemplos de verificación).
- Soporte de preguntas tipadas, como el tipo `noul` mostrado en el ejemplo de la model card.
- No es un modelo de chat completion; no está orientado a generación de texto libre ni a conversación multi-turno.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking.
- Capacidades multilingües: no disponible.

## Casos de uso

- Enrutamiento de incidencias en producción: el modelo recibe el texto de un ticket y decide si requiere atención inmediata o a qué categoría debe dirigirse, mediante el endpoint `/v1/systemone` y preguntas tipadas.
- Triaje de alertas con puntuación de severidad: se le pasa el estado de una alerta y devuelve una severidad acotada en una escala de 0 a 2, útil para ordenar colas de operaciones.
- Clasificación binaria con umbral configurable: las probabilidades sí/no permiten aplicar un cutoff (por ejemplo 0,50) y ajustar la sensibilidad según el coste de falsos positivos o negativos.
- Despliegue local en CPU con llama.cpp: las cuantizaciones Q2_K (3,99 GB) y Q3_K_M (4,88 GB) permiten ejecutar el modelo en equipos sin GPU dedicada, con la cabeza de salida en BF16.
- Servicios de decisión en entornos con requisitos de privacidad: al ejecutarse localmente con llama-server, el estado sensible (tickets, alertas) no sale del perímetro del sistema.
- Evaluación de políticas de decisión en pipelines automatizados: el endpoint devuelve salidas estructuradas y reproducibles, adecuadas para integrarse en flujos de CI/CD o en sistemas de reglas que necesitan una señal probabilística.
- Comparación de fidelidad entre cuantizaciones: los siete ficheros permiten medir la deriva de probabilidades frente al BF16 y elegir el compromiso entre tamaño y precisión para un caso concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye una prueba de humo (smoke test) de cuatro casos en CPU sobre `/v1/systemone`, que cubre elecciones de enrutamiento, probabilidades sí/no y puntuaciones acotadas de severidad. El autor advierte explícitamente de que este conjunto de fixtures no establece precisión en casos límite ni calibración general.

## Requisitos de hardware

- VRAM o memoria estimada según el fichero: BF16 16,99 GB; Q8_0 9,53 GB; Q6_K 7,61 GB; Q5_K_M 6,69 GB; Q4_K_M 5,83 GB; Q3_K_M 4,88 GB; Q2_K 3,99 GB.
- GPU recomendadas: no disponibles en la información proporcionada. El autor ejecutó la verificación en CPU.
- Cabe en GPU de consumo: las cuantizaciones Q4_K_M (5,83 GB) y superiores caben en GPUs con 8 GB o más de VRAM; Q2_K y Q3_K_M caben en GPUs de 6 GB. No se especifican modelos concretos.
- Opciones de despliegue: llama.cpp con `llama-server`, en una build en `441c2309d1ba6f28b2d493b23e308e68211c081c` o posterior compatible con soporte nativo de Nemotron Decision. No se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La categoría (modelo de decisión con salida estructurada) es específica y no se ofrecen alternativas ni métricas comparativas.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA Nemotron 3.5 Decision 8B (GGUF, netprojects) | 8,49B | no disponible | openmdw-1.1 | Hugging Face, llama.cpp |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de chat: no debe usarse para generación de texto libre ni conversación multi-turno.
- La verificación se limita a cuatro casos de prueba; no hay evidencia publicada de precisión en casos límite ni de calibración general.
- La deriva de probabilidades crece con la cuantización: hasta 0,00141 en Q2_K frente al BF16.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información disponible; el modelo responde sobre el estado suministrado, pero no se documenta su comportamiento ante estados ambiguos.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia openmdw-1.1: deben revisarse los términos de la licencia y las divulgaciones del modelo upstream de NVIDIA antes de uso comercial.
- Requiere una build de llama.cpp con soporte nativo de Nemotron Decision y el endpoint `/v1/systemone`; no funciona con el endpoint de chat estándar.
- El tamaño del repositorio es de 55,5 GB, lo que implica un coste de almacenamiento considerable si se descargan todas las cuantizaciones.

## Enlaces

- [Hugging Face: netprojects/NVIDIA-Nemotron-3.5-Decision-8B-GGUF](https://huggingface.co/netprojects/NVIDIA-Nemotron-3.5-Decision-8B-GGUF)
- [Checkpoint base BF16 de NVIDIA](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16/tree/23d5cfcfa6df559b92b1d4be81c7d980055f829e)
- [llama.cpp (build de referencia 441c2309d1ba6f28b2d493b23e308e68211c081c)](https://github.com/ggml-org/llama.cpp)
- Fichero de verificación `release-smoke.json`: incluido en el repositorio del modelo.

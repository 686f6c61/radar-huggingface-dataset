# reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT

## Resumen
Qwen3-1.7B-Distilled-30B-A3B-SFT es un modelo denso de 1.700 millones de parametros (2.031.739.904 pesos segun los metadatos del Hub) publicado por el usuario reaperdoesntknow, que parte de Qwen3-1.7B y lo entrena en dos fases: primero destila conocimiento de un profesor MoE de 30B (Qwen3-30B-A3B-Instruct-2507) sobre 6.122 muestras de razonamiento STEM con cadena de pensamiento, y despues aplica un ajuste supervisado (SFT) sobre datos de instrucciones legales. El resultado es un modelo pequeno orientado a dispositivos de borde (edge) con una columna vertebral de razonamiento estructurado.

El modelo es relevante porque propone una hipotesis concreta de entrenamiento: ensenar primero a razonar (destilacion) y despues sobre que razonar (SFT), de modo que el ajuste final aplique estructuras de razonamiento ya aprendidas a un dominio nuevo en lugar de memorizar plantillas. La licencia es Apache 2.0 y el unico idioma declarado es ingles. El repositorio ocupa 4,1 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso basado en Qwen3-1.7B (sin routing MoE en despliegue) |
| Parametros totales | 2.031.739.904 (aprox. 1,7B) |
| Parametros activos | No aplica (modelo denso; el profesor era MoE con unos 3B activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es un transformer denso derivado de Qwen3-1.7B. El entrenamiento se divide en dos etapas. En la etapa 1 (destilacion de conocimiento) el estudiante se destila desde Qwen3-30B-A3B-Instruct-2507, un MoE de 30B totales y unos 3B activos por token, sobre 6.122 muestras STEM de cadena de pensamiento procedentes de 12 datasets de 0xZee (fisica, algebra lineal, ecuaciones diferenciales, electromagnetismo, matematicas, ingenieria, mecanica clasica, mecanica teorica, calculo avanzado, fisica moderna, fisiologia y biologia molecular), con particion 95/5 (5.815 de entrenamiento y 307 de evaluacion), semilla 42, 1 epoca, batch efectivo 8, AdamW con weight decay 0,01, learning rate 1,5e-5 a 1e-6 con coseno y 30 pasos de warmup, clipping 1,0, temperatura 2,0 y precision bf16.

La funcion de perdida combina dos terminos: entropia cruzada ponderada por prueba (55%), que amplifica el peso de los tokens dentro de la region de derivacion entre "Proof:" y "Final Answer:" con un peso que decae linealmente de 2,5x a 1,5x, y divergencia KL de destilacion (45%) frente a las distribuciones del profesor a temperatura 2,0, escalada por T al cuadrado. La etapa 1 produce el checkpoint intermedio reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled. En la etapa 2 se aplica SFT con TRL SFTTrainer sobre Alignment-Lab-AI/Lawyer-Instruct (pares instruccion/respuesta de conceptos legales, analisis de casos e interpretacion estatutaria), tambien con particion 95/5, 1 epoca y batch efectivo 8 (2 x 4 de acumulacion de gradiente). Los hiperparametros restantes de la etapa 2 estan truncados en la model card.

## Capacidades
- Generacion de texto y razonamiento estructurado paso a paso en dominios STEM (fisica, matematicas, ingenieria, biologia) mediante derivaciones explicitas.
- Resolucion de problemas matematicos y fisicos con formato de prueba ("Problem:", "Proof:", "Final Answer:").
- Razonamiento legal e instrucciones en dominio juridico tras la etapa de SFT (analisis de casos, interpretacion de normas, conceptos legales).
- Inferencia logica, segun el dataset KK04/LogicInference_OA incluido en los metadatos.
- Seguimiento de instrucciones en formato "### Instruction:" / "### Response:".
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso
- Tutoria STEM en dispositivos de borde: con 1,7B de parametros y licencia Apache 2.0, el modelo puede ejecutarse en portatiles o mini-PC para generar derivaciones paso a paso de problemas de fisica y matematicas, manteniendo el formato de prueba aprendido en la destilacion.
- Asistente de resolucion de ejercicios universitarios: el sesgo de perdida ponderada por prueba favorece cadenas de derivacion correctas frente a respuestas plausibles pero mal justificadas, lo que es adecuado para generar soluciones explicadas en algebra lineal, ecuaciones diferenciales o mecanica.
- Generacion de explicaciones tecnicas en ingles para documentacion de ingenieria: el modelo puede estructurar derivaciones y justificaciones de calculos en un formato consistente de problema-prueba-respuesta.
- Prototipado de asistente legal en ingles: tras el SFT sobre Lawyer-Instruct, puede redactar analisis estructurados de conceptos legales y casos, util como primera capa en herramientas internas de revision documental.
- Filtrado y clasificacion de razonamientos en pipelines de datos: al estar entrenado para producir derivaciones estructuradas, puede usarse para generar cadenas de pensamiento sinteticas que alimenten otros procesos de destilacion o evaluacion.
- Despliegue en entornos con recursos limitados sin GPUs de datacenter: al ser un modelo denso de 1,7B sin overhead de routing MoE, simplifica la inferencia en CPU o GPU consumer frente al profesor de 30B.
- Base para ajuste fino adicional en dominios concretos: su columna vertebral de razonamiento destilado sirve como punto de partida para SFT en nuevos dominios con presupuestos de computo reducidos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita en la model card. Como referencia por tamano (1,7B de parametros, 2.031.739.904 pesos), en bf16/fp16 rondaria unos 4 GB de pesos, y en cuantizaciones de 8 y 4 bits aproximadamente 2 GB y 1 GB respectivamente; estas cifras son estimaciones basadas en el numero de parametros, no datos publicados.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: por tamano, si, en tarjetas con 4-8 GB de VRAM o superiores; no hay confirmacion del autor.
- Opciones de despliegue: no disponible en la informacion proporcionada (formato safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Distilled-30B-A3B-SFT | 1,7B (dense) | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |
| Qwen3-1.7B (base) | 1,7B | No disponible | No disponible en esta ficha | Apache 2.0 (segun Qwen3) | Hugging Face |
| Qwen3-30B-A3B-Instruct-2507 (profesor) | 30B totales, ~3B activos | No disponible | No disponible en esta ficha | Apache 2.0 (segun Qwen3) | Hugging Face |
| reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled (etapa 1) | 1,7B | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenarse solo en ingles y con datasets STEM y legales, es probable un sesgo hacia esos dominios y hacia el formato de respuesta ensenado.
- Riesgo de alucinacion: la model card no reporta evaluaciones de factualidad; en dominios legales y cientificos, las derivaciones plausibles pueden contener errores, especialmente con solo 6.122 muestras de destilacion y 1 epoca.
- Limitaciones de contexto o idioma: solo ingles declarado; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; no se indican restricciones adicionales.
- Caveats para produccion: la model card esta truncada en los hiperparametros de la etapa 2; no hay benchmarks, ni informacion de tool calling, ni de cuantizaciones; los metadatos muestran 816 descargas y 0 likes, lo que indica un modelo poco validado por la comunidad; el pipeline no esta declarado.
- El nombre del repositorio menciona "30B-A3B", pero el modelo desplegado es denso de 1,7B; no debe confundirse con el profesor MoE.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Modelo base (etapa 1): https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-STEM-Proof-Distilled
- Profesor de destilacion: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Dataset de SFT legal: https://huggingface.co/datasets/Alignment-Lab-AI/Lawyer-Instruct
- Documentacion de TRL SFTTrainer: https://huggingface.co/docs/trl/en/sft_trainer
- Autor de los datasets STEM: https://huggingface.co/0xZee

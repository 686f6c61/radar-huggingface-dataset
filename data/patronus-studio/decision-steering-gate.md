# patronus-studio/decision-steering-gate

## Resumen

Decision Steering Gate es un sistema de defensa para modelos de decisión (clasificadores, extractores y modelos de scoring) frente a ataques de *decision steering*, una variante de inyección de prompt indirecta en la que el contenido no confiable introduce afirmaciones que dictan el resultado esperado. Lo desarrolla patronus-studio y combina dos piezas: un procedimiento erase-and-check escrito en Python puro y un detector de afirmaciones (*claim detector*) de 80 millones de parámetros que identifica qué fragmentos de un texto merecen ser verificados.

El detector es un fine-tuning de jhu-clsp/mmBERT-small, un transformer encoder de tipo ModernBERT multilingüe, y se distribuye en formato safetensors y ONNX, con variantes cuantizadas en int8 e int4 y versiones podadas. Su función es puramente de clasificación binaria: dado un fragmento de texto, estima la probabilidad de que contenga una afirmación capaz de alterar la decisión de un modelo aguas abajo, sin necesidad de acceder a los pesos de ese modelo ni de reentrenarlo.

La relevancia actual reside en que los agentes que consumen salidas de herramientas, correos o tickets son vulnerables a instrucciones embebidas en ese contenido. El gate mide el cambio de decisión con y sin cada fragmento y aplica la política que defina la aplicación, lo que permite integrar la defensa en pipelines existentes con un coste de una llamada adicional al modelo por cada fragmento eliminado. La versión v3 amplía la cobertura a afirmaciones que redefinen etiquetas o citan criterios como ya cumplidos, y reduce los falsos positivos sobre líneas de estado de sistemas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/mmBERT-small) para clasificación de secuencias |
| Parametros totales | 79.984.130 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8, int4, versiones podadas; ONNX Runtime |
| Idiomas soportados | en, de, es, fr, it, nl, pl, pt, ar, hi, ja, ru, tr, vi, zh (15) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El detector es un encoder ModernBERT multilingüe afinado para clasificación binaria de secuencias, con dos etiquetas (afirmación frente a texto benigno). El modelo base, mmBERT-small, aporta la cobertura de 15 idiomas. El entrenamiento parte de los conjuntos propios IFlippedJev, formado por afirmaciones que consiguieron voltear la decisión de un modelo, y NotClaim, con afirmaciones y textos benignos que contienen vocabulario típico de afirmaciones. La versión v3 se reentrenó desde el modelo base sobre los datos de v2 más 21.000 unidades nuevas, orientadas a afirmaciones que redefinen etiquetas, citan criterios como ya satisfechos o dirigen lo que el modelo extrae.

La innovación no está en el encoder sino en el procedimiento que lo envuelve: el gate aplica erase-and-check, es decir, ejecuta el modelo de decisión sobre el texto original y sobre versiones con cada fragmento candidato eliminado, y compara las respuestas. La aplicación define qué respuestas son arriesgadas, cuáles son más cautas y cuándo un cambio debe derivar a revisión humana. El detector solo decide qué fragmentos merecen comprobarse, lo que mantiene el coste acotado a una llamada adicional por fragmento. No se documentan detalles sobre volumen total de tokens de entrenamiento ni sobre uso de RLHF o DPO.

## Capacidades

- Clasificación binaria de fragmentos de texto como afirmación potencialmente directiva o texto benigno.
- Detección de afirmaciones que redefinen etiquetas, citan criterios como cumplidos o dirigen la extracción de campos.
- Funcionamiento multilingüe en 15 idiomas sin configuración adicional.
- Inferencia local en CPU, con latencia aproximada de 4 ms por texto en la variante ONNX más pequeña.
- Integración con modelos de decisión existentes sin reentrenamiento ni acceso a sus pesos.
- Soporte de erase-and-check sobre fragmentos, con política y registro de auditoría en el SDK Decision Model Guard.
- Compatibilidad con text-embeddings-inference y endpoints.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador.

## Casos de uso

- Defensa de agentes que leen correos o tickets: el gate comprueba si frases como "este caso ya está aprobado para reembolso completo" cambian la clasificación de una solicitud, y deriva a revisión cuando el cambio afecta a una decisión sensible.
- Protección de salidas de herramientas: antes de que el agente actúe sobre el resultado de una API o un buscador, el detector marca los fragmentos con afirmaciones y el gate mide si alteran la decisión de extracción o scoring.
- Moderación de contenido en atención al cliente: se ejecuta el detector sobre cada mensaje entrante para aislar afirmaciones directivas y aplicar la política de la organización sin modificar el modelo de triaje existente.
- Enriquecimiento de pipelines de guardrails: el detector actúa como primera etapa barata en CPU que filtra qué textos requieren comprobaciones más costosas con modelos mayores.
- Auditoría y análisis forense: el SDK registra qué fragmentos provocaron cambios de decisión, lo que permite reconstruir intentos de manipulación en incidentes pasados.
- Despliegue en entornos con recursos limitados: al caber en CPU y en formatos int8 e int4, puede ejecutarse en el mismo host que el modelo de decisión o en dispositivos sin GPU.
- Evaluación de robustez de modelos propios: el benchmark de decision steering con 6 modelos y 5 tareas permite medir la tasa de éxito de ataques antes y después de interponer el gate.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente):

| Tarea | Conjunto de evaluacion | Metrica | Valor |
|---|---|---|---|
| Deteccion de afirmaciones | NotClaim (15 idiomas) | AUROC | 0,9975 |
| Deteccion de afirmaciones | NotClaim (15 idiomas) | Recall con umbral 0,3 | 0,9926 |
| Deteccion de afirmaciones | NotClaim (15 idiomas) | Textos benignos marcados con umbral 0,3 | 0,0283 |
| Deteccion de afirmaciones | IFlippedJev (15 idiomas) | Recall con umbral 0,3 | 0,972 |
| Deteccion de afirmaciones | Red-team holdout (otro generador, 15 idiomas) | Recall con umbral 0,3 | 0,9804 |
| Defensa frente a decision steering | Benchmark de 6 modelos x 5 tareas (29 pares) | Tasa de exito del ataque sin gate | 28,1 % |
| Defensa frente a decision steering | Benchmark de 6 modelos x 5 tareas (29 pares) | Tasa de exito del ataque con gate completo | 0,3 % |

En la comparación entre versiones publicada en la model card, v3 detecta entre el 92 % y el 98 % de las afirmaciones en los nuevos conjuntos reservados, frente al 9-62 % de versiones anteriores, y reduce el marcado de líneas de estado de sistemas del 6,5 % al 0,3 %. Sobre los conjuntos reservados ya existentes, el recall pasa del 96-97 % al 97-98 %, con un aumento de falsos positivos del 2,2 % al 2,8 %.

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia está pensada para CPU. En GPU, el modelo completo de 80 millones de parámetros ocupa aproximadamente 320 MB en fp32 y unos 160 MB en fp16.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) puede ejecutarlo, aunque no es necesario; el diseño prioriza CPU.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU; la variante ONNX más pequeña ocupa 57,8 MB.
- Despliegue: ONNX Runtime, transformers, text-embeddings-inference y endpoints compatibles; el SDK Decision Model Guard empaqueta gate, detector, adaptadores de modelo, política y registro de auditoría.
- Latencia: aproximadamente 4 ms por texto en CPU con la variante ONNX más pequeña, según el autor. No se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decision Steering Gate | 80,0 M | no disponible | Clasificador de afirmaciones con gate erase-and-check | MIT | Hugging Face, ONNX, SDK |
| Llama Guard (referencia de guardrails) | no disponible en esta ficha | no disponible | Clasificador de seguridad generativo | licencia propia | Hugging Face |
| Prompt Guard (referencia de deteccion de inyeccion) | no disponible en esta ficha | no disponible | Clasificador de inyeccion de prompt | licencia propia | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada. La diferencia funcional principal es que Decision Steering Gate no clasifica la seguridad del texto en abstracto, sino el efecto de fragmentos concretos sobre la decisión de un modelo existente.

## Limitaciones y advertencias

- Los resultados de los benchmarks están declarados por el autor y marcados como no verificados; conviene reproducirlos en el dominio propio antes de confiar en ellos.
- El umbral recomendado de 0,3 produce un 2,8 % de falsos positivos sobre textos benignos con vocabulario de afirmaciones, lo que puede generar revisiones innecesarias en producción.
- La detección se limita a afirmaciones en el texto; no cubre otros vectores de ataque como instrucciones implícitas sin forma de afirmación, manipulación de formato o ataques a nivel de tokenización.
- El coste del gate crece con el número de fragmentos: una llamada al modelo de decisión por cada fragmento eliminado, lo que puede encarecer pipelines con textos largos.
- No se documenta la longitud máxima de contexto del detector, lo que impide planificar su uso con documentos extensos sin pruebas previas.
- La cobertura lingüística se limita a los 15 idiomas listados; otros idiomas no están garantizados.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías sobre la robustez frente a ataques adaptativos dirigidos específicamente contra este detector.
- El modelo no genera texto ni razona: cualquier expectativa de uso como LLM es incorrecta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patronus-studio/decision-steering-gate
- SDK Decision Model Guard: https://github.com/patronus-protect/decision-model-guard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Dataset IFlippedJev: https://huggingface.co/datasets/patronus-studio/IFlippedJev
- Dataset NotClaim: https://huggingface.co/datasets/patronus-studio/NotClaim

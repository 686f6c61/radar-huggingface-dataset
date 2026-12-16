# simg-un/semillero-systemone-2b

## Resumen

semillero-systemone-2b es un adaptador LoRA sobre Qwen/Qwen3.5-2B desarrollado por simg-un, disenado para tareas de clasificacion y decision tipada. El modelo recibe un estado en texto o JSON junto con preguntas de tres tipos (choice, noul y score) y devuelve probabilidades calibradas en una unica pasada, sin generar texto. Es relevante porque propone una interfaz estandarizada de "decisiones tipadas" compatible con APIs tipo System One, orientada a enrutado y scoring en produccion con un coste computacional bajo.

El adaptador tiene un tamano de repositorio de 0,1 GB y se distribuye bajo licencia Apache 2.0. Soporta ingles, espanol y portugues. No es un modelo de razonamiento ni de generacion libre: su proposito es clasificar, enrutar y puntuar con probabilidades calibradas, lo que lo hace adecuado para pipelines de decision automatizada donde se necesita una salida estructurada y una medida de confianza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen/Qwen3.5-2B) con adaptador LoRA r=16 en todas las capas lineales |
| Parametros totales | 2B (modelo base) + adaptador LoRA (tamano de repo 0,1 GB) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (requiere bf16, ~6 GB de VRAM) |
| Idiomas soportados | en, es, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 aplicado sobre todas las capas lineales de Qwen/Qwen3.5-2B. El entrenamiento consistio en una epoca con learning rate 1e-4, batch efectivo de 8 y scheduler cosine. La funcion de perdida combina entropia cruzada contra probabilidades suaves (provenientes de un teacher de eikos o de la fraccion de anotadores) junto con una perdida ordinal CRPS para las preguntas de tipo score.

La inferencia se realiza en una sola pasada por pregunta: se leen los logits de los codigos de opcion (A, B, C, etc.) en la posicion de respuesta. El archivo config.json fija temperaturas especificas por tipo de pregunta (choice: 1.57, noul: 1.07, score: 1.17), necesarias para evitar sobreconfianza en preguntas choice dificiles. Los datos de entrenamiento solo utilizan licencias permisivas y splits de train, segun el archivo NOTICE.md.

## Capacidades

- Clasificacion de tipo choice: seleccionar una opcion entre N con probabilidades calibradas.
- Decision binaria de tipo noul: responder si o no con probabilidad asociada.
- Puntuacion ordinal de tipo score: asignar un nivel dentro de una rubrica ordenada.
- Calibracion de confianza: el modelo devuelve probabilidades, no texto generado, con temperaturas ajustadas por tipo.
- Soporte multilingue en ingles, espanol y portugues.
- Interfaz compatible con APIs "System One" mediante peticiones JSON con estado y preguntas.
- No soporta tool calling, agentes, generacion de texto libre ni razonamiento multi-paso.

## Casos de uso

- Enrutado de tickets de soporte: el modelo recibe el texto del ticket como estado y preguntas de tipo choice para asignar departamento (facturacion, soporte, otro), noul para detectar solicitud de reembolso y score para estimar urgencia. La salida son probabilidades que permiten priorizar y enrutar sin generar texto.
- Clasificacion de correos entrantes: con un estado en JSON que incluya remitente, asunto y cuerpo, se pueden definir preguntas choice para categoria y noul para acciones como "requiere respuesta humana", aprovechando la calibracion para derivar casos inciertos.
- Moderacion de contenido: preguntas noul para detectar infracciones y score para graduar la severidad en una rubrica ordenada, con probabilidades que permiten fijar umbrales de decision.
- Puntuacion de leads comerciales: preguntas score sobre rubricas como presupuesto, urgencia e interes, con probabilidades calibradas para segmentar leads en niveles.
- Evaluacion de respuestas en pipelines de RLHF o anotacion: el modelo puede actuar como scorer de rubricas ordenadas sobre pares estado-respuesta, devolviendo niveles con confianza.
- Triaje de incidencias tecnicas: combinacion de choice para tipo de fallo y score para severidad, integrable en sistemas de monitorizacion que necesitan decisiones estructuradas y rapidas (~100-150 ms por pregunta en RTX 3060).
- Clasificacion multilingue en entornos de habla hispana y portuguesa: el modelo reporta 86.1 % en heldout de eikos-decisions (es 85.7 %, pt 87.6 %), lo que lo hace util para flujos de atencion al cliente en esos idiomas.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| OpenDecisions (scorer oficial) | Capability 66.7 (Intelligence 45.6, Calibration 87.8); 2352 de 2352 items predichos |
| Heldout de eikos-decisions (1191 items, familias no vistas) | 86.1 % (en 86.0 %, es 85.7 %, pt 87.6 %) |
| Holdout de Nimble (324 items) | 67.6 % |

Desglose de OpenDecisions por tipo:

| Tipo | Accuracy | Competence | Calibration |
|---|---|---|---|
| choice | 71.2 % | 62.1 | 86.3 |
| noul | 76.3 % | 49.4 | 88.7 |
| score | 56.3 % | 25.4 | 88.2 |

Referencia de la tabla de OpenDecisions (2026-10-15): Jev 1.13.0 80.1, Wald-4B 77.1, Jeff-1.0-Qwen-4B 67.7, SemIf (4B, sin entrenar) 58.9.

## Requisitos de hardware

- VRAM estimada: ~6 GB en bf16 segun la model card.
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM en bf16; la model card cita una RTX 3060 como referencia.
- Cabe en GPU consumer: si, en RTX 3060 y superiores con 6 GB o mas.
- Opciones de despliegue: el uso se realiza con torch, transformers, peft y numpy mediante el script predict.py; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia estimada: ~100-150 ms por pregunta en una RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | OpenDecisions Capability | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| semillero-systemone-2b | 2B + LoRA | no disponible | 66.7 | Apache 2.0 | Hugging Face (simg-un) |
| Jev 1.13.0 | no disponible | no disponible | 80.1 | no disponible | no disponible |
| Wald-4B | 4B | no disponible | 77.1 | no disponible | no disponible |
| Jeff-1.0-Qwen-4B | 4B | no disponible | 67.7 | no disponible | no disponible |
| SemIf (4B, sin entrenar) | 4B | no disponible | 58.9 | no disponible | no disponible |

Los datos de comparacion provienen de la tabla de referencia de OpenDecisions citada en la model card (2026-10-15). No se dispone de informacion adicional sobre contexto, licencia o disponibilidad de los modelos comparados.

## Limitaciones y advertencias

- Entrenado con una sola semilla, lo que limita la robustez estadistica de los resultados.
- Las temperaturas se ajustaron con el holdout de Nimble (324 items); OpenDecisions no se uso para ajustar nada, pero el conjunto de calibracion es pequeno.
- El tipo score es el mas debil (competence 25.4); no es fiable para aritmetica, conteo o fechas complejas.
- El espanol se evaluo principalmente en datos generados por LLM (eikos) y en solo 41 items de OpenDecisions.
- No es un modelo de razonamiento ni de generacion: no debe usarse para tareas conversacionales ni de generacion libre.
- Requiere aplicar las temperaturas de config.json; sin ellas el modelo es sobreconfiado en preguntas choice dificiles.
- No esta afiliado a TypeSafe AI ni a Jev, aunque use un formato de peticion compatible con APIs "System One".
- Riesgo de alucinacion en el sentido de clasificaciones erroneas con alta confianza si no se aplican las temperaturas calibradas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen/Qwen3.5-2B.

## Enlaces

- Hugging Face: https://huggingface.co/simg-un/semillero-systemone-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset OpenDecisions: https://huggingface.co/datasets/jgeuter/OpenDecisions

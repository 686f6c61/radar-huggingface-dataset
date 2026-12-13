# wendellperbar/serigy-banking77-ptbr-multi

## Resumen

Serigy · Banking77 PT-BR (3 sensores, 15 heads) es un comité de clasificación de intenciones para mensajes de atención al cliente bancaria en portugués de Brasil, construido sobre el dataset BANKING77 traducido (c2d-usp/banking77-pt-br). No es un modelo generativo al uso: es un conjunto de 15 cabezas de clasificación ligeras (entre 1,0 y 1,3 millones de parámetros cada una) que leen los estados ocultos de tres LLM congelados —Manacá-1B, S5-nano y Lumi-4B— y responden preguntas tipadas definidas por el usuario en forma de elección múltiple, escala ordenada o proposición booleana.

El modelo lo desarrolla wendellperbar y se distribuye bajo licencia Apache 2.0. Su propuesta diferencial es el paradigma "system one": el texto se procesa una sola vez por cada LLM y cada pregunta adicional sobre ese texto tiene un coste marginal casi nulo. Cada respuesta incluye métricas de `confidence` (para decidir) y `uncertainty` (para saber si las cabezas coinciden), lo que facilita la integración en pipelines con umbrales de derivación humana.

El repositorio solo contiene los pesos entrenados (~67 MB); los tres LLM base y el encoder MiniLM multilingüe se descargan de sus repositorios originales en la primera ejecución. El uso se realiza exclusivamente a través de la SDK `serigy` (PyPI), no mediante código de inferencia incluido en el repositorio. Con los tres sensores cargados simultáneamente se requieren ~21 GB en bf16, aunque existe una variante de un solo sensor (S5-nano) que ocupa 9,3 GB con precisión comparable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Comité de 15 cabezas de clasificación sobre estados ocultos de 3 LLM congelados (Manacá-1B, S5-nano, Lumi-4B) + encoder MiniLM multilingüe |
| Parametros totales | ~67 MB de pesos entrenados (15 cabezas de 1,0–1,3 M de parámetros cada una); los LLM base suman ~10,4 B de parámetros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | bf16 (por defecto en GPU), fp32 |
| Idiomas soportados | Portugués (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cabezas) + JSON de manifiesto; los LLM base en sus formatos originales |

## Arquitectura y entrenamiento

La arquitectura es un comité de clasificación de tipo "frozen LLM + heads": tres modelos de lenguaje congelados (Manacá-1B, S5-nano y Lumi-4B) procesan el mensaje de entrada y exponen sus estados ocultos; sobre cada uno se entrenan cinco cabezas ligeras (15 en total, con seeds 42–46), cada una especializada en responder una primitiva tipada (`Escolha`, `Indice`, `Verdadeiro`). Un encoder MiniLM multilingüe (paraphrase-multilingual-MiniLM-L12-v2) se emplea para procesar las instrucciones y opciones que escribe el usuario.

El entrenamiento se realizó sobre el dataset BANKING77 traducido al portugués de Brasil (c2d-usp/banking77-pt-br), con un banco de paráfrasis de instrucciones, claves y descripciones variadas, polaridad invertida y opción de escape. El modelo fue evaluado con formulaciones que no vio durante el entrenamiento. La innovación técnica principal es el paradigma "system one": una sola pasada de lectura por LLM sirve para responder múltiples preguntas tipadas, con coste marginal casi nulo por pregunta adicional. Cada respuesta incorpora `confidence` calibrada (mediante temperaturas registradas en `comite.json`) y `uncertainty` basada en cuantiles de referencia para medir el acuerdo entre cabezas.

## Capacidades

- Clasificación de intenciones bancarias en portugués: cinco categorías de asunto (tarjeta, transferencias y pagos, tasas y cobros, recarga y saldo, cuenta y registro).
- Preguntas tipadas definidas por el usuario: elección múltiple (`Escolha`, 2–6 opciones con claves y descripciones libres), escala ordenada (`Indice`, niveles ordenados) y proposición booleana (`Verdadero`).
- Calibración de confianza: cada respuesta incluye `confidence` y `uncertainty` para umbrales de decisión y derivación.
- Detección de urgencia: la primitiva `Indice` permite codificar niveles como duda de rutina, petición sin perjuicio, cliente bloqueado o importe erróneo, y posible fraude o pérdida.
- Opción de escape: la clave `nenhuma_das_anteriores` permite redirigir mensajes fuera de las cinco categorías conocidas.
- Procesamiento multi-pregunta eficiente: una lectura por LLM responde varias preguntas sobre el mismo texto.
- Salida JSON pública mediante `as_public_dict()`.
- No soporta tool calling, agentes, visión, audio ni generación de texto libre.

## Casos de uso

- Triaje de mensajes en atención al cliente bancaria: el modelo clasifica cada mensaje entrante en una de las cinco colas (tarjeta, pagos, tasas, recarga, cuenta) y asigna prioridad mediante `Indice`, permitiendo enrutar automáticamente miles de mensajes diarios con umbrales de confianza.
- Detección de posibles fraudes: la escala de urgencia con nivel superior "posible fraude o pérdida" y la primitiva `Verdadeiro` permiten marcar mensajes que mencionan compras no reconocidas o robo de tarjeta para revisión inmediata.
- Derivación humana selectiva: usando `uncertainty` como señal de desacuerdo entre cabezas, el sistema puede derivar a un agente humano solo los casos ambiguos, reduciendo la carga de revisión manual.
- Clasificación multi-etiqueta con preguntas encadenadas: sobre una misma lectura del mensaje se pueden lanzar varias preguntas (asunto, urgencia, si es solo una duda) con coste marginal casi nulo, algo útil en pipelines de alto volumen.
- Enrutamiento en sistemas de ticketing: integración en plataformas de soporte para asignar tickets a equipos y prioridades según las respuestas tipadas y su confianza calibrada.
- Filtrado previo en chatbots: antes de invocar un LLM generativo costoso, el comité clasifica la intención y decide si la consulta puede resolverse con respuestas predefinidas o requiere escalado.
- Análisis de cohortes de mensajes: procesamiento por lotes de históricos de soporte para etiquetar asuntos y urgencias y alimentar dashboards operativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el acierto del comité de tres sensores queda dentro del intervalo de confianza al 95 % del comité de un solo sensor (S5-nano), y que en la mayoría de usos el modelo de un sensor basta. No se proporcionan cifras concretas de accuracy, F1 ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada: ~21 GB en bf16 con los tres sensores cargados; ~42 GB en fp32. La variante de un solo sensor (S5-nano) requiere 9,3 GB.
- GPU recomendadas: GPU con 24 GB o más para el comité completo (A100, H100, RTX 3090/4090 con 24 GB justos).
- Consumer GPU: el comité completo cabe en RTX 3090/4090 de 24 GB en bf16; la variante de un solo sensor cabe en GPUs de 12–16 GB.
- Apple Silicon: backend MLX opcional, requiere Mac con 32 GB o más de memoria unificada para el comité completo.
- Opciones de despliegue: SDK `serigy` (backend torch con CUDA → MPS → CPU; extra `serigy[mlx]` para GPU de Mac). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Serigy Banking77 PT-BR multi (este) | 15 cabezas de 1,0–1,3 M + 3 LLM congelados (~10,4 B) | No disponible | Clasificación tipada con confianza calibrada | Apache 2.0 | Hugging Face + SDK serigy |
| Serigy Banking77 PT-BR (un sensor) | 5 cabezas + S5-nano (9,3 GB) | No disponible | Misma familia, un solo sensor | Apache 2.0 | Hugging Face |
| Clasificador fine-tuned de BERTimbau | ~110 M | ~512 tokens | Clasificación supervisada clásica | Según checkpoint | Hugging Face |

La comparación con clasificadores BERT clásicos es cualitativa: este modelo ofrece preguntas tipadas flexibles y calibración de confianza a cambio de un coste de inferencia mucho mayor (tres LLM de miles de millones de parámetros frente a un encoder de ~110 M). No se dispone de datos de rendimiento comparativo publicados.

## Limitaciones y advertencias

- Cobertura limitada a cinco asuntos: tarjeta, transferencias y pagos, tasas y cobros, recarga y saldo, cuenta y registro. Asuntos como préstamos o inversiones no se reconocen; es obligatorio incluir la opción de escape `nenhuma_das_anteriores`.
- Solo portugués de Brasil; no soporta otros idiomas.
- El uso de claves y descripciones muy distintas a las del entrenamiento degrada la precisión (la model card indica que cuesta "algunos puntos").
- La escala de `Indice` debe respetar el sentido aprendido (duda de rutina → petición sin perjuicio → bloqueo o importe erróneo → fraude o pérdida); invertirla o reordenarla puede degradar los resultados.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea con alta confianza aparente; conviene usar `uncertainty` como control.
- Requiere cargar tres LLM (~21 GB en bf16), lo que limita el despliegue en hardware modesto; la variante de un sensor es la opción práctica.
- No se redistribuyen los LLM base ni el encoder: dependencia de repositorios externos con revisión fijada, lo que añade latencia en la primera ejecución y dependencia de disponibilidad de terceros.
- No incluye código de inferencia en el repositorio; el uso está atado a la SDK `serigy` (versión >=0.5).
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia de los modelos base (Manacá-1B, S5-nano, Lumi-4B) para uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wendellperbar/serigy-banking77-ptbr-multi
- Variante de un solo sensor: https://huggingface.co/wendellperbar/serigy-banking77-ptbr
- SDK serigy en PyPI: https://pypi.org/project/serigy/
- Modelo base Manacá-1B: https://huggingface.co/AIInstituteLNCC/manaca-1b-base
- Modelo base S5-nano: https://huggingface.co/maritaca-ai/S5-nano
- Modelo base Lumi-4B: https://huggingface.co/ceia-research/lumi-4b
- Encoder MiniLM multilingüe: https://huggingface.co/sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2
- Dataset BANKING77 PT-BR: https://huggingface.co/datasets/c2d-usp/banking77-pt-br

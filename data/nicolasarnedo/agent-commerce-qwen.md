# nicolasarnedo/agent-commerce-qwen

## Resumen

Agent commerce adapter for Qwen3.5 2B es un adaptador LoRA de tipo GGUF publicado por el desarrollador independiente nicolasarnedo. No es un modelo de lenguaje completo, sino un ajuste fino sobre el modelo base Qwen3.5 2B (registrado en QVAC como `QWEN3_5_2B_MULTIMODAL_Q8_0`) que ensena al modelo a interpretar peticiones de compra y pago en el contexto de un agente de comercio que se ejecuta en el propio dispositivo. Su funcion es convertir una frase corta del usuario en JSON estructurado con la intencion (busqueda, pago ya realizado u otra cosa), la consulta, el precio maximo, la divisa, el comerciante y el importe.

El adaptador alimenta el chat de Nest, una aplicacion para iPhone que ejecuta sus modelos en el telefono mediante QVAC (Tether) y que realiza pagos de forma autonoma. El modelo nunca decide una compra ni ejecuta un pago: solo lee la conversacion y extrae campos, que la aplicacion valida despues contra las palabras exactas del usuario. Esta version 2 (23 de noviembre de 2026) se reentreno con datos de conversacion publicados y mejora de forma sustancial a la version 1 y al modelo base sin adaptador en las pruebas ciegas publicadas.

El modelo destaca por su enfoque practico: un adaptador de bajo rango (rank 16) sobre un modelo de 2B, con contexto de entrenamiento de solo 352 tokens y un conjunto de datos de 670 filas. Es un ejemplo de ajuste fino pequeno y orientado a una tarea concreta, disenado para inferencia en dispositivo con cuantizacion Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre Qwen3.5 2B (transformer multimodal) |
| Parametros totales | 10.911.744 (pesos del adaptador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 352 tokens (longitud de entrenamiento) |
| Tipos de cuantizacion | GGUF Q4_K_M (copia que ejecuta el telefono); modelo base en Q8_0 |
| Idiomas soportados | no disponible (datos de entrenamiento en ingles, espanol y arabe via MASSIVE) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (adaptador LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rank 16 y alpha 32 aplicado sobre las proyecciones `attn_q, attn_k, attn_v, attn_o, ffn_gate, ffn_up, ffn_down` del modelo base Qwen3.5 2B. Se entreno con el SDK de fine-tuning de QVAC sobre el modelo del registro `QWEN3_5_2B_MULTIMODAL_Q8_0` y se aplica en tiempo de carga mediante `modelConfig.lora`. El entrenamiento duro 2 epocas con tasa de aprendizaje 1e-5 (minimo 1e-6) y longitud de contexto de 352 tokens; un primer intento con la tasa de la version 1 (3e-5) divergio y se detuvo. Solo se entrenaron los tokens del asistente.

El conjunto de datos consta de 670 filas: 270 decisiones de comerciante (sin cambios respecto a la version 1) y 400 peticiones de chat. De estas ultimas, 272 se escribieron especificamente para Nest (notas de pago, busquedas, recibos) y el resto proceden de conjuntos publicados reescritos al formato de peticion de Nest: 59 de MASSIVE (ingles, espanol y arabe), 30 de Taskmaster-1 y -2, 24 de recibos CORD v2, 8 de Banking77 y 7 de CLINC150. El paso final (1.340) se eligio mediante una regla de seleccion fijada antes de cualquier puntuacion ciega.

## Capacidades

- Clasificacion de intencion en tres categorias: busqueda, pago ya realizado u otra cosa.
- Extraccion de campos estructurados en JSON: consulta, precio maximo, divisa, comerciante e importe.
- Interpretacion de notas de pago, busquedas de productos y texto de recibos.
- Procesamiento multilingue limitado a los idiomas presentes en los datos de entrenamiento (ingles, espanol y arabe via MASSIVE).
- Lectura de conversaciones cortas de chat para un agente de comercio en dispositivo.
- No soporta tool calling generico ni razonamiento multi-paso; su alcance es la extraccion de intencion y campos.
- No decide compras ni ejecuta pagos: la aplicacion valida cada campo contra las palabras del usuario.

## Casos de uso

- Agente de compras en el telefono: el adaptador convierte una frase como una busqueda de producto en JSON con consulta y precio maximo, que la app usa para lanzar la busqueda; encaja por su tamano reducido y su ejecucion en dispositivo via QVAC.
- Registro de pagos ya realizados: cuando el usuario escribe una nota de pago, el modelo extrae comerciante, importe y divisa para que la app anote la transaccion, con confirmacion previa del usuario.
- Lectura de recibos: a partir de texto de recibos (formato CORD v2), el modelo localiza el importe y el comerciante para conciliar gastos, aunque con limitaciones en nombres largos.
- Clasificacion de intencion en asistentes conversacionales: distingue si el mensaje es una busqueda, un pago u otra cosa, lo que permite enrutar la conversacion en un agente de comercio.
- Demo de comercio agentico en testnet: sirve como componente de lectura de chat en una prueba de concepto de agente que paga de forma autonoma, sin pretension de produccion.
- Filtrado previo en pipelines de atencion al cliente: al extraer intencion y campos de mensajes cortos, puede alimentar sistemas de enrutamiento o validacion antes de pasos mas costosos.
- Experimentacion con LoRA y QVAC: util como referencia de ajuste fino pequeno (670 filas, rank 16) para quienes quieran replicar el flujo en el SDK de QVAC.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con el propio parseo y las comprobaciones de campos de la aplicacion. "Totalmente correcto" significa que la intencion y todos los campos son correctos.

| Metrica | Version 2 (este archivo) | Version 1 | Base 2B sin adaptador |
|---|---|---|---|
| Conjunto ciego nuevo, totalmente correcto (de 88) | 74 | 28 | 52 |
| Conjunto ciego nuevo, intencion correcta (de 88) | 84 | 47 | 66 |
| Conjunto anterior, totalmente correcto (de 48) | 38 | 22 | 25 |
| Conjunto anterior, intencion correcta (de 48) | 47 | 38 | 37 |
| Decisiones ciegas de comerciante, correctas (de 24) | 22 | 20 | 10 |
| Decisiones ciegas de comerciante, compras erroneas | 2 | 0 | 14 |

El conjunto ciego nuevo de 88 peticiones lo escribio un agente distinto a partir del prompt y el esquema, y se congelo antes de que existiera ninguna fila de entrenamiento. La version 2 acierta 48 casos que la version 1 falla y falla 2 que la version 1 acierta (test de signos p ≈ 2e-12). La model card de la version 1 reportaba 46/48 peticiones de chat, pero esa cifra contaba la intencion antes de las comprobaciones de campos; puntuada igual, la version 1 obtiene 38/48 intenciones y 22/48 totalmente correctas.

## Requisitos de hardware

- VRAM estimada para inferencia: no medida en el telefono; al ser un adaptador sobre un modelo de 2B en Q4_K_M, la huella es la del modelo base cuantizado (del orden de 1-2 GB), pero el autor no publica cifras.
- GPU recomendadas: no disponible; el caso de uso es inferencia en dispositivo (iPhone) via QVAC.
- Cabe en GPU de consumo: previsiblemente si, al tratarse de un modelo de 2B en Q4_K_M, aunque no hay mediciones publicadas.
- Opciones de despliegue: QVAC SDK (aplicacion del adaptador mediante `modelConfig.lora`); al ser GGUF, es compatible en principio con runtimes GGUF, pero el autor solo documenta QVAC.
- Latencia y throughput: no medidos en el telefono ni publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agent commerce adapter (este) | 10,9 M (adaptador) sobre 2B | 352 tokens (entrenamiento) | Extraccion de intencion y campos para comercio en dispositivo | Apache-2.0 | Hugging Face |
| Qwen3.5 2B base | 2B | no disponible | Modelo multimodal general | no disponible | Registro QVAC |
| Version 1 del adaptador | adaptador sobre 2B | no disponible | Misma tarea, datos sin conversacion publicada | Apache-2.0 | Historial del repo (commit `aac0fd4`) |

No se dispone de datos publicados de otros adaptadores de comercio agentico comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No debe usarse para decidir compras: cometio 2 compras erroneas en las decisiones ciegas de comerciante (un revendedor autorizado de Apple y Applebee's, ambos respondidos como Apple). En Nest, las decisiones de comerciante usan recuperacion con EmbeddingGemma y codigo; este modelo solo lee el chat.
- Los mensajes que mueven dinero pero no son notas de pago ("Send 300 dirhams to Ahmed") se leen como pagos en 3 de 88 casos ciegos; la app pide confirmacion al usuario antes de anotar nada.
- En texto largo de recibos localiza el importe pero corta el nombre del comerciante en el lugar equivocado en 5 de 11 recibos ciegos.
- Solo se realizo una ejecucion de entrenamiento; los checkpoints vecinos oscilan en la tarea de decision, por lo que una segunda ejecucion podria dar resultados distintos.
- No se midieron velocidad ni memoria en el telefono.
- Esta construido para una demo en testnet, no para produccion.
- El contexto de entrenamiento es muy corto (352 tokens), lo que limita conversaciones largas.
- Los idiomas soportados no estan declarados formalmente; los datos cubren ingles, espanol y arabe, pero no hay evaluacion por idioma.
- Riesgo de alucinacion en la extraccion de campos, mitigado en parte por la validacion de la app contra las palabras del usuario.

## Enlaces

- Hugging Face: https://huggingface.co/nicolasarnedo/agent-commerce-qwen
- Codigo de la primera version de Nest: https://github.com/nicolasarnedo99/Nest-v1
- MASSIVE 1.0 (FitzGerald et al., 2022): no disponible
- Taskmaster-1 y -2 (Byrne et al., 2019): no disponible
- CORD v2 (Park et al., 2019): no disponible
- Banking77 (Casanueva et al., 2020): no disponible
- CLINC150 (Larson et al., 2019): no disponible

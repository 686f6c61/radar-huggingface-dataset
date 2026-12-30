# Privoid-ai/Privoid-Commerce-Qwen3-4B

## Resumen

Privoid-Commerce-Qwen3-4B es un adaptador LoRA de la empresa Privoid-ai construido sobre el modelo base Qwen/Qwen3-4B (revision `1cfa9a7208912126459214e8b04321603b3df60c`). Su proposito es especializar al modelo base en la generacion de llamadas a herramientas (tool calling) para dominios de comercio electronico: pedidos, envios, devoluciones, reembolsos, cambios, carrito y busqueda de productos.

El adaptador se distribuye como pesos PEFT en formato safetensors con un tamano de repositorio de 0,1 GB, lo que permite cargarlo sobre el modelo base sin duplicar el coste de almacenamiento ni de VRAM. Segun la model card, sobre 956 ejemplos retenidos la tasa de exito en tarea sube +0,240 puntos frente a Qwen3-4B (intervalo de confianza al 95 %: +0,189 a +0,296), pero el rendimiento en escrituras de multiples pasos en el replay de tau-bench retail empeora ligeramente (-0,025).

Es relevante ahora porque la especializacion mediante LoRA permite adaptar un modelo de 4B a un catalogo de herramientas concreto con un coste de ajuste bajo, y porque la model card hace un ejercicio poco habitual de transparencia: publica intervalos de confianza, desglosa el resultado por subconjuntos y advierte explicitamente de que no debe usarse en cambios de pedido sin validacion humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA de tipo PEFT sobre transformer Qwen3-4B |
| Parametros totales | No disponible (el adaptador ocupa 0,1 GB; el modelo base Qwen3-4B tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, no un modelo completo: requiere cargar Qwen/Qwen3-4B en la revision indicada y superponer el adaptador con `PeftModel.from_pretrained(..., subfolder="adapter")`. Segun la model card, es una continuacion de otro adaptador llamado Privoid Tool, lo que sugiere un entrenamiento incremental en dos fases sobre el conjunto de herramientas de comercio electronico.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se uso RLHF o DPO. El formato de llamada a herramienta adoptado es el nativo de Qwen3, con las etiquetas think desactivadas en la generacion, y la plantilla `apply_chat_template` del tokenizador del adaptador.

## Capacidades

- Generacion de llamadas a herramientas en formato nativo de Qwen3 con el esquema de `tool_call` y argumentos en JSON.
- Especializacion en catalogos de comercio electronico: estado de pedido, envio, devoluciones, reembolsos, cambios, carrito y busqueda de producto.
- Seleccion de herramienta correcta (precicion 0,892 y recall 0,902 segun la model card) y validez de esquema casi perfecta (0,999).
- Manejo de conversaciones multiturno (1,000 en el subconjunto de 54 ejemplos) y de situaciones con informacion faltante (1,000 en el subconjunto de 54 ejemplos).
- Deteccion de herramientas no disponibles (1,000, frente a 0,222 del modelo base) y resistencia a resultados adversarios de herramientas (1,000).
- Rechazo de llamadas innecesarias: tasa de llamadas superfluas 0,048 frente a 0,101 del base.
- Reduccion de errores en peticiones ambiguas: 0,591 frente a 0,136 del base.
- No esta orientado a chat general; la model card lo describe explicitamente como un asistente de tienda privada sobre un catalogo definido de herramientas.

## Casos de uso

- Asistente de tienda privada en atencion al cliente: el adaptador propone llamadas a las funciones del catalogo (consultar pedido, tramitar devolucion) y el backend valida cada llamada; es adecuado porque la validez de esquema es 0,999 y la precision de herramienta supera 0,89.
- Clasificacion y enrutado de peticiones en un chatbot de retail: el modelo distingue entre contestar, preguntar por datos que faltan, rechazar y llamar a herramienta (subconjuntos `missing_info`, `no_tool_needed` y `competing_tools` con nota 1,000 o 0,972).
- Catalogo de herramientas cambiante: cuando el conjunto de funciones cambia entre tiendas, el modelo logra 0,833 en `qrz_heldout_schema` y 1,000 en `unseen_schema`, lo que lo hace util para despliegues con esquemas variados.
- Gestion de consultas ambiguas: con puntuacion 0,591 frente a 0,136 del base, sirve para peticiones mal formuladas del cliente preguntando al usuario antes de ejecutar una accion.
- Integracion en pipelines internos de validacion: las propuestas de llamada pueden procesarse en un orquestador que aplique autorizacion, confirmacion y registro antes de ejecutar la accion, dado que el modelo solo propone y no concede permisos.
- Despliegue en entornos sin conexion: el adaptador y el base pueden descargarse y ejecutarse sin acceso a internet, util en infraestructura privada o regulada.
- Base para adaptaciones verticales adicionales: al ser LoRA de 0,1 GB sobre Qwen3-4B, sirve como punto de partida para otros dominios de comercio electronico con coste de almacenamiento bajo.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 956 ejemplos retenidos:

| Metrica | Qwen3-4B | Privoid Tool | Privoid Commerce |
|---|---:|---:|---:|
| Puntuacion de tarea | 0,698 | 0,852 | 0,928 |
| Seleccion de herramienta | 0,884 | 0,882 | 0,902 |
| Precision de llamada | 0,877 | 0,887 | 0,892 |
| Recall de llamada | 0,884 | 0,882 | 0,902 |
| Validez de esquema | 0,973 | 0,967 | 0,999 |
| Correccion de argumentos | 0,518 | 0,525 | 0,758 |
| Llamada completa correcta | 0,518 | 0,525 | 0,758 |
| Llamadas innecesarias (menor es mejor) | 0,101 | 0,106 | 0,048 |

Cambio en exito de tarea frente a Qwen3-4B: +0,240 (IC 95 %: +0,189 a +0,296). Frente a Privoid Tool: +0,199 (IC 95 %: +0,163 a +0,241).

Desglose por subconjunto:

| Subconjunto | Ejemplos | Qwen3-4B | Privoid Tool | Privoid Commerce | Cambio vs Qwen3-4B (IC 95 %) |
|---|---:|---:|---:|---:|---|
| tau_retail_write | 157 | 0,223 | 0,178 | 0,197 | -0,025 (-0,060 a +0,006) |
| qrz_heldout_schema | 180 | 0,272 | 0,311 | 0,833 | +0,561 (+0,489 a +0,633) |
| qrz_canonical | 170 | 0,441 | 0,382 | 0,847 | +0,406 (+0,329 a +0,482) |
| familiar_new_request | 108 | 0,870 | 0,954 | 0,981 | +0,111 (+0,047 a +0,190) |
| competing_tools | 72 | 0,903 | 0,972 | 0,972 | +0,069 (+0,017 a +0,130) |
| missing_info | 54 | 1,000 | 1,000 | 1,000 | +0,000 |
| multi_turn | 54 | 1,000 | 1,000 | 1,000 | +0,000 |
| unavailable_tool | 45 | 0,222 | 1,000 | 1,000 | +0,778 (+0,708 a +0,857) |
| unseen_schema | 45 | 0,978 | 1,000 | 1,000 | +0,022 (+0,000 a +0,073) |
| adversarial_result | 36 | 1,000 | 1,000 | 1,000 | +0,000 |
| ambiguous | 22 | 0,136 | 0,091 | 0,591 | +0,455 (+0,455 a +0,455) |
| no_tool_needed | 13 | 1,000 | 1,000 | 1,000 | +0,000 |

No se comparo ningun modelo frontera en la evaluacion. No se publican resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria GPU: la model card reporta 11,0 GB en el modelo base y 11,7 GB con el adaptador durante evaluacion por lotes en una NVIDIA L4.
- GPU recomendadas: NVIDIA L4 es la unica mencionada explicitamente en la model card; cualquier GPU con al menos 12 GB de VRAM puede cargar el modelo base mas el adaptador en bfloat16. No se documentan cifras para A100, H100 o RTX 4090.
- Latencia: mediana de una peticion cada vez, 2,63 s sin cambio y 4,79 s con el ajuste fino, medidas en L4 sobre 20 ejemplos.
- Conclusiones: no cabe en GPU consumer de 8 GB en bfloat16; si cabe en tarjetas de 12 GB o superiores en bfloat16, aunque con margen ajustado.
- Opciones de despliegue: la model card solo documenta inferencia con `transformers` y `peft` en Python. No se documentan vLLM, llama.cpp, Ollama ni TGI; al ser un adaptador LoRA sobre safetensors, la conversion a GGUF no esta indicada en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la eval | Licencia |
|---|---|---|---|---|
| Privoid-Commerce-Qwen3-4B | Adaptador LoRA sobre Qwen3-4B | No disponible | Tarea 0,928; tau-bench retail 0,197 | Apache 2.0 |
| Qwen3-4B (base) | 4B | No disponible | Tarea 0,698; tau-bench retail 0,223 | Apache 2.0 |
| Privoid Tool | Adaptador LoRA sobre Qwen3-4B | No disponible | Tarea 0,852; tau-bench retail 0,178 | No disponible |
| Modelos frontera | No comparados en la evaluacion | No disponible | No disponible | No disponible |

La Comparativa con modelos similares fuera de la familia Privoid no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La mejora no se extiende a acciones de retail en multiples pasos. En el replay de tau-bench retail las escrituras mejoran muy poco (0,197 frente a 0,223 del base, cambio -0,025 con IC 95 % de -0,060 a +0,006) y cerca de cuatro de cada cinco escrituras fallan.
- La model card pide no usarlo para cambios de pedido sin validacion y confirmacion humana, dado que una salida del modelo no concede permisos.
- No es un asistente general: la model card lo describe como especializado en un catalogo de herramientas definido y excluye su uso como chatbot generico.
- Parte de los datos de test es sintetica y las subcategorias ask y decline se evaluan por patrones de texto, por lo que esas puntuaciones son aproximadas.
- El resultado de tau_retail_write es un replay offline y no la puntuacion oficial de tau-bench, por lo que no debe compararse con cifras de leaderboard.
- La postura de la model card es que los resultados no demuestran estar listo para produccion.
- Riesgo de alucinacion: no documentado con numeros propios en esta model card; la validez de esquema de 0,999 y la precision de argumentos de 0,758 indican que aun hay un 24 % de argumentos incorrectos.
- Sesgos: no documentados en la informacion disponible.
- Idiomas: no documentados; el conjunto de evaluacion y los ejemplos de la model card estan en ingles, por lo que no hay evidencia sobre castellano ni otros idiomas.
- Longitud de contexto: no documentada; hereda la del modelo base Qwen3-4B pero no se hace explicito en la model card.
- Licencia: Apache 2.0, que permite uso comercial con atribucion; el adaptador se apoya en Qwen3-4B, tambien Apache 2.0.

## Enlaces

- Hugging Face: https://huggingface.co/Privoid-ai/Privoid-Commerce-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B (revision `1cfa9a7208912126459214e8b04321603b3df60c`)
- Repositorio de benchmarks del autor: no disponible como URL; la model card cita `benchmark/benchmark.png` y `benchmark/benchmark.json` dentro del repositorio.

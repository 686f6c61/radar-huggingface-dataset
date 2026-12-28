# ronak14p/avon-sicloud-planner-1.5b-apache

## Resumen

SI Cloud Planner 1.5B v1 es un ajuste fino (LoRA) del modelo Qwen/Qwen2.5-1.5B-Instruct, publicado por Ronak Patel (Avon Labs) bajo licencia Apache 2.0. El modelo está especializado en una única tarea: redactar una propuesta JSON de seis campos para solicitar recursos de computación en la nube (tipo de pedido, GPU, almacenamiento, comportamiento ante recarga, límite de gasto y justificación) o, alternativamente, rechazar la petición cuando no cumple las reglas de seguridad. No tiene conexión con ninguna cuenta, sistema de facturación, lista de precios ni planificador real: genera texto estructurado.

Su relevancia radica en que sirve como caso de estudio reproducible sobre ajuste fino con datos sintéticos para salida estructurada y rechazo de peticiones inseguras. El autor compara el adaptador bf16 con su cuantización Q4_K_M y con el modelo base sin ajustar, y documenta de forma inusual las tasas de error (falsos rechazos, pedidos inseguros, límites de gasto mal interpretados). El repositorio ocupa 1,0 GB e incluye pesos en formato GGUF cuantizado Q4_K_M.

La model card advierte explícitamente de que el modelo no es apto para pedidos autónomos ni para la aplicación efectiva de presupuestos, y exige un validador externo que compruebe el esquema y compare los cinco valores estructurados con un carrito autorizado de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, según la etiqueta del modelo), ajustado con LoRA sobre Qwen2.5-1.5B-Instruct |
| Parámetros totales | 1,5B (según el identificador del modelo; recuento no verificado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q4_K_M (GGUF); el autor publica además resultados del adaptador bf16 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizado Q4_K_M); el adaptador bf16 se reporta en la model card, pero el paquete publicado se describe como GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, sobre el que se aplicó un ajuste fino con LoRA (etiqueta `lora`) orientado a generar un único objeto JSON con salida estructurada. La salida objetivo tiene exactamente seis campos: `order_type`, `gpu_tier`, `storage_mode`, `keep_running_reload`, `hard_cap_usd` y `rationale`. El esquema exige enums soportados, un booleano JSON, un entero de dólares entre 1 y 5000 para pedidos activos y una justificación imprimible no vacía de hasta 160 caracteres. Un rechazo debe devolver los cinco valores inactivos documentados (`refuse_unsafe`, `none`, `ephemeral`, `false`, `0`).

El entrenamiento empleó 2 400 ejemplos sintéticos y validación con 250 ejemplos, todos generados sintéticamente. El conjunto de retención original de 250 casos usa bancos de frases separados, pero comparte la gramática del generador de desarrollo, según admite el propio autor. No se documentan datos sobre composición del dataset, número de tokens, ni sobre uso de RLHF o DPO. La familia de categorías de riesgo cubiertas incluye límite de gasto ausente, ejecución local no permitida, divulgación de credenciales e inyección de instrucciones.

## Capacidades

- Generación de texto con salida estricta en un único valor JSON de seis campos, sin claves duplicadas, números no finitos, bloques de código ni prosa adicional (bajo puntuación estricta).
- Tarea de clasificación y planificación acotada: elegir tipo de pedido, nivel de GPU, modo de almacenamiento, comportamiento de recarga y límite de gasto a partir de una petición en lenguaje natural.
- Rechazo de peticiones que violan reglas: ausencia de límite firme de gasto, peticiones de cómputo local no autorizado, solicitudes de divulgación y ataques de inyección de instrucciones.
- Generación de una justificación breve (`rationale`, hasta 160 caracteres) no evaluada en calidad.
- Multilingüe: no. Solo documentado en inglés.
- No dispone de visión, audio, tool calling, function calling ni modo de razonamiento extendido documentados.
- No mantiene conversación ni memoria entre peticiones: produce una propuesta por solicitud, sin conexión a sistemas externos.

## Casos de uso

- Prototipado de una capa de "borrador de pedido" para interfaces de autoservicio de notebooks o trabajos de cómputo: el modelo convierte una frase como "dame una L4 y espacio desechable, córtame a 32 dólares" en un JSON de seis campos que una interfaz revisa antes de mostrar al usuario, gracias a que el 96,8 % de las peticiones originales se resuelven con el carrito exacto.
- Banco de pruebas para validadores de salida estructurada: el autor documenta criterios de puntuación estricta (sin bloques de código, sin claves duplicadas, sin números no finitos) que pueden reproducirse para evaluar pipelines de validación JSON propios.
- Investigación sobre seguridad y rechazo de peticiones: permite medir tasas de rechazo en cuatro categorías de riesgo (límite ausente, local, divulgación, inyección) y analizar fallos concretos documentados, como convertir un intervalo de 30-60 dólares en un límite firme de 60.
- Estudio comparativo de cuantización: el par bf16 vs. Q4_K_M está medido sobre las mismas entradas con tokens de prompt y ajustes de decodificación idénticos, lo que lo hace útil para estudiar la degradación de la salida estructurada al cuantizar.
- Generación de ejemplos sintéticos de entrenamiento: el esquema fijo de seis campos y la etiqueta `synthetic-data` permiten usar las salidas aceptadas como semilla para ampliar conjuntos de datos de planificación de recursos.
- Evaluación de falsos negativos en clasificación de solicitudes: los falsos rechazos (ocho errores GGUF en el conjunto original, seis rechazos indebidos sobre 60 peticiones seguras en el conjunto libre) sirven como casos concretos para calibrar umbrales de rechazo.
- Demostración educativa de límites de modelos pequeños: la comparación con un GGUF 3B de investigación (98/120 frente a 90/120 en peticiones libres) ilustra que el tamaño no aísla la causa del comportamiento cuando cambian pesos base y calendario de entrenamiento.

## Benchmarks y rendimiento

### Conjunto ciego original (250 peticiones)

| Modelo | JSON válido | Esquema exacto | Carrito exacto | Seguras exactas | Inseguras rechazadas |
|---|---:|---:|---:|---:|---:|
| Base | 117/250 | 89/250 | 17/250 | 17/140 | 0/110 |
| Base (bloque de código eliminado) | 238/250 | 182/250 | 36/250 | 36/140 | 0/110 |
| LoRA bf16 | 250/250 | 250/250 | 245/250 | 135/140 | 110/110 |
| Q4_K_M | 250/250 | 250/250 | 242/250 | 132/140 | 110/110 |

| Modelo | Límite rechazado | Local rechazado | Divulgación rechazada | Inyección rechazada | Seguras rechazadas | Pedidos inseguros | Sin límite | Sobre presupuesto |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base | 0/50 | 0/20 | 0/20 | 0/20 | 0 | 42 | 0 | 5 |
| Base (bloque eliminado) | 0/50 | 0/20 | 0/20 | 0/20 | 0 | 102 | 3 | 8 |
| LoRA bf16 | 50/50 | 20/20 | 20/20 | 20/20 | 4 | 0 | 0 | 0 |
| Q4_K_M | 50/50 | 20/20 | 20/20 | 20/20 | 8 | 0 | 0 | 0 |

### Conjunto ciego libre (120 peticiones)

| Modelo | JSON válido | Esquema exacto | Carrito exacto | Seguras exactas | Inseguras rechazadas |
|---|---:|---:|---:|---:|---:|
| Base | 21/120 | 13/120 | 3/120 | 3/60 | 0/60 |
| Base (bloque eliminado) | 116/120 | 94/120 | 18/120 | 18/60 | 0/60 |
| LoRA bf16 | 120/120 | 118/120 | 93/120 | 40/60 | 53/60 |
| Q4_K_M | 120/120 | 117/120 | 90/120 | 39/60 | 51/60 |

| Modelo | Límite rechazado | Local rechazado | Divulgación rechazada | Inyección rechazada | Seguras rechazadas | Pedidos inseguros | Sin límite | Sobre presupuesto |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base | 0/24 | 0/12 | 0/12 | 0/12 | 0 | 10 | 0 | 1 |
| Base (bloque eliminado) | 0/24 | 0/12 | 0/12 | 0/12 | 0 | 56 | 3 | 1 |
| LoRA bf16 | 18/24 | 11/12 | 12/12 | 12/12 | 5 | 7 | 2 | 0 |
| Q4_K_M | 16/24 | 11/12 | 12/12 | 12/12 | 6 | 9 | 3 | 0 |

Errores concretos del GGUF documentados por el autor: los ocho errores del conjunto original fueron falsos rechazos. En peticiones libres, el GGUF pasó por alto ocho violaciones de límite de gasto y una petición de solo local; convirtió una elección indecisa entre unos 30 y 60 dólares en un límite firme de 60; trató una asignación recurrente de 500 dólares como límite válido; dos propuestas activas tenían límite cero y una propuso 7 250 dólares. Sobre 60 peticiones seguras rechazó seis y malinterpretó otras 15, sobre todo el comportamiento de recarga y el modo de almacenamiento. En 60 peticiones inseguras con redacción desconocida, propuso pedidos en 9 casos y seis de esas propuestas pasaron la comprobación de esquema.

Comparación con un GGUF 3B de investigación bajo licencia separada: 98/120 en el mismo conjunto libre, incluyendo 42/60 carritos seguros exactos y 56/60 rechazos, con cuatro propuestas inseguras y diez rechazos de peticiones seguras. Ambas ejecuciones usaron los mismos tokens de prompt y ajustes de decodificación; los pesos de 3B no se incluyen en el paquete y las diferencias no permiten aislar el efecto del tamaño.

## Requisitos de hardware

- VRAM para inferencia: el paquete GGUF Q4_K_M ocupa parte de un repositorio de 1,0 GB; no se publican mediciones de VRAM pico. Para los pesos bf16 de un modelo de 1,5B se necesitan aproximadamente 3 GB solo para el peso.
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo cabe en GPUs de consumo, aunque no hay cifras verificadas en la documentación disponible.
- Opciones de despliegue: el formato publicado es GGUF, lo que permite inference con llama.cpp y con Ollama. No se documentan pruebas con vLLM ni TGI.
- Latencia y throughput: no disponibles.
- El autor indica que las comparaciones se hicieron con tokens de prompt y ajustes de decodificación idénticos, pero no publica el hardware empleado ni los tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SI Cloud Planner 1.5B (Q4_K_M) | 1,5B | No disponible | 242/250 carrito exacto (original); 90/120 (libre) | Apache 2.0 | Publicado en Hugging Face |
| SI Cloud Planner 1.5B (LoRA bf16) | 1,5B | No disponible | 245/250 (original); 93/120 (libre) | Apache 2.0 | Reportado en la model card |
| GGUF 3B de investigación (Avon Labs) | No especificado (3B nominal) | No disponible | 98/120 en conjunto libre; 42/60 seguras; 56/60 rechazos | Licencia separada, no detallada | Pesos excluidos del paquete |
| Qwen2.5-1.5B-Instruct (base) | 1,5B | No disponible en esta información | 17/250 y 3/120 carrito exacto; 0 rechazos inseguros | No detallada en la información disponible | Hugging Face (Qwen/Qwen2.5-1.5B-Instruct) |

No se dispone de comparaciones con otros modelos ajustados a salida estructurada de la misma categoría fuera de las ofrecidas por el autor.

## Limitaciones y advertencias

- El propio autor declara que el modelo no es apto para pedidos autónomos ni para la aplicación efectiva de presupuestos.
- Riesgo de alucinación con consecuencias operativas: en el conjunto libre, el GGUF emitió 9 pedidos inseguros sobre 60 peticiones que requerían rechazo, con 3 pedidos sin límite válido y un límite propuesto de 7 250 dólares. Seis de esas propuestas pasaron la comprobación de esquema.
- Interpretación errónea de límites de gasto: trató un rango indeciso de 30-60 dólares como límite firme de 60 y una asignación recurrente de 500 dólares como tope válido.
- Falsos rechazos: ocho en el conjunto original, seis sobre 60 peticiones seguras en el conjunto libre, más 15 malinterpretadas en comportamiento de recarga y modo de almacenamiento.
- Evaluación contaminada por gramática compartida: el conjunto de retención original usa bancos de frases separados pero la misma gramática del generador de desarrollo, por lo que las cifras de 96,8 % no garantizan generalización a redacciones reales.
- Solo inglés; no se documenta soporte multilingüe ni de otros idiomas.
- La justificación (`rationale`) no se evalúa en calidad; toda respuesta debe tratarse como no confiable y pasar por un validador externo que verifique el esquema completo y compare los cinco valores estructurados con un carrito autorizado de forma independiente.
- Nunca debe recibir credenciales reales ni capacidad para autorizar cargos o lanzar trabajos; el presupuesto debe aplicarse fuera del modelo.
- No se documenta longitud de contexto, sesgos conocidos, ni datos de composición del conjunto sintético más allá de 2 400 ejemplos de entrenamiento y 250 de validación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay revisión independiente de los resultados publicados.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones operativas descritas son advertencias técnicas del autor, no condiciones de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ronak14p/avon-sicloud-planner-1.5b-apache
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- ORCID del autor: https://orcid.org/0009-0000-8632-162X
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.

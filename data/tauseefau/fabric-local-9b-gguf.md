# tauseefau/fabric-local-9b-GGUF

## Resumen
Alkindex 9B (GGUF) es un modelo de lenguaje ajustado mediante QLoRA/LoRA sobre Qwen3.5-9B, orientado especificamente a la generacion de planes de paginas de Power BI y expresiones DAX a partir de peticiones en lenguaje natural. Lo desarrolla el usuario tauseefau y forma parte del ecosistema Alkindex (aplicacion aun no publicada), cuyo codigo de entrenamiento y evaluacion esta disponible en GitHub. El modelo recibe la definicion de tablas, columnas y medidas de un modelo semantico y devuelve un plan en JSON con visuales, medidas, granularidad, filtros y top N, que posteriormente debe validarse y ejecutarse sobre los datos reales.

La propuesta es relevante porque cubre un nicho poco atendido por los modelos generalistas: la generacion de especificaciones BI estructuradas y DAX con plausibilidad de ejecucion. Se distribuye exclusivamente en formato GGUF para su uso con Ollama, con un tamano de repositorio de 17 GB que incluye varias versiones (v8, v9 experimental y v11 principal). El modelo base es Qwen3.5-9B, sobre el que se aplica un LoRA de rango 16 y alpha 32, entrenado durante 2 epocas con secuencias de hasta 8.192 tokens.

El checkpoint principal es v11, la version con la que se construyo y probo la aplicacion Alkindex, que incorpora visuales combo, scatter, matrix y map. El cuantizado principal Q4_K_M ocupa aproximadamente 5,7 GB y requiere una GPU de al menos 8 GB para una inferencia fluida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, ajuste LoRA (rango 16, alpha 32) sobre Qwen/Qwen3.5-9B |
| Parametros totales | No disponible (el repositorio no desglosa el recuento; tamano de repo 17,0 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento uso secuencias de hasta 8.192 tokens |
| Tipos de cuantizacion | GGUF, incluyendo Q4_K_M (archivo principal ~5,7 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien variantes v8 y v9 en subdirectorios) |

## Arquitectura y entrenamiento
El modelo es un ajuste LoRA (rango 16, alpha 32) sobre Qwen3.5-9B, entrenado durante 2 epocas con secuencias de hasta 8.192 tokens en una unica GPU alquilada. El conjunto de datos de la version v8 consta de 5.555 ejemplos: planes de pagina registrados por un modelo profesor (DeepSeek v4.1 flash) sobre 21 conjuntos de datos abiertos, conservados solo cuando validaban y se ejecutaban correctamente en DuckDB y un juez confirmaba que respondian a la peticion. Se incluyen tambien respuestas DAX ejecutadas sobre un modelo semantico de demostracion y evaluadas por un juez, junto con filas previas de uso de herramientas de Fabric, T-SQL y DAX.

La innovacion principal no reside en la arquitectura del transformer subyacente, sino en el pipeline de curacion de datos: cada ejemplo tiene que pasar un validador de esquema, una ejecucion real sobre el motor de consultas (DuckDB) y una evaluacion por juez. La version v11 se centra en ampliar el catalogo de visuales (combo, scatter, matrix, map) y se compara directamente con v8 en la misma version de la aplicacion (28-30 de diciembre de 2026, Q4_K_M, temperatura 0). La version v9 es experimental y quedo por debajo de v8.

## Capacidades
- Generacion de planes de pagina de Power BI en JSON a partir de peticiones en lenguaje natural (visuales, medidas, grano, filtros, top N).
- Generacion de expresiones DAX sobre un modelo semantico indicado.
- Planificacion de visuales especializados en v11: combo, scatter, matrix y map (v8 no los cubria plenamente).
- Uso de herramientas de Microsoft Fabric en modo conversacional (se evaluo con 30 tareas held-out con thinking desactivado).
- Soporte de razonamiento tipo thinking heredado de Qwen3.5, aunque la propia model card recomienda desactivarlo para estas tareas (`"think": false` en `/api/chat` o `/set nothink` en Ollama; `"reasoning_effort": "none"` en el endpoint OpenAI-compatible `/v1/chat/completions`).
- Conversacional multi-turno orientado a tareas BI (etiqueta conversational).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- Idioma: ingles. No hay evidencia de soporte multilingue.

## Casos de uso
- Generacion asistida de paginas de Power BI: dado el modelo semantico (tablas, columnas, medidas), el modelo devuelve un plan JSON que la aplicacion Alkindex valida y ejecuta sobre los datos antes de construir la pagina.
- Validacion previa de especificaciones: un desarrollador BI puede usar el plan generado como borrador para revisar visuales, filtros y granularidad antes de implementar manualmente.
- Generacion de DAX: el modelo escribe expresiones DAX sobre un modelo de demostracion, util como punto de partida para medidas y calculos que luego se revisan en Power BI Desktop.
- Automatizacion de preguntas de negocio con must-have structural checks: frente a peticiones directas ("dame el grafico de ventas por region y top 10"), el modelo produce la especificacion ejecutable y un verificador confirma que la consulta corre.
- Evaluacion y benchmarking interno: el pipeline permite entrenar y comparar variantes (v7, v8, v9, v11) sobre conjuntos held-out, como hacen con los datasets de Ofcom reservados para test.
- Soporte de consultas sobre Microsoft Fabric: el modelo aprende comandos `fab`/`az` y documentacion, util como ayuda local en entornos sin acceso a un tenant de Fabric (como la evaluacion del autor, con aciertos del 87-97% en tareas held-out, aunque el uso real de herramientas precisa de credenciales activas).
- Prototipado de preguntas BI adversariales: la bateria de 49 preguntas trampa del autor muestra utilidad para detectar errores en planes antes de desplegarlos.

## Benchmarks y rendimiento

Resultados v11 frente a v8 (misma version de la app, Q4_K_M, temperatura 0, thinking desactivado):

| Test set | Casos | 9B v11 | 9B v8 |
|---|---|---|---|
| Held-out: datasets Ofcom nunca vistos en entrenamiento | 99 | 88,9 % | 91,9 % |
| Peticiones dificiles sobre tablas enlazadas | 144 | 91,7 % | 88,2 % |
| Preguntas trampa (respuesta conocida) | 49 | 48/49 | 48/49 |

Resultados historicos v8 (checker de la aplicacion Alkindex, Q4_K_M en Ollama, temperatura 0, thinking desactivado):

| Test set | Casos | 9B v8 | 9B v7 | 4B v8 |
|---|---|---|---|---|
| Held-out: Ofcom nunca visto | 99 | 96,0 % | 80,8 %* | 69,7 % |
| Dificiles | 264 | 82,6 % | 73,9 % | 70,1 % |
| Eval | 350 | 94,9 % | 93,1 %* | 92,0 % |
| Fresh: tres datasets sinteticos nuevos | 90 | 100 % | 100 %* | 100 % |

\* medido con la version anterior del checker.

Uso de herramientas de Fabric (30 tareas held-out, mismos modelos en la misma maquina sin inicio de sesion, thinking desactivado):

| Modelo | respondidas | uso de herramienta | fundamentadas | fundamentadas con comandos |
|---|---|---|---|---|
| 9B v8 | 87 % | 100 % | 83 % | 8/9 |
| 4B v8 | 97 % | 100 % | 83 % | 6/10 |

Resultados publicados de v9 experimental (por debajo de v8): held-out 88,9 % frente a 96,0 %, dificiles 62,9 % frente a 82,6 %, DAX 39/98 frente a 46/98. La model card aclara que aprobar un plan no garantiza que responda exactamente a la pregunta: un plan puede ejecutarse y ajustarse al esquema pero resolver una pregunta ligeramente distinta, motivo por el que Alkindex muestra la pregunta inferida de cada visual en lenguaje natural.

## Requisitos de hardware
- VRAM estimada: el checkpoint principal Q4_K_M ocupa aproximadamente 5,7 GB en disco; con overhead de ejecucion se recomienda GPU de 8 GB o mas. En tarjetas menores, el modelo funciona con offload a CPU, a costa de una velocidad notablemente menor.
- GPU recomendadas: no hay desglose por tarjeta en la informacion; el autor indica explicitamente "GPU con 8 GB o mas", lo que cubre tarjetasconsumer como RTX 3060 8 GB, RTX 4060/4070 o superiores. Para las variantes v8/v9 almacenadas en el mismo repo (17 GB en total), el uso es secuencial: solo se carga el archivo que se vaya a servir.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas para Q4_K_M.
- Opciones de despliegue: Ollama (`ollama pull hf.co/tauseefau/alkindex-9b-GGUF:Q4_K_M`); cualquier runtime GGUF como llama.cpp. No se documentan plantillas para vLLM, TGI u otros motores, aunque el endpoint OpenAI-compatible de Ollama es compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Aspecto | Alkindex 9B (v11) | Alkindex 4B (v8) | Qwen3.5-9B base | Alkindex 9B v8 |
|---|---|---|---|---|
| Parametros | Base Qwen3.5-9B con LoRA | Base Qwen3.5-4B con LoRA | 9B | Base Qwen3.5-9B con LoRA |
| Contexto | no disponible (entrenamiento 8.192 tokens) | no disponible | no disponible en esta ficha | no disponible |
| Held-out Ofcom | 88,9 % | 69,7 % | no disponible | 91,9 % |
| Peticiones dificiles | 91,7 % | 70,1 % | no disponible | 88,2 % |
| DAX | no disponible en v11; v9 39/98 | no disponible | no disponible | 46/98 |
| Licencia | Apache 2.0 | no disponible en la ficha | Apache 2.0 (modelo base) | Apache 2.0 |
| Disponibilidad | GGUF via Ollama | GGUF via Ollama | Repositorio Qwen | GGUF en subdirectorio `v8/` |

La comparativa principal es frente a su hermano 4B y frente a v8. En las tres baterias el 9B supera con claridad al 4B (69,7 % frente a 96,0 % en held-out Ofcom v8). Entre 9B v8 y v11 el empate es casi total: v11 gana en peticiones dificiles, v8 en held-out. No hay comparativa publicada frente al Qwen3.5-9B base ni frente a otros modelos especializados en BI.

## Limitaciones y advertencias
- Plantea, no comprueba: el modelo produce planes que pueden ser validos a nivel de esquema y, aun asi, resolver una pregunta ligeramente distinta. Es obligatorio usar un verificador (la app Alkindex ejecuta cada visual sobre los datos) o revisar la salida manualmente.
- DAX debil en areas concretas: time intelligence, ranking y running totals fueron las categorias peor resueltas en la ultima prueba de DAX publicada (v6).
- Idiomas: oficialmente solo ingles. No hay pruebas de calidad en castellano ni otros idiomas.
- Thinking de Qwen3.5: con la plantilla por defecto de Ollama el modelo puede activar el modo de razonamiento; si no se desactiva, la respuesta puede ir al campo de reasoning y dejar vacio el contenido. Es necesario enviar `"think": false` en `/api/chat`, `/set nothink` en `ollama run`, o `"reasoning_effort": "none"` en `/v1/chat/completions`.
- Uso de herramientas de Fabric: el modelo puede aprender comandos `fab`/`az` y documentacion, pero la propia evaluacion del autor se hizo sin inicio de sesion; en produccion precisa credenciales reales y un entorno autenticado.
- El repositorio contiene versiones antiguas y experimentales (v8, v9) en subdirectorios; v9 esta explicitamente marcada como experimental y por debajo de v8. La version principal (v11) es la que usa la aplicacion Alkindex.
- Licencia Apache 2.0, sin restricciones conocidas para uso comercial, aunque la ausencia de publicacion de la aplicacion Alkindex limita el respaldo operativo del ecosistema.
- La informacion del recuento de parametros no esta verificada por el autor; no infieras tamano de pesos ni VRAM a partir de ello.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tauseefau/fabric-local-9b-GGUF
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Hermano 4B: https://huggingface.co/tauseefau/alkindex-4b-GGUF
- Repositorio de entrenamiento y evaluacion: https://github.com/tauseefau/alkindex

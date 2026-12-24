# Tileward-Inc/Tileward-Kimi-K3.1-Pro-TWX3

## Resumen

Tileward-Kimi-K3.1-Pro-TWX3 es una version cuantizada y comprimida del modelo Kimi K3.1 Pro de Moonshot AI, publicada por la empresa Tileward bajo su metodo de compresion TWX3. El modelo reduce el peso en disco de los 1.561,3 GB del original a 1.178,4 GB (un 25 % menos, factor 1,3x), manteniendo los pesos ya almacenados en 4 bits, con una perdida de solo 0,6 puntos en MMLU (90,5 frente a 91,1 del original en 5-shot).

La relevancia de esta ficha es practica: demuestra que es posible servir un modelo de escala muy grande en un nodo de 8 GPU con 147,9 GiB cargados por tarjeta, frente a los 192,5 GiB del original, lo que aumenta la capacidad de cache KV por tarjeta de 2.135.421 a 4.915.678 tokens (al 90 % de ocupacion). Conviene subrayar que el modelo no publica pesos en Hugging Face: el acceso se realiza bajo peticion, y la licencia es la del modelo base (Kimi K3.1 Pro License).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base Kimi K3.1 Pro) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card reporta capacidad de cache KV: 4.915.678 tokens al 90 % en 8 tarjetas) |
| Tipos de cuantizacion | 4 bits (comprension TWX3 de Tileward, con relacion 1,3x sobre el original) |
| Idiomas soportados | no disponible |
| Licencia | other / kimi-k3.1-pro (Kimi K3.1 Pro License) |
| Formato de pesos | no disponible (pesos no publicados en el repositorio; entrega bajo peticion) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna (tipo de transformer, atencion, numero de capas o dimensiones) ni sobre el proceso de entrenamiento en la informacion proporcionada. Lo unico documentado es que el modelo es una cuantizacion del modelo base `moonshotai/Kimi-K3.1-Pro` mediante el metodo TWX3 de Tileward, que comprime los pesos a 4 bits y reduce el espacio ocupado en disco en un 25 % respecto a la version de Moonshot AI.

Como metricas de fidelidad frente al original, la model card reporta una concordancia de siguiente palabra del 91,2 % y un incremento en la tasa de hechos inventados al redactar documentos del 0,0 % al 0,1 %. En llamadas a herramientas, sobre 600 pruebas con esfuerzo de razonamiento bajo y alto, el modelo obtiene 599/600 y 598/600 respectivamente, frente a 600/600 del original en ambos casos.

## Capacidades

- Generacion de texto y razonamiento de proposito general, segun el pipeline declarado (`text-generation`) y los resultados declarados en MMLU.
- Escritura de documentos: la model card evalua la generacion de hechos al redactar un documento, con una tasa de fabricacion del 0,1 %.
- Llamada a herramientas (tool calling): probado con 600 llamadas, con 599 aciertos en esfuerzo de razonamiento bajo y 598 en alto.
- Modos de esfuerzo de razonamiento (thinking effort bajo y alto), segun las pruebas de tool calling reportadas.
- Capacidades multilingues: no disponible.
- Capacidades de vision, audio u otras modalidades: no disponible.
- Soporte de agentes en multiples pasos: no documentado explicitamente; la presencia de tool calling y de modos de esfuerzo de razonamiento sugiere uso agente, pero la informacion disponible no lo detalla.

## Casos de uso

- Servicio de inferencia de gran escala en 8 GPU: el modelo se sirve en un nodo de 8 tarjetas con 147,9 GiB por tarjeta, lo que lo hace viable en configuraciones de 8x A100 de 80 GB o superior; la reduccion de peso permite cargar el modelo alli donde el original no cabria.
- Atencion al cliente de contexto largo: la cache KV permite retener hasta 4.915.678 tokens al 90 % de ocupacion por tarjeta, mas del doble que el original (2.135.421), util para conversaciones multi-turno con historiales extensos.
- Agentes con uso de herramientas: la fiabilidad de tool calling es del 99,8 % en esfuerzo bajo (599/600) y del 99,7 % en alto (598/600), adecuada para automatizacion de tareas con llamadas a API.
- Generacion de documentacion tecnica: la tasa de hechos fabricados del 0,1 % permite asistir en la redaccion de documentos de referencia con revision humana.
- Evaluacion de compresiones TWX en produccion: util para un equipo que quiera comparar TWX3 y TWX2.5 (1.008,3 GB, tambien 90,5 en MMLU) y decidir el equilibrio entre tamano y fidelidad antes de contratar el acceso.
- Razonamiento con esfuerzo configurable: el modelo permite alternar entre esfuerzo bajo y alto segun latencia y presupuesto de calculo, por ejemplo para triaje rapido frente a analisis detallado.
- Tareas de clasificacion y respuesta de conocimiento general: con 90,5 en MMLU 5-shot, sirve para evaluaciones comparativas dentro de un mismo nodo de hardware.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (el indicador MMLU figura como no verificado):

| Modelo | MMLU (5-shot) | Tamano en disco |
|---|---|---|
| Kimi K3.1 Pro (original, Moonshot AI) | 91,1 | 1.561,3 GB |
| Tileward Kimi K3.1 Pro TWX3 | 90,5 | 1.178,4 GB |
| Tileward Kimi K3.1 Pro TWX2.5 | 90,5 | 1.008,3 GB |

Metricas comparativas contra el original, en una sesion sobre ocho tarjetas:

| Metrica | Kimi K3.1 Pro | TWX3 |
|---|---|---|
| Hechos inventados al redactar un documento (menor es mejor) | 0,0 % | 0,1 % |
| Llamadas a herramientas correctas de 600 (esfuerzo bajo / alto) | 600 / 600 | 599 / 598 |
| Concordancia de siguiente palabra con el original | – | 91,2 % |
| Carga por tarjeta | 192,5 GiB | 147,9 GiB |
| Tokens de cache al 90 % de cada tarjeta | 2.135.421 | 4.915.678 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Carga del modelo: 147,9 GiB por tarjeta en una sesion sobre ocho GPU (1.178,4 GB en total en disco), frente a 192,5 GiB por tarjeta del original.
- VRAM necesaria por tarjeta: al menos 147,9 GiB para servir el modelo, por lo que se requiere hardware de 160 GB o superior por GPU; las A100 y H100 de 80 GB no son suficientes en una configuracion de 8 tarjetas segun los datos de carga reportados. No se documenta configuracion con mas tarjetas.
- GPU consumer: no es viable en GPU de consumo (RTX 4090, 24 GB) ni en una sola tarjeta de 80 GB; el modelo esta pensado para nodos de centro de datos.
- Memoria de cache KV: al 90 % de ocupacion, 4.915.678 tokens por tarjeta, lo que determina la longitud de contexto practica en funcion del numero de secuencias concurrentes.
- Opciones de despliegue: no disponible; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, y los pesos no se publican en el repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | MMLU (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Kimi K3.1 Pro (Moonshot AI) | 1.561,3 GB | 91,1 | Kimi K3.1 Pro License | Pesos publicados en Hugging Face |
| Tileward Kimi K3.1 Pro TWX3 | 1.178,4 GB | 90,5 | Kimi K3.1 Pro License | Bajo peticion |
| Tileward Kimi K3.1 Pro TWX2.5 | 1.008,3 GB | 90,5 | Kimi K3.1 Pro License | Bajo peticion |

Dentro de la misma familia, TWX3 ocupa 170 GB menos que el original a cambio de 0,6 puntos en MMLU, y 170 GB mas que TWX2.5 con el mismo resultado en MMLU. No se dispone de datos de otros modelos de escala comparable en la informacion proporcionada, por lo que no se incluye comparativa con arquitecturas de terceros.

## Limitaciones y advertencias

- Pesos no publicados: el repositorio de Hugging Face no contiene los pesos; el acceso se obtiene bajo peticion, lo que impide pruebas locales sin contacto previo con Tileward.
- Licencia restrictiva para uso comercial: hereda la Kimi K3.1 Pro License; es imprescindible revisar el enlace a la licencia del modelo base, ya que las condiciones de uso comercial no se detallan en la model card.
- Ligero aumento de alucinacion: la tasa de hechos inventados pasa del 0,0 % al 0,1 % en la prueba de redaccion de documentos reportada por el autor, con margen de error no documentado.
- Peor rendimiento en tool calling que el original: 599/600 y 598/600 frente a 600/600 en ambos modos de esfuerzo.
- Benchmarks no verificados: el resultado de MMLU (90,5) figura con `verified: false` y lo declara el autor; no hay verificacion independiente.
- Datos incompletos: no se publican arquitectura, parametros, longitud de contexto, formatos de pesos ni idiomas soportados.
- Hardware exigente: con 147,9 GiB por tarjeta no es desplegable en GPU de consumo ni en tarjetas de 80 GB en la configuracion evaluada.
- Fecha de publicacion posterior a la del ultimo actualizacion relevante del modelo base: fecha del repositorio 2026-11-16, actualizado 2026-12-17, con 0 descargas y 0 «likes», lo que indica ausencia de uso o validacion comunitaria.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Tileward-Inc/Tileward-Kimi-K3.1-Pro-TWX3
- Modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro
- Licencia del modelo base: https://huggingface.co/moonshotai/Kimi-K3.1-Pro/blob/main/LICENSE
- Version TWX2.5: https://huggingface.co/Tileward-Inc/Tileward-Kimi-K3.1-Pro-TWX2.5
- Articulo de investigacion de Tileward: https://tileward.com/research/a-smaller-kimi-k3-1-pro/
- Biblioteca de modelos de Tileward: https://tileward.com/model-library/#model-kimik31protwx3
- Investigacion de Tileward: https://tileward.com/research/
- Sitio de Tileward: https://tileward.com
- Reserva de sesion con un ingeniero: https://calendar.app.google/hg2DzFTxKJgwFWm19

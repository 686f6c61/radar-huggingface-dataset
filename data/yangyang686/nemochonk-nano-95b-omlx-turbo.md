# yangyang686/NemoChonk-Nano-95B-oMLX-turbo

## Resumen

NemoChonk Nano 95B oMLX Turbo es un parche de código, no un conjunto de pesos, que acelera la inferencia del modelo NemoChonk Nano 95B (variante A7B) sobre oMLX, el servidor de inferencia para Apple Silicon. Lo publica el usuario yangyang686 y se distribuye bajo licencia Apache 2.0, con documentación en inglés y en vietnamita.

El parche reparte la lectura de prompts entre la GPU y la Neural Engine de forma solapada: mientras la GPU ejecuta los expertos de un bloque de 2.048 tokens, la Neural Engine calcula la entrada de atención del mismo bloque y la capa compartida del siguiente. Según las mediciones del autor sobre un M4 Max (40 núcleos GPU, 128 GB), la lectura de prompts mejora entre un 26% y un 46% según la longitud, y la escritura alrededor de un 10%.

Su relevancia es práctica: permite ejecutar un modelo MoE de 95B parámetros totales y 7B activos en un Mac con memoria unificada, con menor consumo energético y sin modificar la aplicación oMLX. No contiene pesos: requiere descargar aparte el checkpoint cuantizado del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE derivada de Mistral Large 5 (según etiquetas del repositorio); parche de inferencia para MLX/oMLX |
| Parametros totales | 95B (según nombre del modelo); no disponible en detalle |
| Parametros activos | 7B (designación A7B) |
| Longitud de contexto | No especificada; se han medido prompts de hasta 26.000 tokens |
| Tipos de cuantizacion | Checkpoint de referencia en oQ4e (4 bits); uso interno de tablas de 4 bits, 8 bits (Neural Engine) y 1 bit (borrador especulativo) |
| Idiomas soportados | Inglés y vietnamita (según la model card y las etiquetas) |
| Licencia | Apache 2.0 (parche); el checkpoint base tiene licencia propia |
| Formato de pesos | No aplica al parche (solo código Python); el checkpoint de referencia usa formato oMLX/MLX |

## Arquitectura y entrenamiento

El parche actúa sobre una arquitectura MoE del ecosistema Mistral Large 5, ejecutada con el runtime oMLX sobre MLX. El modelo del que depende, NemoChonk Nano 95B A7B Heretic oQ4e MTP, es una modificación de un modelo de Mistral realizada por synthetic0x y cuantizada por underlotus; se trata de una variante sin censura con su propia licencia.

La innovación del parche reside en el reparto heterogéneo de cómputo. El prompt se trocea en bloques de 2.048 tokens procesados de dos en dos; la GPU ejecuta los expertos de un bloque mientras la Neural Engine calcula la entrada de atención del mismo bloque y la capa compartida del otro, con un calendario escalonado que evita esperas mutuas y conserva el estado cada 2.048 tokens para mantener la caché de prefijo. Además, incorpora kernels de GPU que omiten los ceros en los expertos (alrededor del 87% de su entrada), selección del siguiente token sobre una copia de 4 bits de la tabla de salida con recálculo exacto de los 1.024 mejores candidatos, cesión temprana del siguiente paso a la GPU y decodificación especulativa con tabla de 1 bit. Los pesos de 8 bits de la Neural Engine se redondean dos veces, lo que introduce diferencias numéricas menores: la tasa de acierto de primera elección fue del 69,36% con Neural Engine y del 69,41% sin ella sobre 24.573 posiciones, dentro del ruido normal.

No se dispone de información sobre los datos de entrenamiento, el número de tokens, la composición del dataset ni sobre fases de RLHF o DPO, ya que el repositorio no publica esos datos del modelo base.

## Capacidades

- Generación de texto en inglés y vietnamita, con modo de razonamiento (thinking) configurable a nivel alto según las mediciones publicadas.
- Generación de código y razonamiento, evaluados por el autor con 350 tokens de salida en modo thinking alto.
- Decodificación especulativa integrada mediante tabla de 1 bit como borrador.
- Gestión simultánea de varias conversaciones de distinta longitud con camino rápido (`turbo/nhieucau.py`).
- Caché de prefijo compatible con el estado guardado cada 2.048 tokens.
- Ejecución híbrida GPU más Neural Engine para lectura de prompts largos.
- No se mencionan soporte de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Servidor local de chat en Mac con memoria unificada: ejecutar el modelo cuantizado en oQ4e (58 GB) con el parche para obtener respuestas más rápidas en un único equipo, sin infraestructura de GPU dedicada.
- Análisis de documentos largos: la lectura de prompts de 25.000 a 26.000 tokens pasa de 932 a 1.361 tokens/s según el autor, lo que reduce el tiempo hasta la primera respuesta en tareas de resumen o extracción sobre textos extensos.
- Asistente de programación en local: el autor mide 95 tokens/s en generación de código con Neural Engine activada frente a 87 tokens/s de oMLX estándar, adecuado para autocompletado interactivo con privacidad de datos.
- Investigación y experimentación con decodificación especulativa: el repositorio expone las piezas separadas (`thua.py`, `chondau.py`, `vong.py`) para evaluar kernels de omisión de ceros y borradores de 1 bit sobre MLX.
- Despliegue con ahorro energético en portátiles Apple: el autor reporta un 28% menos de consumo del Mac completo al leer un prompt de 14.000 tokens con Neural Engine activada, relevante para sesiones desatendidas.
- Servidor de API local multiusuario ligero: `start.sh` lanza oMLX en `http://127.0.0.1:8000` con las opciones estándar (`--port`, etc.), aprovechando la gestión de chats concurrentes del parche.
- Evaluación comparativa de runtimes: las variables de entorno (`TURBO=0`, `HAIMAY=0`, `SOM=0`, `NHIEU=0`) permiten aislar el efecto de cada optimización frente al oMLX sin parchear.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en un M4 Max (40 núcleos GPU, 128 GB), comparando oMLX 0.8.10.dev1 con el parche y el mismo modelo y ajustes, con caché vacía y ejecuciones alternadas.

| Lectura de prompt | oMLX estandar | Turbo | Mejora |
|---|---|---|---|
| 1.400 a 1.900 tokens | 941 tokens/s | 1.190 tokens/s | +26% |
| 7.200 a 8.900 tokens | 933 tokens/s | 1.288 tokens/s | +38% |
| 25.000 a 26.000 tokens | 932 tokens/s | 1.361 tokens/s | +46% |

| Escritura, 350 tokens, thinking alto | oMLX estandar | Turbo | Mejora |
|---|---|---|---|
| Código | 87 tokens/s | 95 tokens/s | +9% |
| Razonamiento | 92 tokens/s | 104 tokens/s | +13% |
| Prosa | 77 tokens/s | 87 tokens/s | +12% |

Un prompt de 26.000 tokens pasó de unos 28 segundos a 19. La lectura de un prompt de 14.000 tokens con Neural Engine consumió aproximadamente un 28% menos de energía del Mac completo que sin ella. Sobre 24.573 posiciones, la tasa de acierto de primera elección fue del 69,36% con Neural Engine y del 69,41% sin ella (69,35% con lectura en bloques más pequeños en GPU).

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- Memoria: el servidor usó 58 GB en total con chats cortos, incluyendo el checkpoint cuantizado de 58 GB; el autor midió sobre un equipo de 128 GB y no probó Mac con menos memoria.
- Equipo medido: Mac con M4 Max (40 núcleos GPU y 128 GB de memoria unificada).
- Compatibilidad de chips: en chips M5, `start.sh` arranca oMLX estándar porque oMLX usa otros kernels; M1, M2 y M3 no han sido probados.
- Requisitos de software: oMLX 0.8.10.dev1 instalado en `/Applications`; con cualquier otra versión se ejecuta oMLX sin parche.
- Modelo dependiente: `underlotus/NemoChonk-Nano-95B-A7B-Heretic-oQ4e-mtp` (58 GB) en `~/.omlx/models` por defecto; no se han probado otras variantes de NemoChonk.
- Neural Engine: tarda unos 15 segundos tras cargar el modelo en mostrar `Neural Engine: ready`; durante los primeros segundos la escritura puede ser alrededor de un 10% más lenta mientras se construyen los programas.
- Despliegue: el parche se aplica en memoria al lanzar `start.sh`; el servidor escucha en `http://127.0.0.1:8000` y acepta cualquier opción de `omlx serve`.
- Aceleración: el camino rápido es de un prompt a la vez; con otro chat escribiendo, oMLX lee en bloques más pequeños y solo usa la GPU.

## Comparativa con modelos similares

| Aspecto | NemoChonk Nano 95B oMLX Turbo | oMLX 0.8.10.dev1 sin parche | NemoChonk Nano 95B A7B Heretic oQ4e MTP |
|---|---|---|---|
| Tipo | Parche de código sobre oMLX | Servidor de inferencia MLX | Checkpoint cuantizado del modelo |
| Lectura de prompt (25k-26k tokens, M4 Max) | 1.361 tokens/s | 932 tokens/s | No disponible |
| Escritura (razonamiento, 350 tokens) | 104 tokens/s | 92 tokens/s | No disponible |
| Uso de Neural Engine | Sí, solapado con GPU | No | No aplica |
| Licencia | Apache 2.0 | Según oMLX | Licencia propia del autor |
| Contexto | No especificado | No especificado | No especificado |

No se dispone de datos de otros modelos comparables de 95B MoE ejecutados en Apple Silicon en la información proporcionada.

## Limitaciones y advertencias

- Solo se ha medido en un M4 Max; M1, M2 y M3 no se han probado y en M5 se ejecuta oMLX estándar.
- La parte de Neural Engine usa una interfaz de Apple no pública a través del código que ya incluye oMLX; una actualización de macOS puede romperla. El parche se autocomprueba antes del primer uso y, si reporta error, la GPU lee de nuevo ese bloque; un bloqueo de la Neural Engine sin error no fue probado.
- La doble cuantización de los pesos de 8 bits de la Neural Engine cambia ligeramente los números y puede alterar la redacción de las respuestas; la métrica de acierto (69,36% frente a 69,41%) quedó dentro del ruido.
- La aceleración solo aplica a un prompt a la vez; con varios chats activos se reduce a bloques más pequeños y solo GPU.
- Durante los primeros segundos tras cargar el modelo la escritura puede ser entorno a un 10% más lenta.
- El repositorio no contiene pesos: depende de un checkpoint de terceros de 58 GB, una variante sin censura con su propia licencia, que debe revisarse antes de cualquier uso comercial.
- En los prompts de menos de unos 1.200 tokens la mejora es mínima.
- El modelo solo declara inglés y vietnamita; no hay información sobre rendimiento en castellano.
- Riesgo de alucinación y sesgos del modelo base no evaluados en la información disponible.
- Los comentarios del código están en vietnamita, lo que puede dificultar el mantenimiento a terceros.

## Enlaces

- Hugging Face: https://huggingface.co/yangyang686/NemoChonk-Nano-95B-oMLX-turbo
- Checkpoint base: https://huggingface.co/underlotus/NemoChonk-Nano-95B-A7B-Heretic-oQ4e-mtp
- oMLX: https://github.com/jundot/omlx
- Pull request de oMLX citado: https://github.com/jundot/omlx/pull/6794
- Proyecto fastnano: https://github.com/cgaspard/fastnano
- Entrada de blog de vLLM sobre dispersión de activaciones: https://vllm.ai/blog/2026-12-22-ergo-activation-sparsity

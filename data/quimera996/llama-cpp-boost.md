# Quimera996/llama.cpp-boost

## Resumen

`Quimera996/llama.cpp-boost` no es un modelo de pesos, sino un repositorio de Hugging Face que documenta un fork de `llama.cpp` optimizado para inferencia local de modelos grandes en tarjetas de 12 GB de VRAM. Lo mantiene el usuario Quimera996 y su objetivo es acelerar la generacion de tokens en conversaciones largas (hasta 430 000 tokens de contexto) sobre una RTX 4070 con 16 GB de RAM del sistema, un escenario habitual en agentes de programacion locales.

El fork incluye tres ramas en GitHub, una por cada modelo objetivo: Qwen4 35B-A3B en cuantizacion de 2 bits, Ternary Bonsai 2.5 27B e Inkling 2 Mini en 2 bits. Cada rama parte de una base distinta de `llama.cpp` (oficial b13718, el fork de Prism b12397 y el de Unsloth b12858-mix) y aplica entre 10 y 19 cambios centrados en el movimiento de memoria, el calculo de la atencion en GPU y la decodificacion especulativa.

Su relevancia es practica: publica mediciones reproducibles de velocidad de escritura en tokens por segundo antes y despues de los cambios, con mejoras de entre el 10 % y el 49 % segun modelo y longitud de chat. El material se distribuye bajo licencia MIT y no contiene ficheros de modelo; hay que compilar el fork siguiendo las instrucciones de `BOOST.md` de cada rama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: es un fork de `llama.cpp` (motor de inferencia), no un modelo |
| Parametros totales | No aplica (los modelos objetivo son Qwen4 35B-A3B, Ternary Bonsai 2.5 27B e Inkling 2 Mini) |
| Parametros activos | No disponible para Inkling 2 Mini; Qwen4 35B-A3B opera con 3B activos segun su nomenclatura |
| Longitud de contexto | Determinada por el modelo cargado; se reportan pruebas hasta 430 000 tokens (Qwen4), 150 000 (Bonsai) y 200 000 (Inkling) |
| Tipos de cuantizacion | GGUF en 2 bits y ternaria (Ternary Bonsai), segun las pruebas publicadas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No aplica (el repositorio no incluye pesos); los modelos que carga son GGUF |

## Arquitectura y entrenamiento

El repositorio no entrena modelos: modifica el codigo de inferencia de `llama.cpp`. En la rama de Qwen4, partiendo de `llama.cpp` b13718 con 20 cambios, destaca la eliminacion de la copia parcial de la memoria de chat por token (ahora se lee directamente y la memoria liberada se dedica a los expertos en GPU), el calculo de las tablas de atencion en la tarjeta en lugar de la CPU y la division de los expertos MoE en fragmentos mas pequenos para aumentar la ocupacion de la GPU. Ademas se anade el parametro `--reasoning-min`, que fuerza un minimo de tokens de razonamiento (32) para evitar bucles de llamadas a herramientas fallidas: paso de 2 de 40 intentos con repeticion a 0 de 40.

La rama de Bonsai parte de `llama.cpp` de PrismML-Eng (b12397) con 10 cambios: restringe la decodificacion especulativa a los 32 768 tokens mas frecuentes (requiere una modificacion del fichero del modelo, con script incluido), reduce el coste de verificacion de las hipotesis en GPU y precarga la siguiente porcion de memoria de contexto. El servidor lee solo el texto nuevo del chat en lugar de reprocesarlo entero. La rama de Inkling parte del fork de Unsloth (b12858-mix) con 19 cambios: evita recalcular operaciones repetidas en capas ejecutadas varias veces, agrupa calculos de atencion, adapta el ajuste de atencion para chats largos a la tarjeta concreta y fusiona tres pasos de gestion de memoria en uno. Casi todos los cambios tienen un interruptor para desactivarlos.

## Capacidades

- Decodificacion especulativa optimizada para modelos cargados por encima de la VRAM disponible (offloading a RAM del sistema).
- Gestion eficiente de contextos muy largos: hasta 430 000 tokens medidos en Qwen4 35B-A3B en 2 bits.
- Ejecucion de modelos MoE (Qwen4 35B-A3B) con reparto de expertos optimizado para GPU.
- Ejecucion de modelos ternarios (Ternary Bonsai 2.5 27B) con verificacion de hipotesis acelerada.
- Soporte de modelos con multi-ruma de capas repetidas (Inkling 2 Mini) eliminando calculos redundantes.
- Parametro `--reasoning-min` para estabilizar el razonamiento con llamadas a herramientas en cuantizaciones agresivas de 2 bits.
- Servidor HTTP compatible con la interfaz de `llama.cpp`, con lectura incremental del historial de conversacion.
- Interruptores por cambio para aislar cada optimizacion y reproducir mediciones.

## Casos de uso

- Agentes de programacion locales con historiales largos: el fork reduce la penalizacion por contexto largo, manteniendo 118 tokens/s en Qwen4 35B-A3B con 430 000 tokens frente a los 79 tokens/s del servidor original, lo que permite sesiones de depuracion de horas sin regenerar contexto.
- Inferencia en hardware de consumo con 12 GB de VRAM: permite ejecutar modelos MoE de 35B mediante offloading a RAM con una perdida de rendimiento tolerable en comparacion con el baseline.
- Despliegue de modelos ternarios en tarjetas de gama media: la rama de Bonsai mantiene 95 tokens/s a 150 000 tokens, útil para asistentes de documentacion sobre repositorios grandes.
- Evaluacion reproducible de optimizaciones de inferencia: al publicar tabla de antes/despues por cada cambio y con interruptores individuales, sirve como banco de pruebas para ingenieros que quieran dimensionar el efecto de cada tecnica.
- Servidores de chat multi-turno con reanudacion incremental: el servidor lee solo el texto nuevo del historial, reduciendo el coste de preprocesado en conversaciones acumulativas.
- Estabilizacion de razonamiento con herramientas en cuantizaciones de 2 bits: `--reasoning-min` elimina bucles de llamadas fallidas, adecuado para pipelines automaticos donde un bucle infinito bloquea la ejecucion.
- Prototipado de atencion adaptada al hardware: la rama de Inkling ajusta los parametros de atencion a la tarjeta disponible, útil para equipos que trabajan con GPUs distintas a las del autor.

## Benchmarks y rendimiento

Velocidad de escritura en tokens por segundo, servidor original frente al fork, un usuario, mismo sistema Linux, segun la model card:

| Modelo | Tokens en el chat | Original | Este fork |
|---|---:|---:|---:|
| Qwen4 35B-A3B, 2 bits | 1k | 111 | 129 |
| Qwen4 35B-A3B, 2 bits | 100k | 101 | 125 |
| Qwen4 35B-A3B, 2 bits | 430k | 79 | 118 |
| Ternary Bonsai 2.5 27B | 1k | 133 | 142 |
| Ternary Bonsai 2.5 27B | 35k | 112 | 126 |
| Ternary Bonsai 2.5 27B | 150k | 76 | 95 |
| Inkling 2 Mini, 2 bits | 1k | 87-88 | 103-105 |
| Inkling 2 Mini, 2 bits | 46k | 73 | 89 |
| Inkling 2 Mini, 2 bits | 200k | 46 | 64 |

El autor indica que Inkling lee chats largos algo mas despacio que antes: 741 frente a 764 tokens/s entre 100k y 200k. Desglose de cambios individuales medidos (no acumulables segun el autor):

| Rama | Cambio | Antes | Despues | Medido en |
|---|---|---:|---:|---|
| Qwen4 | Lectura directa de memoria de chat, memoria liberada para expertos | 90 | 118 | chat de 430k |
| Qwen4 | Tablas de atencion calculadas en GPU en lugar de CPU | 91 | 99 | chat de 100k |
| Qwen4 | Expertos divididos en piezas mas pequenas | 95 | 101 | chat corto |
| Bonsai | Decodificacion especulativa restringida a 32 768 tokens | 133 | 138 | chat corto |
| Bonsai | Menos trabajo en GPU al verificar 2 o 3 hipotesis | 79 | 85 | chat de 150k |
| Bonsai | Precarga de la siguiente porcion de memoria | 87 | 91 | chat de 150k |
| Inkling | Eliminacion de recalculos en capas repetidas | 107 | 114 | chat corto, temperatura 0 |
| Inkling | Agrupacion de calculos de atencion | 92 | 96 | chat corto |
| Inkling | Ajuste de atencion segun la tarjeta | 66 | 70 | chat de 100k |
| Inkling | Fusion de tres pasos de gestion de memoria en uno | 75 | 77 | chat de 100k |

No se publican resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM: optimizado explicitamente para una RTX 4070 de 12 GB con 16 GB de RAM del sistema; los modelos objetivo (35B-A3B, 27B, Mini) se ejecutan mediante offloading parcial a RAM.
- GPU recomendadas: al menos RTX 4070; el autor indica que muchas optimizaciones estan pensadas para la serie RTX 40. No se han probado otras tarjetas.
- Cabe en GPU de consumo: si, en RTX 4070 (12 GB). No hay datos para modelos inferiores.
- Despliegue: compilacion manual del fork `llama.cpp` (rama por modelo) seguida de ejecucion del servidor de `llama.cpp`; las instrucciones estan en `BOOST.md` de cada rama.
- Latencia y throughput: entre 118 y 129 tokens/s en Qwen4 35B-A3B, 95 a 142 tokens/s en Ternary Bonsai 2.5 27B y 64 a 105 tokens/s en Inkling 2 Mini, segun la longitud del chat.

## Comparativa con modelos similares

| Herramienta | Objetivo | Ventana optimizada | Licencia | Disponibilidad |
|---|---|---|---|---|
| `llama.cpp-boost` | Fork centrado en GPUs de 12 GB y chats largos | Hasta 430k tokens | MIT | GitHub, compilacion manual |
| `llama.cpp` oficial (ggml-org) | Motor generalista, multiples backends | Depende del modelo cargado | MIT | Repositorios y releases binarios |
| `llama.cpp` de Unsloth (b12858-mix) | Optimizaciones para modelos cuantizados y GPUs de consumo | No disponible | Licencia de llama.cpp (MIT) | GitHub |
| `llama.cpp` de PrismML-Eng (b12397) | Soporte y optimizacion de modelos ternarios | No disponible | Licencia de llama.cpp (MIT) | GitHub |

No se dispone de datos de rendimiento comparativo entre estos forks en las mismas condiciones, mas alla de las cifras del autor frente a la base correspondiente en cada rama.

## Limitaciones y advertencias

- Es un fork de investigacion personal, no un proyecto con mantenimiento garantizado; el autor solicita a otros usuarios que reporten sus mediciones.
- No incluye ficheros de modelo: requiere compilar el codigo y disponer de los modelos GGUF por separado.
- Las optimizaciones estan calibradas para la RTX 4070 del autor, con overclocking; los numeros pueden no reproducirse en otras tarjetas.
- La rama de Bonsai exige modificar el fichero del modelo (restriccion de decodificacion especulativa a 32 768 tokens) mediante un script, lo que puede afectar a la calidad de la generacion al limitar el vocabulario de hipotesis.
- Se degrada el throughput de lectura de contexto en Inkling (741 frente a 764 tokens/s), aunque la escritura mejora.
- Las mediciones son de un unico usuario y no representan escenarios concurrentes.
- En 2 bits, Qwen4 puede repetir llamadas a herramientas fallidas si no se activa `--reasoning-min`; incluso con el parametro, la cuantizacion agresiva incrementa el riesgo de errores de razonamiento.
- Riesgo de alucinacion inherente a los modelos cargados en cuantizaciones de 2 bits, no evaluado en la documentacion.
- La comparativa de rendimiento con la base de cada rama se hizo midiendo cambios uno a uno, por lo que las mejoras no son aditivas.
- No hay datos sobre sesgos ni sobre idiomas de los modelos objetivo.
- La licencia MIT cubre el codigo del fork; las licencias de los modelos GGUF utilizados deben verificarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/Quimera996/llama.cpp-boost
- Repositorio GitHub del fork: https://github.com/Quimera996/llama.cpp-boost
- llama.cpp oficial: https://github.com/ggml-org/llama.cpp
- Fork de PrismML-Eng: https://github.com/PrismML-Eng/llama.cpp
- Fork de Unsloth: https://github.com/unslothai/llama.cpp

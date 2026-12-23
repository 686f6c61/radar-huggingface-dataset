# yaser-aj/plainshell

## Resumen

plainshell es un modelo de lenguaje de 0,8 mil millones de parametros desarrollado por yaser-aj, disenado especificamente para narrar en lenguaje natural la salida de comandos de shell. Se trata de un ajuste fino (LoRA) de Qwen/Qwen3.5-0.8B, destilado a partir de Kimi-K3 en la plataforma Qai, que se integra como complemento de zsh para traducir la salida tecnica de cualquier comando a una explicacion comprensible en tiempo real.

El modelo resuelve un problema concreto: la salida de comandos de terminal es densa, tecnica y a menudo dificil de interpretar, especialmente cuando algo falla. plainshell actua como narrador local, ejecutandose en CPU sin acceso a red, con un consumo aproximado de 0,5 GB de memoria y una latencia tipica de 1 a 3 segundos por comando en 4 nucleos de CPU. Su relevancia radica en que demuestra que un modelo pequeno, ajustado con datos sinteticos y reales de alta calidad, puede resolver una tarea vertical concreta de forma privada y eficiente.

El modelo se distribuye en formato GGUF cuantizado a 4 bits (529 MB) para su uso en Ollama, con licencia Apache 2.0. Fue creado para la competicion Qai Solo Dev Showdown.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-0.8B, ajuste LoRA) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el narrador procesa hasta 8.000 caracteres por fragmento) |
| Tipos de cuantizacion | 4-bit (GGUF, 529 MB) y 8-bit (GGUF) |
| Idiomas soportados | no disponibles (el modelo card esta en ingles; las narraciones de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para Ollama) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino mediante LoRA de Qwen3.5-0.8B, un transformer de 752 millones de parametros. El entrenamiento se realizo en una unica GPU A10G durante aproximadamente 15 minutos, seguido de conversion a GGUF y cuantizacion a 4 bits para Ollama. La arquitectura subyacente es la de Qwen3.5-0.8B, sin modificaciones estructurales; el ajuste se centra en la tarea de narracion de salida de comandos.

El proceso de destilacion consta de tres rondas. En la primera se recopilaron 622 comandos reales ejecutados en un contenedor Ubuntu desechable, con tiempos, errores deliberados, flujos y salidas largas; Kimi-K3 genero las narraciones y actuo como juez con una lista de verificacion, ademas de una comprobacion offline de que cada numero de la narracion aparece en la salida. Para unas 440 herramientas no reproducibles en contenedor (gestores de servicios, herramientas de Wi-Fi y VPN, Docker, CLIs de nube), Kimi-K3 invento salidas realistas, las narro y las evaluo en tres rondas de 16 situaciones por herramienta. La segunda ronda ataco los tipos de fallo del estudiante (tablas mal leidas, causas adivinadas, conteos erroneos, flujos) y la tercera cubrio formatos poco representados: texto de ayuda y version, JSON y YAML, logs con marcas de tiempo, barras de progreso, dry runs y prompts de confirmacion. Solo se usaron ejemplos que pasaron tanto el juez como la comprobacion numerica.

En total se generaron unas 28.000 narraciones y se conservaron 22.900; el conjunto de entrenamiento final tiene 21.117 ejemplos. El coste en creditos de Kimi-K3 fue de aproximadamente 240 dolares de un presupuesto de 250.

## Capacidades

- Narracion en lenguaje natural de la salida de comandos de shell, incluyendo errores, flujos de datos y salidas largas.
- Procesamiento incremental de flujos: el narrador entrega al modelo lo que ha llegado desde la ultima comprobacion (hasta 8.000 caracteres por fragmento), de modo que comandos como `ping` se narran pieza a pieza.
- Interpretacion de formatos estructurados: tablas, JSON, YAML, logs con marcas de tiempo, barras de progreso, texto de ayuda y version, dry runs y prompts de confirmacion.
- Comprobacion numerica: el modelo mantiene la propiedad de que el 99% de los numeros de la narracion aparecen en la salida real del comando.
- Integracion con zsh mediante un hook (`plain.zsh`) y un narrador (`bin/plain-narrate`).
- Modo silencioso: no emite narracion cuando un comando tiene exito sin salida.
- Fallback: imprime la salida original si el modelo no esta disponible.
- Exencion de comandos: deja intactos pipes, ficheros, programas a pantalla completa (`vim`, `top`, `ssh`) y comandos cuyo contenido es la propia salida (`cat`, `echo`); el comando `raw <comando>` muestra la salida original.
- Ejecucion local en CPU sin acceso a red.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Narracion de errores en terminal: cuando un comando falla (por ejemplo, `cp nothing.txt work/`), el modelo explica en lenguaje llano que la operacion fallo porque el fichero no existe, a partir de la salida real del comando. Es adecuado porque el modelo fue entrenado especificamente con errores deliberados y salidas de fallo.
- Interpretacion de comandos de red: `ping`, `traceroute` o `curl` producen salidas con latencias y codigos que el modelo resume en frases como "las tres respuestas llegaron en 11,4, 12,4 y 13,4 ms". El procesamiento incremental permite narrar flujos mientras llegan.
- Diagnostico de servicios y contenedores: para salidas de `systemctl`, `docker` o CLIs de nube, el modelo fue entrenado con salidas inventadas de unas 440 herramientas no reproducibles en contenedor, por lo que puede narrar estados de servicio y errores de despliegue.
- Lectura de logs y JSON: la tercera ronda de entrenamiento cubrio logs con marcas de tiempo, JSON y YAML, lo que permite resumir salidas estructuradas de pipelines y herramientas de CI.
- Asistencia a usuarios noveles en entornos Linux: el complemento actua en cada comando sin que el usuario lo solicite, traduciendo la salida tecnica a lenguaje natural; es adecuado porque el modelo cabe en 0,5 GB de memoria y no requiere red, por lo que puede instalarse en portatiles modestos.
- Auditoria y soporte remoto con privacidad: como la salida de comandos contiene nombres de ficheros, hosts y procesos, la ejecucion local garantiza que nada sale de la maquina; es adecuado para entornos con requisitos de confidencialidad.
- Formacion y demos: el modelo permite mostrar en directo que un estudiante de 0,8B destilado de un profesor de mayor tamano puede resolver una tarea vertical con calidad utilizable.

## Benchmarks y rendimiento

Evaluacion sobre 300 comandos reservados (100 grabaciones reales y 200 inventados), nunca vistos en entrenamiento. "Pass" significa que Kimi-K3, actuando como juez, no encontro ningun error en ninguna narracion de ese comando.

| Modelo (4-bit, en Ollama) | Ejemplos de entrenamiento | Total 300 | Grabaciones reales | Herramientas inventadas |
|---|---|---|---|---|
| Qwen3.5 0.8B sin entrenar, con las instrucciones completas del profesor | 0 | 11% | 6% | 14% |
| Ronda 1 | 5.954 | 56% | 63% | 53% |
| Rondas 1-2 (interino) | 12.880 | 67% | 63% | 69% |
| Rondas 1-3 (version publicada) | 21.117 | 66% | 73% | 62% |

- El 99% de los numeros de la narracion aparecen en la salida real del comando, en todos los modelos entrenados.
- Tiempo mediano por comando: 1,3 s en 4 nucleos de CPU.
- 4-bit frente a 8-bit, medido en el modelo de la ronda 1: 56% frente a 57%, por lo que se publica el fichero de 4 bits (529 MB).
- Las dos ultimas filas empatan en el total: 40 comandos pasaron solo con el modelo interino y 36 solo con el final; las diferencias de pocos puntos son ruido del juez y de cambios menores de redaccion. Se publica el final por su mejor resultado en grabaciones reales.
- Entre 13.000 y 21.000 ejemplos la puntuacion global dejo de subir; el autor senala que un estudiante mayor o un filtro mas estricto serian los siguientes pasos.
- Las propias narraciones de Kimi-K3 pasaron el 93% de las veces en grabaciones reales al primer intento, lo que se considera el techo aproximado.

## Requisitos de hardware

- VRAM/memoria para inferencia: aproximadamente 0,5 GB de memoria en CPU con el fichero de 4 bits (529 MB); el fichero de 8 bits ocupa mas y no se especifica su tamano exacto.
- GPU recomendadas: no se requieren; el modelo esta disenado para ejecutarse en CPU. El entrenamiento se realizo en una unica GPU A10G durante unos 15 minutos.
- Cabe en cualquier GPU de consumo y en portatiles sin GPU dedicada, al ejecutarse en CPU con Ollama.
- Opciones de despliegue: Ollama (formato principal, GGUF), y por extension otros motores compatibles con GGUF como llama.cpp.
- Latencia y throughput estimados: 1 a 3 segundos por narracion tipica en 4 nucleos de CPU; mediana de 1,3 s por comando. Los flujos rapidos se narran a la velocidad del modelo.

## Comparativa con modelos similares

No se dispone de datos comparativos con modelos de la misma categoria en la informacion proporcionada. La unica comparacion disponible es frente al modelo base sin entrenar (Qwen3.5 0.8B con las instrucciones completas del profesor), que obtiene un 11% de acierto frente al 66% del modelo publicado, y frente al profesor Kimi-K3, cuyas narraciones pasan el juez el 93% de las veces en grabaciones reales.

| Modelo | Parametros | Contexto | Rendimiento (300 comandos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| plainshell (rondas 1-3) | 752 M | no disponible | 66% (73% en reales) | Apache 2.0 | GGUF en Hugging Face, Ollama |
| Qwen3.5 0.8B sin entrenar | 752 M | no disponible | 11% (6% en reales) | Apache 2.0 | Hugging Face |
| Kimi-K3 (profesor, como juez y generador) | no disponible | no disponible | 93% en reales al primer intento | no disponible | plataforma Qai |

## Limitaciones y advertencias

- El estudiante a veces malinterpreta a que columna de una tabla pertenece un numero.
- En ocasiones adivina una causa que no esta respaldada por la salida del comando.
- La puntuacion global dejo de mejorar entre 13.000 y 21.000 ejemplos; mas datos del mismo tipo no cerraran la brecha con el profesor.
- Las diferencias de pocos puntos entre rondas son ruido del juez y de cambios de redaccion, no mejoras fiables.
- El juez es estricto: una narracion falla por un solo numero erroneo, una causa adivinada o una pieza de jerga sin explicar.
- El modelo card esta redactado en ingles y los ejemplos de narracion estan en ingles; no se documentan los idiomas soportados.
- La longitud de contexto no esta documentada; el narrador limita cada fragmento a 8.000 caracteres.
- No se documentan capacidades de tool calling, agentes, vision ni audio.
- El modelo esta especializado en narracion de salida de shell; su uso fuera de esa tarea no esta evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B y los datos generados con Kimi-K3 pueden tener condiciones adicionales que no se detallan en la informacion disponible.
- El modelo tiene 0 descargas y 0 likes en Hugging Face en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yaser-aj/plainshell
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.

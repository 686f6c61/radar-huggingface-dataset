# oguzserdar/nemotron-lightning-verilog-sft

## Resumen

Nemotron-lightning-verilog-sft es un ajuste fino supervisado (SFT) del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, desarrollado por el usuario oguzserdar como entrada en la competicion White Circle Halo, pista ft-nemotron. El objetivo concreto es la generacion de modulos Verilog a partir de una especificacion, una tarea de diseno RTL donde la correccion funcional se verifica con el simulador Icarus Verilog. El modelo hereda la arquitectura hibrida Nemotron-H del base (atencion y capas Mamba, con mezcla de expertos) y un total de 31.577.940.288 parametros, de los cuales se activan aproximadamente 3.000 millones por token segun la nomenclatura A3B del nombre.

La relevancia de esta ficha es doble. Por un lado, documenta un caso de uso muy especializado (generacion de RTL verificado por simulador) con una mejora medida y honesta pero modesta: +5,3 puntos porcentuales en el conjunto oficial de 200 tareas (86,0 a 91,3 de media en tres semillas), con un intervalo de confianza que incluye el cero en ese conjunto aislado. Por otro lado, ilustra una receta de autoentrenamiento sin profesor externo: el propio modelo base genera las respuestas, un simulador filtra las correctas y solo esas trazas se usan para el ajuste LoRA.

El modelo se publica con licencia OpenMDW-1.1, en formato safetensors y con un repositorio de 63,2 GB. No hay datos de benchmarks generales publicados para este checkpoint, y el autor advierte explicitamente que solo se entreno y evaluo con tareas Verilog generadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (hibrida: atencion y capas Mamba, mezcla de expertos) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | aproximadamente 3.000 millones (nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible en la informacion proporcionada (la evaluacion usa 32.768 tokens maximos de generacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (revision a9904d24bcc1d289a1950fa9d2b978c47cf903b9), un transformer hibrido de la familia Nemotron-H que combina capas de atencion con capas Mamba y una mezcla de expertos con unos 3.000 millones de parametros activos sobre 31.580 millones totales. Sobre ese base se aplico una unica epoca de LoRA SFT con la herramienta Halo: rango 64, alpha 128, aplicado a las proyecciones de atencion, Mamba y expertos, con tasa de aprendizaje 1e-4 y scheduler coseno, empaquetado de secuencias y paralelismo de expertos 2 sobre 2 GPU H200. El entrenamiento duro 158 pasos (checkpoint 158 de la ejecucion 20261205-193526-7ee1f3) y el adaptador LoRA se fusiono en los pesos finales.

Los datos de entrenamiento son enteramente sinteticos y autogenerados: 600 preguntas Verilog generadas a partir de 14 familias de circuitos, con 4 respuestas por pregunta producidas por el propio modelo base con modo de razonamiento activado. De todas ellas se conservaron integras las 1.491 respuestas que superaron todas las comprobaciones del simulador Icarus Verilog, incluyendo el razonamiento. No se uso ningun modelo profesor ni salidas de modelos cerrados. El conjunto de datos esta publicado en oguzserdar/nemotron-lightning-verilog-sft-data.

## Capacidades

- Generacion de modulos Verilog a partir de una especificacion en lenguaje natural, con verificacion funcional mediante simulador.
- Razonamiento multi-paso con modo de pensamiento activado (etiquetas think), que es como se entreno y evaluo el modelo.
- Generacion de codigo RTL dentro de 14 familias de circuitos vistas en entrenamiento y 6 familias no vistas usadas como validacion.
- Conversacion multi-turno segun el pipeline declarado (text-generation, conversational).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso fuera del dominio Verilog: no documentadas ni evaluadas.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Generacion de borradores de modulos Verilog en flujos de diseno RTL: el modelo recibe la especificacion de un circuito y produce un modulo que puede validarse inmediatamente con Icarus Verilog, lo que encaja en un bucle de generar, simular y corregir.
- Asistencia a ingenieros de verificacion: dado que el modelo fue entrenado con trazas que pasaron el simulador, sus respuestas incluyen razonamiento intermedio util para revisar decisiones de diseno en familias de circuitos como las 14 usadas en entrenamiento.
- Generacion de codigo de testbench y modulos auxiliares en proyectos de FPGA: el modelo puede proponer implementaciones de bloques pequenos y medianos que el ingeniero revisa y simula antes de integrar.
- Prototipado rapido de circuitos didacticos: en docencia de diseno digital, el modelo puede generar ejemplos de modulos a partir de enunciados y el estudiante comprobar la correccion con un simulador libre.
- Automatizacion de pipelines de sintesis y linting: integrado con vLLM y un orquestador, el modelo puede generar candidatos de RTL que pasan por lint y simulacion antes de llegar a sintesis, reduciendo el trabajo manual en tareas repetitivas.
- Investigacion sobre autoentrenamiento con verificadores: el checkpoint y su dataset sirven como referencia reproducible de la receta de generar, filtrar con simulador y ajustar con LoRA, aplicable a otros dominios con verificador automatico.
- Evaluacion comparativa de modelos de codigo en dominios especializados: util para medir cuanto mejora un ajuste pequeno sobre un base fuerte en una tarea con criterio objetivo (simulacion), con intervalos de confianza publicados.

## Benchmarks y rendimiento

Los unicos resultados publicados son sobre tareas Verilog generadas, con modo de pensamiento activado, temperatura 1,0, top_p 0,95 y 32.768 tokens maximos, una respuesta por tarea. El conjunto oficial son 200 tareas de 6 familias de circuitos no vistas en entrenamiento; el conjunto de desarrollo son 213 tareas usadas para elegir el modelo.

| Conjunto | Semillas | Base | Este modelo |
|---|---|---|---|
| Oficial, 200 tareas | 1234, 2234, 3234 | 85, 87, 86 (media 86,0) | 92, 90, 92 (media 91,3) |
| Desarrollo, 213 tareas | 1234, 2234, 3234 | 102, 105, 105 | 110, 115, 112 |

La diferencia por tarea en el conjunto oficial es de +0,027 con intervalo de confianza al 95% de [-0,0167, +0,0683], por lo que ese conjunto aislado no excluye una mejora nula. Agrupando con el conjunto de desarrollo, la diferencia es +0,033 con intervalo [+0,0048, +0,0613]. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este checkpoint en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: alrededor de 63 GB solo para pesos, mas cache de clave-valor y estados Mamba; en la practica requiere multiples GPU o cuantizacion.
- GPU recomendadas: el autor sirve el modelo con vLLM 0.32.0 en configuracion de tensor parallel 2, lo que encaja con 2 GPU de 80 GB (H100 o H200) o 2 A100 de 80 GB. El entrenamiento se hizo en 2 H200.
- Viabilidad en GPU de consumo: no cabe en una RTX 4090 (24 GB) en BF16; seria necesaria cuantizacion agresiva y no hay datos publicados de cuantizaciones probadas para este checkpoint.
- Opciones de despliegue: vLLM 0.32.0 con los flags --trust-remote-code, --mamba-ssm-cache-dtype float32, --tensor-parallel-size 2 y --reasoning-parser nemotron_v3. No hay informacion sobre soporte en llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-lightning-verilog-sft | 31.580 M totales, unos 3.000 M activos | no disponible | 91,3 de media en conjunto oficial de 200 tareas Verilog | OpenMDW-1.1 | Hugging Face, safetensors |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31.580 M totales, unos 3.000 M activos | no disponible | 86,0 de media en el mismo conjunto | OpenMDW-1.1 | Hugging Face, safetensors |
| Otros modelos especializados en Verilog de tamano comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion con datos publicados es contra el modelo base, que sirve como referencia directa del efecto del ajuste. No se dispone de resultados de otros modelos de generacion de Verilog en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo se entreno y evaluo con tareas Verilog generadas; el autor advierte que la comprobacion de capacidad general se hizo sobre el modelo base, no sobre este checkpoint, por lo que no hay garantia de que conserve el rendimiento general del base.
- La mejora medida es pequena y, en el conjunto oficial aislado, el intervalo de confianza incluye el cero; el resultado solo es significativo al agrupar con el conjunto de desarrollo usado para elegir el modelo.
- El modelo mantiene un habito del base: declarar una salida en la lista de puertos y volver a declararla como reg en el cuerpo del modulo, lo que puede generar advertencias o errores en herramientas de sintesis estrictas.
- Riesgo de alucinacion en especificaciones ambiguas o en familias de circuitos no representadas en los datos de entrenamiento; la validacion con simulador sigue siendo imprescindible.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento fuera del dominio Verilog.
- Licencia OpenMDW-1.1: es necesario revisar sus terminos antes de uso comercial, ya que no es una licencia permisiva estandar tipo Apache o MIT.
- El despliegue requiere vLLM con soporte para la arquitectura Nemotron-H y flags especificos; no hay evidencia de soporte en otros motores de inferencia.
- El repositorio ocupa 63,2 GB y el modelo no cabe en GPU de consumo en BF16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oguzserdar/nemotron-lightning-verilog-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/oguzserdar/nemotron-lightning-verilog-sft-data
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Writeup de la competicion con intervalos y resultados por familia: https://huggingface.co/spaces/oguzserdar/halo-verilog-lightning
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/

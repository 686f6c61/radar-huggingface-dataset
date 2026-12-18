# qusaialtair/nemochonk-nano-95b

## Resumen

NemoChonk-Nano-95B-A7B es una cuantizacion comunitaria del modelo Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), un modelo de mezcla de expertos (MoE) de 95.000 millones de parametros totales y aproximadamente 7.000 millones de parametros activos. La ha publicado el usuario qusaialtair en Hugging Face y esta empaquetada en el formato propietario `.basalt` para el motor de inferencia CUDA nemochonk-engine.

El objetivo del paquete es reducir el peso del modelo de 63,32 GB (pack sin perdida) a 45,72 GB mediante cuantizacion Q3_K/Q2_K en los expertos enrutados y Q8 en las capas densas, manteniendo la cabeza de decodificacion especulativa MTP (multi-token prediction) nativa. Segun los datos del autor, esto permite servir el modelo completo en una unica GPU de consumo (RTX 5080 de 16 GB) con un contexto de 262K tokens y sin acceso a NVMe durante la inferencia.

La relevancia actual radica en que demuestra un caso real de despliegue de un MoE de 95B en hardware de consumo mediante cuantizacion agresiva de expertos, con metricas de calidad frente al pack sin perdida (KL medio de 0,069 nats, coseno de 0,978 y acuerdo top-1 del 89,8%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) derivada de Mistral 5 Nano; incluye cabeza MTP para decodificacion especulativa |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | Aproximadamente 7.000 millones (~7B) |
| Longitud de contexto | 262.144 tokens (262K) segun las mediciones del autor |
| Tipos de cuantizacion | Q3_K y Q2_K en expertos enrutados; Q8 en tensores densos; KV cache con opcion `--kv q4` |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License |
| Formato de pesos | `.basalt` (formato propietario de nemochonk-engine) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 95B de parametros totales y unos 7B activos por token, lo que reduce el coste computacional por token frente a un modelo denso de tamano equivalente. La cuantizacion comunitaria aplica precision reducida (Q3_K/Q2_K) a los expertos enrutados, que concentran la mayor parte del peso, y mantiene los tensores densos en Q8, lo que preserva la calidad de las capas mas sensibles. El pack incluye la cabeza MTP (multi-token prediction) nativa del modelo base, que se usa para decodificacion especulativa con `--spec 8`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. El autor tampoco detalla el proceso de calibracion de la cuantizacion. El motor nemochonk-engine es un runtime CUDA especializado que sirve el formato `.basalt` con soporte de decodificacion especulativa MTP y cache KV cuantizada.

## Capacidades

- Generacion de texto en dominios de codigo y prosa, con throughput medido por el autor en ambos casos.
- Razonamiento y matematicas: la puerta de calidad del pack incluye evaluacion sobre prosa, codigo, JSON y matematicas frente al pack sin perdida.
- Generacion de codigo: es el dominio con mayor rendimiento medido (131,94 tok/s con decodificacion especulativa).
- Decodificacion especulativa mediante cabeza MTP nativa (`--spec 8`), que eleva el throughput de 77,24-77,86 tok/s sin especulacion a 131,94 tok/s en codigo.
- Contexto largo de 262K tokens, segun las mediciones del autor.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Asistente de programacion en local: el modelo alcanza 131,94 tok/s en decodificacion de codigo con decodificacion especulativa MTP, lo que lo hace viable como copiloto interactivo en una estacion de trabajo con una unica GPU de consumo.
- Procesamiento de repositorios completos: con 262K tokens de contexto puede ingerir ficheros grandes o varios modulos de un proyecto en una sola pasada, util para revision de codigo y explicacion de arquitecturas.
- Generacion y validacion de JSON estructurado: la puerta de calidad del pack evalua explicitamente salidas JSON, y el formato de salida estructurado es habitual en pipelines de extraccion de datos.
- Servicio de inferencia en una sola GPU: el pack de 45,72 GB cabe en un unico acelerador de consumo segun el autor, lo que permite desplegar un MoE de 95B sin cluster ni almacenamiento NVMe en la ruta de servicio.
- Razonamiento matematico asistido: el modelo base es de proposito general y la evaluacion del pack cubre matematicas, por lo que es adecuado para resolucion de problemas paso a paso en entornos de investigacion.
- Procesamiento batch de documentos largos: el prefill medido de 1.712,7 tok/s para 1.024 tokens y 1.274,0 tok/s para 4.096 tokens permite procesar lotes de documentos en tareas de resumen o clasificacion.
- Experimentacion con cuantizacion y motores de inferencia: el pack sirve como referencia para evaluar el compromiso calidad/rendimiento de Q3_K/Q2_K en expertos frente al pack sin perdida.

## Benchmarks y rendimiento

El autor publica metricas de rendimiento de inferencia y una puerta de calidad frente al pack sin perdida, medidas en una RTX 5080 de 16 GB con Ryzen 9 9950X3D, contexto de 262K y servicio residente:

| Carga de trabajo | Rendimiento |
|---|---|
| Decodificacion individual, codigo (`--spec 8` MTP) | 131,94 tok/s (pico 145,63) |
| Decodificacion individual, prosa (`--spec 8` MTP) | 94,45 tok/s (pico 104,73) |
| Decodificacion individual, sin especulacion | 77,24-77,86 tok/s |
| Prefill por lotes, 1.024 tokens | 1.712,7 tok/s |
| Prefill por lotes, 4.096 tokens | 1.274,0 tok/s |

Puerta de calidad frente al pack sin perdida (prosa, codigo, JSON y matematicas en held-out):

| Metrica | Valor |
|---|---|
| KL medio | 0,069 nats |
| Similitud coseno | 0,978 |
| Acuerdo top-1 | 89,8% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el pack `.basalt` ocupa 45,72 GB en disco; el autor indica que se sirve en una RTX 5080 de 16 GB, lo que implica descarga de pesos por capas desde memoria del sistema o mecanismos equivalentes del motor. No se detalla el desglose de memoria residente en GPU.
- GPU recomendadas: RTX 5080 de 16 GB (medicion del autor). No se publican mediciones en A100, H100 u otras GPUs.
- Cabe en GPU de consumo: si, segun el autor, en una RTX 5080 de 16 GB con Ryzen 9 9950X3D.
- Opciones de despliegue: nemochonk-engine con `basalt serve --model nemochonk-q3k2k-q8d.basalt --kv q4`. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: 131,94 tok/s en codigo y 94,45 tok/s en prosa con decodificacion especulativa; 77,24-77,86 tok/s sin especulacion; prefill de 1.712,7 tok/s a 1.024 tokens.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base (Mistral 5 Nano) es un MoE de 95B/7B activos, pero no se han facilitado parametros, contexto, rendimiento ni licencia de alternativas de la misma categoria para construir una comparativa fiable.

## Limitaciones y advertencias

- La cuantizacion Q3_K/Q2_K en expertos introduce perdida de calidad medible: 0,069 nats de KL medio y 89,8% de acuerdo top-1 frente al pack sin perdida, lo que puede afectar a tareas sensibles a la precision.
- El formato `.basalt` y el motor nemochonk-engine son propietarios y comunitarios; no hay evidencia de soporte en los runtimes de inferencia habituales, lo que limita la portabilidad.
- Los datos de rendimiento y calidad provienen unicamente del autor y no han sido replicados de forma independiente.
- La licencia Mistral 5 Ecosystem Open-Weight License restringe el uso comercial para operadores de Model-as-a-Service y organizaciones con ingresos superiores a 1.000 millones de dolares, que requieren licencia comercial de Mistral.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos del modelo.
- El modelo y las salidas se proporcionan "as-is", sin garantias.
- El contexto de 262K tokens medido por el autor puede degradar la calidad en el extremo superior de la ventana; no se publican evaluaciones de aguja en pajar ni de recuperacion a larga distancia.

## Enlaces

- Hugging Face: https://huggingface.co/qusaialtair/nemochonk-nano-95b
- Repositorio de nemochonk-engine: https://github.com/ouroborosofficial/nemochonk-engine
- Licencia: LICENSE.md en el repositorio de Hugging Face del modelo

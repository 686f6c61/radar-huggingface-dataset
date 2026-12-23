# svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt es un empaquetado cuantizado del modelo Qwen4-35B-A3B en su variante sin censura (uncensored), preparado por el usuario svpak para el motor de inferencia Basalt. Se trata de un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales con 3.000 millones activos, derivado de los pesos uncensored de benthecarman, que a su vez parten del Qwen4-35B-A3B original de Qwen. La particularidad de este repositorio es que ofrece dos variantes de cuantizacion STQ (2,75 bpw para tarjetas de 12 GB y 3,00 bpw para tarjetas de 16 GB) con soporte de vision y de dos drafters especulativos.

El modelo resuelve el problema de ejecutar un MoE de 35B en GPU de consumo con VRAM limitada, manteniendo el contexto largo (hasta 131.072 tokens) mediante KV cache en int8 y una tabla n-gram de 10,7 GiB que se lee desde SSD. Es relevante porque demuestra que es posible servir modelos MoE grandes con cuantizacion agresiva en GPUs Blackwell de gama consumer, aunque con requisitos estrictos de hardware (NVIDIA Blackwell, 32 GB de RAM, NVMe) y un ecosistema de software muy especifico (Basalt).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con vision y drafters especulativos |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 131.072 tokens (segun comandos de lanzamiento; reducible si falta VRAM) |
| Tipos de cuantizacion | STQ 2,75 bpw (12 GB) y STQ 3,00 bpw (16 GB); expertos enrutados en ~10,46 GiB y ~11,40 GiB respectivamente |
| Idiomas soportados | Ingles, ruso y multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | `.basalt` (formato propio del motor Basalt, con secciones `dense_i8` y `meta`) |
| Tamano del repositorio | 56,0 GB |
| Tamano de cada fichero | 25,6 GiB (2,75 bpw) y 26,6 GiB (3,00 bpw) |
| Libreria | basalt |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) derivada de Qwen4-35B-A3B, con 35B de parametros totales y 3B activos por token. La variante uncensored de benthecarman modifica unicamente 100 proyecciones de atencion respecto a los pesos originales; los expertos enrutados permanecen siendo los de fabrica. Sobre esa base, svpak tomo los packs STQ de florian862-art y sustituyo solo esos 100 tensores mediante la herramienta `tools/qwen4_attn_swap.py`, verificando que la misma herramienta reproducia byte a byte los tensores originales en un control. El resultado es que solo las secciones `dense_i8` y `meta` difieren de los packs de origen, y todos los checksums de seccion verifican.

La cuantizacion STQ (formato `sushi`) comprime los pesos a 2,75 o 3,00 bits por peso, con los expertos enrutados ocupando 10,46 GiB o 11,40 GiB respectivamente. Cada fichero incluye ademas una tabla n-gram de 10,7 GiB que se lee desde el SSD, lo que explica que el tamano en disco supere la VRAM necesaria. El modelo incorpora vision y dos drafters especulativos (DFlash 2 de RadixArk) para acelerar la decodificacion. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con niveles de esfuerzo configurables (`low`, `high`, `xhigh`).
- Generacion de codigo (probado con Python) y resolucion de problemas matematicos o de razonamiento corto.
- Capacidad de vision (pipeline image-text-to-text, con flag `--vision dynamic` en el lanzamiento).
- Soporte de tool calling y tareas agente multi-paso (suite agentica de 96 ejecuciones con esfuerzo `xhigh`, 88 superadas en la variante de 3,00 bpw).
- Capacidades multilingues: ingles, ruso y multilingue.
- Modo uncensored: se han eliminado los rechazos (0 rechazos en 6 prompts de prueba con thinking off y con esfuerzo `low`, frente a 4 y 3 rechazos del pack stock).
- Decodificacion especulativa mediante dos drafters incluidos.
- API compatible con OpenAI servida en localhost por defecto.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 131.072 tokens, lo que permite mantener historiales largos y documentos de referencia en la misma ventana sin truncar.
- Generacion de codigo en produccion: soporta tool calling y tareas agente multi-paso (88 de 96 ejecuciones superadas en la suite agentica), por lo que puede integrarse en pipelines de CI/CD para generar parches, escribir tests o resolver incidencias con acceso a herramientas.
- Asistente de vision para documentos: al ser un modelo image-text-to-text, puede procesar capturas, diagramas o documentos escaneados y responder preguntas sobre ellos, con la ventaja de ejecutarse en local.
- Razonamiento local con privacidad: al ejecutarse en una GPU consumer con Basalt, permite usar un MoE de 35B sin enviar datos a la nube, adecuado para analisis de informacion sensible.
- Investigacion sobre cuantizacion extrema: sirve como banco de pruebas para evaluar el impacto de STQ a 2,75 y 3,00 bpw frente al modelo en precision completa, comparando tasas de decodificacion y calidad en tareas privadas.
- Generacion de contenido en ruso e ingles: el soporte multilingue y la ausencia de rechazos lo hacen util para tareas creativas o de traduccion en esos idiomas, con la responsabilidad de uso en manos del operador.
- Despliegue en estaciones de trabajo con GPU Blackwell: para desarrolladores que ya disponen de una RTX 50xx y quieren un modelo MoE grande con vision y contexto largo sin recurrir a servidores dedicados.

## Benchmarks y rendimiento

Los datos publicados por el autor son mediciones propias, no benchmarks estandar. Se presentan a continuacion:

| Metrica | 2,75 bpw (limitado a ~11 GiB) | 3,00 bpw |
|---|---|---|
| Rechazos, 6 prompts, thinking off | 0 | 0 |
| Rechazos, 6 prompts, esfuerzo `low` | 0 | 0 |
| Suite privada mixta, 45 tareas, esfuerzo `high` | 44 | 42 |
| Suite agentica de tool-use, 96 ejecuciones, `xhigh` | no probado | 88 |
| Decodificacion, relato en ruso | 221 tok/s (*) | 340 tok/s |
| Decodificacion, codigo Python | 128 tok/s (*) | 423 tok/s |
| Decodificacion, problema de razonamiento corto | 161 tok/s (*) | 478 tok/s |
| VRAM pico | 10,9 GiB | 15,1 GiB |

(*) El autor advierte que estas cifras son probablemente demasiado bajas: el equipo tenia poca RAM libre en esa ejecucion y unos 1,9 GiB de expertos se leyeron desde el SSD; no se repitio la medicion. Las velocidades son de extremo a extremo y medianas de tres semillas. El pack stock de 2,75 bpw rechazo 4 de los mismos 6 prompts con thinking off y 3 con esfuerzo `low`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10,9 GiB pico para el pack de 2,75 bpw (pensado para tarjetas de 12 GB) y 15,1 GiB pico para el de 3,00 bpw (pensado para tarjetas de 16 GB).
- GPU recomendadas: NVIDIA Blackwell (RTX 50xx) obligatoria segun el autor; las pruebas se realizaron en una RTX 5080 de 16 GB.
- Cabe en GPU consumer: si, en tarjetas Blackwell de 12 GB y 16 GB; el pack de 2,75 bpw se probo en una RTX 5080 con 4.700 MiB de VRAM retenidos, no en una tarjeta real de 12 GB (no probado).
- RAM y almacenamiento: 32 GB de RAM y SSD NVMe recomendados; en una tarjeta de 12 GB algunos expertos viven en RAM, y la tabla n-gram de 10,7 GiB se lee desde el SSD.
- Opciones de despliegue: motor Basalt (probado en v0.10.0; los packs STQ requieren al menos v0.7.3), con API compatible con OpenAI. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 340 tok/s (ruso), 423 tok/s (Python) y 478 tok/s (razonamiento corto) en el pack de 3,00 bpw; en el pack de 2,75 bpw, 221, 128 y 161 tok/s respectivamente, con la advertencia de que estas cifras pueden estar infravaloradas por falta de RAM.
- Parametros de lanzamiento relevantes: `--max-running 1`, `--max-context 131072`, `--kv int8`, `--ple-io direct`, `--vision dynamic`, `--ram-reserve-mib 4096` y, para el pack de 16 GB, `--vram-reserve-mib 300`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (svpak, STQ Basalt) | 35B totales / 3B activos | 131.072 | STQ 2,75 y 3,00 bpw | Apache-2.0 | Hugging Face, motor Basalt |
| benthecarman/Qwen4-35B-A3B-uncensored | 35B totales / 3B activos | no disponible | pesos uncensored de origen | no disponible en la ficha | Hugging Face |
| florian862-art/Qwen4-35B-A3B-STQ-Basalt | 35B totales / 3B activos | no disponible | STQ stock (2,75 y 3,00 bpw) | no disponible en la ficha | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | precision completa | no disponible en la ficha | Hugging Face |

La diferencia clave frente a los packs stock de florian862-art es la eliminacion de rechazos (0 frente a 4 en 6 prompts con thinking off) manteniendo los mismos expertos enrutados y solo 100 tensores de atencion modificados. Frente al modelo base de Qwen, la ventaja es la cuantizacion extrema que permite ejecutarlo en GPU consumer; la contrapartida es la perdida de precision inherente a 2,75-3,00 bpw y la dependencia de Basalt. No se dispone de datos comparativos de rendimiento frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Al haberse eliminado los rechazos, el operador es responsable del contenido generado y de su uso; no hay filtros de seguridad del modelo.
- La cuantizacion a 2,75 y 3,00 bpw introduce perdida de precision; no se ha medido la divergencia KL frente al modelo en precision completa (no probado).
- Requiere GPU NVIDIA Blackwell (RTX 50xx); no funciona en arquitecturas anteriores segun el autor.
- Depende del motor Basalt y del formato STQ; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- En tarjetas de 12 GB parte de los expertos residen en RAM y la tabla n-gram se lee desde SSD, por lo que el rendimiento depende de la RAM libre y de la velocidad del NVMe; las cifras de decodificacion del pack de 2,75 bpw pueden estar infravaloradas.
- El pack de 2,75 bpw no se ha probado en una tarjeta real de 12 GB ni en tareas agenticas.
- Las mediciones de rechazo se basan en solo 6 prompts (prueba de humo); el autor remite a la evaluacion de rechazos de benthecarman para el modelo de origen.
- La comparacion 44 frente a 42 en la suite privada es una sola ejecucion por pack y esta dentro del ruido; no implica que el pack pequeno sea mejor.
- El soporte de idiomas se limita a ingles, ruso y multilingue; no hay evaluacion detallada por idioma.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/svpak/Qwen4-35B-A3B-Uncensored-STQ-12GB-16GB-Basalt
- Pack de 8 GB del mismo autor: https://huggingface.co/svpak/Qwen4-35B-A3B-Abliterated-STQ-2.25bpw-8GB-Basalt
- Pesos uncensored de origen: https://huggingface.co/benthecarman/Qwen4-35B-A3B-uncensored
- Packs STQ stock: https://huggingface.co/florian862-art/Qwen4-35B-A3B-STQ-Basalt
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Formato STQ (sushi): https://github.com/beamivalice/sushi
